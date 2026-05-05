---
name: competitor-feature-breakdown
description: "Research and benchmark how a specific feature works across competitors in the Indian retail brokerage and investment-platform space. Covers 19 competitors plus Upstox with equal coverage — Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock, Finvasia, Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal. Use whenever the user asks to compare a feature across competitors, benchmark a feature, do a feature teardown, see how competition handles X, or understand what is unique about a competitor implementation. Examples: benchmark watchlist, feature breakdown for screeners, how does competition do GenAI, compare MTF, what is everyone doing on US stocks, or simply scalper or homepage. Output is a single 4-column table — Feature, Company, Mechanics (date-prefixed timeline that is append-only across runs), Uniqueness."
---

# Competitor Feature Breakdown

Produces a deep, multi-source feature teardown across 19 competitors plus Upstox. The output is a single 4-column table that benchmarks how each company implements a given feature, with explicit attention to UX/UI choices and a timeline of changes maintained inline within the Mechanics column.

## Scope

**Companies covered (20 total — 19 competitors + Upstox):**

Upstox (always first row), then: Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock (Mirae Asset), Finvasia, Kotak Neo (Kotak Securities), HDFC SKY (HDFC Securities), ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal.

**Equal coverage rule:** All 19 competitors get the full source pass on every run — no tiering, no shortcuts. The fact that some competitors ship features less frequently doesn't justify checking them less thoroughly. A bank-backed broker's MTF implementation should be researched with the same care as Zerodha's. This rule mirrors the competitor-release-tracker skill.

**Input:** A feature name. The user types something like "benchmark watchlist", "feature breakdown for screeners", "compare US stocks", or just "scalper".

**Features the skill handles (the user's defined list):**
1. watchlist
2. search
3. screeners
4. api trading
5. algo trading
6. advisory
7. mtf
8. us stocks
9. insurance
10. uplearn (learning platform)
11. strategy builder
12. scalper
13. orders page
14. holding page
15. funds page
16. homepage
17. genai

If the user asks for a feature not on this list, attempt the benchmark anyway — the workflow is feature-agnostic. Mention briefly that it's outside the canonical list but proceed.

## Workflow

### Step 1: Confirm the feature only if ambiguous

If the user is clear ("benchmark watchlist", "how does the competition do scalper"), skip to Step 2. Only ask for clarification if the feature name is genuinely ambiguous (e.g. "compare orders" — orders page UX or order-types-supported?).

### Step 2: Fetch sources per the source map — DIG HARD, EQUAL COVERAGE FOR ALL 19 + UPSTOX

Read `references/sources.md` for the full per-competitor and per-feature source map. **Default behavior is to dig deep on every competitor — no tiering, no shortcuts.**

For **each of the 20 companies** (19 competitors + Upstox), exhaust these source types:

1. **Help center / user manual article** for that feature (often the most accurate mechanics source — e.g. support.zerodha.com, support.groww.in, help.dhan.co)
2. **Feature landing page** if one exists (e.g. dhan.co/mtf-online/, groww.in/mtf, indmoney.com/us-stocks)
3. **App store release notes** — the "What's New" section of Play Store and App Store often contains feature-specific updates with dates
4. **Walkthrough / review** with UX/UI detail (chittorgarh, garvthakur, YouTube walkthroughs, Mint/ET product reviews)
5. **Pricing page** if quantitative limits matter for this feature
6. **Forum / community** (TradingQnA for Zerodha, MadeForTrade for Dhan, Fyers Community, etc.) — pinned product threads often have version history
7. **App store screenshots** — for surface features (homepage, orders page, holdings page, funds page, search), screenshots are often the only reliable source

Use 3-5 sources per (feature × company) — enough to triangulate mechanics, capture vendors used, and gather UX nuance. Don't pad; if a competitor's feature is a thin wrapper around a partner product (e.g. Angel One US Stocks → Vested), call that out as part of the mechanics.

**Bank-backed brokers and US-stock specialists need extra care:** their help centers are often more useful than blogs. For Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan — start with help center + app store. For Vested, Stockal, m.Stock — start with feature landing page + app store.

**For GenAI specifically:** the definition is broad — "how is the competition using GenAI for users." Capture any user-facing GenAI deployment, regardless of category (chat, research, smart screening, anomaly detection, AI search, summarization, recommendations, etc.). One row per competitor's primary GenAI product or feature; if a competitor has multiple, mention them all in one row.

**For surface features (homepage, orders page, holdings page, funds page, search):** docs are thin. Lean on app store screenshots, YouTube walkthroughs, and review sites with screenshots. UX/UI observations are the bulk of the output for these features.

### Step 3: Skip if absent

If a competitor doesn't have the feature at all (e.g. Sahi doesn't sell insurance, Dhan doesn't offer US stocks, m.Stock doesn't have algo trading), **skip that competitor entirely for that feature.** Do not add a "Not offered" row. The table only contains positive findings.

### Step 4: Same feature, different product surfaces — separate rows

If a single competitor has the same feature across multiple distinct product surfaces (e.g. Dhan has watchlist in both the main app AND in Options Trader app, or INDmoney has watchlist in both INDstocks and Flash apps), **create separate rows for each surface.** Use parenthetical to distinguish:

```
| Watchlist | Dhan (main app) | ... | ... |
| Watchlist | Dhan (Options Trader) | ... | ... |
```

This keeps the comparison clean instead of conflating different implementations into one cell. Rule of thumb: if the surfaces have meaningfully different mechanics, capacities, or UX, they warrant separate rows.

### Step 5: Output — timeline-based Mechanics column

**One single 4-column table. That's it.**

```
| Feature | Company | Mechanics | Uniqueness |
|---------|---------|-----------|------------|
| Watchlist | Upstox | 2026-05-05 → 10 watchlists × 100 stocks each. Tap-to-add from search. Sortable by name, LTP, % change. Drag-to-reorder. Synced across web/mobile. In-house infra. | Mid-pack on capacity. No standout differentiator vs. competitors. |
| Watchlist | Zerodha | 2026-05-05 → 25 lists × 250 symbols. Custom Groups feature lets users create sub-folders within a watchlist. Tap-to-add from search. Sorting by 5 criteria. Drag-to-reorder. Price alerts via in-app + email (uses Twilio for SMS). In-house infra. Universal keyboard shortcuts on web. | Custom Groups feature is unique — sub-folders within a watchlist let traders organize by sector/strategy without using up a full slot. |
| Watchlist | Dhan (main app) | 2026-05-05 → 20 watchlists × 250 symbols. Multiple custom watchlists. In-line buy/sell from watchlist row. Shareable via link. TradingView integration shows watchlist on charts (uses tv.dhan.co integration). | Watchlists shareable via link — useful for traders who follow community pickers or want to share with friends. In-line buy/sell from watchlist row reduces clicks for active traders. |
| ... | ... | ... | ... |
```

**Column rules:**

- **Feature** — same value for all rows in the table (the feature being benchmarked). Repeat in every row for sortability.
- **Company** — Upstox or one of the 19 competitor display names. If multiple product surfaces exist for one competitor, use parenthetical (e.g. "Dhan (Options Trader)"). 
- **Mechanics** — Date-prefixed timeline. **Format: `YYYY-MM-DD → [description]`.** First run for any competitor sets a single baseline entry with today's date. Subsequent runs append new dated entries when changes are detected. Each entry should cover: how the feature works, capacities/limits, UX/UI specifics, vendors/third-parties used (mentioned inline, no separate column), key flows. Aim for 2-5 dense sentences per timeline entry. Don't pad.
- **Uniqueness** — What's genuinely distinctive about this competitor's implementation, OR something good a PM could learn from even if not unique. Compare against other rows mentally and surface the differentiator. Could be: a quantitative advantage (highest limit, fastest), a UX choice (single-screen layout, swipe-to-buy), a partnership (Sensibull integration, Vested for US stocks), positioning (trader-first vs investor-first), or a missing thing that's intentional. If genuinely nothing is unique — i.e. "parity with the rest" — say that explicitly. Don't invent uniqueness. **Uniqueness is overwritten on each run, not timestamped** — it reflects current-state assessment, not history. The history of the feature lives in Mechanics.

**Sort order:** Group by Company in the order: Upstox first, then Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock, Finvasia, Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal. (Upstox first so the user sees their own implementation as the anchor.)

**No prose, no summary, no headers.** Just the table. End with one short closing line: "Want me to dig deeper on any of these?"

### Step 6: Append-only timeline behavior on reruns

This is the core architectural principle of this skill — explicitly different from the release tracker.

When the skill is rerun for the same feature (in a future conversation, when persistence is wired up via Supabase, OR when the user pastes the previous run's table back in):

- **Never strip existing timeline entries.** The Mechanics column is cumulative.
- For each (feature × company), the Mechanics cell maintains a chronological timeline of dated entries.
- On rerun, fetch fresh sources and **append a new dated entry only if there's a genuine change** — new mechanic, capacity bump, vendor change, UX overhaul, removal. Even minor updates (e.g. "limit increased from 250 to 500 symbols") get an entry per user spec.
- Entries are append-only forever. Cell will grow long over 1-2 years; that's by design.
- For removed capabilities, do not delete the original entry. Add a new dated entry like `2026-08-12 → Removed: shareable watchlist links no longer work.`
- **Uniqueness column gets fully rewritten on each run** — it's a current-state assessment.

**Cross-skill handoff with competitor-release-tracker:**

When the user runs both skills in the same conversation, or pastes recent release tracker output before running feature breakdown, this skill should cross-reference:

- If a release tracker row matches the feature being benchmarked AND the company, use the release date as the timeline entry date and incorporate the release tracker's description as a dated entry in Mechanics.
- Example: release tracker says "Dhan launched Gold Vault on 2026-04-30." If the user later runs feature breakdown on "us stocks" or "wealth management" or any related category, the Dhan row should incorporate this as a dated entry.

**For v1 (no Supabase persistence yet):** the skill always produces a full snapshot with `2026-MM-DD → [current state]` as the only timeline entry per cell, unless the user pastes prior runs or release tracker output for cross-reference. Append-only behavior across truly persistent runs activates once the Supabase pipeline is wired in. The output structure is already shaped to support it.

### Step 7: Structured JSON output (for Supabase upload)

**After the markdown table, ALWAYS emit a JSON block in a fenced ```json code block.** This is required, not optional. The uploader script parses this block and writes/upserts to the `feature_breakdowns` table in Supabase.

**The JSON must follow this exact shape:**

```json
{
  "skill": "competitor-feature-breakdown",
  "run_date": "YYYY-MM-DD",
  "feature": "watchlist",
  "rows": [
    {
      "feature": "watchlist",
      "company": "Upstox",
      "mechanics_timeline": [
        {"date": "2026-05-05", "entry": "Up to 50 watchlists × 50 stocks each. Search-to-add via universal search bar. Sorting by name, LTP, % change, exchange. Drag-to-reorder; long-press to rearrange. Synced across web, mobile, and Pro Web. Predefined market index lists (Nifty 50, Bank Nifty, Sensex). In-house infrastructure."}
      ],
      "uniqueness": "Mid-pack on capacity. Cross-surface sync (app + web + Pro Web) is solid. Currently lacks shareable lists, bulk import, custom groups, and tag-based discovery."
    },
    {
      "feature": "watchlist",
      "company": "Zerodha",
      "mechanics_timeline": [
        {"date": "2026-05-05", "entry": "Kite Web: 25 watchlists × 250 instruments each (up from 7×100 in May 2025). Custom Groups feature lets users create sub-folders within a single watchlist..."}
      ],
      "uniqueness": "Custom Groups with collapse/expand and color coding is genuinely differentiated."
    }
  ]
}
```

**JSON field rules:**

- **`skill`** — Always the literal string `"competitor-feature-breakdown"`. Never change.
- **`run_date`** — Today's date in YYYY-MM-DD format.
- **`feature`** — The feature being benchmarked. Lowercase, single-word or hyphenated where natural (e.g. `"watchlist"`, `"us-stocks"`, `"api-trading"`, `"genai"`). Use the same canonical form across runs so the uploader can match.
- **`rows`** — Array of one object per (feature × company) covered. Each row is a snapshot of current research findings.
- **`feature`** in row — Same as top-level `feature`. Repeat for every row (uploader uses this for the unique constraint).
- **`company`** — Display name string. Use exact strings: `"Upstox"`, `"Zerodha"`, `"Groww"`, `"Dhan"`, `"Dhan (main app)"`, `"Dhan (Options Trader)"`, `"Sahi"`, `"INDmoney"`, `"INDmoney (main app)"`, `"INDmoney (INDstocks/Flash)"`, `"Angel One"`, `"Motilal Oswal"`, `"Motilal Riise"`, `"5paisa"`, `"Paytm Money"`, `"Fyers"`, `"m.Stock"`, `"Finvasia"`, `"Kotak Neo"`, `"HDFC SKY"`, `"ICICI Direct"`, `"SBI Securities"`, `"Sharekhan"`, `"Vested"`, `"Stockal"`. When a competitor has multiple product surfaces, use the parenthetical form consistently — uploader treats `"Dhan (main app)"` and `"Dhan (Options Trader)"` as separate companies.
- **`mechanics_timeline`** — Array of dated entries. Each entry is `{"date": "YYYY-MM-DD", "entry": "<text>"}`. On first run for a (feature × company), the array has one entry with today's date. On reruns, it's the skill's responsibility to fetch the existing timeline (when the user pastes prior runs) and add new dated entries; the uploader will then merge these with what's already in Supabase.
- **`uniqueness`** — Plain text current-state assessment. Single string, not an array. The uploader **overwrites** this field on every run (current-state, not history).

**Critical JSON rules:**

- Every row in the markdown table MUST have a corresponding object in the JSON array, in the same order.
- Skip absent competitors entirely (no row in table = no row in JSON). Never emit empty placeholder rows.
- Timeline entry text in JSON should NOT include the `YYYY-MM-DD →` prefix that the markdown table uses — the date is in the `date` field separately. Strip the prefix when building JSON.
- Same feature, multiple product surfaces (e.g. Dhan main app + Options Trader) = separate rows with parenthetical company names, exactly as the markdown table.
- Vendors mentioned inline in the entry text — no separate vendor field.
- The JSON must be valid — no trailing commas, properly escaped quotes inside strings, line breaks as `\n`.

## Key behaviors and rules

### UX/UI is required for every feature

Even for "API trading" or "Insurance," the skill captures UX choices — where the feature lives in the app, what the entry CTA looks like, what the journey feels like. This is non-negotiable per user spec. If sources are thin on UX (Motilal especially, plus most bank-backed brokers), supplement with app store gallery screenshots and chittorgarh/garvthakur reviews that include screenshots.

### Skip absences silently

If a competitor doesn't have the feature, no row. Don't note the absence anywhere in the table. Don't list "not offered by: X, Y, Z" at the bottom. The user can read the gaps from which competitors are missing from the table.

### GenAI is broad, not narrow

When the feature is "genai", capture every user-facing GenAI deployment — not just LLM chatbots. Smart alerts, AI-driven recommendations, AI scan builders, AI research summaries, AI categorization — all count. Each competitor gets one row even if they have multiple GenAI features; describe all in the Mechanics column.

### Source weight: docs > marketing

When mechanics from the help center conflict with what a feature landing page claims, trust the help center. Marketing pages overstate.

### Vendors mentioned inline in Mechanics

No separate column for third-party services or vendors. Mention them in Mechanics where relevant: "TradingView for charts (uses tv.dhan.co integration)", "Twilio for SMS alerts", "DriveWealth and Alpaca as the SEC-registered US brokers", "Sensibull for option strategy builder", "Blostem for FD aggregation", "Vested as the US stocks partner", etc. Vendor changes over time get their own dated timeline entry.

### Don't fabricate

If a source is thin and you can't confidently characterize a competitor's implementation, write a shorter row honestly. A 1-sentence row that's accurate beats a 5-sentence row that's invented. Flag thin coverage with: "(coverage thin — based on app store screenshots only)" inline in Mechanics.

### Upstox row

For Upstox, the skill should rely on its existing knowledge of Upstox's product surfaces and the user's prior context. If a feature is brand-new at Upstox or the user is currently building it (e.g. the Scanners Platform), describe the *current* state and flag the in-progress work in the Mechanics column.

## Common failure modes to avoid

- **Treating marketing pages as ground truth.** Cross-check with help docs and reviews.
- **Padding with parity.** If 5 competitors all do the same thing, the Uniqueness column for those 5 should be terse — "parity with rest" or empty. Save space for the genuinely differentiated rows.
- **Drifting back into prose.** No summaries, no per-competitor sections, no analysis. The output is the table and a single closing line.
- **Confusing partner products with native ones.** Zerodha's option strategy builder is Sensibull (third-party); Angel One's US stocks are via Vested. These should be flagged as partner integrations in Mechanics, not described as native.
- **Skipping the UX/UI capture.** Even for API trading — note developer onboarding flow, doc quality, sandbox availability, etc.
- **Inflating GenAI rows.** Don't add competitors with no actual GenAI just because GenAI is the topic. If Dhan has no positioned GenAI product, no row.
- **Forgetting Upstox.** Upstox is one of the 20 companies, listed first. Don't drop Upstox even when it's the user's own platform — the comparison is more useful with Upstox in it.
- **Dropping the date prefix in Mechanics.** Every Mechanics cell starts with `YYYY-MM-DD → `. Even a single-entry baseline gets the date prefix.
- **Mixing timeline entries with current state.** Each timeline entry is self-contained — describes the state of the feature *as of that date*. Don't write "now does X" in an old entry; write "added X" in a new dated entry.
- **Skimping on Tier 2 / bank-backed competitors.** All 19 get equal coverage. If Kotak Neo has watchlist, find out how it works with the same effort as Dhan.

## What this skill does NOT output

The user has flagged these as out-of-scope for now (will be added in later versions if requested):
- Strategic implications / recommendations
- Per-feature scoring or rankings
- Sources-checked transparency table
- Per-competitor narrative sections

If the user explicitly asks for any of these in a specific run ("also give me strategic implications"), add them. Otherwise stick to the table, JSON block, and the closing line.
