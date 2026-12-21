# Data sources and collection

Load at workflow steps 3–4.

## Source tiers (prefer in this order)

| Tier | Sources | Signals | Main limitation |
|---|---|---|---|
| Macro / official | National statistics, regulators, government data, international orgs | Industry revenue, employment, firm counts, output, policy | Slow updates; inconsistent industry definitions |
| OSS / technical supply | GitHub REST/GraphQL, Hugging Face, Papers with Code | Project activity, issues, PRs, releases, tech direction | Developer-sample bias; repo popularity ≠ market size |
| Community / discussion | Hacker News API, Reddit, Stack Overflow, public forums | Problem statements, workarounds, adoption blockers | User-group bias; repeated retelling and emotion |
| Reviews / software directories | G2, Capterra, public product reviews | Satisfaction, feature gaps, buying decisions, switching reasons | Access rules, licensing, sample representativeness |
| Search interest | Google Trends | Relative interest, topic change, regional differences | Not absolute volume; sampling/normalization |
| Academic | OpenAlex, papers, research institutions | Research-topic growth, tech maturity | Time lag to commercial adoption |
| Corporate / market activity | Announcements, jobs, product updates, procurement, press | Corporate investment, hiring, product direction | Promotional exaggeration; hiring ≠ adoption |

## Collection priority

1. Official API — structured, stable, incremental, clear rules.
2. RSS/Atom — company blogs, media, institutions, product updates.
3. Sitemap and static public pages — only where access is explicitly permitted.
4. Browser automation (Playwright) — last resort, small dynamic pages only, never the
   main workhorse.

## GitHub specifics (verified 2026)

- REST core: 5,000 req/hour authenticated, 60/hour unauthenticated. Search: 30/min
  authenticated (10/min anonymous), 1,000-result cap per query — slice by star range
  and `created:` date.
- GraphQL: 5,000 points/hour with PAT (10,000 via GitHub App). Batch ~100 repos/query.
- Secondary limits: 100 concurrent requests; 900 points/min per REST endpoint; 2,000
  points/min GraphQL. On 403/429 back off per `Retry-After` or `X-RateLimit-Reset`.
- `GITHUB_TOKEN` in Actions is capped at 1,000 req/hr/repo — often not enough. Use a
  fine-grained, public-read-only PAT stored as an Actions secret; rotate periodically.
- **ETag / conditional requests**: send `If-None-Match`; a 304 does not count against
  the primary limit. Cache per token (ETags differ per token).
- Actions caution: `schedule:` triggers can be delayed 30+ min or silently dropped;
  public repos auto-disable scheduled workflows after 60 days of no activity (a
  successful run is not activity — a commit is). Commit output every run and add a
  watchdog workflow that fails loudly if data is stale.
- Never ship a token to the client; the browser makes zero GitHub API calls.

## Reddit specifics (2026)

- Anonymous `.json` endpoints were deprecated May 2026; a browser User-Agent gets 403
  on `.rss`, but a feed-reader UA returns 200. Official RSS + Arctic Shift cover hot/
  new/top and history; OAuth is an optional enhancement, not a prerequisite.
- Any single listing caps around 1,000 items — combine sorts (new/top/hot/controversial),
  time filters, and incremental runs.
- Public pages are broadly collectable, but Reddit's terms restrict automated access;
  keep to public data, respect rate limits, and be careful with personal identifiers.

## Compliance principles (hard rules)

- Follow each source's terms, robots rules, rate limits, and authorization scope.
- Do not bypass login, CAPTCHA, paywalls, or other access control.
- Do not assume a bulk-scraping right on G2, Capterra, Product Hunt, job sites, etc.
- Keep source URL, platform ID, published time, and collected time; retain only
  necessary summaries and structured fields.
- Avoid long-term bulk copying of reviews or personal information.
- When a needed source is not clearly licensed, stop and ask the user before collecting.

## Collection status fields (track every run)

last/next/successful collection time; requests used, rows, updates, error types;
consecutive failures, data-quality state, pause-queue flag; source version, field
changes, rate-limit state, recovery strategy.

## Cadence

- Daily: incremental collection (GitHub/RSS/HN) + normalization/dedupe/quality checks.
- Weekly: pain clustering, demand trends, solution coverage (record model + metric version).
- Monthly: industry reports, historical comparison, opportunity + falsification lists.
- On demand: urgent trend alerts (do not chase real-time in v0.1).
