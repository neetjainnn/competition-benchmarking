#!/usr/bin/env python3
"""
uploader.py — Parse a skill's output and write it to Supabase.

Designed for the competition-benchmarking repo:
  - Reads either a JSON file, a markdown file with a fenced ```json block,
    or stdin in either format.
  - Auto-detects which of the three skills produced it from the `skill` field.
  - Writes an audit row to `skill_runs`, then writes data rows to the
    appropriate table with the correct merge semantics:

      competitor-release-tracker   → competitor_releases   (insert; idempotent on
                                                            (competitor, feature, date))
      competitor-feature-breakdown → feature_breakdowns    (upsert; merges new
                                                            timeline entries by date,
                                                            overwrites uniqueness)
      competitor-user-sentiment    → sentiment_snapshots   (insert; idempotent on
                                                            (feature, company,
                                                            snapshot_date))

Usage:
  python uploader.py --input runs/release-2026-05-05.md
  python uploader.py --input runs/feature-watchlist.json
  cat run.md | python uploader.py
  python uploader.py --input runs/sentiment.md --dry-run

Env vars (read from environment or .env in the project root):
  SUPABASE_URL          — https://<ref>.supabase.co
  SUPABASE_SECRET_KEY   — service role / secret key (full DB access)
  RUN_ENV               — optional tag, e.g. "production" or "local"
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

import requests

try:
    from dotenv import load_dotenv  # type: ignore
except ImportError:  # python-dotenv is optional in CI where env vars come from secrets
    load_dotenv = None


# ---------- config / setup ----------

REPO_ROOT = Path(__file__).resolve().parent.parent

SKILL_TO_TABLE = {
    "competitor-release-tracker": "competitor_releases",
    "competitor-feature-breakdown": "feature_breakdowns",
    "competitor-user-sentiment": "sentiment_snapshots",
}


def load_env() -> None:
    """Load .env from repo root if python-dotenv is available."""
    if load_dotenv is not None:
        load_dotenv(REPO_ROOT / ".env")


def get_supabase_config() -> tuple[str, str]:
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if not url or not key:
        sys.exit(
            "ERROR: SUPABASE_URL and SUPABASE_SECRET_KEY must be set "
            "(in .env or environment)."
        )
    return url, key


# ---------- input parsing ----------

JSON_BLOCK_RE = re.compile(r"```json\s*\n(.*?)\n```", re.DOTALL)


def extract_json_payload(raw: str) -> dict[str, Any]:
    """
    Accept either:
      - a markdown document containing a fenced ```json block, or
      - a raw JSON document.

    If markdown contains multiple ```json blocks, the LAST one is used —
    that matches the skill spec ("emit a JSON block AFTER the markdown table").
    """
    raw = raw.strip()
    if not raw:
        sys.exit("ERROR: input is empty.")

    # Try to find a fenced json block first.
    matches = JSON_BLOCK_RE.findall(raw)
    if matches:
        candidate = matches[-1].strip()
    else:
        candidate = raw

    try:
        return json.loads(candidate)
    except json.JSONDecodeError as e:
        sys.exit(f"ERROR: could not parse JSON payload: {e}")


def read_input(path: str | None) -> str:
    if path is None or path == "-":
        return sys.stdin.read()
    p = Path(path)
    if not p.exists():
        sys.exit(f"ERROR: input file not found: {path}")
    return p.read_text(encoding="utf-8")


# ---------- Supabase REST client (thin) ----------

class Supabase:
    """Minimal PostgREST client. Avoids pulling in the full supabase-py SDK."""

    def __init__(self, url: str, key: str):
        self.base = f"{url}/rest/v1"
        self.headers = {
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Prefer": "return=representation",
        }

    def insert(
        self,
        table: str,
        rows: list[dict[str, Any]],
        on_conflict: str | None = None,
        ignore_duplicates: bool = False,
    ) -> list[dict[str, Any]]:
        if not rows:
            return []
        params = {}
        headers = dict(self.headers)
        if on_conflict:
            params["on_conflict"] = on_conflict
        if ignore_duplicates:
            headers["Prefer"] = "return=representation,resolution=ignore-duplicates"
        else:
            headers["Prefer"] = "return=representation,resolution=merge-duplicates"
        r = requests.post(
            f"{self.base}/{table}",
            params=params,
            headers=headers,
            json=rows,
            timeout=30,
        )
        if not r.ok:
            raise RuntimeError(f"insert {table} failed: {r.status_code} {r.text}")
        try:
            return r.json()
        except json.JSONDecodeError:
            return []

    def select(
        self, table: str, params: dict[str, str]
    ) -> list[dict[str, Any]]:
        r = requests.get(
            f"{self.base}/{table}",
            params=params,
            headers=self.headers,
            timeout=30,
        )
        if not r.ok:
            raise RuntimeError(f"select {table} failed: {r.status_code} {r.text}")
        return r.json()

    def update(
        self, table: str, params: dict[str, str], patch: dict[str, Any]
    ) -> list[dict[str, Any]]:
        r = requests.patch(
            f"{self.base}/{table}",
            params=params,
            headers=self.headers,
            json=patch,
            timeout=30,
        )
        if not r.ok:
            raise RuntimeError(f"update {table} failed: {r.status_code} {r.text}")
        try:
            return r.json()
        except json.JSONDecodeError:
            return []


# ---------- per-skill upload logic ----------

def write_skill_run(
    sb: Supabase, skill: str, run_date: str, status: str,
    rows_written: int, error: str | None, payload_meta: dict | None
) -> int | None:
    row = {
        "skill": skill,
        "run_date": run_date,
        "status": status,
        "rows_written": rows_written,
        "run_env": os.environ.get("RUN_ENV"),
        "error": error,
        "payload_meta": payload_meta or {},
    }
    res = sb.insert("skill_runs", [row])
    return res[0]["id"] if res else None


def upload_releases(sb: Supabase, payload: dict, run_id: int | None, dry_run: bool) -> int:
    """Append-only insert. Idempotent on (competitor, feature_name, release_date)."""
    rows_in = payload.get("rows", [])
    rows_out = []
    for r in rows_in:
        rows_out.append({
            "competitor":   r["competitor"],
            "feature_name": r["feature_name"],
            "description":  r.get("description") or "",
            "release_date": r["release_date"],
            "source_url":   r.get("source_url"),
            "source_type":  r.get("source_type"),
            "is_upcoming":  bool(r.get("is_upcoming", False)),
            "run_id":       run_id,
        })
    if dry_run:
        print(f"[dry-run] would insert {len(rows_out)} rows into competitor_releases")
        if rows_out:
            print(f"[dry-run] sample row: {json.dumps(rows_out[0], indent=2)}")
        return len(rows_out)
    inserted = sb.insert(
        "competitor_releases",
        rows_out,
        on_conflict="competitor,feature_name,release_date",
        ignore_duplicates=True,
    )
    return len(inserted)


def upload_feature_breakdown(
    sb: Supabase, payload: dict, run_id: int | None, dry_run: bool
) -> int:
    """
    Upsert with timeline merge.
    For each row:
      - Fetch existing (feature, company) row if any.
      - Merge mechanics_timeline by `date` field (preserve old entries, add new).
      - Overwrite `uniqueness`.
      - Update last_updated_on.
    """
    rows_in = payload.get("rows", [])
    today = date.today().isoformat()
    written = 0

    for r in rows_in:
        feature = r["feature"]
        company = r["company"]
        new_timeline = r.get("mechanics_timeline", []) or []
        uniqueness = r.get("uniqueness") or ""

        if dry_run:
            print(
                f"[dry-run] would upsert feature_breakdowns "
                f"({feature!r}, {company!r}) with {len(new_timeline)} new "
                f"timeline entries"
            )
            written += 1
            continue

        existing = sb.select(
            "feature_breakdowns",
            params={
                "feature": f"eq.{feature}",
                "company": f"eq.{company}",
                "select":  "id,mechanics_timeline",
            },
        )

        if existing:
            old_timeline = existing[0].get("mechanics_timeline") or []
            merged = _merge_timeline(old_timeline, new_timeline)
            sb.update(
                "feature_breakdowns",
                params={"id": f"eq.{existing[0]['id']}"},
                patch={
                    "mechanics_timeline": merged,
                    "uniqueness":         uniqueness,
                    "last_updated_on":    today,
                    "run_id":             run_id,
                },
            )
        else:
            sb.insert("feature_breakdowns", [{
                "feature":            feature,
                "company":            company,
                "mechanics_timeline": new_timeline,
                "uniqueness":         uniqueness,
                "first_seen_on":      today,
                "last_updated_on":    today,
                "run_id":             run_id,
            }])
        written += 1
    return written


def _merge_timeline(
    old: list[dict[str, Any]], new: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Combine timelines, dedupe on (date, entry), keep chronological order."""
    seen = set()
    merged: list[dict[str, Any]] = []
    for item in list(old) + list(new):
        if not isinstance(item, dict):
            continue
        d = item.get("date")
        e = item.get("entry")
        if not d or not e:
            continue
        key = (d, e.strip())
        if key in seen:
            continue
        seen.add(key)
        merged.append({"date": d, "entry": e})
    merged.sort(key=lambda x: x["date"])
    return merged


def upload_sentiment(sb: Supabase, payload: dict, run_id: int | None, dry_run: bool) -> int:
    """Insert one snapshot per (feature, company, snapshot_date). Idempotent."""
    rows_in = payload.get("rows", [])
    snapshot_date = payload.get("run_date") or date.today().isoformat()
    rows_out = []
    for r in rows_in:
        rows_out.append({
            "feature":        r["feature"],
            "company":        r["company"],
            "snapshot_date":  snapshot_date,
            "what_users_say": r["what_users_say"],
            "insights":       r["insights"],
            "run_id":         run_id,
        })
    if dry_run:
        print(f"[dry-run] would insert {len(rows_out)} rows into sentiment_snapshots")
        if rows_out:
            print(f"[dry-run] sample row: {json.dumps(rows_out[0], indent=2)}")
        return len(rows_out)
    inserted = sb.insert(
        "sentiment_snapshots",
        rows_out,
        on_conflict="feature,company,snapshot_date",
        ignore_duplicates=True,
    )
    return len(inserted)


# ---------- main ----------

def main() -> None:
    parser = argparse.ArgumentParser(description="Upload a skill run to Supabase.")
    parser.add_argument(
        "--input", "-i", default=None,
        help="Path to a .md or .json file. If omitted, reads stdin."
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Parse and validate, but don't write to Supabase.",
    )
    args = parser.parse_args()

    load_env()
    raw = read_input(args.input)
    payload = extract_json_payload(raw)

    skill = payload.get("skill")
    if skill not in SKILL_TO_TABLE:
        sys.exit(
            f"ERROR: payload.skill must be one of {list(SKILL_TO_TABLE)}, "
            f"got {skill!r}"
        )

    run_date = payload.get("run_date") or date.today().isoformat()
    n_rows = len(payload.get("rows", []))
    print(f"[uploader] skill={skill} run_date={run_date} rows={n_rows} "
          f"dry_run={args.dry_run}")

    if args.dry_run:
        sb = None  # type: ignore  # avoid hitting network in dry-run
    else:
        url, key = get_supabase_config()
        sb = Supabase(url, key)

    run_id: int | None = None
    if not args.dry_run:
        run_id = write_skill_run(
            sb, skill=skill, run_date=run_date, status="success",
            rows_written=0, error=None,
            payload_meta={"input_rows": n_rows},
        )

    try:
        if skill == "competitor-release-tracker":
            written = upload_releases(sb, payload, run_id, args.dry_run)
        elif skill == "competitor-feature-breakdown":
            written = upload_feature_breakdown(sb, payload, run_id, args.dry_run)
        elif skill == "competitor-user-sentiment":
            written = upload_sentiment(sb, payload, run_id, args.dry_run)
        else:
            sys.exit(f"ERROR: unhandled skill {skill!r}")
    except Exception as e:
        if not args.dry_run and run_id is not None:
            sb.update(
                "skill_runs",
                params={"id": f"eq.{run_id}"},
                patch={"status": "failed", "error": str(e)[:2000]},
            )
        raise

    # Patch the audit row with final count.
    if not args.dry_run and run_id is not None:
        sb.update(
            "skill_runs",
            params={"id": f"eq.{run_id}"},
            patch={"rows_written": written},
        )

    print(f"[uploader] done — {written} rows written.")


if __name__ == "__main__":
    main()
