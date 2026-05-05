#!/usr/bin/env python3
"""
run_all.py — orchestrator the daily 9pm cron calls.

This script runs every night. It does NOT generate the competitor data itself;
that's the job of `routine` (or whatever runtime is invoking this repo).
What this script does:

  1. Find the freshest skill output produced by the runtime, in `runs/`.
     Convention: routine writes its output as
         runs/<skill-name>/<YYYY-MM-DD>.md
     with the skill's full output (markdown table + JSON block) in it.

  2. For each skill that has a fresh run for today, invoke uploader.py on it.

  3. Summarize what happened to stdout.

If you want to run JUST one skill, use uploader.py directly:
    python scripts/uploader.py --input runs/competitor-release-tracker/2026-05-05.md

This script is the convenience layer over uploader.py for the daily routine.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR  = REPO_ROOT / "runs"
UPLOADER  = REPO_ROOT / "scripts" / "uploader.py"

SKILLS = [
    "competitor-release-tracker",
    "competitor-feature-breakdown",
    "competitor-user-sentiment",
]


def find_latest_run(skill: str, target_date: str) -> Path | None:
    """
    Look for runs/<skill>/<YYYY-MM-DD>.md or .json.
    Falls back to the most recent file in that directory if today's isn't there.
    """
    skill_dir = RUNS_DIR / skill
    if not skill_dir.exists():
        return None
    today_md = skill_dir / f"{target_date}.md"
    today_json = skill_dir / f"{target_date}.json"
    if today_md.exists():
        return today_md
    if today_json.exists():
        return today_json
    candidates = sorted(
        list(skill_dir.glob("*.md")) + list(skill_dir.glob("*.json")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return candidates[0] if candidates else None


def upload(path: Path) -> bool:
    """Invoke uploader.py as a subprocess. Returns True on success."""
    print(f"\n--- uploading {path.relative_to(REPO_ROOT)} ---", flush=True)
    result = subprocess.run(
        [sys.executable, str(UPLOADER), "--input", str(path)],
        env=os.environ.copy(),
    )
    return result.returncode == 0


def main() -> None:
    today = date.today().isoformat()
    print(f"[run_all] target_date={today}")
    print(f"[run_all] runs dir: {RUNS_DIR}")
    if not RUNS_DIR.exists():
        sys.exit(
            f"[run_all] no runs/ directory yet — routine should write skill outputs to "
            f"{RUNS_DIR}/<skill>/<YYYY-MM-DD>.md before this script is called."
        )

    failures: list[str] = []
    skipped:  list[str] = []
    succeeded: list[str] = []

    for skill in SKILLS:
        path = find_latest_run(skill, today)
        if path is None:
            skipped.append(skill)
            print(f"[run_all] skipping {skill}: no run files found")
            continue
        ok = upload(path)
        (succeeded if ok else failures).append(skill)

    print("\n========== summary ==========")
    print(f"succeeded: {succeeded}")
    print(f"failed:    {failures}")
    print(f"skipped:   {skipped}")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
