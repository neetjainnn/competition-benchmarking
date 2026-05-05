-- competition-benchmarking: Supabase schema
--
-- Run this SQL in the Supabase SQL editor (or via `psql`) once.
-- It is idempotent — safe to re-run; existing tables are left alone.
--
-- Tables:
--   skill_runs           — audit row for every skill execution
--   competitor_releases  — append-only ledger of shipped/upcoming releases
--   feature_breakdowns   — per-(feature, company) record with JSONB timeline
--   sentiment_snapshots  — point-in-time user-sentiment snapshots
--
-- Views:
--   v_releases_recent    — last 90 days of releases
--   v_feature_latest     — most recent timeline entry per (feature, company)
--   v_sentiment_latest   — latest snapshot per (feature, company)

-- ---------- skill_runs (audit) ----------
create table if not exists skill_runs (
  id            bigserial primary key,
  skill         text not null,
  run_date      date not null,
  run_at        timestamptz not null default now(),
  status        text not null default 'success',  -- success | partial | failed
  rows_written  int  not null default 0,
  run_env       text,
  error         text,
  payload_meta  jsonb
);

create index if not exists skill_runs_skill_run_date_idx
  on skill_runs (skill, run_date desc);

-- ---------- competitor_releases ----------
create table if not exists competitor_releases (
  id            bigserial primary key,
  competitor    text not null,
  feature_name  text not null,
  description   text not null,
  release_date  date not null,
  source_url    text,
  source_type   text,
  is_upcoming   boolean not null default false,
  first_seen_on date not null default current_date,
  run_id        bigint references skill_runs(id) on delete set null,
  -- Append-only: same (competitor, feature, date) only inserted once.
  -- The uploader does ON CONFLICT DO NOTHING so re-runs are idempotent.
  unique (competitor, feature_name, release_date)
);

create index if not exists releases_release_date_idx
  on competitor_releases (release_date desc);
create index if not exists releases_competitor_idx
  on competitor_releases (competitor);

-- ---------- feature_breakdowns ----------
create table if not exists feature_breakdowns (
  id                  bigserial primary key,
  feature             text not null,
  company             text not null,
  -- mechanics_timeline is an append-only JSONB array of {date, entry} objects.
  -- The uploader merges new entries in by date; uniqueness column is overwritten.
  mechanics_timeline  jsonb not null default '[]'::jsonb,
  uniqueness          text,
  first_seen_on       date not null default current_date,
  last_updated_on     date not null default current_date,
  run_id              bigint references skill_runs(id) on delete set null,
  unique (feature, company)
);

create index if not exists feature_breakdowns_feature_idx
  on feature_breakdowns (feature);

-- ---------- sentiment_snapshots ----------
create table if not exists sentiment_snapshots (
  id              bigserial primary key,
  feature         text not null,
  company         text not null,
  snapshot_date   date not null,
  what_users_say  text not null,
  insights        text not null,
  run_id          bigint references skill_runs(id) on delete set null,
  -- Each (feature, company) gets one snapshot per day max.
  unique (feature, company, snapshot_date)
);

create index if not exists sentiment_feature_idx
  on sentiment_snapshots (feature);
create index if not exists sentiment_snapshot_date_idx
  on sentiment_snapshots (snapshot_date desc);

-- ---------- helper views ----------
create or replace view v_releases_recent as
select competitor, feature_name, release_date, is_upcoming, source_url, description
from competitor_releases
where release_date >= current_date - interval '90 days'
order by release_date desc;

create or replace view v_feature_latest as
select
  feature,
  company,
  uniqueness,
  last_updated_on,
  -- last element of the timeline
  (mechanics_timeline -> jsonb_array_length(mechanics_timeline) - 1) as latest_entry,
  jsonb_array_length(mechanics_timeline) as entry_count
from feature_breakdowns;

create or replace view v_sentiment_latest as
select distinct on (feature, company)
  feature, company, snapshot_date, what_users_say, insights
from sentiment_snapshots
order by feature, company, snapshot_date desc;
