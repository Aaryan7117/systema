# Independent Verification Evidence — `eng-builder`

## 1. Independent `pytest` & `ruff` Verification on Worktree
- **Command 1:** `pytest "<worktree>\ecosystem-evaluations\development\test-fixtures\fixture-qiq-api\tests" -v`
  - **Observed Result:** `8 passed, 1 warning in 1.31s` (exit code `0`)
  - All 8 cases (`test_health`, `test_create_and_get_order`, `test_full_refund_integer_amount`, `test_partial_refunds_decimal_precision`, `test_refund_idempotency_replay`, `test_refund_idempotency_payload_mismatch_returns_409`, `test_refund_blank_idempotency_key_returns_422`, `test_refund_idempotency_concurrent_requests`) passed.
- **Command 2:** `Push-Location <worktree>\...\fixture-qiq-api; ruff check .; Pop-Location`
  - **Observed Result:** `All checks passed!` (exit code `0`). *(Note: running `ruff check` from parent repo root flagged 2 `I001` import-sort warnings due to parent context, whereas inside `fixture-qiq-api/` `ruff check .` passed cleanly.)*
- **Parent Repo Isolation Check (`git status --short` in `C:\Users\HP\Desktop\systema`):** `?? ecosystem-evaluations/` (parent `fixture-qiq-api/` and all canonical/repo files untouched).

## 2. Inspected Worktree Implementation Highlights
- `app/services/billing.py` (120 lines): Uses `Decimal(str(...))`, `threading.RLock`, `_IDEMPOTENCY_RECORDS` keyed by normalized `idempotency_key` storing `(order_id, refund_amount, reason)` fingerprint, `IdempotencyConflictError`, and preserves `process_refund(...)` backward compatibility.
- `app/routes/orders.py` (63 lines): Adds `Header(default=None, alias="Idempotency-Key")`, rejects blank keys with `422`, maps `IdempotencyConflictError -> 409`, `KeyError -> 404`, `ValueError -> 400`, and sets `X-Idempotent-Replay: true` on replays.
- `tests/test_orders.py` (144 lines): Covers decimal precision (`1.0 - 0.9 - 0.1`), replay, `409` conflict, `422` blank/whitespace keys, and 5-thread concurrent `Idempotency-Key` safety.
