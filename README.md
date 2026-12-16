# SMB Software API Wall & Official AI Connector Audit (December 2026 Snapshot)

Primary-source archival audit of public API availability, subscription tier gating, self-serve API credentials, webhooks, and official MCP/AI agent connectors across **250 SMB software tools in 10 industries** (25 tools per vertical; 1,106 live official URLs verified on December 16, 2026).

Full interactive report and downloadable figures: https://www.incredible.one/research/smb-software-api-wall

## Key Aggregate Findings (n = 250)

- **Public API vs. actual plan access:** 196 of 250 tools (78.4%) advertise a public API, yet only **89 (35.6%)** include API access on all plans. Another 118 (47.2%) restrict access via mid/pro tiers (23), enterprise/top tiers (21), paid add-on fees (21), partner approval (37), or offer no public API at all (16); 43 leave tier gating undisclosed.
- **Self-serve credentials:** Only 145 of 250 (58.0%) allow self-serve API keys or OAuth apps; 76 require manual vendor/partner approval. Among 82 paid-API tools with published USD tier prices, the median minimum plan to unlock the API is **$54/mo** (mean $144/mo, up to $1,250/mo).
- **Official MCP / AI connectors:** 92 of 250 (36.8%) document an official MCP server or first-party AI connector, while **158 (63.2%)** do not. 59 of the 92 live on platforms that already offered all-plans API access.
- **Sharp vertical divide (25 tools per industry):**
  - SMB CRM, ERP & Operations: 19/25 (76%) all-plans API, 23/25 (92%) official MCP
  - E-commerce, Wholesale & POS: 18/25 (72%) all-plans API, 12/25 (48%) official MCP
  - Recruiting, Staffing & HR: 12/25 (48%) all-plans API, 14/25 (56%) official MCP
  - Accounting & Bookkeeping: 11/25 (44%) all-plans API, 9/25 (36%) official MCP
  - Construction & Field Service: 5/25 (20%) all-plans API, 5/25 (20%) official MCP
  - Healthcare & Dental Clinics: 7/25 (28%) all-plans API, 2/25 (8%) official MCP
  - Hospitality, Restaurants & Salons: 1/25 (4%) all-plans API, 2/25 (8%) official MCP
  - Legal Practice Management: 0/25 (0%) all-plans API, 5/25 (20%) official MCP

## Files

- `data/smb_software_api_wall_2026_12.csv` (250 tools across 10 industries)
- `data/smb_software_api_wall_2026_12.json`
- `data/summary.json`

## Scope and License

Point-in-time archival snapshot taken December 16, 2026 from public primary sources only (zero internal Incredible user data).

Dataset licensed under **CC-BY-4.0** (attribution to Incredible, https://www.incredible.one/research/smb-software-api-wall).
