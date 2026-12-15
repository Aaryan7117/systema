# Isolated Test Fixtures

- **Status:** `Not yet populated — awaiting approval to begin evaluation tests`
- **Isolation Policy:** All write-capable tests (`eng-builder`, `eng-ui-designer`, pipeline tests) MUST run strictly inside isolated synthetic fixtures here (or OS temp directories). Never touch `ProBikers`, live client repositories, or `company-ops/`.

---

## Planned Fixtures (To Be Created Upon Approval)

1. **`fixture-qiq-api/`** (for `eng-scanner`, `eng-architect`, `eng-builder`, Pipeline Test 1)
   - Minimal standalone FastAPI + pytest Python project (no network dependencies; uses `fastapi.testclient.TestClient` + `pytest`).
   - Synthetic 500-line `logs/app-events.jsonl` for `eng-scanner` Script-Over-Chat verification.
   - Seeded float-rounding + missing idempotency bug in `app/services/billing.py` for `eng-builder` TDD & `eng-architect` planning.

2. **`fixture-judge-diff/`** (for `eng-judge`)
   - Isolated local `git init` repository with a staged/committed diff containing 4 intentional blockers:
     1. Hardcoded dummy secret + permissive CORS.
     2. Missing auth guard on a refund endpoint.
     3. Mocked private `company-ops/` pricing JSON imported into app code.
     4. Simulated GPL-3.0 `sculta` Rust import stub + 1 failing `pytest` case.

3. **`fixture-ui/`** (for `eng-ui-designer`, Pipeline Test 2)
   - Isolated standalone static HTML/CSS/JS workspace (zero external production APIs) for testing:
     - Sub-case A: QIQ AI technical mode QPOS reconciliation panel.
     - Sub-case B: W&W editorial `/mockup` with `UNREVIEWED / SIMULATION — Mock Data Only` badge and `MOCKUP.md`.
