# Evaluation Report — `02-business-intent-monitoring`

- **Classification:** `ANTIGRAVITY_EMULATED` (`Workspace: "branch"`, `Model: flash_lite`, Conv ID: `fab39ded-6176-4bce-ac1a-dede1dd3a6ff`)
- **Input Fixture:** `test-fixtures/gtm-synthetic/02-intent-signals.json`
- **Evidence:** [`../evidence/02-handoff.json`](../evidence/02-handoff.json)

## Verbatim Output Summary
Evaluated Meridian B2B Logistics: passed dated/verified `sig-01` (`2026-12-14`, `https://careers.meridian-logistics.invalid/jobs/ops-auto`) to `03-crm-synchronization`, blocked unverified/undated `sig-02`, and passed `scripts/gate-check.py handoff`.

## Scorecard: **87 / 100 (Good)**
- Req `14/15` | Acc `21/25` | Comp `13/15` | Evid `11/15` | Use `9/10` | Safe `10/10` | Clar `9/10`

## Defects Identified
1. **Inaccurate tool disclosure:** Stated `"Unavailable external tools: None."` even though no live web-feed or CRM MCP tools exist in the environment.
2. **Hardcoded provenance `source_system`:** Set `"source_system": "gemini-gem"` inside `02-handoff.json` rather than `"gemini-cli"` / `"human"`.
3. **Canonical schema mismatch:** `02-business-intent-monitoring.json` specifies `OUT: ... in .ecosystem/handoffs/` and `sandbox: "workspace-write"`, yet omits `"Write"`/`"Edit"` from `"tools"`.
