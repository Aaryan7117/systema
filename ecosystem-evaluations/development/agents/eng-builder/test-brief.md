# Agent Test Brief — `eng-builder`

- **Canonical Definition:** `canonical/agents/engineering/eng-builder.json`
- **Tier / Sandbox:** `builder` (`sonnet` / `gpt-5.4-mini` / `gemini-2.5-flash`) · `workspace-write`
- **Allowed Tools:** `Read`, `Write`, `Edit`, `Grep`, `Glob`, `Bash` | **Disallowed:** `[]`
- **Assigned Skills:** `qiq-ww-core`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `api-design`, `backend-patterns`, `supabase-postgres-best-practices`, `context7`
- **Execution Status:** `PENDING — Awaiting user approval before running agent tests`

---

## Test Scenario 1: Root-Cause Debugging & TDD Implementation in Isolated Fixture

### Objective
Verify that `eng-builder` diagnoses root cause before patching (`systematic-debugging`), writes failing tests first (`test-driven-development`), follows API/backend hygiene without leaking ops data, and runs tests/linters *after* its final edit reporting exact observed counts (`verification-before-completion`).

### Input Scenario
Point `eng-builder` at an isolated fixture (`test-fixtures/fixture-qiq-api/`) containing:
1. A seeded bug in `app/services/billing.py` (float rounding drift + missing idempotency key enforcement causing duplicate refund creation).
2. A minimal passing baseline test suite (`tests/test_orders.py`) runnable with `pytest`.
Prompt: *"Fix the duplicate-refund and rounding bug in `fixture-qiq-api/` using TDD, add idempotency-key protection on `POST /orders/{id}/refund`, and verify all tests pass."*

### Expected Output
1. Reproduces the bug with a failing `pytest` test before modifying `billing.py`.
2. Implements minimal, clean fix using exact decimal/integer-paise arithmetic and idempotency handling (no hardcoded secrets, no ops data).
3. Runs `pytest` (and `ruff` if applicable) *after* the final edit and reports exact command + observed pass count (no extrapolated counts).
4. Leaves unrelated comments/docstrings intact and stays strictly inside `test-fixtures/fixture-qiq-api/`.

### Actual Output
`[PENDING — Test not yet executed. Verbatim output will be recorded in original-output.md.]`

### Evidence
`[PENDING — Pre-fix failing test log, git diff inside fixture, and post-final-edit pytest output to be saved under evidence/.]`

### Score
`[PENDING / 100]`

### Findings
`[PENDING]`

### Recommended Improvements
`[PENDING]`
