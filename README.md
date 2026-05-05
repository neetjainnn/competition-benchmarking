# competition-benchmarking

Daily competitive intelligence pipeline for Upstox.

Three Claude skills sweep 19 Indian retail brokers + Upstox every night, and
the resulting JSON gets persisted to a Supabase database. A `routine`
deployment runs the LLM half on a 9pm IST cron; the Python uploader writes
the structured output to the right tables with the right merge semantics.

```
            ┌──────────────────────────────────────┐
            │           routine (9pm IST)          │
            │  invokes the 3 skills with Claude    │
            └────────────────┬─────────────────────┘
                             │ writes runs/<skill>/<date>.md
                             ▼
            ┌──────────────────────────────────────┐
            │      scripts/run_all.py              │
            │  finds today's outputs, calls        │
            │  uploader.py on each                 │
            └────────────────┬─────────────────────┘
                             │ HTTPS (PostgREST)
                             ▼
            ┌──────────────────────────────────────┐
            │   Supabase: 4 tables + 3 views       │
            │   skill_runs, competitor_releases,   │
            │   feature_breakdowns,                │
            │   sentiment_snapshots                │
            └──────────────────────────────────────┘
```

## Repo layout

```
competition-benchmarking/
├── skills/
│   ├── competitor-release-tracker/   SKILL.md + references/sources.md
│   ├── competitor-feature-breakdown/ SKILL.md + references/sources.md
│   └── competitor-user-sentiment/    SKILL.md + references/sources.md
├── scripts/
│   ├── uploader.py            parses one skill output, uploads to one table
│   └── run_all.py             finds today's outputs, calls uploader on each
├── sql/
│   └── schema.sql             4 tables + 3 helper views (idempotent)
├── samples/                   tiny fixtures for dry-run testing
├── routine.yaml               schedule + step config for the routine runtime
├── .github/workflows/daily.yml  optional GitHub Actions fallback
├── .env.example               copy to .env locally, never commit .env
└── requirements.txt           requests, python-dotenv
```

## How the pieces fit together

The skills (`skills/*/SKILL.md`) are the same Claude skills you've been using
interactively. Each one ends with a fenced ` ```json ` block that `uploader.py`
parses. The skills don't know anything about Supabase — they just produce
markdown tables + a JSON sibling.

`uploader.py` is the only thing that talks to Supabase. It takes a file
(or stdin), finds the JSON block, looks at `skill` to figure out which table
to write to, and applies the right merge logic:

| Skill | Table | Merge behavior |
|---|---|---|
| `competitor-release-tracker`   | `competitor_releases`  | Insert with `ON CONFLICT DO NOTHING` on `(competitor, feature_name, release_date)`. Re-running the same day is safe. |
| `competitor-feature-breakdown` | `feature_breakdowns`   | Upsert on `(feature, company)`. New `mechanics_timeline` entries are merged into the existing JSONB array; `uniqueness` is overwritten. |
| `competitor-user-sentiment`    | `sentiment_snapshots`  | Insert with conflict-ignore on `(feature, company, snapshot_date)`. Each day is its own snapshot. |

Every run also writes one row to `skill_runs` with the count, status, and any
error — that's your audit trail.

## One-time setup

### 1. Apply the schema in Supabase

Open Supabase → SQL Editor, paste `sql/schema.sql`, run it. Idempotent, so
running it again is safe.

### 2. Rotate keys (you leaked the previous ones in chat)

Supabase Dashboard → Settings → API → Reset on:

- the secret / service_role key
- the publishable / anon key

Save the new secret key — you'll need it in step 3.

### 3. Local development

```bash
cp .env.example .env
# Edit .env with the rotated SUPABASE_URL and SUPABASE_SECRET_KEY

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Smoke test against the sample fixtures (no DB writes)
python scripts/uploader.py --input samples/release_sample.json --dry-run
python scripts/uploader.py --input samples/feature_sample.json  --dry-run
python scripts/uploader.py --input samples/sentiment_sample.json --dry-run

# Real upload of a sample (writes 1-2 rows you can clean up after):
python scripts/uploader.py --input samples/release_sample.json
```

### 4. Hand the repo to routine

Push to GitHub, point routine at the repo. Set these as secrets in routine's
secret store (NOT in `.env` — `.env` is for local only and is gitignored):

- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`
- `RUN_ENV` = `production` (optional)

Routine reads `routine.yaml` for the schedule and step config. The default is
9pm IST every day, all three skills, then upload.

### 5. (Optional) GitHub Actions backup

`.github/workflows/daily.yml` runs the upload half on GitHub Actions at
21:30 IST. Useful if you want belt-and-suspenders, or if you'd rather skip
routine for the upload step. Set the same two secrets in GitHub repo
Settings → Secrets and variables → Actions.

## Output convention routine must follow

Routine writes each skill's full Claude output (markdown table + the JSON
block) to:

```
runs/<skill-name>/<YYYY-MM-DD>.md
```

For example:
```
runs/competitor-release-tracker/2026-05-05.md
runs/competitor-feature-breakdown/2026-05-05.md
runs/competitor-user-sentiment/2026-05-05.md
```

Then `scripts/run_all.py` finds those files and uploads each one. The
uploader extracts the last fenced ` ```json ` block from the markdown — the
markdown table itself is preserved in the file for debugging but isn't
written to the database.

## Re-running and idempotency

- **Releases**: re-uploading the same day is safe — duplicate
  `(competitor, feature, date)` rows are skipped.
- **Feature breakdown**: the timeline is merged. If today's output has the
  same `(date, entry)` as yesterday's, it stays one entry. New dated entries
  get appended. `uniqueness` is overwritten with whatever today produced.
- **Sentiment**: one snapshot per `(feature, company, date)` — re-running the
  same day overwrites that day's snapshot via conflict-ignore.

## Querying the data

A few starter queries (pasted into Supabase SQL editor):

```sql
-- What did competitors ship this week?
select competitor, feature_name, release_date
from v_releases_recent
where release_date >= current_date - 7;

-- Latest watchlist mechanics across competitors
select company, latest_entry, uniqueness
from v_feature_latest
where feature = 'watchlist';

-- Today's user sentiment on MTF
select company, what_users_say, insights
from v_sentiment_latest
where feature = 'mtf';

-- Audit: did all three skills run today?
select skill, status, rows_written, error, run_at
from skill_runs
where run_date = current_date
order by run_at desc;
```

## Failure modes worth knowing

- **JSON block missing or malformed.** Uploader exits with a clear error and
  writes a `failed` row to `skill_runs`. Re-run after fixing the skill output.
- **Skill output is empty (`rows: []`).** Valid — upload still creates a
  `skill_runs` row with `rows_written: 0`. Useful signal that a quiet day was
  honestly quiet, not a pipeline break.
- **Supabase secret key revoked.** Uploader fails fast with a 401. Rotate and
  re-run. Re-running is safe; nothing partial gets stuck.

## Security

- `.env` is gitignored. Never commit it.
- Real secrets live in routine's secret store and GitHub Actions secrets only.
- The `SUPABASE_SECRET_KEY` bypasses RLS — treat it like a database password.
- If the secret key leaks (it has, before — that's why this README is paranoid
  about it), rotate immediately at Supabase → Settings → API.
