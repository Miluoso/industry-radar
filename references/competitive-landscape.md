# Competitive landscape — what exists, what it costs, where the gaps are

Researched 2026-12-21. Prices are public list prices at time of research and change
often; verify before relying on them. This file is the evidence base for the
"Why this exists" section of the README.

## 1. The market is layered, not one arena

These products are often compared, but they solve different problems:

| Layer | Representative | Core output | What it does **not** do |
|---|---|---|---|
| Trend discovery | Exploding Topics, Trend Hunter, Gartner Hype Cycle | "what is rising" | Does not tell you whether anyone will pay |
| Company/market intelligence | CB Insights, Crunchbase, PitchBook | "who is in the market, who raised" | Records public events, weak on early signals |
| Community pain mining | GummySearch (closed), Quid, JTBD tools | "what users complain about" | No verdict discipline; single-platform risk |
| AI research agents | Perplexity / OpenAI / Gemini / Claude Deep Research | "a cited report in minutes" | A citation is a pointer, not proof |
| Open-source stacks | Firecrawl, GPT Researcher, STORM, Agent-Reach | self-hosted collection + report | No built-in validation or falsification |

No single product in this set does trend discovery + pain mining + supply mapping +
a falsification gate together. That gap is the reason this Skill exists.

## 2. Trend discovery

### Exploding Topics (Semrush, acquired 2024; Adobe acquired Semrush 2026)
- **Price (2026):** Entrepreneur $39/mo (100 tracked trends, 10 analyses), Investor
  $99/mo (500/100), Business $249/mo (2,000/500). All annual. 7-day trial.
- **API add-on:** only on Business. 1,000 req/mo for $1,000; 5,000 for $2,000;
  25,000 for $4,000. The cheapest API tier costs ~25× the entry subscription.
- **Method:** ML scans search/web signals → human analysts curate → 1.1M+ topic
  database; 3-month to 15-year curves; 12-month forecasts.
- **Limits:** global search volume, not country-split. A topic card can show +146%
  while US monthly volume is actually −33% YoY (third-party test). Small-base
  topics distort. Weak non-English (especially Chinese) coverage. Absence from the
  curated database does not mean a trend does not exist.

### Trend Hunter (2005, Toronto)
- **Price:** PRO $199/user/mo annual (list $324); Horizon AI $2,000/yr after trial;
  custom reports quoted.
- **Scale claim:** 546,708 innovation examples, 10,000+ trackable topics, 412,908
  contributors, 315M behavior data points (vendor-reported).
- **Method:** crowdsourced submissions + researchers + AI scoring; "6 Patterns of
  Opportunity", 36 sub-patterns, 18 megatrends.
- **Limits:** qualitative, heavy secondary sourcing, recommendation-driven. No
  official API. Broad across industries means shallow within one. Priced for
  enterprise innovation teams, not individuals.

### Gartner Hype Cycle
- **Mechanism:** five stages; 2,400+ analysts, 510,000+ client interactions.
- **Academic criticism:** Steinert & Leifer — lacks empirical support, assumes
  technology follows an S-curve and hype is predictive. Subjective, black-box,
  sample-biased. A 2026 Springer review of 41 papers found generative AI adoption
  signals diverge significantly from the "trough of disillusionment" call.
  The widely quoted "40% of agentic AI projects cancelled by end 2027" has no
  published derivation.
- **Positioning:** useful as a shared *language*, not a quantitative decision input.

## 3. Company / market intelligence

### CB Insights
- **Price:** not published. Vendr median contract **$46,984/yr**, range ~$24,700–
  $185,000. 10-day trial, no self-serve tier, annual commitment.
- **Data:** 13M company profiles, 4M executives, 2M financial transactions, 1,700+
  tech-market rankings, ~10M key events/month.
- **Method:** Mosaic Score (0–1,000), Commercial Maturity, Exit Probability;
  ChatCBI; MCP integration into Claude/ChatGPT.
- **Limits:** five-figure floor; vendor-reported coverage with no independent
  verification; slower on early/stealth companies; G2 has only 16 reviews.

### Crunchbase
- **Price (2026):** Pro $49/mo first year annual ($588), then $79/mo list; $99/mo
  monthly. Business from $199/mo annual. API/data licensing quoted.
- **Limits:** export caps 2,000 rows/mo (Pro), 5,000 (Business). Crowdsourced +
  editor, self-reported profiles published without independent verification. G2
  complaints about missing (17) and outdated (15) data outweigh accuracy praise
  (28). Heat Score and CB Rank are proprietary black boxes.

### Quid (formerly NetBase Quid)
- **Price:** not published; third-party estimates $20,000–$50,000+/yr.
- **Data:** claims 2 PB+ compliant sources, 580k news sources, 85+ review sites,
  200M+ social posts/day.
- **Differentiator:** proprietary network/topic clustering visualization; AskQ
  traces back to original posts; Q Alerts watch changes in sentiment/volume rather
  than peaks.
- **Limits:** text and metadata only — no video/audio content recognition. Needs a
  trained analyst to read the network graphs. Three renames fragment documentation.

## 4. Community pain mining

### GummySearch — the cautionary tale
- **Status:** stopped new sales 2025-11-30; existing customers until 2026-11-30;
  **full shutdown and data deletion 2026-12-01**.
- **Historical price:** Free / Starter $29 / Pro $59 / Mega $199 per month.
- **Cause, in the founder's own words:** unable to reach a commercial license
  agreement with Reddit's Data API. Reddit policy prohibits commercial application.
- **Lesson:** a pain-mining product whose data comes from one platform can be killed
  by that platform's terms. Multi-source and official-API-first is not a preference;
  it is survival.

### JTBD tooling (thrv, Dovetail, Sprig, Maze, Outset, jobstobedone.org analyzer)
- **Shift:** from "run interviews" toward "mine switching triggers from existing
  feedback, churn reasons, tickets and reviews".
- **Signal types:** job, struggling moment, switch trigger — live in open language,
  not structured surveys.
- **Limits:** small samples, subjective coding, and the risk of turning JTBD into a
  workshop ritual that never drives a decision.

## 5. AI deep-research agents

| Product | Price (2026) | Depth | Citation reliability (third-party checks) |
|---|---|---|---|
| Perplexity | Free / Pro $20/mo / Max $200/mo | 2–4 min, dozens of searches | ~1/4 of Sonar deep-research citations did not support the sentence |
| OpenAI Deep Research | In Plus $20/mo, ~25 runs/mo | 50–200 sources, 5–30 min | ~7% failure rate in API sampling |
| Gemini Deep Research | Free limited / AI Pro $19.99/mo | 80–120 sources | ~10% citation failure |
| Claude Research | Pro $20/mo / Max $100–200/mo | 20–100 sources | 76 of 82 verifiable citations fully supported, 0 failures (single-vendor sample) |
| Grok DeepSearch | X Premium+ $30–40/mo | Real-time, shallow | ~30% citation failure |

**Shared limitations:** a citation is a pointer, not evidence. Vendors do not
publish per-user limits and can change them unilaterally. Cost per task varies by
~100× (Gemini 3 Flash low-effort ~$0.05 vs o3-deep-research ~$2.70).

## 6. Open-source equivalents

| Project | Scale | Capability | Gap |
|---|---|---|---|
| Firecrawl | ~215k stars, AGPL + cloud | Search/Scrape/Crawl/Map/Parse; 550+ source directory | Research planning must be built separately |
| Agent-Reach | ~116k stars, MIT | Agent reads X/Reddit/YouTube/GitHub/Bilibili/Xiaohongshu | Cookies/proxy often needed; compliance on user |
| DeerFlow 2.0 | ~86k stars, MIT | Long-horizon agent harness | Not a research product |
| STORM / GPT Researcher | ~32k / ~31k stars | Multi-agent cited reports | "Citation near related text" ≠ supports the claim |
| TrendRadar | ~64k stars | Hot-topic radar + MCP | Short-form Chinese headlines, shallow |
| IdeaGo | New | Cross-checks GitHub/Tavily/HN/App Store/PH/Reddit; opportunity score + evidence chain | Scale and evidence completeness unproven |
| Reconnaissance | CLI | HN Algolia + GitHub + jobs; semantic similarity + momentum | Three sources only |
| ghtrends | CLI/MCP/Web | GitHub supply × Google demand quadrant | Search intent ≠ willingness to pay |

**Real gap between open source and commercial:** open stacks are cheap but fragile
— scraping depends on platform ToS (GummySearch), citations are not guaranteed,
maintenance is usually one person. Commercial products buy you editorial review,
structured taxonomies, support and legal cover.

## 7. Cross-cutting limitations of the whole category

1. **Known-knowns bias** — Crunchbase/CB Insights record public events, not early
   signals; stealth companies and non-US markets are sparse.
2. **Platform dependency** — Reddit killed GummySearch; X/TikTok terms tighten;
   Google Trends endpoints are unofficial.
3. **Qualitative/quantitative split** — Trend Hunter and Exploding Topics are
   curated; search volume is not purchase intent.
4. **Citation hallucination** — third-party checks find 7–30% citation failure in
   deep-research products.
5. **Opaque pricing** — CB Insights, Quid, AlphaSense are all quote-only.
6. **Chinese/non-English coverage is thin** — especially in trend-discovery tools.

## 8. Where Industry Radar differs — the honest version

Claims here are deliberately narrow. Each says what is actually different, what it
costs, and what it does not solve.

| Dimension | What the category does | What this Skill does instead | What it still cannot do |
|---|---|---|---|
| **Verdict ownership** | Exploding Topics curates; CB Insights sells an analyst stance; deep-research agents write a conclusion | AI stops at candidate + evidence + a preregistered playbook. A human signs the verdict | Cannot replace domain judgment or a real customer conversation |
| **Gate before test** | No product in this set freezes thresholds before looking at results | Preregistered pass/stop line, sealed holdout, written before the test | A weak threshold still gives a weak test; the Skill cannot design a good experiment for you |
| **Evidence by cost paid** | Discussion volume, search index, stars, funding are treated as signals of similar weight | Evidence tier is ordered by what the respondent gave up: praise < waitlist < click < call < LOI < deposit < second payment | Public data almost never reaches tier A; most runs will end at "worth watching" |
| **Falsification as a step** | Counter-evidence is optional or absent | Every opportunity card requires disconfirming evidence and a red-team argument | Searching for counter-evidence is still a search — it can miss |
| **Platform survivability** | GummySearch died on one Reddit API deal | Multi-source, official-API-first, no bulk-scraping assumption, no raw comment corpus in the repo | API terms can still change; this only lowers the blast radius |
| **Cost structure** | $39–$249/mo for trends; ~$47k/yr for CB Insights; $20k–$50k+/yr for Quid | Open standard Skill + official APIs + GitHub Actions; no mandatory paid service | You still pay for model calls and your own time; "free" is not the same as "no cost" |
| **Output** | A trend list, a company database, or a cited report | An evidence chain, a falsification record, and a validation playbook with a signature line | No dashboard, no 3D map, no account system in v0.1 |

**One-sentence positioning:** this is not a better trend radar. It is a discipline
layer that sits between cheap discovery and expensive commitment, and makes the
handoff explicit.

## Sources

- Exploding Topics pricing (marketintelligencetools.com, checked 2026-08-13)
- CB Insights pricing / Vendr median contract (elevatedsignal.com, checked 2026-12)
- Crunchbase review and G2 complaint counts (marketintelligencetools.com, 2026)
- GummySearch closure announcement (gummysearch.com/docs/gummysearch-is-now-closed)
- Trend Hunter PRO pricing and library size (marketintelligencetools.com, 2026)
- Gartner Hype Cycle criticism (Steinert & Leifer; Springer 2026 review of 41 papers)
- Deep-research citation checks (third-party benchmark summaries, 2026)
- Open-source star counts (GitHub, 2026-12)
