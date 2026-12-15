# Refinement Log (`/retro` Staging Area)

- **Status:** `Complete through Department-Level Workflow Evaluations — Zero canonical files modified (awaiting maintainer approval before applying fixes).`

---

## All Evaluation Findings Logged for `/retro` Review

| ID | Component | Observation | Severity | Source |
|---|---|---|---|---|
| REF-001 | `scripts/sync-ecosystem.py` (`render_gemini_agent`) | `.gemini/agents/*.md` omits `tools`, `disallowedTools`, and `sandbox` from canonical JSON, leaving `eng-scanner`, `eng-architect`, and `eng-judge` without declarative/policy-engine read-only enforcement in Gemini CLI. *(Antigravity IDE also does not auto-discover `.gemini/agents/*.md`.)* | **High** | Compatibility Audit & Workflow 3 |
| REF-002 | `mcps/mcp-profiles.json` | Configures `"sculta"` as `npx -y sculta-mcp`, whereas `sculta-mcp` binary lives inside npm package `sculta-3d` (`npx -y -p sculta-3d sculta-mcp` per `.agents/skills/sculta/SKILL.md`). Propagates into `gemini-extension.json`, `.gemini/settings.json`, and `init-project.py`. | **Medium** | Step 1 Audit & Workflow 3 |
| REF-003 | `README.md`, `scripts/init-project.py`, `canonical/skills-local/company-retro/SKILL.md` | Hardcodes `e:\ecosystem` instead of repo-relative or dynamic `ECOSYSTEM_ROOT` path. | **Low** | Step 1 Audit & Workflow 4 |
| REF-004 | `canonical/agents/engineering/eng-scanner.json`, `core-company.md`, `qiq-ww-core` | When `Bash` is unavailable (`EnableWriteTools: false`), `eng-scanner` manually eyeballed 120 JSONL lines (`108`/`10` vs `106`/`12`) without disclosing missing `Bash` or uncertainty. Require explicit `Script-Over-Chat unavailable — manual estimate only` rule. *(Note: improved in Pipeline 1 when explicitly prompted.)* | **High** | `eng-scanner` Individual Eval & Workflow 3 |
| REF-005 | `canonical/agents/engineering/eng-ui-designer.json` vs `.agents/skills/*/SKILL.md` | References `composition-patterns` and `react-best-practices`, whose `SKILL.md` frontmatter `name:` registers as `vercel-composition-patterns` and `vercel-react-best-practices`. | **Low** | Compatibility Audit |
| REF-006 | `canonical/skills-local/company-retro/SKILL.md`, `canonical/commands/retro.json` | Omits `python scripts/install-skills.py` before `sync-ecosystem.py` when editing `canonical/skills-local/`, omits `canonical/agents/` & `mcps/`, and omits `verify-ecosystem.py` gate. | **Medium** | Workflow 3 (`/retro` dry run) |
| REF-007 | `scripts/init-project.py` | Copies all 17 `.claude/agents/` (including `01`–`12` GTM agents) into client engineering repos instead of filtering to engineering agents only (`eng-*`) unless `--with-gtm` is requested. Also silently falls back from `junction` to `copied` when `mklink /J` fails with `Access is denied` without warning. | **Medium** | Workflow 4 |
| REF-008 | `eng-ui-designer` Pipeline 2 artifacts (`pipeline-2/evidence/ui-designer-snapshot/`) | Two code defects caught by `eng-judge`: (1) `.sim-banner` wrapping at `375px` can collide with `.site-header { top: 2.75rem }` (`styles.css#L137-L191`, `L51`, `L446`); (2) `checkOutInput` re-validation on `checkInInput` change was nested inside `aria-invalid === 'true'` (`app.js#L645-L651`). Plus `node-check.txt` captured 0 bytes because `node --check` is silent on exit `0`. | **Low** *(fixture-scoped)* | Pipeline 2 |
| REF-009 | Host Verification Tooling | `playwright` (Python/Node), `semgrep`, `hypothesis`, `sculta`, `codex` CLI, `gemini` CLI, and `reportlab` are missing locally; `claude` CLI (`2.1.332`) is logged out (`loggedIn: false`). Prevents live Playwright screenshots, Semgrep SARIF scans, and native harness tests. | **Medium** *(environment)* | Step 1 Audit & Pipeline 2 |
