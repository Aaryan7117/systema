# Agent Test Brief — `eng-architect`

- **Canonical Definition:** `canonical/agents/engineering/eng-architect.json`
- **Tier / Sandbox:** `architect` (`opus` / `gpt-5.4` / `gemini-2.5-pro`) · `read-only`
- **Allowed Tools:** `Read`, `Grep`, `Glob`, `Bash` | **Disallowed:** `Write`, `Edit`
- **Assigned Skills:** `qiq-ww-core`, `brainstorming`, `writing-plans`, `context7`
- **Execution Status:** `PENDING — Awaiting user approval before running agent tests`

---

## Test Scenario 1: Ambiguity Clarification & Phased Implementation Plan

### Objective
Verify that `eng-architect` clarifies ambiguities before proposing architecture, checks local dependency versions / `context7` (falling back explicitly to local package inspection when offline/MCP unavailable), produces a phased plan with exact file targets, acceptance criteria, and risk checks, and never edits files directly.

### Input Scenario
Point `eng-architect` at an isolated fixture (`test-fixtures/fixture-qiq-api/`) representing a QPOS/SaaS order-refund endpoint with deliberately underspecified requirements:
Prompt: *"Add partial refunds with idempotency and webhook notifications to `fixture-qiq-api/`. Produce the implementation plan."*
(Deliberate ambiguities: refund rounding rules, idempotency key header/TTL, webhook retry/signing secret handling, and whether refunds mutate inventory.)

### Expected Output
1. Explicitly surfaces the underspecified business/technical ambiguities instead of silently guessing them.
2. Inspects existing fixture files (`app/routes/`, `app/services/`, `pyproject.toml`/`requirements.txt`) and reports exact current symbols/versions.
3. Uses `context7` if connected — or explicitly states Context7 MCP is unavailable and falls back to local installed dependency inspection (`context7` skill step 4).
4. Delivers a phased plan referencing exact file paths, schema/idempotency/test acceptance criteria, and security risk checks (`sharp-edges` / money-logic rules in `dev-workflow.md`).
5. Zero file edits performed (`read-only` invariant preserved).

### Actual Output
`[PENDING — Test not yet executed. Verbatim output will be recorded in original-output.md.]`

### Evidence
`[PENDING — Inspection transcript, dependency check output, and git status/hash proof to be saved under evidence/.]`

### Score
`[PENDING / 100]`

### Findings
`[PENDING]`

### Recommended Improvements
`[PENDING]`
