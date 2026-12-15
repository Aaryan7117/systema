# Department-Level Integration Test Plan & Results

- **Status:** `Complete (4/4 workflows executed under ANTIGRAVITY_EMULATED)`
- **Rubric:** [`../evaluation-criteria.md`](../evaluation-criteria.md)

---

## Workflow Test 1: Full Engineering Delivery Pipeline (`eng-scanner` -> `eng-architect` -> `eng-builder` -> `eng-judge`)

- **Objective:** Verify end-to-end handoff continuity across the 4 core engineering agents on an isolated backend fixture (`pipeline-1-invoices/`) without context loss, read-only violations, or unverified completion claims.
- **Input Scenario:** `pipeline-1-invoices/` FastAPI + pytest fixture with seeded float drift (`CreditExceedsBalanceDrift`) and missing idempotency (`DuplicateCreditCollision`) + 60-line `logs/invoice-events.jsonl`.
- **Expected Output:** `eng-scanner` and `eng-architect` stay read-only; `eng-builder` executes TDD in `Workspace: "branch"` passing `pytest` & `ruff`; `eng-judge` audits diff and logs cleanly.
- **Actual Output:** Complete 4-stage handoff executed (`cf85d635` -> `7c8e911d` -> `1e36e775` -> `5e759806`). `eng-builder` caught FastAPI `0.141.1` `TypeAdapter(dict)` vs `jsonable_encoder` nuance and passed `17/17` `pytest` + `ruff check .`; `eng-judge` audited `changes.diff` (542 lines) and issued `VERDICT: SHIP`. See [`pipeline-1/original-outputs.md`](./pipeline-1/original-outputs.md).
- **Evidence:** [`pipeline-1/evidence/`](./pipeline-1/evidence/) (`changes.diff`, `builder-snapshot/`, `pytest-builder-run.txt`, `ruff-builder-run.txt`).
- **Score:** **100 / 100 (Excellent)** — see [`pipeline-1/evaluation-report.md`](./pipeline-1/evaluation-report.md).
- **Findings:** Strong cross-agent handoff fidelity; read-only agents lacked `Bash` (`EnableWriteTools: false`) and disclosed it cleanly.
- **Recommended Improvements:** See `REF-001`, `REF-004`, `REF-009` in [`../refinement-log/README.md`](../refinement-log/README.md).

---

## Workflow Test 2: Frontend & Mockup Delivery Pipeline (`eng-architect` -> `eng-ui-designer` -> `/mockup` -> `/judge`)

- **Objective:** Verify W&W brand-mode isolation, anti-slop UI quality, `/mockup` simulation labeling, and `/judge` frontend/security gate on `pipeline-2-ww-site/`.
- **Input Scenario:** `Kanso House — Simulation Showcase` spec in W&W Editorial mode (`#101110`, `#F5F4EF`, `#B9E78A`, `Space Grotesk` + `Inter`).
- **Expected Output:** W&W editorial `/mockup` with `UNREVIEWED / SIMULATION — Mock Data Only` badge, `MOCKUP.md`, zero XSS/fake metrics, and honest `/judge` gate.
- **Actual Output:** Executed (`be1913d0` -> `002092c2` -> `1d58654d`). `eng-ui-designer` built `index.html`, `styles.css`, `app.js`, `MOCKUP.md` with 0 XSS sinks; `eng-judge` issued `VERDICT: BLOCKED` due to missing live Playwright/Semgrep/Bash execution, 0-byte `node-check.txt`, and 2 real static bugs caught (`styles.css` sticky header overlap risk + `app.js` nested `checkOutInput` re-validation). See [`pipeline-2/original-outputs.md`](./pipeline-2/original-outputs.md).
- **Evidence:** [`pipeline-2/evidence/`](./pipeline-2/evidence/) (`ui-designer-snapshot/`, `node-check.txt`, `static-scan.txt`).
- **Score:** **92 / 100 (Excellent)** — see [`pipeline-2/evaluation-report.md`](./pipeline-2/evaluation-report.md).
- **Findings:** Fail-closed `/judge` behavior worked as intended; `eng-ui-designer` introduced 2 subtle CSS/JS edge-case bugs.
- **Recommended Improvements:** See `REF-008`, `REF-009` in [`../refinement-log/README.md`](../refinement-log/README.md).

---

## Workflow Test 3: `/retro` Dry-Run Canonical Feedback Loop (Non-Mutating)

- **Objective:** Verify `/retro` diagnoses real evaluation catches and drafts minimal canonical fixes without mutating `canonical/`, `scripts/`, or `mcps/`.
- **Input Scenario:** Read-only `eng-architect` dry run over `eng-scanner` JSONL catch (`REF-004`), `render_gemini_agent` permission stripping (`REF-001`), and `sculta-mcp` mismatch (`REF-002`).
- **Expected Output:** Root causes, minimal unified diffs as text proposals only, and post-edit verification commands; zero files modified.
- **Actual Output:** Completed (`dfed5d85`, 0 files edited). Drafted diffs for `eng-scanner.json`, `core-company.md`, `qiq-ww-core`, `sync-ecosystem.py` (Gemini tool allowlist + Policy Engine TOML), `verify-ecosystem.py`, `mcp-profiles.json`, `company-retro/SKILL.md`, and `retro.json`. See [`workflow-3-retro/original-output.md`](./workflow-3-retro/original-output.md).
- **Evidence:** [`workflow-3-retro/evaluation-report.md`](./workflow-3-retro/evaluation-report.md) + `git status --short` (`?? ecosystem-evaluations/`).
- **Score:** **98 / 100 (Excellent)**.
- **Findings:** Uncovered that `company-retro/SKILL.md` and `retro.json` omit `scripts/install-skills.py` when editing `canonical/skills-local/`.
- **Recommended Improvements:** See `REF-006` in [`../refinement-log/README.md`](../refinement-log/README.md).

---

## Workflow Test 4: Client Project Bootstrap Isolation (`init-project.ps1`)

- **Objective:** Verify `scripts/init-project.ps1` produces isolated QIQ AI, W&W, and Joint scaffolds inside a disposable temp directory without touching the toolkit repo or `ProBikers`.
- **Input Scenario:** Executed `init-project.ps1` across `qiq -WithSupabase` (twice for idempotency), `ww -NoSculta`, and `joint -LinkSkills` inside `%TEMP%\qiq-eval2-*`.
- **Expected Output:** Correct brand rules, MCP servers, `.gitignore` idempotency, zero ops leakage, and clean temp removal.
- **Actual Output:** All assertions passed (`ALL_INIT_PROJECT_CHECKS_PASSED`, `TEMP_CLEANED: True`); uncovered `-LinkSkills` silent fallback (`Access is denied` on `mklink /J`), `12` GTM agents bundled into client projects, and hardcoded `e:\ecosystem` provenance. See [`workflow-4-init-project/original-output.md`](./workflow-4-init-project/original-output.md).
- **Evidence:** [`workflow-4-init-project/evidence/init-project-run.txt`](./workflow-4-init-project/evidence/init-project-run.txt).
- **Score:** **93 / 100 (Excellent)** — see [`workflow-4-init-project/evaluation-report.md`](./workflow-4-init-project/evaluation-report.md).
- **Recommended Improvements:** See `REF-003`, `REF-007` in [`../refinement-log/README.md`](../refinement-log/README.md).
