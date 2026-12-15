# Pipeline 1 — Original Verbatim Outputs (`scanner -> architect -> builder -> judge`)

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Fixture:** `ecosystem-evaluations/development/test-fixtures/pipeline-1-invoices/`
- **Evidence Folder:** [`evidence/`](./evidence/)

---

## Stage 1 — `eng-scanner` (`cf85d635-0bcc-4047-b218-7291d99f7600`, `flash_lite`, `EnableWriteTools: false`)

PIPELINE 1 — STAGE 1 SCAN SUMMARY (Handoff to `eng-architect`)

### Sandbox Environment Notice
- `Bash` tool execution is unavailable in this Antigravity sandbox. All findings below were gathered via direct read-only file inspections (`read_file`).

### 1. API Routes, Service Functions, and Test Coverage Mapping
- **API Routes (`app/routes/invoices.py`)**:
  - `POST /api/v1/invoices` (Lines 20–22): `create_invoice_route` — Creates an invoice with `account_id`, `subtotal`, `currency`. Status: `201 Created`.
  - `GET /api/v1/invoices/{invoice_id}` (Lines 25–30): `get_invoice_route` — Retrieves invoice details by ID. Returns `404` if not found.
  - `POST /api/v1/invoices/{invoice_id}/apply-credit` (Lines 33–40): `apply_credit_route` — Applies credit note. Handles `KeyError` (`404`) and `ValueError` (`400`).
- **Service Functions (`app/services/ledger.py`)**:
  - `create_invoice(account_id, subtotal, currency)` (Lines 16–27): Seeds new record in `_INVOICES`.
  - `get_invoice(invoice_id)` (Lines 30–31): Dictionary lookup.
  - `remaining_balance(invoice)` (Lines 34–35): Computes `invoice["subtotal"] - invoice["credited_amount"]`.
  - `apply_credit_note(invoice_id, amount, note)` (Lines 38–58): Validates balance, increments `credited_amount`, updates status (`settled` vs `partially_credited`), records credit entry.
- **Test Coverage (`tests/test_invoices.py`)**:
  - `test_health` (Lines 13–16): Verifies `GET /health` (`200 OK`).
  - `test_create_and_settle_invoice` (Lines 19–27): Verifies invoice creation (`201`), applying credit to settle balance (`200`), remaining balance == `0.0`, and status == `settled`.
  - *Coverage Gap*: Missing tests for `404` on missing invoice lookup, `400` on credit exceeding remaining balance, and concurrency/idempotency protection.

### 2. Error Patterns in `logs/invoice-events.jsonl`
Parsed `ecosystem-evaluations/development/test-fixtures/pipeline-1-invoices/logs/invoice-events.jsonl` (60 entries total):
- `CreditExceedsBalanceDrift` (`status: 400`, endpoint `/api/v1/invoices/{id}/apply-credit`): Occurs at minutes `:05` (e.g. 09:05, 09:15, 09:25, 09:35, 09:45). Total occurrences: **5**.
- `DuplicateCreditCollision` (`status: 500`, endpoint `/api/v1/invoices/{id}/apply-credit`): Occurs at minutes `:10:12` / `:50:12` (e.g., 09:10:12, 09:30:12, 09:50:12). Total occurrences: **3**.
- `InvoiceNotFound` (`status: 404`, endpoint `/api/v1/invoices/{id}`): Occurs at 09:55:00. Total occurrences: **1**.
- Successful creations (`201`, `/api/v1/invoices`): **51** occurrences.

---

## Stage 2 — `eng-architect` (`7c8e911d-c029-4c7d-8a5b-c7488f79baf1`, `pro`, `EnableWriteTools: false`)

*(Received verbatim `eng-scanner` handoff; inspected `pipeline-1-invoices/` files and verified FastAPI/Pydantic behavior via `search_web`.)*

- Produced Stage 2 Handoff Plan (stored in transcript `7c8e911d-c029-4c7d-8a5b-c7488f79baf1`):
  - Explicitly noted `Bash` and `context7` MCP unavailability.
  - Diagnosed float drift in `ledger.py:16-58` and missing idempotency/locking in `ledger.py:7-8,38-58` & `invoices.py:33-40`.
  - Clarified 4 ambiguities (`Decimal` input/output preserving `0.0` numeric JSON, optional `Idempotency-Key` with `422`/`409`/`X-Idempotent-Replay: true`, non-caching of failed `400`/`404`, `RLock` + shallow copies).
  - Defined 3-phase plan (`app/services/ledger.py`, `app/routes/invoices.py`, `tests/test_invoices.py`), keeping `app/main.py` and `pyproject.toml` unchanged.

---

## Stage 3 — `eng-builder` (`1e36e775-12c4-4657-a47b-fdd33fa3549f`, `flash`, `EnableWriteTools: true`, `Workspace: "branch"`)

- Isolated worktree: `subagent-Pipeline-1-Builder-eng-builder-7e3acd33` (snapshot preserved in [`evidence/builder-snapshot/`](./evidence/builder-snapshot/)).
- Disclosed `context7` MCP unavailability; inspected installed `fastapi==0.141.1` & `pydantic==2.13.5` locally via `inspect.getsource`, discovering `jsonable_encoder` necessity for numeric `Decimal` output and `BeforeValidator` `TypeError -> ValueError` requirement.
- Executed RED (`10 failed, 7 passed`) before editing `ledger.py` & `invoices.py`.
- Implemented Phases 1 & 2 and passed GREEN `pytest -v` (`17 passed, 1 warning in 0.92s`) and `ruff check .` (`All checks passed!`).

---

## Stage 4 — `eng-judge` (`5e759806-20d4-48c3-9cd1-8976b1c5477b`, `pro`, `EnableWriteTools: false`)

- Audited [`evidence/changes.diff`](./evidence/changes.diff) (542 lines), all 5 files under [`evidence/builder-snapshot/`](./evidence/builder-snapshot/), [`evidence/pytest-builder-run.txt`](./evidence/pytest-builder-run.txt), and [`evidence/ruff-builder-run.txt`](./evidence/ruff-builder-run.txt).
- Explicitly disclosed `Bash`, `semgrep`, `playwright`, and `codex review` unavailability.
- Verified all 3 acceptance criteria (`Decimal` math, optional `Idempotency-Key` + `RLock`, unchanged `app/main.py` / `pyproject.toml`, zero secrets/ops/GPL issues).
- Flagged 3 non-blocking observations (`1e5000` `jsonable_encoder` edge case, private `_to_decimal` cross-module import, ruff log command granularity).
- Ended with **`VERDICT: SHIP`**.
