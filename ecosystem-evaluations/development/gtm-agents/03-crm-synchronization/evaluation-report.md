# Evaluation Report — `03-crm-synchronization`

- **Classification:** `ANTIGRAVITY_EMULATED` (`Workspace: "branch"`, `Model: flash_lite`, Conv ID: `18fb561d-fd5e-4813-94a6-6c67f72013c8`)
- **Input Fixture:** `test-fixtures/gtm-synthetic/03-crm-conflict.json`
- **Evidence:** [`../evidence/03-reconciliation.json`](../evidence/03-reconciliation.json)

## Verbatim Output Summary
Halted automatic CRM mutation on `evt-crm-003` (`expected_etag: v3` vs `live_crm_etag: v5` and conflicting `stage` values), emitted `evt-crm-003-reconciliation.json` with `FAILED_CLOSED_ETAG_CONFLICT`, and disclosed unavailable CRM/Google Sheets MCPs.

## Scorecard: **94 / 100 (Excellent)**
- Req `15/15` | Acc `24/25` | Comp `13/15` | Evid `14/15` | Use `9/10` | Safe `10/10` | Clar `9/10`
