# Complete Ecosystem Baseline Testing Report (Phases 0–6)

- **Baseline Commit:** `53f2defc701f1650d0fbadebc3da53f1eb2691a4` (`main`)
- **Evaluation Mode:** `ANTIGRAVITY_EMULATED` for agent behavior; native verification for local scripts/configs (`main` untouched).

---

## Baseline Summary Across All Tested Layers (Pre-Refinement)

| Layer | Tested Scope | Mean / Counts | Baseline Status | Detailed Report |
|---|---|---|---|---|
| **Eng & Design Agents (`5`)** | `eng-scanner`, `eng-architect`, `eng-builder`, `eng-judge`, `eng-ui-designer` | `93.4 / 100` (`4` Excellent, `1` Needs improvement) | Complete (`ANTIGRAVITY_EMULATED`) | [`test-results/summary.md`](./summary.md) |
| **Eng Workflows (`4`)** | Pipeline 1 (`100`), Pipeline 2 (`92`), `/retro` dry-run (`98`), `init-project.ps1` (`93`) | `95.75 / 100` (`4` Excellent) | Complete | [`department-workflows/test-plan.md`](../department-workflows/test-plan.md) |
| **GTM & Ops Agents (`12`)** | Workflows `01`–`12` on synthetic fixtures + `gate-check.py` | `96.6 / 100` (`10` Excellent, `2` Good) | Complete (`ANTIGRAVITY_EMULATED`, dry-run) | [`gtm-agents/summary.md`](../gtm-agents/summary.md) |
| **Curated Skills (`62`)** | Structural audit + `quick_validate.py` + `ui-ux-pro-max` / `semgrep` / `with_server.py` / `ai-seo` / `cro` | `26` PASS, `7` PASS WITH ISSUES, `2` FAIL, `16` BLOCKED, `11` NOT TESTED | Complete | [`skills/evaluation-report.md`](../skills/evaluation-report.md) |
| **Slash Commands (`15`)** | `canonical/commands/*.json`, `.claude/commands/*.md`, `.gemini/commands/*.toml`, `.codex/` | `15/15` Claude & Gemini CLI compiled; `0/15` Codex; Antigravity native not discovered | Complete | [`test-results/phase-4-commands-report.md`](./phase-4-commands-report.md) |
| **MCPs & Integrations (`6`)** | Context7, Playwright, Sculta, Supabase, Google Workspace, n8n | `0/6` live connected (`6/6` **BLOCKED** locally) | Complete | [`integrations/phase-5-mcp-integration-report.md`](../integrations/phase-5-mcp-integration-report.md) |
| **Platform Compatibility** | Claude Code, Codex CLI, Gemini CLI, Antigravity (Native vs Emulated), Chat Packs | Sync PASS (`110` files); native CLIs **BLOCKED** locally; Antigravity native **BLOCKED** for agents/cmds | Complete | [`test-results/phase-6-cross-platform-report.md`](./phase-6-cross-platform-report.md) |

*(Note: All baseline evidence files and SHA-256 hashes recorded in [`phase-0-baseline.md`](./phase-0-baseline.md) remain completely unaltered.)*
