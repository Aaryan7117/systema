# Phase 3 — Complete Skill Inventory & Functional Test Report (`62` Skills)

- **Inventory Sync Status:** `62` directories in `.agents/skills/` = `62` in `canonical/skills-lock.json` = `62` in `gemini-extension.json`.
- **Structural & Validator Evidence:**
  - [`evidence/skills-audit.json`](./evidence/skills-audit.json)
  - [`evidence/quick-validate-all.txt`](./evidence/quick-validate-all.txt) (`skill-creator/scripts/quick_validate.py`: `60` OK, `2` FAIL)
  - [`evidence/ui-ux-pro-max-cli.txt`](./evidence/ui-ux-pro-max-cli.txt) & [`evidence/ui-ux-pro-max-pytest-cwd.txt`](./evidence/ui-ux-pro-max-pytest-cwd.txt)
  - [`evidence/semgrep-merge-pytest.txt`](./evidence/semgrep-merge-pytest.txt) (`30 passed, 2 failed`)
  - [`evidence/with-server-help.txt`](./evidence/with-server-help.txt)

---

## Classification Summary (All `62` Skills Accounted For)

| Status | Count | Meaning |
|---|---:|---|
| **PASS** | 26 | `quick_validate.py` passed + cleanly exercised in Phases 1–2 (and/or local scripts verified) with 0 structural defects |
| **PASS WITH ISSUES** | 7 | `quick_validate.py` passed + exercised/run, but structural, path, or test-harness issues observed |
| **FAIL** | 2 | Failed `skill-creator/scripts/quick_validate.py` frontmatter validation |
| **BLOCKED** | 16 | Missing local binaries (`semgrep`, `playwright`, `sculta`, `soffice`, PDF/DOCX/PPTX libs), offline MCPs, or missing n8n/Supabase credentials |
| **NOT TESTED** | 11 | `quick_validate.py` passed, readable on disk, not functionally invoked in Phases 1–2 |
| **Total** | **62** | |

---

## Detailed Skill Results

### 1. PASS (`26` Skills)
- **Engineering & Design (`15`):** `qiq-ww-core`, `brainstorming`, `writing-plans`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `api-design`, `backend-patterns`, `company-judge`, `differential-review`, `sharp-edges`, `company-mockup`, `frontend-design`, `web-design-guidelines`.
- **GTM & Marketing (`11`):** `sales-enablement`, `analytics`, `revops`, `copywriting`, `copy-editing`, `cold-email`, `content-strategy`, `seo-audit`, `ai-seo` (`node --check check-ai-crawlers.mjs` exit `0`), `schema`, `social`.

### 2. PASS WITH ISSUES (`7` Skills)
1. **`ui-ux-pro-max`:** `search.py` & `validate_data.py` (`OK: validated 12 domain files, 23 stack files, and ui-reasoning.csv`) PASS, but `pytest` (`scripts/tests/`) fails collection (`5 errors`, `StopIteration`) because `REPO = next(...)` expects the upstream full-repo root rather than `.agents/skills/`.
2. **`company-retro`:** Dry-run workflow PASS, but `SKILL.md` hardcodes `e:\ecosystem\canonical\` and omits `scripts/install-skills.py` (needed when editing `canonical/skills-local/`) and `scripts/verify-ecosystem.py`.
3. **`cro`:** `screen-counts.mjs` syntax OK (`rc=0`), exercised in SEO/CRO specs, but `SKILL.md` references missing `references/inbound-routing.md`.
4. **`composition-patterns`:** `quick_validate.py` PASS, but `SKILL.md` `name: vercel-composition-patterns` mismatches directory name and `eng-ui-designer.json` reference (`composition-patterns`).
5. **`react-best-practices`:** `quick_validate.py` PASS, but `SKILL.md` `name: vercel-react-best-practices` mismatches directory name and `eng-ui-designer.json` reference (`react-best-practices`).
6. **`modern-web-guidance`:** CSS/HTML guidance applied in UI tasks, but live `npx modern-web-guidance@latest` CLI hung offline in sandbox.
7. **`skill-creator`:** `quick_validate.py` executed successfully across all 62 skills; `run_eval.py` / `run_loop.py` require external LLM/CLI environment.

### 3. FAIL (`2` Skills)
1. **`claude-api`:** `quick_validate.py` failed (`rc=1`): `Description is too long (1068 characters). Maximum is 1024 characters.` Also unassigned to any canonical agent.
2. **`property-based-testing`:** `quick_validate.py` failed (`rc=1`): `Unexpected key(s) in SKILL.md frontmatter: effort.` Also `hypothesis` is missing locally and the skill is unassigned in `eng-builder.json` / `eng-judge.json` despite `dev-workflow.md` §2 requiring it for money logic.

### 4. BLOCKED (`16` Skills)
1. **`context7`:** Context7 MCP unconfigured at root / offline sandbox (offline fallback to local package inspection PASS in `eng-builder`).
2. **`semgrep`:** `merge_sarif.py` unit tests passed (`30 passed`), **2 contract tests failed** (`AssertionError: semgrep is not installed`); `semgrep` binary missing and `scripts/run-scans.sh` is bash-only.
3. **`webapp-testing`:** `with_server.py --help` PASS, Python `playwright` module missing (`ModuleNotFoundError`).
4. **`sculta`:** `sculta` / `sculta-mcp` missing; `mcps/mcp-profiles.json` (`sculta-mcp`) conflicts with `SKILL.md` (`sculta-3d`); `examples/goal-planner/README.md` is an external GitHub URL.
5. **`supabase`:** `SUPABASE_ACCESS_TOKEN` unset; remote `https://mcp.supabase.com/mcp` offline/unauthenticated.
6–9. **`docx`, `pdf`, `pptx`, `xlsx`:** Document conversion/validation scripts blocked by missing `python-docx`, `python-pptx`, `pypdf`, `pdf2image`, `PIL`, and LibreOffice `soffice` (`openpyxl` and `defusedxml` are installed).
10–16. **All `7` n8n skills** (`n8n-ai-nodes-official`, `n8n-credentials-and-security-official`, `n8n-error-handling-official`, `n8n-expressions-official`, `n8n-node-configuration-official`, `n8n-workflow-lifecycle-official`, `using-n8n-skills-official`): blocked from live workflow execution (`N8N_API_URL` and `N8N_API_KEY` unset; no n8n MCP in `mcp-profiles.json`). Additionally, `3` contain missing or cross-skill reference paths (`n8n-ai-nodes-official`: `AGENT_TOOL_BINARY.md`, `COMMS_NODES.md`; `n8n-workflow-lifecycle-official`: `NAMING_AND_DISCOVERY.md` vs `NAMING_CONVENTIONS.md`; `using-n8n-skills-official`: 7 sibling `references/*.md` paths).

### 5. NOT TESTED Functionally (`11` Skills — `quick_validate.py` PASS)
`brand-guidelines`, `finishing-a-development-branch`, `mcp-builder`, `receiving-code-review`, `requesting-code-review`, `spec-to-code-compliance`, `subagent-driven-development`, `supabase-postgres-best-practices`, `theme-factory`, `using-git-worktrees`, `using-superpowers`.

*(Note: `24` skills total are not listed in any canonical agent's `"skills"` array in `canonical/agents/**/*.json`, relying solely on main-context progressive disclosure.)*
