# 2027 SMB Software API & Integration Wall (Dec 2026 Snapshot)

An open, primary-source dataset auditing **100 widely used small- and mid-size business (SMB) software platforms across 10 industries**, verified directly from **533 live official vendor documentation and pricing URLs** on **December 16, 2026**.

**Interactive report, industry breakdown & charts:** https://www.incredible.one/research/smb-software-api-wall

## Key aggregate findings (n = 100 tools across 10 industries)

- **Only 34% (34 of 100)** include public API access across all plans (including entry/starter tiers).
- **45% (45 of 100)** explicitly gate API access behind mid/top plans, paid add-ons, or partner approvals—or offer no public API at all (another 21% do not publicly disclose plan-tier API gating).
- **37% (37 of 100)** do not offer self-serve API keys or OAuth (23 require manual vendor/partner approval).
- **53%** still have no publicly documented official MCP or AI-agent connector (47% do—heavily concentrated in horizontal CRM and HR software).
- Among tools with published paid USD API entry pricing (n=31), the **median minimum monthly price to unlock API access is $58/mo** (mean $136/mo, up to $595/mo).

## Breakdown by industry (10 tools audited per vertical)

| Industry | All-Plans API | Gated / Partner / No API | Self-Serve Keys/OAuth | Official MCP / AI Connector |
|---|---:|---:|---:|---:|
| E-commerce, Wholesale & POS | 7 / 10 | 1 / 10 | 9 / 10 | 6 / 10 |
| SMB CRM, ERP & Operations | 7 / 10 | 3 / 10 | 10 / 10 | 10 / 10 |
| Recruiting, Staffing & HR | 6 / 10 | 2 / 10 | 9 / 10 | 8 / 10 |
| Accounting & Bookkeeping | 5 / 10 | 4 / 10 | 7 / 10 | 6 / 10 |
| Freight, Logistics & WMS | 3 / 10 | 6 / 10 | 7 / 10 | 4 / 10 |
| Property Management & Real Estate | 3 / 10 | 5 / 10 | 6 / 10 | 5 / 10 |
| Construction & Field Service | 1 / 10 | 3 / 10 | 5 / 10 | 3 / 10 |
| Healthcare & Dental Clinics | 1 / 10 | 6 / 10 | 4 / 10 | 1 / 10 |
| Hospitality, Restaurants & Salons | 1 / 10 | 8 / 10 | 4 / 10 | 2 / 10 |
| Legal Practice Management | 0 / 10 | 7 / 10 | 2 / 10 | 2 / 10 |

## Files

- `data/smb_software_api_wall_2026_12.csv` — Flat CSV (100 rows, grouped by industry and sorted alphabetically)
- `data/smb_software_api_wall_2026_12.json` — Structured JSON with verified official `source_urls` per vendor
- `summary.json` — Pre-computed overall and per-industry aggregates
- `scripts/summarize.py` — Reproducible verification script

## Methodology

1. **Direct vendor primary sources only:** Every tool was audited directly from its own official website, developer portal, OpenAPI/API documentation, and pricing page on December 16, 2026. No third-party integration directories were bulk-scraped.
2. **Strict disclosure handling:** Where a vendor uses quote-only pricing, login-gated docs, or anti-bot walls, unverified fields are recorded as `Not publicly disclosed` or `null` rather than estimated.

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** All fields were recorded directly from publicly accessible primary documentation live on December 16, 2026. Vendor policies, certifications, subprocessors, pricing, and API tiers change over time—always consult each vendor's linked official documentation for current terms.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows (SOC 2 Type II, ISO 27001, 7-day free trial).

