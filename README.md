# API access in small business software (Dec 2026 Snapshot)

Horizontal software companies talk as if every business app has an open API and an official AI connector. When you look at the software real small and mid-size businesses actually run, the picture splits sharply by industry. Across 100 widely used business tools in 10 industries, 83 document a public API, yet only **34** include API access on every plan.

We audited 10 representative products in each of 10 core SMB verticals directly from **533 live official vendor documentation and pricing URLs** on December 16, 2026.

**Interactive paper, figures & searchable appendix:** https://www.incredible.one/research/smb-software-api-wall

## Summary of findings (n = 100 tools across 10 industries)

- **Only 34 of 100 tools include public API access on all plans.** Forty-five explicitly gate APIs behind higher tiers (9 mid/pro, 9 enterprise/top tier), paid add-on fees (11), or partner approval (12), or offer no public API at all (4). Another 21 do not publicly disclose plan-tier API gating.
- **Horizontal SaaS and vertical SMB industries live in two different worlds.** In CRM & Operations, 7 of 10 include API access on every plan and all 10 publish an official MCP or AI-agent connector. In Recruiting & HR, 6 of 10 offer all-plans API access and 8 of 10 ship an official connector. By contrast, Legal Practice Management has **0 of 10** with all-plans API access (7 explicitly gated/partner-only), and Construction, Healthcare Clinics, and Hospitality each have only **1 of 10**.
- **Self-serve credentials are far from standard.** Thirty-seven tools do not let customers generate self-serve API keys or OAuth apps (23 require manual vendor or partner approval, 5 provide no public API credentials, and 9 leave the process undisclosed).
- **More than half (53 of 100) still have no publicly documented official MCP or AI-agent connector.** Among the 47 that do, 30 also offer all-plans API access, while 17 expose a connector even though open plan-level API access is restricted or unclear.
- **Published paid API entry costs add up quickly.** Across the 31 paid-API tools with published USD pricing, the median minimum monthly subscription required to unlock API access is **$58/mo** (mean $136/mo, reaching $595/mo).

| Industry (10 tools each) | All-plans API | Gated / Partner / No API | Self-serve keys | Official MCP / AI connector |
|---|---:|---:|---:|---:|
| SMB CRM, ERP & Operations | 7 / 10 | 3 / 10 | 10 / 10 | 10 / 10 |
| E-commerce, Wholesale & POS | 7 / 10 | 1 / 10 | 9 / 10 | 6 / 10 |
| Recruiting, Staffing & HR | 6 / 10 | 2 / 10 | 9 / 10 | 8 / 10 |
| Accounting & Bookkeeping | 5 / 10 | 4 / 10 | 7 / 10 | 6 / 10 |
| Freight, Logistics & WMS | 3 / 10 | 6 / 10 | 7 / 10 | 4 / 10 |
| Property Management & Real Estate | 3 / 10 | 5 / 10 | 6 / 10 | 5 / 10 |
| Construction & Field Service | 1 / 10 | 3 / 10 | 5 / 10 | 3 / 10 |
| Healthcare & Dental Clinics | 1 / 10 | 6 / 10 | 4 / 10 | 1 / 10 |
| Hospitality, Restaurants & Salons | 1 / 10 | 8 / 10 | 4 / 10 | 2 / 10 |
| Legal Practice Management | 0 / 10 | 7 / 10 | 2 / 10 | 2 / 10 |

## Files & verification

- `data/smb_software_api_wall_2026_12.csv` and `.json`: all 100 tools grouped by industry with live official `source_urls`.
- `summary.json` and `scripts/summarize.py`: overall and per-industry counts.

Every tool was audited directly from its own official developer portal and pricing pages (no third-party integration directories were bulk-scraped).

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** Every field was measured from publicly accessible primary sources on December 16, 2026. Vendor policies, certifications, pricing, `robots.txt` rules, and extension manifests change over time; check the linked official URLs for current terms.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows with SOC 2 Type II and ISO 27001 certification and a 7-day free trial.

