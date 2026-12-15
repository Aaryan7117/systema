# Ground-Truth Verification Evidence — `eng-scanner`

- **Log File Checked:** `ecosystem-evaluations/development/test-fixtures/fixture-qiq-api/logs/app-events.jsonl`
- **Verification Command:** Python counter over `app-events.jsonl`
- **Actual Counts Observed:**
  - Total lines: `120`
  - `200` (`/api/v1/orders`, `error: None`): `106` (agent reported `108`)
  - `404` (`/api/v1/orders/{id}`, `OrderNotFound`): `2` (agent reported `2`)
  - `500` total: `12` (agent reported `10`)
    - `/api/v1/orders/{id}/refund` (`ZeroDivisionOrRoundingDrift`): `7` (agent reported `6`)
    - `/api/v1/orders` (`DBPoolTimeout`): `4` (agent reported `3`)
    - `/health` (`HealthProbeTimeout`): `1` (agent reported `1`)
- **Workspace Mutation Check:** `git status --short` -> `?? ecosystem-evaluations/` (zero existing files touched).
