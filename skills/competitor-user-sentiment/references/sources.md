# Source Map — Competitor User Sentiment

This is the source map for the **competitor-user-sentiment** skill. Different shape from skills #1 and #2 — this one chases **representativeness across multiple sources**, not recency or depth. Sentiment is noisy and biased; the only way to extract real signal is to triangulate.

## Source tiers (for sentiment specifically)

- **Tier 1 — Reddit.** Best for unfiltered sentiment, but biased toward active traders and away from passive investors. Search with site filters for individual subreddits.
- **Tier 2 — Official broker forums.** High signal for articulated demands (well-written feature requests). Biased toward "good citizen" feedback because brokers moderate. Only some competitors have these.
- **Tier 3 — App store reviews.** Voluminous but extreme-biased (very angry or very happy). Most useful when filtered to last 60 days.
- **Tier 4 — Twitter/X.** Incident-driven. Useful for outages, brokerage hikes, recent failures.
- **Tier 5 — Independent review sites.** chittorgarh, garvthakur, top10stockbroker. SEO-driven and somewhat templated, but pros/cons sections summarize patterns.
- **Tier 6 — YouTube comment threads.** Under broker review videos by Indian trading educators. Hard to scrape but high signal when accessible via web_search.

**Rule of thumb:** an item makes it into the table only if it appears across at least **2 source types** with at least **3 distinct mentions** in the **last 6 months**.

---

## Per-competitor source patterns

### 🟢 Zerodha
**Reddit:** highest volume of any competitor.
- `site:reddit.com/r/IndianStockMarket Zerodha`
- `site:reddit.com/r/IndianStreetBets Zerodha Kite`
- `site:reddit.com/r/IndiaInvestments Zerodha`
- `site:reddit.com/r/DalalStreetTalks Zerodha`
**Forum:** TradingQnA at `tradingqna.com` — official, Discourse-based. Categories: Zerodha Feature Announcements (`tradingqna.com/c/zerodha-feature-announcements/45`), Bug reports, etc.
**App stores:** Kite — Play Store (`play.google.com/store/apps/details?id=com.zerodha.kite3`), App Store iOS.
**Twitter/X:** `@zerodhaonline`, `#KiteDown`, `#zerodha down`. Outage-driven discussion. Outage tracker at `outage.report/zerodha`.
**Reviews:** `chittorgarh.com/stockbroker/Zerodha/`, `trustpilot.com/review/zerodha.com`, `techjockey.com/reviews/zerodha-kite`.
**Persistent themes (from prior runs):** outages during high-volume days, technical glitches, customer support quality, account closure friction, NRI experience, lack of bulk import in watchlist.

### 🟡 Groww
**Reddit:** medium volume; r/IndiaInvestments more than r/IndianStockMarket.
**Forum:** none.
**App stores:** Groww — Play Store (`play.google.com/store/apps/details?id=com.nextbillion.groww`), App Store iOS. Both have very high volume of recent reviews.
**Twitter/X:** `@_groww`, `@grow_official`. Less incident-driven than Zerodha.
**Reviews:** `chittorgarh.com/broker/groww/`, `garvthakur.com/Broker/Groww`, `pissedconsumer.com/company/groww`.
**Persistent themes:** account freezes/holds, withdrawal delays, F&O margin issues, mutual fund tax statement complaints, fast onboarding praised, app-stability complaints during peak.

### 🟢 Dhan
**Reddit:** high volume relative to user base; trader-skewed.
**Forum:** MadeForTrade at `madefortrade.in` — official, Discourse. Active feature request and bug discussion. Notable categories: Dhan Help and Support (`madefortrade.in/c/dhan-help-and-support/3`), Feature Requests, Product Announcements.
**App stores:** Dhan + Dhan Options Trader (separate apps).
**Twitter/X:** `@DhanHQ`, `@dhanhq`. Active community.
**Reviews:** `chittorgarh.com/broker/dhan/`, `garvthakur.com/Broker/Dhan`.
**Persistent themes:** speed/UX praise, options-trader-first design praise, IPO experience, MTF interest rate complaints, DEXT T3 feature gaps.

### 🟡 Sahi
**Reddit:** thin (newer brand, smaller user base); search yields fewer specific threads.
**Forum:** none.
**App stores:** Sahi — Play Store, App Store iOS. Volume lower than incumbents.
**Twitter/X:** `@sahidotcom` and search for "Sahi trading app".
**Reviews:** `chittorgarh.com/stockbroker/Sahi/184/`, `garvthakur.com/Broker/Sahi`, `aseemjuneja.in/sahi-trading-app-real-or-fake/` (trust-focused content).
**Persistent themes:** speed praise, scalper UX praise, trust/scam concerns from new users, Series B coverage as positive sentiment, occasional withdrawal/customer support complaints.

### 🟡 INDmoney
**Reddit:** moderate volume; US stocks complaints heavy.
**Forum:** none.
**App stores:** INDmoney + INDstocks + Flash (3 separate apps). Most signal on INDmoney main app.
**Twitter/X:** `@indmoneycom`. Active for support escalations.
**Reviews:** `garvthakur.com/Broker/INDmoney`, `pissedconsumer.com/company/indmoney`.
**Persistent themes:** US stocks customer support complaints (slow refunds, transaction failures), iOS app instability, charges complaints, net worth tracker praise.

### 🟢 Angel One
**Reddit:** moderate volume; mix of trader and investor.
**Forum:** Angel One Community at `community.angelone.in` — official Discourse. Categories: Site Feedback, Product Update, Bug Reports.
**App stores:** Angel One — Play Store, App Store iOS.
**Twitter/X:** `@AngelOne`. Mixed signal.
**Reviews:** `chittorgarh.com/stockbroker/AngelOne/`, `garvthakur.com/Broker/Angel-One`.
**Persistent themes:** ARQ recommendation complaints, watchlist limit complaints (50 stocks), accidental order placement (button position), advisor calls/spam, unified search praise.

### 🔴 Motilal Oswal
**Reddit:** thin; mostly comparative ("MO vs Zerodha") rather than dedicated discussion.
**Forum:** StoCoMo — invite-only, not crawlable.
**App stores:** Riise (Play Store: `play.google.com/store/apps/details?id=com.mosl.mobile`), MO Trader, MO AMC. Riise is primary signal. Heavy advisor-related complaints in reviews.
**Twitter/X:** `@MotilalOswalLtd`.
**Reviews:** `chittorgarh.com/stockbroker/Motilal-Oswal/`, `garvthakur.com/Broker/Motilal-Oswal`.
**Persistent themes:** advisor recommendation complaints (perceived low quality, aggressive calls), brokerage complaints, US stocks praise, research access praise, app stability mixed.

### 🟢 Upstox
**Reddit:** moderate volume; mostly trader-skewed.
**Forum:** Upstox Community at `community.upstox.com` — official Discourse. Categories: Feature Requests, Bug Reports, General. Active feature discussion.
**App stores:** Upstox + Upstox Pro — Play Store, App Store iOS.
**Twitter/X:** `@upstox`.
**Reviews:** `chittorgarh.com/stockbroker/Upstox/`, `garvthakur.com/Broker/Upstox`.
**Persistent themes:** charts praise (TradingView integration), watchlist limit demands, global search demand, scalper mode praise, customer support complaints, charges-related complaints.

---

## Cross-cutting signal sources (Tier 5/6)

Useful for triangulation across all competitors:

- **outage.report** — has dedicated pages for major brokers; useful for confirming outage frequency
- **trustpilot.com** — reviews for most brokers, though volume varies
- **pissedconsumer.com** — complaint-focused, useful for severe issues
- **YouTube** trade educator videos — search like "Zerodha vs Dhan 2025 review" — comment threads have hundreds of comparative comments
- **Quora** — older but useful for long-running gripes ("Why is Zerodha customer support so bad?" type threads)
- **Indian finance Substacks/blogs** — Capitalmind, ProfitMart blogs, etc., for thoughtful long-form sentiment

---

## How to use this map (for the skill)

For each of the 19 competitors plus Upstox, the workflow is:

1. **App store pass** — fetch recent reviews from Play Store (primary) and App Store iOS, filtered by feature keywords
2. **Reddit pass** — search across r/IndianStreetBets, r/IndiaInvestments, r/Daytrading, broker-specific subs with `site:reddit.com/r/<sub>` for last 90 days
3. **Forum pass** — if the company has a public forum, hit it for recent feature requests + complaints
4. **Twitter/X pass** — search for feature-specific commentary, outages, recent incidents
5. **YouTube comment pass** — under broker walkthrough videos and feature reviews
6. **News & product coverage pass** — Mint, ET, Inc42, Moneycontrol product reviews

Then build the table:
- One row per (Company × Feature) where there's specific, repeated user signal across at least 2 source types
- "What users are saying" cell: 2-4 sentences, plain English, direct quotes when sharper than paraphrase
- "Insights" cell: 1-2 sentences, general principle, no Upstox-specific prescription
- Skip rows entirely if signal is vague, generic, or absent
- Closing line names the omitted brokers and notes what the silence means

## Honest caveats (skill keeps these in mind, doesn't surface them in output)

- **Casual investors are underrepresented.** SIP investors don't write reviews or post on Reddit at trader rates. Groww/INDmoney/Paytm Money positive sentiment is therefore underweighted.
- **Negativity bias.** Complaints will always have higher volume than likes. Dense complaint columns don't mean a "bad" broker.
- **Recency bias.** Recent incidents (outages, brokerage hikes) dominate disproportionately to long-term importance.
- **Bank-backed broker reviews skew older.** Their user base is less Reddit-active. App store reviews carry more weight than for discount brokers.
- **US-stocks specialists' signal is concentrated on Reddit and r/IndiaInvestments.** Few have active forums.
- **The output is patterns, not statistics.** Never say "X% of users complain" — only "users repeatedly complain that..."

---

# ADDITIONAL COMPETITORS — Source URLs

These competitors get the same equal coverage as the original 8 — full sweep, every run.

## 5paisa
**App stores:** Play Store `com.fivepaisa.trade`, App Store iOS
**Reddit:** `site:reddit.com/r/IndiaInvestments 5paisa`, `site:reddit.com/r/IndianStockMarket 5paisa`
**Twitter/X:** `@5paisa`
**Forum:** No active community forum; rely on app store + Reddit
**Reviews:** `chittorgarh.com/stockbroker/5paisa/`
**Persistent themes likely:** brokerage charges, app stability, MTF interest rate complaints

## Paytm Money
**App stores:** App Store `id1344431352`, Play Store `com.paytmmoney`
**Reddit:** `site:reddit.com/r/IndianStockMarket "Paytm Money"`, `site:reddit.com/r/IndianStreetBets "Paytm Money"`
**Twitter/X:** `@PaytmMoney`
**Forum:** No active community forum
**Reviews:** `chittorgarh.com/stockbroker/paytm-money/`
**Persistent themes likely:** Trader Mode launch reception, F&O activation issues, withdrawal speed

## Fyers
**App stores:** Play Store `com.fyers.trader`, App Store iOS
**Reddit:** `site:reddit.com/r/algotrading Fyers`, `site:reddit.com/r/IndianStreetBets Fyers`
**Forum:** Fyers Community at `community.fyers.in/` and `fyers.in/community/` — active for power users and algo traders
**Twitter/X:** `@FyersHQ`
**Reviews:** `chittorgarh.com/stockbroker/fyers/`
**Persistent themes likely:** API changes, algo trading reliability, mobile-vs-web parity, scalper mode reception

## m.Stock (Mirae Asset)
**App stores:** Play Store `com.mstock.app`
**Reddit:** `site:reddit.com/r/IndianStockMarket mStock`, `site:reddit.com/r/IndiaInvestments mStock`
**Twitter/X:** `@mstock_official`
**Forum:** No active community forum
**Reviews:** `chittorgarh.com/stockbroker/m-stock/`
**Persistent themes likely:** lifetime free brokerage trust issues, app feature gaps vs discount brokers

## Finvasia (Shoonya)
**App stores:** Play Store `com.finvasia.shoonya`
**Reddit:** `site:reddit.com/r/algotrading Shoonya`, `site:reddit.com/r/IndianStockMarket Finvasia`
**Forum:** Shoonya Community at `shoonya.com/community/` — active among algo traders
**Twitter/X:** `@finvasia`
**Persistent themes likely:** zero-brokerage trust, API quality, withdrawal speed

## Kotak Neo (Kotak Securities)
**App stores:** Play Store `com.msf.kbank.mobile`
**Reddit:** `site:reddit.com/r/IndiaInvestments "Kotak Neo"`, `site:reddit.com/r/IndianStockMarket Kotak`
**Twitter/X:** `@KotakSecurities`
**Forum:** No public community forum; rely on app store reviews
**Reviews:** `chittorgarh.com/stockbroker/kotak-securities/`
**Persistent themes likely:** 3-in-1 account convenience vs cost, customer support, charges complaints

## HDFC SKY (HDFC Securities)
**App stores:** Play Store `com.hdfcsec.hdfcsky`
**Reddit:** `site:reddit.com/r/IndiaInvestments "HDFC Sky"`, `site:reddit.com/r/IndianStockMarket "HDFC Sky"`
**Twitter/X:** `@HDFC_Securities`
**Forum:** No public community forum
**Reviews:** `chittorgarh.com/stockbroker/hdfc-sky/`
**Persistent themes likely:** flat ₹20 brokerage reception, app stability, HDFC trust factor

## ICICI Direct
**App stores:** Play Store `com.idirect.iciciapp`
**Reddit:** `site:reddit.com/r/IndiaInvestments "ICICI Direct"`, `site:reddit.com/r/IndianStockMarket "ICICI Direct"`
**Twitter/X:** `@ICICI_Direct`
**Forum:** No public community forum
**Reviews:** `chittorgarh.com/stockbroker/icici-direct/`
**Persistent themes likely:** brokerage too high vs discount brokers, watchlist capacity (5×50), 3-in-1 stickiness, research quality

## SBI Securities
**App stores:** Play Store `com.sbi.securities.app`
**Reddit:** `site:reddit.com/r/IndiaInvestments "SBI Securities"`
**Twitter/X:** `@sbisecurities`
**Forum:** No public community forum; signal is thin overall
**Reviews:** `chittorgarh.com/stockbroker/sbi-securities/`
**Persistent themes likely:** customer support frustration, app gaps, slow feature releases

## Sharekhan (Mirae Asset Sharekhan)
**App stores:** Play Store `com.sharekhan.gtdmobile` (main), Espresso app for discount sub-brand
**Reddit:** `site:reddit.com/r/IndianStockMarket Sharekhan`, `site:reddit.com/r/IndiaInvestments Sharekhan`
**Twitter/X:** `@Sharekhan`
**Forum:** No public community forum
**Reviews:** `chittorgarh.com/stockbroker/sharekhan/`
**Persistent themes likely:** Mirae acquisition reception, full-service vs Espresso confusion, research quality, charges

## Vested
**App stores:** Play Store `com.vested.android`
**Reddit:** `site:reddit.com/r/IndiaInvestments Vested`, `site:reddit.com/r/IndianStockMarket Vested` — strongest single source
**Twitter/X:** `@vestedfinance`
**Forum:** No public community forum
**Reviews:** `chittorgarh.com/article/vested/`
**Persistent themes likely:** withdrawal speed, INR-to-USD conversion costs, tax loss harvesting praise, Premium tier value, customer support

## Stockal
**App stores:** Play Store `com.stockal.investinusstocks`
**Reddit:** `site:reddit.com/r/IndiaInvestments Stockal`
**Twitter/X:** `@stockal`
**Forum:** No public community forum
**Reviews:** `chittorgarh.com/article/stockal/`
**Persistent themes likely:** vs Vested comparisons, withdrawal/conversion friction, Stacks reception
