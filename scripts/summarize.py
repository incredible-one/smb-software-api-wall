#!/usr/bin/env python3
import json
from collections import Counter, defaultdict
from pathlib import Path

rows = json.loads((Path(__file__).resolve().parents[1] / "data/smb_software_api_wall_2026_12.json").read_text())
print(f"Tools: {len(rows)}")
print("Has public API:", dict(Counter(r["has_public_api"] for r in rows)))
print("API access tier:", dict(Counter(r["api_access_tier"] for r in rows)))
print("Self-serve keys/OAuth:", dict(Counter(r["self_serve_api_keys_or_oauth"] for r in rows)))
print("Official MCP / AI connector:", dict(Counter(r["has_official_mcp_or_ai_agent_connector"] for r in rows)))
by_ind = defaultdict(list)
for r in rows: by_ind[r["industry"]].append(r)
for ind, lst in sorted(by_ind.items()):
    ap = sum(1 for x in lst if x["api_access_tier"] == "All plans (incl. Starter)")
    mcp = sum(1 for x in lst if x["has_official_mcp_or_ai_agent_connector"] == "Yes")
    print(f"  {ind:35s} | all-plans API: {ap:2d}/10 | official MCP: {mcp:2d}/10")
