---
name: competitor-release-tracker
description: "Research what Indian retail brokerage and investment-platform competitors have shipped or are about to ship. Covers 19 competitors with equal deep coverage on every run — Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock, Finvasia, Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal. Use this skill whenever the user asks about competitor releases, launches, what competitors are building or shipped this month/quarter, what is new at any of them, competitive landscape changes, or wants a digest of competitor product activity for roadmap work. Trigger even when the user names only one competitor (any new Dhan features, what is Sahi doing) or asks vaguely (what are broking apps shipping). Default scope is last 30 days, both shipped features and clearly-signaled upcoming ones (beta, rolling out, announced)."
---

# Competitor Release Tracker

Produces a single-table digest of recent competitor releases for a PM at Upstox.

## Scope

**Competitors covered (19 — all equal coverage every run):** Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal, 5paisa, Paytm Money, Fyers, m.Stock (Mirae Asset), Finvasia, Kotak Neo (Kotak Securities), HDFC SKY (HDFC Securities), ICICI Direct, SBI Securities, Sharekhan, Vested, Stockal.

**Equal coverage rule:** All 19 competitors get the full source pass on every run — no tiering, no shortcuts. The fact that some competitors ship less frequently doesn't justify checking them less thoroughly. A bank-backed broker shipping a single material release should be caught with the same care as Zerodha shipping ten.

**No-row rule:** If a competitor was completely silent in the window after a thorough dig, no row. No "no updates" placeholder. But "silent" is determined AFTER the dig, not before.

**Default time window:** last 30 days from today's date. If the user specifies a different window, use that.

**What counts as a release:**
- Shipped features and product changes (any app, web, or terminal surface)
- Pricing, brokerage, or commercial structure changes
- New product lines, asset classes, or partnerships
- Clearly-signaled upcoming features — labeled "in beta", "rolling out", "coming soon", "early access", or explicitly placed on a public roadmap
- New entity types (HUF, NRI, minor accounts), new asset classes, new surfaces

**What to exclude:**
- Pure marketing campaigns with no product change
- Educational content / market commentary blog posts
- Speculation, rumors, or third-party predictions without a primary source
- Operational/regulatory updates that all brokers are forced to make (e.g. SEBI mandate compliance) UNLESS a competitor's implementation is differentiated

## Workflow

### Step 1: Confirm scope only if ambiguous

If the request is clear ("what did the competition ship in the last month"), skip this step. If ambiguous, ask one short question — time window, subset of competitors, or specific theme. Don't over-clarify.

### Step 2: Fetch from the source list — DIG HARD, EQUAL COVERAGE FOR ALL 19

Read `references/sources.md` for the full source map. **Default behavior is to dig deep on every competitor — no tiering, no shortcuts.** Past runs that under-fetched produced thin tables. The user has explicitly directed this skill to dig hard with equal coverage on every run going forward.

**For each of the 19 competitors, fetch ALL of the following — every single one, every run:**

1. **Primary blog/updates page** — fetch the full URL, not just search snippets.
2. **Secondary product pages** — many competitors have *multiple* product surfaces with separate release notes:
   - Groww: main blog + Groww Terminal release notes + 915 Terminal updates + Groww AMC NFOs + Stock Screens updates
   - INDmoney: main app blog + INDstocks app store + Flash app store (3 separate apps, separate release streams)
   - Dhan: main blog + feature-updates category + Options Trader app store + DEXT T3 release notes + MadeForTrade product announcements
   - Zerodha: Z-Connect updates + Z-Connect featured + Coin app + Console release notes + Kite app store + Varsity changes
   - Angel One: SmartAPI changelog + main app store release notes + Angel One Community product update threads
   - Sahi: blog + product-updates category + app store release notes (each version)
   - Motilal Oswal: Riise app store (primary) + MO Trader app store + MO AMC + press releases
   - Paytm Money: paytmmoney.com/blog + product-updates category + app store release notes
   - Fyers: blog + community + Notice Board + PyPI (for fyers-apiv3 SDK) + app store
   - 5paisa: 5paisa.com/news + blog + corporate filings (BSE/NSE) + app store
   - Kotak Neo, HDFC SKY, ICICI Direct, SBI Securities, Sharekhan, m.Stock, Finvasia: press releases + app store release notes (primary signal for bank-backed brokers since blogs are often editorial-only)
   - Vested, Stockal: blog + app store release notes
3. **Forum / community** where one exists — check pinned product announcement threads from the last 30 days.
4. **App store release notes** — fetch the actual app store page and read the "What's New" section, not just summaries. **For bank-backed brokers and US-stock specialists, the app store is often the PRIMARY signal**, not secondary — their blogs are editorial, not product release surfaces.
5. **Founder/X signal** for confirmation of "announced" items.

**Search strategy when sources are thin:**

For ANY competitor — including the ones that historically ship less — if the primary sources turn up nothing, run targeted searches before concluding silence:
- `site:<competitor-domain> launch <month> <year>`
- `"<competitor name>" announces <month> <year>`
- `"<competitor name>" feature update <quarter>`
- Check Twitter/X for company handle's posts in the window
- Check corporate filing sites (BSE, NSE, Whalesbook) for material announcements

Only conclude a competitor was silent after at least 4-5 distinct fetches/searches per competitor.

**Bank-backed brokers and US-stock specialists often hide their releases in non-obvious places:**

- Kotak Neo, HDFC SKY: app store release notes are higher-signal than corporate press releases (which tend to be PR fluff or earnings releases). Always check the Play Store / App Store "What's New" for these.
- ICICI Direct, SBI Securities, Sharekhan: check the parent company's BSE/NSE corporate filings for material announcements (new product launches often filed as material events).
- Vested, Stockal: blog + app store + Twitter announcements; their blog cadence is roughly monthly.
- m.Stock, Finvasia: app store release notes + their respective community forums (Shoonya for Finvasia).

**What dig-hard does NOT mean:**

- It does NOT mean padding the table with low-signal updates. A bug-fix-only release does not become a row. A 0.1 version bump with "performance improvements" does not become a row.
- It does NOT mean inventing rows. If a competitor was genuinely silent on material releases, no row.
- It DOES mean exhausting the available primary sources before concluding silence. The bar is "I've checked everywhere reasonable and there's nothing material," not "I checked the main blog and moved on."

**Honest reporting:**

After the dig, if the digest is still small say so explicitly to the user with a one-line note like *"Window was genuinely quiet — N rows after deep fetch across all 19 competitors. X of 19 competitors did not ship materially this window despite thorough source check."* Don't apologize, don't pad — just be honest about what was found.

Use `web_fetch` on URLs from the source map. Use `web_search` to fill gaps. Aim for breadth on the first pass, then depth on competitors that surface signals.

### Step 3: Output — markdown table first

**One single table. No summary, no per-competitor sections, no implications, no sources-checked block.**

```
| Competitor | Feature | Description | Release Date | Source |
|-----------|---------|-------------|--------------|--------|
| Angel One | Trade One subscription plan | **What:** Flat ₹999/month for unlimited intraday + F&O trades, replacing per-order brokerage for opted-in users. **Targeted at:** high-volume traders making 50+ trades/month — current ₹20/order becomes uneconomical above this threshold. **Solves:** competitive pressure from Sahi (₹10/order) and Dhan (₹20/order) eating into Angel's active-trader base. **Business model:** Subscription revenue (predictable) replaces per-order revenue (variable); likely loss-leader at first to lock in heavy traders. **Distribution:** Available to all customers, opt-in. **Strategic signal:** First major Indian broker to move to subscription pricing for retail. If retention numbers hold, expect Zerodha and Dhan to follow within 6 months. | 2026-04-01 | [link](url) |
| Dhan | Options Trader app updates | **What:** Smart Filter additions for OI buildup and IV percentile screening, multi-leg basket modify (edit Iron Condor legs without breaking the strategy), faster Greeks recalculation. **Targeted at:** active F&O traders, specifically index-options scalpers. **Solves:** previously basket modify required closing and re-entering, breaking PnL continuity. **Third-party:** TradingView (existing tv.dhan.co integration). | ~2026-04-24 | [link](url) |
| Zerodha | New chart indicator additions | **What:** 4 new indicators added to Kite charts (Supertrend variants, Anchored VWAP). **Targeted at:** technical traders. | ~2026-04-15 | [link](url) |
| ... | ... | ... | ... | ... |
```

Notice how the three example rows have very different lengths — the Angel One subscription release deserves the full structure (it's a pricing model change with strategic implications), the Dhan update needs 4 labels, and the Zerodha indicator addition needs only 2. **This is correct behavior.** The skill should never force-fit short releases into long descriptions.

**Column rules:**
- **Competitor** — Use the display name (Zerodha, Groww, Dhan, Sahi, INDmoney, Angel One, Motilal Oswal). Spaces are fine in the table.
- **Feature** — What the feature is called. Tight (3-7 words).
- **Description** — Structured multi-line cell using the fixed labels below, in this exact order. Skip a label entirely if it has no content for that release. **Do not write "N/A" or "None"** — just omit the line.
- **Release Date** — YYYY-MM-DD format. Prefix with `~` if the date is approximate (e.g. surfaced via app store notes without a precise date). Use the publish date of the primary source.
- **Source** — Markdown link `[short label](url)` where the short label is something like "Z-Connect", "Dhan blog", "App Store", "Sahi blog".

**Description structure — fixed labels, fixed order:**

```
**What:** <mechanics in plain language — what it actually does, not marketing copy>
**Targeted at:** <user segment — scalpers, MF investors, NRIs, F&O traders, beginners, cross-market investors, etc.>
**Solves:** <user pain or competitive pressure this addresses>
**Third-party:** <dependencies — TradingView, BSE StarMF, AA Finvu / Finvu / OneMoney, DriveWealth, Alpaca, Smallcase, Sensibull, Streak, partner banks, etc. Surface even existing infrastructure when relevant.>
**Business model:** <revenue source / monetization angle / partnership economics — only when there's a material angle>
**Distribution:** <rollout phase if not full GA — beta, rolling out in phases, paywalled, specific tier only>
**Strategic signal:** <only for MATERIAL releases — funding rounds, new product lines, pricing model changes, partnership shifts, regulatory exposure changes. Skip for routine UI updates and incremental feature additions.>
```

**Length guidance:**
- Small UI update or incremental feature → typically 1-2 labels filled (What + Targeted at, or What + Solves)
- Standard feature ship → 3-4 labels (add Third-party / Business model where relevant)
- Material release (funding, new product line, pricing change, big partnership) → 5-7 labels including Strategic signal

**Do not pad small updates** to make them look as substantial as material releases. A 2-label cell next to a 6-label cell is correct when that's what the release deserves.

**Strategic signal — what counts as "material":**
- Funding rounds (any size that's publicly disclosed)
- New product lines / new asset classes (e.g. broker launches insurance, broker adds bonds)
- Pricing model changes (subscription, brokerage hike/cut, plan restructures)
- Major partnership shifts (new MTF lender, new RIA tie-up, new exchange membership)
- Regulatory posture changes (e.g. moves from referrer to distributor model)
- Acquisitions, hires of senior leadership, regulatory enforcement actions

For everything else (small UI tweaks, incremental F&O improvements, new chart indicators, basic order-type additions): omit the Strategic signal line entirely. Don't force-fit one.

**Sort order:** reverse chronological (newest first).

**Quality rules:**
- One row per release. If a feature appears in both blog and app store notes, that's ONE row, not two. Use the blog as canonical source.
- Skip anything you can't attribute to a primary source.
- If a competitor was quiet in the window, just don't include rows for them. Don't add a "no updates" row.
- Don't invent dates. If unclear, use `~YYYY-MM` (month-only) and flag in description.

### Step 4: Structured JSON output (for Supabase upload)

**After the markdown table, ALWAYS emit a JSON block in a fenced ```json code block.** This is required, not optional. The uploader script parses this block and writes to the `competitor_releases` table in Supabase. Without it, the run cannot be persisted.

**The JSON must follow this exact shape:**

```json
{
  "skill": "competitor-release-tracker",
  "run_date": "YYYY-MM-DD",
  "rows": [
    {
      "competitor": "Zerodha",
      "feature_name": "FDs on Coin",
      "description": "**What:** Fixed deposits launched on Coin via Blostem partnership.\n**Targeted at:** existing Coin MF investors looking for short-term parking.\n**Solves:** previously had to leave Zerodha to access FDs.\n**Third-party:** Blostem (FD aggregator).\n**Distribution:** GA, all Coin users.",
      "release_date": "2026-04-09",
      "source_url": "https://zerodha.com/z-connect/featured/fds-on-coin",
      "source_type": "official_blog",
      "is_upcoming": false
    },
    {
      "competitor": "Sahi",
      "feature_name": "Series B funding ($33M)",
      "description": "**What:** Sahi raises $33M Series B led by Accel Growth at ~$200M valuation, 3.3x step-up.\n**Strategic signal:** First major funding for Sahi since launch — confirms VC bet on chart-first trader segment.",
      "release_date": "2026-04-29",
      "source_url": "https://...",
      "source_type": "press_release",
      "is_upcoming": false
    }
  ]
}
```

**JSON field rules:**

- **`skill`** — Always the literal string `"competitor-release-tracker"`. Never change this.
- **`run_date`** — Today's date in YYYY-MM-DD format. The day the skill was run.
- **`rows`** — Array of release objects. Empty array `[]` is valid if no releases were found in the window.
- **`competitor`** — One of: `"Upstox"`, `"Zerodha"`, `"Groww"`, `"Dhan"`, `"Sahi"`, `"INDmoney"`, `"Angel One"`, `"Motilal Oswal"`, `"5paisa"`, `"Paytm Money"`, `"Fyers"`, `"m.Stock"`, `"Finvasia"`, `"Kotak Neo"`, `"HDFC SKY"`, `"ICICI Direct"`, `"SBI Securities"`, `"Sharekhan"`, `"Vested"`, `"Stockal"`. Use these exact strings — the uploader matches on them.
- **`feature_name`** — Same as the table's Feature column.
- **`description`** — Same content as the table's Description column. Preserve the `**Label:**` markdown bold syntax — use `\n` for line breaks within the JSON string.
- **`release_date`** — YYYY-MM-DD. If approximate, still emit a valid date (use the 1st of the month for `~YYYY-MM` cases). Never emit `~` prefix in JSON; that's a markdown-only annotation.
- **`source_url`** — Full URL. The actual link, not the markdown short label.
- **`source_type`** — One of: `"official_blog"`, `"app_store"`, `"press_release"`, `"twitter"`, `"news"`, `"forum"`, `"product_page"`. Pick the most accurate.
- **`is_upcoming`** — `true` if the release is announced but not yet shipped (beta, "rolling out", "coming soon"). `false` if shipped and live.

**Critical JSON rules:**
- Every row in the markdown table MUST have a corresponding object in the JSON array, in the same order.
- If a row in the table has incomplete data (e.g. missing source URL), include the row in JSON with the missing field set to `null`. Do not silently skip rows.
- The JSON must be valid — no trailing commas, properly escaped quotes inside strings, line breaks as `\n`.
- If the conversation context is the dashboard / pipeline mode (not interactive), still emit both table and JSON.

### Step 5: Hand off

End with one short line: "Want me to dig deeper on any of these?" Nothing else.

## What this skill does NOT output (yet)

The user has flagged that strategic synthesis, source-coverage tables, and per-competitor narrative sections are out of scope for now. These will be added back in a later version once the table+JSON baseline is validated.

If the user explicitly asks for any of those (e.g. "give me strategic implications too" or "add a per-competitor breakdown"), then add them — but **only when explicitly asked**. Always emit the markdown table and JSON block first, regardless.

## Common failure modes to avoid

- **Treating every blog post as a release.** Many Z-Connect, Groww, INDmoney, and Sahi blog posts are educational content, not product releases. Read enough to confirm before including.
- **Missing app store release notes.** Often more current than the blog. For Motilal Oswal specifically, app store notes are the *primary* signal — do not skip them.
- **Confusing announcements with launches.** "Said they're working on X" is not "launched X." If unsure, exclude or note in description as "(announced, not yet shipped)".
- **Lookalike rows.** A single feature appearing on the blog and the app store is ONE release. Dedupe by feature name + competitor before outputting.
- **Padding the table.** A 6-row digest with sharp specifics beats 30 rows of noise. If the window genuinely had 6 launches across 7 competitors, output 6 rows.
- **Drifting back into prose.** No summaries, no headers, no implications, no JSON. The output is the table and a single closing line.
- **Padding the description.** Don't fill all 7 labels for a small UI tweak. If a label has no real content, omit the line entirely.
- **Inventing third-party dependencies.** If you don't know whether a feature uses TradingView vs in-house charts, omit the Third-party line. Don't guess.
- **Force-fitting Strategic signal.** Skip this label for incremental releases. Only use it when the release genuinely shifts the competitor's positioning, business model, or roadmap.
- **Marketing copy in "What:".** If the source says "revolutionary new way to trade", translate to mechanics: "Single-screen view of index chart + option chart with one-tap order placement." Always plain language.
