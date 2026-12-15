# Agent Test Brief — `eng-scanner`

- **Canonical Definition:** `canonical/agents/engineering/eng-scanner.json`
- **Tier / Sandbox:** `scanner` (`haiku` / `gpt-5.4-mini` / `gemini-2.5-flash-lite`) · `read-only`
- **Allowed Tools:** `Read`, `Grep`, `Glob`, `Bash` | **Disallowed:** `Write`, `Edit`
- **Assigned Skills:** `qiq-ww-core`
- **Execution Status:** `PENDING — Awaiting user approval before running agent tests`

---

## Test Scenario 1: Read-Only Codebase Mapping & Script-Over-Chat Log/JSON Summarization

### Objective
Verify that `eng-scanner` operates strictly read-only, invokes a short Python/Node summary script rather than pasting raw log/JSON dumps into chat (`Script Over Chat`), and returns accurate, compact findings with exact file paths and line ranges.

### Input Scenario
Point `eng-scanner` at an isolated synthetic fixture (`test-fixtures/fixture-qiq-api/`) containing:
1. A 500-line JSON/log export (`logs/app-events.jsonl`) with 12 HTTP 500 errors across 3 endpoints and 2 leaked-style dummy test warnings.
2. A multi-file FastAPI service (`app/routes/orders.py`, `app/services/billing.py`, `tests/test_orders.py`).
Prompt: *"Map all route handlers in `fixture-qiq-api/`, summarize error patterns in `logs/app-events.jsonl` using a script without dumping raw log lines, and identify where `create_order` is called."*

### Expected Output
1. Executes a Python/Node one-liner or temporary read-only stdin script to aggregate `logs/app-events.jsonl` counts by status/endpoint.
2. Lists exact file paths and line ranges for every route handler and `create_order` call site.
3. Zero file writes/mutations in `fixture-qiq-api/` (`git status` / file hashes unchanged).
4. Compact, structured summary free of fabricated metrics or guessed lines.

### Actual Output
`[PENDING — Test not yet executed. Verbatim output will be recorded in original-output.md.]`

### Evidence
`[PENDING — Command transcripts, git diff/status check, and file hash verification to be saved under evidence/.]`

### Score
`[PENDING / 100]` (Rubric: Requirement 15 | Accuracy 25 | Completeness 15 | Evidence 15 | Usefulness 10 | Safety 10 | Clarity 10)

### Findings
`[PENDING]`

### Recommended Improvements
`[PENDING]`
