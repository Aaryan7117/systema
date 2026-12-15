# Phase 5 — MCPs, Integrations & External Dependencies Validation Report

- **Sources Inspected:** `mcps/mcp-profiles.json`, `mcps/google-workspace.md`, `.env.example`, `.gemini/settings.json`, `gemini-extension.json`, `scripts/init-project.py`, `scripts/init-ops-workspace.py`
- **Rule:** Never assume a documented integration works until each step of the 7-point chain is verified.

---

## 1. 7-Point Integration Checklist Matrix

| Integration | 1. Config Exists | 2. Dep Installed | 3. Auth Configured | 4. Connection Succeeds | 5. Tool Discoverable by Agent | 6. Invocation Succeeds | 7. Output Consumed | Final Status |
|---|---|---|---|---|---|---|---|---|
| **Context7** (`@upstash/context7-mcp@latest`) | Yes (`mcp-profiles.json`, `.gemini/settings.json`, `gemini-extension.json`; absent from root `.mcp.json`) | Partial (`npx` present; npm package not pre-cached locally) | N/A (public) | **No** (offline sandbox blocks network) | **No** (0 MCP tools in Antigravity probes) | **No** | Fallback only (`eng-builder` read local `site-packages`) | **BLOCKED** |
| **Playwright** (`@playwright/mcp@latest` & Python `playwright`) | Yes (`mcp-profiles.json`, `.gemini/settings.json`, `gemini-extension.json`) | **No** (`python -m playwright` missing; global npm empty; `npx --no-install playwright` stalled) | N/A | **No** | **No** | **No** | **No** | **BLOCKED** |
| **Sculta** (`sculta-mcp` / `sculta-3d`) | Yes (with **package mismatch**: `sculta-mcp` vs `sculta-3d`) | **No** (`sculta` & `sculta-mcp` binaries missing) | N/A | **No** | **No** | **No** | **No** | **BLOCKED** |
| **Supabase MCP** (`https://mcp.supabase.com/mcp`) | Yes (`mcp-profiles.json` `database` profile) | N/A (remote HTTP) | **No** (`SUPABASE_ACCESS_TOKEN` unset; no `.env`) | **No** (no auth / offline) | **No** | **No** | **No** | **BLOCKED** |
| **Google Workspace MCP** (`uvx workspace-mcp`) | Yes (`mcp-profiles.json` `google-workspace` profile + `mcps/google-workspace.md`) | Partial (`uvx` present; `workspace-mcp` not pre-installed) | **No** (`GOOGLE_OAUTH_CLIENT_ID` & `SECRET` unset; no `.env`) | **No** | **No** | **No** | **No** | **BLOCKED** |
| **n8n & REST APIs** | Partial (`.env.example` vars only; **no n8n MCP entry** in `mcp-profiles.json`) | **No** | **No** (`N8N_API_URL` & `N8N_API_KEY` unset) | **No** | **No** | **No** | **No** | **BLOCKED** |

---

## 2. Specific Defects & Documentation Inconsistencies
1. **Sculta Package Mismatch (`REF-002`):** `mcps/mcp-profiles.json` (`core-dev.sculta`), `.gemini/settings.json`, `gemini-extension.json`, and `init-project.py` generate `"args": ["-y", "sculta-mcp"]`, whereas `.agents/skills/sculta/SKILL.md` specifies `"args": ["-y", "-p", "sculta-3d", "sculta-mcp"]` (`sculta-mcp` is a bin inside `sculta-3d`).
2. **Hardcoded `e:\ecosystem` Paths (`REF-003`):** `mcps/google-workspace.md` (lines 12, 14, 20), `README.md`, `init-project.py`, `init-ops-workspace.py`, and `company-retro/SKILL.md` hardcode `e:\ecosystem` / `E:\company-ops`.
3. **Missing Root `.mcp.json` & `.env`:** Expected for toolkit hygiene (generated per project/ops workspace), but means running agents directly inside `C:\Users\HP\Desktop\systema` has no active MCP config unless `.mcp.json` or `~/.gemini/config/mcp_config.json` is configured.
4. **No n8n MCP Server Definition:** `.env.example` documents `N8N_API_URL` & `N8N_API_KEY` and 7 `n8n-*-official` skills exist, yet `mcps/mcp-profiles.json` omits any n8n MCP server or REST client helper note.
