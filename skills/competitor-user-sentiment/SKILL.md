---
name: competitor-user-sentiment
description: "Surface what real users are saying about specific features across Indian brokerage and investment-platform competitors, and pull out actionable insights. Covers 19 competitors plus Upstox — Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock, Finvasia, Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal. Use when the user asks what users think about a feature, sentiment on X feature, what people are complaining about, what users love or hate, voice of customer, or app review analysis. Examples: user sentiment on watchlist, what are people saying about MTF, complaints about Dhan options, voice of trader on scalper. Output is a single 4-column table — Company, Feature, What users are saying (in plain spoken English with direct quotes), Insights (the takeaway in plain language). Per-run feature selection — user names 1-3 features. Silence is signal — brokers with no specific user signal on a feature are omitted, not padded."
---

# Competitor User Sentiment

Produces a single 4-column table that surfaces what real users are saying about specific features across competitors, and pulls out the actionable insight. Built to give a PM the "ohh, *that's* what users mean" feeling — not a research summary.

## Scope

**Companies covered (20 total — 19 competitors + Upstox):**

Upstox (always first when there's a row), then: Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock (Mirae Asset), Finvasia, Kotak Neo (Kotak Securities), HDFC SKY (HDFC Securities), ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal.

**Equal coverage rule:** All 19 competitors get a full source pass on every run — no tiering, no shortcuts. But the table is short by design — most (broker × feature) combinations will be omitted because users aren't talking about them with specificity. **Silence is itself the signal.**

## Workflow

### Step 1: Confirm the feature(s)

The user will name 1-3 features per run. Examples: "watchlist", "MTF and US stocks", "scalper". If they ask for everything across all 17 features at once, push back — the output gets too thin per cell to be actionable. Suggest they pick 1-3.

Features the skill canonically handles (same list as feature-breakdown): watchlist, search, screeners, api trading, algo trading, advisory, mtf, us stocks, insurance, uplearn, strategy builder, scalper, orders page, holding page, funds page, homepage, genai. Off-list features can be attempted — note briefly that it's outside the canonical list and proceed.

### Step 2: Source pass — equal coverage across all 19 + Upstox

For each (feature × competitor), sweep these source types in the last 90 days (extend to 6 months only if 90 days is too thin):

1. **App store reviews** — Play Store + App Store. Filter recent reviews by feature keywords. Usually the highest-signal source.
2. **Reddit** — r/IndianStreetBets, r/IndiaInvestments, r/Daytrading, broker-specific subs.
3. **Broker community forums** — TradingQnA (Zerodha), MadeForTrade (Dhan), Fyers Community, Angel One Community, Shoonya Community.
4. **Twitter/X** — mentions tagged @broker, public threads, search by feature keyword.
5. **YouTube comments** — comment sections under broker walkthrough videos and feature reviews.
6. **News & product coverage** — Mint, ET, Inc42, Moneycontrol product reviews.

For each broker, dig hard. Bank-backed brokers' app store reviews are often more useful than blog/press coverage. US-stock specialists' Reddit threads on r/IndiaInvestments are gold. Quiet competitors don't get a row — that's the rule.

### Step 3: Triangulation bar

A (broker × feature) cell only enters the table if there's **specific, repeated user signal** — multiple users saying similar things across at least 2 source types. Vague generic feedback ("it's good", "app is bad", "nice features") never enters the table.

**The bar is qualitative, not numeric.** No counts, no "X reviews mentioned Y" framing. Either users are saying something specific that gives a PM a clear picture, or they aren't.

### Step 4: Output — 4-column table

```
| Company | Feature | What users are saying | Insights |
|---------|---------|----------------------|----------|
| Zerodha | Watchlist | Traders love that they can group stocks inside one watchlist — "all four legs of my Iron Condor in one place, finally." But everyone's annoyed it only works on the website. "Why is my mobile still showing the old version, I trade from my phone." Many also want to upload a CSV instead of typing 250 stocks one by one. | Grouping stocks inside a watchlist is a real need, not just a nice-to-have. If you build it, ship mobile and web together — users get angry when one platform gets it first. CSV upload is something every broker's users want and almost no one has built. |
```

**Column rules:**

- **Company** — Upstox or one of the 19 competitor display names. Upstox always first when included.
- **Feature** — the feature being analyzed. Repeat in every row.
- **What users are saying** — Plain spoken English, like a friend telling you what users feel. Quote users directly when their words land sharper than a paraphrase. **No counts. No source-type meta-commentary** ("8 reviews said...", "based on Reddit threads..."). 2-4 sentences max per cell. Dense, specific, vivid.
- **Insights** — The takeaway in plain language. What this *means* for product thinking — but stated as a general principle, not "Upstox should do X." 1-2 sentences max. Should give the reader a "ohh, that's the lesson" feeling.

**Sort order:** Group by Company in this order — Upstox first (when present), then Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock, Finvasia, Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal.

**No prose, no summary, no headers.** Just the table. End with one short closing line that names the brokers omitted from this run for that feature: "Brokers not in the table this run: [list]. Users aren't saying anything specific about their [feature]. That tells you [feature] isn't where these brokers compete."

### Step 5: Append-only on reruns

When the skill is rerun for the same (feature × company) in a future conversation (with Supabase persistence wired up, or when user pastes prior runs back):

- Existing rows stay. New signals get appended within the same cell, with a date prefix if it's a meaningful shift: `As of 2026-08-12: complaints about shareable links have largely quieted after Dhan's August fix.`
- Truly new signals create new rows.
- Old quotes don't get deleted unless they're factually wrong.

For v1 (no Supabase), each run is a snapshot. Mention "as of [date]" in the closing line so the reader knows sentiment is point-in-time.

### Step 6: Structured JSON output (for Supabase upload)

**After the markdown table, ALWAYS emit a JSON block in a fenced ```json code block.** This is required, not optional. The uploader script parses this block and writes to the `sentiment_snapshots` table in Supabase as a fresh point-in-time snapshot.

**The JSON must follow this exact shape:**

```json
{
  "skill": "competitor-user-sentiment",
  "run_date": "YYYY-MM-DD",
  "rows": [
    {
      "feature": "watchlist",
      "company": "Zerodha",
      "what_users_say": "Traders love that they can group stocks inside one watchlist — \"all four legs of my Iron Condor in one place, finally.\" But everyone's annoyed it only works on the website. \"Why is my mobile still showing the old version, I trade from my phone.\" Many also want to upload a CSV instead of typing 250 stocks one by one.",
      "insights": "Grouping stocks inside a watchlist is a real need, not just a nice-to-have. If you build it, ship mobile and web together — users get angry when one platform gets it first. CSV upload is something every broker's users want and almost no one has built."
    },
    {
      "feature": "watchlist",
      "company": "Dhan",
      "what_users_say": "Power users brag about being able to track 10,000+ stocks — \"this is the closest any broker has come to TradingView.\" But sharing a watchlist link to a friend often opens a blank screen. People also want to paste a comma-separated list of stocks like TradingView allows.",
      "insights": "Big watchlists are becoming the baseline expectation for serious traders. Sharing is wanted but the small details (does the link actually work for the recipient?) decide if it lands or flops."
    }
  ]
}
```

**JSON field rules:**

- **`skill`** — Always the literal string `"competitor-user-sentiment"`. Never change.
- **`run_date`** — Today's date in YYYY-MM-DD format. The uploader uses this as the `snapshot_date` in Supabase.
- **`rows`** — Array of one object per (feature × company) where there's real signal. Empty array `[]` is valid if no broker had specific signal for the requested feature.
- **`feature`** — The feature name. Lowercase canonical form, same as feature-breakdown skill — `"watchlist"`, `"us-stocks"`, `"mtf"`, `"genai"`, etc.
- **`company`** — Display name string. Use exact strings: `"Upstox"`, `"Zerodha"`, `"Groww"`, `"Dhan"`, `"Sahi"`, `"INDmoney"`, `"Angel One"`, `"Motilal Oswal"`, `"5paisa"`, `"Paytm Money"`, `"Fyers"`, `"m.Stock"`, `"Finvasia"`, `"Kotak Neo"`, `"HDFC SKY"`, `"ICICI Direct"`, `"SBI Securities"`, `"Sharekhan"`, `"Vested"`, `"Stockal"`. The uploader matches on these exact strings.
- **`what_users_say`** — Same content as the table's "What users are saying" cell. Quote marks inside the string must be escaped as `\"`. Line breaks within the cell as `\n`.
- **`insights`** — Same content as the table's "Insights" cell.

**Critical JSON rules:**

- Every row in the markdown table MUST have a corresponding object in the JSON array, in the same order.
- Brokers omitted from the table (silence is signal) are also omitted from JSON. Do not pad with empty rows.
- Both `what_users_say` and `insights` are required, non-empty strings. If either is genuinely empty, the row should not be in the table OR the JSON.
- Each run creates a fresh snapshot — the uploader handles this via `snapshot_date`. The skill itself doesn't deduplicate against prior snapshots; that's the uploader's job (it has a unique constraint on `feature, company, snapshot_date`).
- The JSON must be valid — escape quotes inside strings, line breaks as `\n`, no trailing commas.

## Key behaviors and rules

### Quote users directly when their words are sharper

Direct quotes give the reader the "ohh that's exactly the issue" moment that paraphrasing kills. Use them whenever a user's actual phrasing captures the feeling better than a summary would. Mark with quotation marks. Don't fabricate quotes — if you're paraphrasing because the actual quote was vague, just paraphrase plainly without quote marks.

### No counts, no meta-commentary about sources

Forbidden phrases:
- "X reviews mentioned..."
- "based on app store data..."
- "Y forum threads complained..."
- "Z% of users said..."

The reader doesn't care about the methodology. They want to know what users feel. State the sentiment, quote where it lands, move on.

### Insights are general principles, not Upstox prescriptions

Old format: "Upstox should ship CSV upload because every broker's users want it."
New format: "CSV upload is something every broker's users want and almost no one has built."

The reader (a PM) will draw the Upstox connection themselves. Stating it explicitly every row reads like sycophantic consulting.

### Plain spoken English

Write like you're texting a colleague, not writing a McKinsey deck. Avoid: "users articulate dissatisfaction with...", "user sentiment trends negative...", "stakeholders express friction with...". Use: "users hate it", "people complain that...", "everyone's annoyed by...". Short sentences. Concrete words. No hedging.

### Silence is signal — never pad

If users aren't saying anything specific about a (broker × feature), no row. Don't write filler like "users find it adequate" or "no major complaints surfaced." The closing line at the bottom names the omitted brokers and explains what the silence means.

### Per-run feature selection

If the user asks for sentiment across all 17 features at once, push back. The output gets too thin per cell to be useful. Suggest they pick 1-3 features per run. Quote: "Doing all 17 features in one run gives you 80+ rows of thin signal. Pick 1-3 features and I'll give you something you can act on."

### Don't fabricate

If a competitor's user signal on a feature is genuinely thin, omit the row. Don't invent or extrapolate. A row with a real quote and a real complaint beats a row with invented sentiment.

### Sensitive feedback handling

Some user complaints involve allegations (fraud, account freezes, customer support failures). Quote them as users say them — these are real signals — but don't editorialize or amplify. The Insights column should focus on the product/UX lesson, not litigate the complaint.

## Common failure modes to avoid

- **Vague filler rows.** "Users find watchlist functional" is not a row. Cut it.
- **Methodology talk.** Never write "based on 14 reviews from the past 30 days..." — it kills the read.
- **Sycophantic Upstox-isms.** Don't write "Upstox could learn from this" in every Insights cell. State the lesson generally.
- **Quoting nothing memorable.** Don't quote a user just to quote them. The quote should land — it should make the PM nod.
- **Overlong cells.** 2-4 sentences max for "What users are saying." 1-2 for "Insights." Anything longer is over-explaining.
- **Padding the table for completeness.** If 8 of the 19 brokers don't have a row, that's fine. The closing line explains why.
- **Confusing user complaints with bugs.** Bugs get fixed in days. Sentiment that reflects a structural product gap is what this skill is for. Skip "the app crashes sometimes" type complaints unless they're a sustained pattern over months.
- **Including Upstox row sycophantically.** Upstox row only goes in if there's real signal on Upstox for that feature too. Don't pad an empty row to "include Upstox."

## What this skill does NOT output

- Bar charts, sentiment scores, NPS-style metrics
- Source counts, review counts, mention counts
- Methodology sections
- Per-broker narrative paragraphs
- Strategic recommendations beyond the Insights column
- "Action plans" or "next steps"

If the user asks for any of these in a specific run, add them — otherwise stick to the table and the closing line.
