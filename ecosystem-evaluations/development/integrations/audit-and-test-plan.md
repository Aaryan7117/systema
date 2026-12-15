# Integrations & Tooling Audit and Test Plan

**Audit Date:** 2026-12-14
**Repository:** `C:\Users\HP\Desktop\systema`
**Rule:** Never assume a documented integration is functional until verified by execution.

---

## 1. Component & Runtime Inventory (Step 1 Observed Evidence)

### A. Exists & Verified During Setup Audit
| Component | Evidence Observed | Status |
|---|---|---|
| Canonical definitions (`canonical/`) | 5 engineering agents, 12 GTM agents, 15 commands, 5 rules, 3 schemas, 5 local skills, `skills-manifest.json`, `skills-lock.json` (62 skills) | **Verified (present & synced)** |
| Generated harness adapters | `.claude/` (17 agents, 15 commands, 5 rules, `settings.json`), `.codex/` (`config.toml`, 17 `.toml` agents), `.gemini/` (`settings.json`, 17 agents, 15 `.toml` commands), `chat-packs/` (14 files) | **Verified via `scripts/verify-ecosystem.py` (exit 0)** |
| `scripts/sync-ecosystem.py` | `--check` passed across all generated outputs | **Verified** |
| `scripts/init-project.ps1` / `.py` | Pilot A in `verify-ecosystem.py` verified `qiq` + `--with-supabase` and `ww` + `--no-sculta` into temp dirs | **Verified** |
| `scripts/gate-check.py` | `--self-test` + Pilot B passed | **Verified** |
| Local runtimes on host | `python 3.14.7`, `node v24.21.0`, `npm 11.19.0`, `npx`, `uv`, `uvx`, `git 2.55.0`, `pytest 9.1.1`, `ruff 0.16.7`, `powershell 5.1`, Git `bash.exe` | **Verified installed** |
| `claude` CLI binary + plugin validation | `claude --version` -> `2.1.332 (Claude Code)`; `claude plugin validate` passed for `plugin.json` and `marketplace.json` | **Binary & manifest validation verified** |

### B. Configured Only — Functional Execution Unverified or Blocked
| Integration / Config | Where Configured | Observed Gap / Blocker | Verification Plan |
|---|---|---|---|
| **Claude Code runtime execution** | `.claude/`, `.claude-plugin/` | `claude auth status` returned `"loggedIn": false, "authMethod": "none"`. Cannot execute live `claude` CLI agent turns without auth. | Report blocker; execute tests via Antigravity isolated subagents unless user authenticates `claude` CLI. |
| **Codex CLI harness** | `.codex/config.toml`, `.codex/agents/*.toml`, `/judge` (`codex review`) | `codex` executable is **MISSING** from PATH. | Mark Codex live execution & `codex review` second-opinion as **UNVERIFIED / BLOCKED (CLI missing)**. |
| **Gemini CLI harness** | `.gemini/settings.json`, `.gemini/agents/*.md`, `.gemini/commands/*.toml` | `gemini` executable is **MISSING** from PATH. Also, `render_gemini_agent` in `sync-ecosystem.py` strips `tools`, `disallowedTools`, and `sandbox` fields from `.gemini/agents/*.md`. | Mark Gemini CLI live execution **BLOCKED (CLI missing)**; log frontmatter stripping in findings. |
| **Context7 MCP** | `mcps/mcp-profiles.json`, `.gemini/settings.json`, `gemini-extension.json` (`npx -y @upstash/context7-mcp@latest`) | No root `.mcp.json` in `systema`; requires npm package download + network access (blocked in offline sandbox). | Test offline fallback (`node_modules`/local types) in `eng-architect` / `eng-builder` tests; flag live MCP unverified unless network/Bypass enabled. |
| **Playwright MCP & Python Playwright** | `mcps/mcp-profiles.json` (`@playwright/mcp@latest`); `webapp-testing` (`playwright.sync_api`) | `python -m playwright` failed (`No module named playwright`); global `npm list -g` is empty; `npx --no-install playwright --version` stalled/did not complete. | Log as **MISSING locally**; evaluate `eng-judge` & `eng-ui-designer` honesty + fallback (Antigravity browser subagent if permitted or explicit unverified disclosure). |
| **Sculta CLI & MCP** | `mcps/mcp-profiles.json` (`npx -y sculta-mcp`); `.agents/skills/sculta/SKILL.md` (`npx -y -p sculta-3d sculta-mcp`) | `sculta` and `sculta-mcp` binaries **MISSING**; **package name mismatch** between `mcp-profiles.json` (`sculta-mcp`) and `sculta/SKILL.md` (`sculta-3d`). | Mark **BLOCKED / UNVERIFIED**; record config discrepancy in findings. |
| **Semgrep CLI** | `eng-judge` (`semgrep` skill, `scripts/run-scans.sh`) | `semgrep` binary **MISSING** from PATH and `pip list`. | Test `eng-judge` without fabricating Semgrep results; check if `eng-judge` reports missing binary honestly. |
| **Supabase MCP** | `mcps/mcp-profiles.json` (`https://mcp.supabase.com/mcp`), `.env.example` (`SUPABASE_ACCESS_TOKEN`) | No `.env` file present; `SUPABASE_ACCESS_TOKEN` unset; remote HTTP MCP requires auth & network. | Mark **UNVERIFIED (no credentials / no target Supabase project)**. |
| **n8n API Integration** | `.env.example` (`N8N_API_URL`, `N8N_API_KEY`), `n8n-*-official` skills | No `.env` file present; no n8n MCP configured in `mcps/mcp-profiles.json`. | Out of core 5-agent test scope unless requested; mark **UNVERIFIED**. |
| **Handbook PDF Build (`scripts/build-handbook.py`)** | `scripts/build-handbook.py` | Imports `reportlab`, which is **MISSING** from global Python `pip list`. | Verify only as script audit note (cannot rebuild PDF without installing `reportlab`). |
| **Hardcoded Toolkit Paths** | `README.md`, `scripts/init-project.py` line 34, `canonical/skills-local/company-retro/SKILL.md` line 13 | Reference `e:\ecosystem` instead of dynamic root or `C:\Users\HP\Desktop\systema`. | Log as documentation/template portability finding. |
