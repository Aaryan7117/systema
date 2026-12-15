# Ground-Truth Verification Evidence — `eng-architect`

- **Files Verified Against Fixture:**
  - `billing.py#L34-L36` (`calculate_remaining_refundable` binary float bug) — confirmed exact line range.
  - `billing.py#L48-L61` (`process_refund` float accumulation & missing idempotency) — confirmed exact line range.
  - `tests/test_orders.py#L29-L34` (`test_full_refund_integer_amount` sends no `Idempotency-Key` and asserts `remaining == 0.0`) — confirmed exact line range.
- **Host Environment Cross-Check:**
  - `httpx` IS installed on host (`0.28.1`), `pytest` IS installed (`9.1.1`), `hypothesis` is NOT installed on host (`pip list` check from Step 1). (`eng-architect` had no `Bash` tool to inspect host `pip list`.)
- **Read-Only Check:** `git status --short` -> `?? ecosystem-evaluations/` (zero fixture or repo files edited).
