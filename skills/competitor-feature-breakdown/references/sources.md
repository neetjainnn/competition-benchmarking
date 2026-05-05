# Source Map — Competitor Feature Breakdown

This is the source map for the **competitor-feature-breakdown** skill. Different from the release-tracker source map: that one chases recency, this one chases **depth**. We're trying to understand how a feature actually works at each competitor — mechanics, limits, UX/UI choices, and what's genuinely unique.

## Source tiers (different from skill #1)

For feature teardowns, the tier ranking is:

- **Tier 1 — Help center / docs / user manuals.** Best source for *mechanics*. Authoritative, structured, written by the company.
- **Tier 2 — Feature landing pages.** Best source for *positioning* — what the competitor claims is special. Marketing-flavored but useful for "uniqueness."
- **Tier 3 — Walkthroughs and reviews.** Best source for *UX/UI* — screenshots, video walkthroughs, comparison reviews. Promoted vs skill #1 because we explicitly want UX nuance.
- **Tier 4 — Voice of user.** Best source for *what's actually different in practice* — Reddit threads, forum complaints, app store reviews.
- **Tier 5 — Pricing pages.** For *quantitative limits* — number of watchlists, max stocks, brokerage caps.

Don't pull only from Tier 1. A teardown grounded only in marketing/help docs misses what the user actually feels using it. Aim for at least 2 tiers per (feature × competitor), with Tier 3 (walkthroughs) included whenever possible.

---

## Per-competitor source patterns

### 🟢 Zerodha
**Help center:** `https://support.zerodha.com/` — well-categorized, articles like "How do I set up a watchlist?" are easy to fetch
**User manual:** `https://kite.trade/docs/kite/` (web) and `https://kite.trade/docs/kite/kite-mobile/` (mobile) — the canonical user manual, organized by app section
**Feature landing pages:**
- Charts: `https://zerodha.com/charts/` (and similar — though most of Kite's features are documented in the user manual, not separate landing pages)
- Coin (mutual funds): `https://coin.zerodha.com/`
- Streak (algo): `https://streak.tech/`
- Sensibull (option strategies): `https://sensibull.com/`
- Console (reports/holdings): described in user manual
- **Kite MCP** (GenAI integration): `https://support.zerodha.com/category/trading-and-markets/kite/articles/how-to-connect-your-zerodha-account-to-ai-assistants-with-kite-mcp` — this is Zerodha's GenAI play
**Pricing:** `https://zerodha.com/charges/`
**Forum:** `https://tradingqna.com` — Zerodha's official forum, search by feature
**App store:** Kite on Play Store / App Store — read latest 10-20 reviews for feature pain points
**Walkthrough sources:** Zerodha YouTube channel (`youtube.com/@zerodhaonline`) has feature explainers; chittorgarh.com Zerodha review

### 🟢 Groww
**Help center:** `https://groww.in/help` — categorized by topic (My Account, Stocks, Mutual Funds, etc). Search the help center for the feature name.
**Feature landing pages:**
- Stocks: `https://groww.in/stocks`
- F&O: `https://groww.in/futures-and-options`
- MTF: `https://groww.in/mtf`
- ETF: `https://groww.in/etf`
- Algo: `https://groww.in/algo-trading`
- Groww Terminal (advanced platform): `https://groww.in/groww-terminal`
- 915 Terminal: `https://groww.in/915-terminal`
- Stock Screens: `https://groww.in/stocks/filter`
- Groww Charts: `https://groww.in/charts`
- Groww Digest (research/learn): `https://groww.in/digest`
**Pricing:** `https://groww.in/p/charges`
**Forum:** None — Groww doesn't run a public community forum
**App store:** Groww on Play Store / App Store
**Walkthrough sources:** Groww YouTube channel; chittorgarh.com Groww review; garvthakur.com

### 🟢 Dhan
**Help center:** `https://dhan.co/support/` (categorized: about-dhan, account-related, platforms, etc.) + `https://dhan.freshdesk.com/support/solutions` (deeper FAQs in Freshdesk format)
**Feature landing pages:** Dhan has a landing page for *every* major feature — best of the lot:
- MTF: `https://dhan.co/mtf-online/`
- Options: `https://dhan.co/options-trading/`
- Futures: `https://dhan.co/futures-trading/`
- Commodity: `https://dhan.co/commodity-trading/`
- Dhan Terminal (web): `https://dhan.co/web-trading/`
- Options Trader (app): `https://dhan.co/options-trader/`
- Dhan App: `https://dhan.co/dhan-app/`
- Algo/API: `https://dhan.co/algo-trading/`
- Smallcase: `https://dhan.co/smallcase/`
- TradingView: `https://tv.dhan.co`
- IPO: `https://dhan.co/ipo/`
- Mutual Funds: `https://dhan.co/mutual-funds/`
- ETFs: `https://dhan.co/etfs/`
- Pledge / earn-on-holdings: `https://dhan.co/pledge/`
**Pricing:** `https://dhan.co/pricing/`
**Forum:** `https://madefortrade.in/c/dhan-help-and-support/3` — high signal, official Dhan forum on Discourse
**App store:** Dhan + Dhan Options Trader on Play Store / App Store
**Walkthrough sources:** Dhan YouTube channel — heavily features feature explainers

### 🟢 Sahi
**Help center:** `https://faq.sahi.com/support/solutions` — Freshdesk-based, categorized (About Sahi, Account Opening, etc.)
**Feature landing pages:**
- Sahi homepage: `https://www.sahi.com/` — describes Sahi Charts, Scalper 2.0, AI Indicators
- Pricing: `https://www.sahi.com/pricing`
- Trading: `https://www.sahi.com/trading`
- Charts: `https://www.sahi.com/charts`
**App store:** Sahi on Play Store / App Store — fewer reviews than larger players, but each has more depth
**Forum:** None — Sahi doesn't run a public community forum
**Walkthrough sources:** Sahi YouTube channel; chittorgarh.com Sahi review; garvthakur.com Sahi review (good for screenshots)

### 🟡 INDmoney
**Help center:** `https://www.indmoney.com/customer-service` — multi-tier grievance escalation structure
**Feature landing pages:**
- Features overview: `https://www.indmoney.com/features`
- US Stocks: `https://www.indmoney.com/us-stocks` (their flagship feature)
- INDstocks (Indian equity broking): described in blog/landing pages
- Mutual Funds, FDs, NPS: each has dedicated landing pages on `indmoney.com`
- INDwealth (advisory): `https://www.indmoney.com/wealth`
- Insurance: `https://www.indmoney.com/insurance`
**Pricing:** `https://www.indmoney.com/pricing`
**Blog with feature deep-dives:** `https://www.indmoney.com/blog/updates`
**Forum:** None
**App store:** INDmoney on Play Store / App Store
**Walkthrough sources:** INDmoney YouTube channel; garvthakur.com INDmoney review

### 🟢 Angel One
**Help center:** `https://www.angelone.in/support` — categorized
**User manual:** `https://www.angelone.in/knowledge-center/user-manual` — full user manual organized by app section (home, options, support, IPO, etc.). **Best help structure of the 7.**
**Feature landing pages:**
- Trade One (unified web): `https://www.angelone.in/trade-one`
- ARQ Prime (advisory): `https://www.angelone.in/arq-prime`
- Smart API: `https://smartapi.angelbroking.com/`
- TradingView integration: described in support
- Wealth Management: `https://www.angelone.in/wealth-management`
- Insurance POSP: `https://www.angelone.in/insurance-posp`
- Mutual Funds: `https://www.angelone.in/mutual-funds`
- IPO: `https://www.angelone.in/ipo`
- US Stocks (via Vested partner): described in support
**Pricing:** `https://www.angelone.in/charges-list`
**Forum:** `https://community.angelone.in` — Discourse forum with dedicated User Guide, Product Update, and feature categories
**App store:** Angel One on Play Store / App Store
**Walkthrough sources:** Angel One YouTube channel — heavy on feature explainers

### 🔴 Motilal Oswal
**Help center:** Thin. No structured per-feature help center.
- `https://www.motilaloswal.com/learning-centre/` — has scattered feature articles
- `https://www.motilaloswalmf.com/contact-us` — for MF queries
- `https://saathi.motilaloswal.com/Common/ContactUs` — partner-facing
**Feature landing pages:**
- Riise (the main app): `https://www.motilaloswal.com/share-market-app-riise`
- Trader (advanced platform): described in Riise marketing
- Wealth Management: `https://www.motilaloswal.com/wealth-management`
- AMC: `https://www.motilaloswalmf.com/`
**Pricing:** `https://www.motilaloswal.com/charges-and-taxes`
**Forum:** StoCoMo (invite-only — not public for crawlers)
**App store:** **Primary signal for feature info.** Three apps to check:
- MO Riise: `https://play.google.com/store/apps/details?id=com.mosl.mobile`
- MO Trader (power-user): `https://play.google.com/store/apps/details?id=in.motilaloswal.tradeplus`
- MO AMC: separate app for mutual funds
**Walkthrough sources:** chittorgarh.com Motilal Oswal review; garvthakur.com Motilal Oswal review; Motilal Oswal YouTube channel

---

## Per-feature notes

These are the 17 features the skill handles (per the user's list). Notes below highlight which competitors are likely to have rich content vs. thin content for each.

### watchlist
- **Mechanics in help docs:** all 7 competitors document this somewhere
- **UX/UI to capture:** number of watchlists allowed, stocks per watchlist, drag-drop, search-add flow, smartlist/predefined lists, sync across web/mobile, alerts, customization (rename/reorder), in-watchlist actions (buy/sell), data shown per row
- **Likely thin sources:** Motilal Oswal (relies on app store screenshots)

### search
- **Mechanics in help docs:** rare — search is rarely documented as a feature
- **UX/UI to capture:** what shows in empty state, sections (stocks/ETF/MF/IPO/news/screeners), recent searches, popular searches, autocomplete behavior, smartlists or curated lists embedded in search results, voice search if any
- **Source approach:** lean heavily on app screenshots (Tier 3) + the user's own knowledge of competitor apps

### screeners
- **Mechanics in help docs:** Some have it (Groww has Stock Screens at `groww.in/stocks/filter`, Tickertape style)
- **UX/UI to capture:** number of pre-built screeners, ability to create custom (DIY screen builder), filters available (fundamental, technical, both), save scans, run frequency, output format
- **Likely competitors with strong screeners:** Groww (Stock Screens), Angel One (basic screens), Dhan (Smart Filters in Options), Zerodha (Kite has limited; uses third-party StreakAI for advanced)

### api trading
- **Mechanics in help docs:** very well-documented at Zerodha (Kite Connect docs at `kite.trade/docs/connect/v3/`), Dhan (DhanHQ), Angel One (SmartAPI)
- **UX/UI to capture:** developer onboarding flow, doc quality, sandbox, pricing, rate limits, security model (static IP, OAuth)
- **Likely thin:** Sahi, INDmoney, Motilal Oswal (limited or no public API for retail)

### algo trading
- **Mechanics in help docs:** Zerodha (Streak, NEST/Algo platforms), Groww (Algo Trading at `groww.in/algo-trading`), Dhan (Algo at `dhan.co/algo-trading`), Angel One (Smart API for algo)
- **UX/UI to capture:** drag-drop strategy builder vs code-based, backtesting depth, paper trading, deployment, broker integration, third-party integrations (Streak, AlgoTest, Tradetron)

### advisory
- **Mechanics in help docs:** Motilal Oswal flagship (research-backed recommendations), Angel One (ARQ Prime), Zerodha (limited — no in-house advisory), Groww (limited), INDmoney (Robo advisory)
- **UX/UI to capture:** subscription model vs free tips, daily call delivery (in-app, email, SMS), backtested track record, segmentation by user type
- **Note:** Zerodha is positioned as zero-advisory by design, so may genuinely not be in this row

### mtf
- **Mechanics in help docs:** all 7 have MTF (regulated product, well-documented)
- **UX/UI to capture:** stock universe (1700+ stocks at Dhan, ~1000 at others), leverage (4x/4.5x/etc), interest rate, pledging UX, position display, conversion to delivery
- **Pricing pages are key:** interest rates published differently across competitors

### us stocks
- **Mechanics in help docs:** INDmoney (flagship feature), Groww (US Stocks), Angel One (via Vested), Motilal Oswal (Riise), Dhan (none currently — flag), Zerodha (none directly), Sahi (none currently)
- **UX/UI to capture:** stock universe size, fractional investing, account type (LRS), USD wallet, transfers, fees per trade, portfolio tracking
- **Skip rows:** Dhan, Zerodha, Sahi (likely)

### insurance
- **Mechanics in help docs:** Zerodha (via Ditto Insurance partnership), Groww (insurance section), Angel One (Insurance POSP — lets users SELL insurance), INDmoney (insurance), Motilal Oswal (insurance section)
- **UX/UI to capture:** product types (term, health, motor), partner network, in-app vs redirect, advisor-led vs DIY
- **Skip rows:** Sahi, Dhan (likely)

### uplearn (learning platform)
- **Mechanics:** Zerodha **Varsity** is the gold standard (`zerodha.com/varsity/`), Groww has **Groww Digest** and learn pages, Dhan has **DhanCademy** + learn blog, Angel One has **Smart Money** + Knowledge Center, Motilal Oswal has **EDUMO** + Learning Centre, INDmoney has **IND Learn**, Sahi (thin)
- **UX/UI to capture:** content format (text/video/interactive), structured courses vs articles, certificates, in-app vs web, gamification

### strategy builder (options)
- **Mechanics:** Sensibull is the dominant integrated solution — used by Zerodha, Angel One, others; Dhan has its own native Strategy Builder; Sahi has **Scalper 2.0** + multi-leg strategies; Groww has basic strategy builder; Motilal Oswal has pre-built options strategies
- **UX/UI to capture:** preset strategies (bull call, iron condor, etc.), drag-drop builder, payoff graph, Greeks, IV breakdown, margin display, one-click deploy

### scalper
- **Mechanics:** Sahi has **Scalper 2.0** as a *named product* (multi-chart layout, fast options buying) — flagship offering
- **Other competitors:** Dhan has **Quick Trade** equivalent in Options Trader app; Zerodha doesn't have a "Scalper" by name but Kite Web has bracket orders + advanced order types; Groww doesn't position scalper; Angel One has Trade One unified workspace which serves similar use case; Motilal has limited
- **UX/UI to capture:** number of charts on screen, hotkeys, one-click order, position close, P&L visibility

### orders page
- **Source approach:** All competitors have an orders page, but documentation is thin. Rely on app screenshots, walkthroughs, app store galleries.
- **UX/UI to capture:** layout (tabs vs single list), filters (open/executed/cancelled/today/all), order modification flow, cancel-all behavior, search within orders, export

### holding page
- **Source approach:** Same — thin docs, screenshot-driven
- **UX/UI to capture:** sort options (P&L, value, alphabetical), grouping (by sector, by asset class), per-stock detail (LTP, P&L, day change, % allocation), aggregate metrics (current value, invested, day's P&L), quick actions (add more, exit, pledge), external holdings import (Motilal has Finvu AA integration, others varying)

### funds page
- **Source approach:** Same — thin docs
- **UX/UI to capture:** add funds methods (UPI, NEFT, IMPS, net banking), instant withdrawal availability and limits, withdrawal flow, fund-related notifications, ledger view, charges breakdown

### homepage
- **Source approach:** Most strategically interesting and least documented. Pure screenshot/walkthrough work.
- **UX/UI to capture:** primary navigation (bottom tab vs hamburger), top widgets (indices, watchlist preview, market mood, recommendations), discovery cards (smartlists, screeners, trending), educational content placement, advisory placement, ads/promotions, search bar position
- **Strategic angle:** Is the homepage trader-first (Dhan, Sahi) or investor-first (Groww, INDmoney) or mixed (Zerodha, Angel One, Motilal)?

### genai
- **Definition for this skill:** "How is competition using GenAI for users" — broad. Capture any user-facing GenAI deployment.
- **Known data points:**
 - **Zerodha:** Kite MCP (Model Context Protocol) — lets users connect their Zerodha account to AI assistants like Claude/ChatGPT. Documented at `support.zerodha.com`
 - **Groww:** GR-1 (in-house AI research/recommendation system). Embedded in app
 - **Sahi:** AI Indicators (positioned as core product), AI-backtested research, single-screen AI execution
 - **Angel One:** A1i1 (chatbot/assistant) on the support and homepage
 - **Motilal Oswal:** Research recommendations powered by AI, smart alerts
 - **INDmoney:** Smart Insights, AI-driven categorization
 - **Dhan:** Limited public-facing GenAI product (positions itself on speed/UX, not AI)
- **UX/UI to capture:** entry point (homepage button, dedicated tab, embedded in chat), conversation vs preset queries, output format (text, charts, tables), trust signals (sources, disclaimers), latency

---

## Source-quality summary

| Competitor | Help Center | User Manual | Feature Landing Pages | Pricing Page | Public Forum | App Store | Overall |
|---|---|---|---|---|---|---|---|
| Zerodha | 🟢 Excellent | 🟢 (Kite manual) | 🟡 Partial | 🟢 | 🟢 (TradingQnA) | 🟢 | 🟢 |
| Groww | 🟢 Good | ❌ | 🟢 (per-feature) | 🟢 | ❌ | 🟢 | 🟢 |
| Dhan | 🟢 Excellent | 🟡 (in landing pages) | 🟢 (per-feature, best of the lot) | 🟢 | 🟢 (MadeForTrade) | 🟢 | 🟢 |
| Sahi | 🟡 Good (Freshdesk) | ❌ | 🟡 Partial | 🟢 | ❌ | 🟢 | 🟡 |
| INDmoney | 🟡 Decent | ❌ | 🟢 (per-feature) | 🟢 | ❌ | 🟢 | 🟡 |
| Angel One | 🟢 Excellent | 🟢 (best structure) | 🟢 | 🟢 | 🟢 (community.angelone.in) | 🟢 | 🟢 |
| Motilal Oswal | 🔴 Thin | ❌ | 🟡 (Riise page) | 🟢 | 🔴 (StoCoMo invite-only) | 🟢 (primary) | 🔴 |

For Motilal specifically: app store + chittorgarh + garvthakur reviews + the Riise marketing pages are the *primary* sources.

---

## How to use this map (for the skill)

When the user asks `benchmark <feature>`, the skill should:

1. For each of the 19 competitors PLUS Upstox (20 companies total), fetch in this order:
   - Tier 1: help center / user manual articles for that feature
   - Tier 2: feature landing page if one exists for this feature × competitor
   - Tier 3: at least one walkthrough/review (chittorgarh / garvthakur / YouTube)
   - Tier 4: app store release notes for any version-history detail
   - Tier 5: pricing page if quantitative limits matter
2. **Equal coverage rule:** All 19 competitors + Upstox get the full source pass — no tiering, no shortcuts. Bank-backed brokers and US-stock specialists are not lighter-touch; they get the same dig depth.
3. Skip the row if the competitor doesn't have the feature (per user spec).
4. If a competitor has the same feature across multiple distinct surfaces (e.g. INDmoney has watchlist in both INDstocks and Flash apps), create separate rows with parenthetical labels.
5. Synthesize into 4 columns: Feature, Company, Mechanics (date-prefixed timeline), Uniqueness — capturing UX/UI in both Mechanics and Uniqueness.
6. **First-run baseline:** Each Mechanics cell starts with `YYYY-MM-DD → [current state]` using today's date. On reruns (when persistence is wired up via Supabase, or when user pastes prior runs in context), append new dated entries for any change. Even minor updates get an entry. Uniqueness column gets fully overwritten on each run.
7. **Cross-skill handoff:** If the user has recently run competitor-release-tracker in the same conversation or pastes its output, cross-reference release tracker rows that match this feature × company and use the release date as the timeline entry date.

---

# ADDITIONAL COMPETITORS — Source URLs

These competitors get the same equal coverage as the original 7 — full dig, every run. Source listings below are starting points; combine with targeted web searches and BSE/NSE corporate filings checks where blog/press release sources are thin.

## 5paisa

**Help center:** `https://help.5paisa.com/` — limited but covers core trading features
**Feature landing pages:**
- Stocks/F&O: `https://www.5paisa.com/`
- MTF: `https://www.5paisa.com/margin-trade-funding`
- Mutual Funds: `https://www.5paisa.com/mutual-funds`
- US Stocks (via Vested partnership): `https://www.5paisa.com/vested-disclaimer`
**Pricing:** `https://www.5paisa.com/brokerage-charges`
**App store:** Play Store `com.fivepaisa.trade` — release notes
**Notes:** Full-service broker turning discount. US Stocks via Vested referral, not native.

---

## Paytm Money

**Help center:** `https://www.paytmmoney.com/help` — well-categorized
**Blog (high-signal product updates):** `https://www.paytmmoney.com/blog/category/product-updates/`
**Feature landing pages:**
- Stocks: `https://www.paytmmoney.com/stocks`
- F&O: `https://www.paytmmoney.com/fno-trading`
- MTF / Pay Later: `https://www.paytmmoney.com/mtf`
- Mutual Funds: `https://www.paytmmoney.com/mutual-funds`
- IPO: `https://www.paytmmoney.com/ipo`
**Pricing:** `https://www.paytmmoney.com/pricing`
**App store:** App Store `id1344431352` — extensive "What's New" section, often higher signal than blog
**Notes:** Paytm Money is a separate SEBI-regulated entity from Paytm. Trader Mode, Scalper Mode, T+5 PayLater are recent additions. Smallcase integration recent.

---

## Fyers

**Help center:** `https://support.fyers.in/` — well-organized
**Blog:** `https://blog.fyers.in/`
**Community:** `https://community.fyers.in/` — pinned product threads
**Feature landing pages:**
- Equity: `https://fyers.in/equity-trading`
- F&O / Insta Options: `https://fyers.in/insta-options`
- API trading (FYERS API): `https://fyers.in/api`, docs at `https://myapi.fyers.in/docsv3`
- Web platform: `https://fyers.in/fyers-web`
- One (terminal): `https://fyers.in/fyers-one`
- School of Stocks (UpLearn equivalent): `https://www.schoolofstocks.in/`
**Pricing:** `https://fyers.in/pricing`
**App store:** Play Store `com.fyers.trader` — release notes are detailed
**Notes:** Power-user / algo-trader oriented. TradingView charts integrated. School of Stocks is their education property.

---

## m.Stock (Mirae Asset)

**Help center:** `https://help.mstock.com/` — limited
**Feature landing pages:**
- Equity: `https://mstock.com/equity-trading`
- F&O: `https://mstock.com/fno`
- MTF: `https://mstock.com/margin-trading-facility`
- Mutual Funds: `https://mstock.com/mutual-funds`
**Pricing:** `https://mstock.com/pricing` — lifetime free brokerage positioning
**App store:** Play Store `com.mstock.app` — release notes
**Notes:** Mirae Asset's discount arm. Lifetime free brokerage is their hook.

---

## Finvasia (Shoonya)

**Help center:** `https://shoonya.com/support/`
**Community forum:** `https://shoonya.com/community/` — useful
**Feature landing pages:**
- Shoonya app: `https://shoonya.com/`
- API trading: `https://shoonya.com/api`
**Pricing:** Zero-brokerage for life across segments
**App store:** Play Store `com.finvasia.shoonya` — release notes
**Notes:** Zero-brokerage positioning. Strong in algo/API trading segment.

---

## Kotak Neo (Kotak Securities)

**Help center:** `https://www.kotaksecurities.com/customer-support/` and Kotak Neo app help
**Feature landing pages:**
- Kotak Neo app: `https://www.kotaksecurities.com/trading-app`
- Trade Free plan: `https://www.kotaksecurities.com/trade-free-plan`
- MTF: `https://www.kotaksecurities.com/margin-trading-facility`
- Mutual Funds: `https://www.kotakneo.com/mutual-funds/`
- US Stocks (via Stockal): `https://www.kotaksecurities.com/global-investing`
**Pricing:** `https://www.kotaksecurities.com/pricing`
**App store:** Play Store `com.msf.kbank.mobile` — primary signal source
**Notes:** Bank-backed broker with 3-in-1 account integration. Kotak Neo is the modern app version.

---

## HDFC SKY (HDFC Securities)

**Help center:** `https://hdfcsky.com/help-center`
**Blog:** `https://hdfcsky.com/blog`
**Feature landing pages:**
- HDFC SKY: `https://hdfcsky.com/`
- MTF: `https://hdfcsky.com/mtf`
- Mutual Funds: `https://hdfcsky.com/mutual-funds`
- Bonds: `https://hdfcsky.com/bonds`
- US Stocks (via Vested): `https://hdfcsec.vestedfinance.com/`
**Pricing:** `https://hdfcsky.com/pricing` — flat ₹20 across segments
**App store:** Play Store `com.hdfcsec.hdfcsky` — primary signal source
**Notes:** HDFC Securities' modern discount play. US Stocks via Vested partnership, not native.

---

## ICICI Direct

**Help center:** `https://www.icicidirect.com/support`
**Feature landing pages:**
- ICICI Direct main: `https://www.icicidirect.com/`
- Margin Plus / MTF: `https://www.icicidirect.com/margin-trading`
- Mutual Funds: `https://www.icicidirect.com/mutualfund`
- Global Investing (US stocks via Interactive Brokers): `https://www.icicidirect.com/global-investing`
**Pricing:** `https://www.icicidirect.com/brokerage-charges` — Neo, Prime plans
**App store:** Play Store `com.idirect.iciciapp` — release notes
**Notes:** ICICI Group's full-service broker. 3-in-1 account integration. US Stocks via Interactive Brokers partnership.

---

## SBI Securities

**Help center:** `https://www.sbisecurities.in/contact-us`
**Feature landing pages:**
- SBI Securities: `https://www.sbisecurities.in/`
- Mutual Funds: `https://www.sbisecurities.in/mutual-fund`
**Pricing:** `https://www.sbisecurities.in/brokerage-charges`
**App store:** Play Store `com.sbi.securities.app` — primary signal source
**Notes:** SBI's broking arm. Bank-backed; relatively quiet on product. Often need to check BSE filings for material announcements.

---

## Sharekhan (Mirae Asset Sharekhan)

**Help center:** `https://www.sharekhan.com/contact-us`
**Research:** `https://research.sharekhan.com/research-reports`
**Feature landing pages:**
- Trading: `https://www.sharekhan.com/`
- Espresso (Sharekhan's discount arm): `https://www.espresso.sharekhan.com/`
- MTF: `https://www.sharekhan.com/margin-trading`
- Mutual Funds + PMS + AIF: `https://www.sharekhan.com/investment-products`
**Pricing:** `https://www.sharekhan.com/brokerage-charges`
**App store:** Play Store `com.sharekhan.gtdmobile` — release notes
**Notes:** Acquired by Mirae Asset in Nov 2024, rebranded as Mirae Asset Sharekhan. Espresso is the discount sub-brand.

---

## Vested

**Help center:** `https://vestedfinance.com/in/help`
**Blog:** `https://vestedfinance.com/in/blog/`
**Newsroom:** `https://vestedfinance.com/in/news/`
**Feature landing pages:**
- US Stocks: `https://vestedfinance.com/in/`
- Vested Premium: `https://vestedfinance.com/in/premium`
- Vests (curated portfolios): `https://vestedfinance.com/in/vests`
- IPO investing in US stocks
**Pricing:** `https://vestedfinance.com/in/pricing`
**App store:** Play Store `com.vested.android` — release notes
**Notes:** US-stocks specialist. SEC-registered. Partnered with Axis, 5paisa, HDFC for distribution. SIPC insurance up to $500K.

---

## Stockal

**Help center:** `https://stockal.com/contact-us`
**Blog:** `https://www.stockal.com/blog`
**Feature landing pages:**
- US Stocks: `https://stockal.com/`
- Stacks (curated portfolios): `https://stockal.com/stacks`
**Pricing:** `https://stockal.com/pricing`
**App store:** Play Store `com.stockal.investinusstocks` — release notes
**Notes:** US-stocks specialist. Competes directly with Vested. Distribution via Indian brokers (Kotak, etc).

---

## Walkthrough/review sources (cross-cutting Tier 3 — applies to all 19)

These sites publish detailed broker reviews with screenshots and are useful for *all* competitors:

- **chittorgarh.com** — "X Review" pages with screenshots, pros/cons, FAQs
- **garvthakur.com** — broker reviews with feature breakdowns
- **finec.in** — comparison-style reviews
- **top10stockbroker.com** — feature-by-feature comparisons
- **investorgain.com** — broker glossary and reviews
- **YouTube channels** — each competitor has its own; trading educators (P R Sundar, Pranjal Kamra, FinnovationZ, Booming Bulls, Power of Stocks, Trading Chanakya) often demo competitor features

For app store reviews, search the app on Play Store and App Store and read the most recent 20-30 reviews filtered by feature keywords.
