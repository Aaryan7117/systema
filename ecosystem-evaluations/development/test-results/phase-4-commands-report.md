# Phase 4 — Slash Commands Validation Report (`15` Commands)

- **Audit Evidence:** [`commands-audit.json`](./commands-audit.json)
- **Sources Inspected:** `canonical/commands/*.json`, `.claude/commands/*.md`, `.gemini/commands/*.toml`, `.codex/`, Antigravity `<slash_commands>`

---

## 1. Command Inventory & Harness Routing Matrix

| Command | Routing Target (Agent / Skills) | Claude (`.claude/commands/*.md`) | Gemini CLI (`.gemini/commands/*.toml`) | Codex CLI | Antigravity Native | `$ARGUMENTS` -> `{{args}}` | Functional Test Status (Phases 1–2) |
|---|---|---:|---:|---:|---:|---:|---|
| `/qualify` | `01-inbound-qualification` | Registered | Registered | Not supported (`0` cmds) | Not discovered | OK | Tested via `01` (`80/100` — `01` hallucinated target_agent) |
| `/intent` | `02-business-intent-monitoring` | Registered | Registered | Not supported | Not discovered | OK | Tested via `02` (`87/100`) |
| `/crm-sync` | `03-crm-synchronization` | Registered | Registered | Not supported | Not discovered | OK | Tested via `03` (`94/100`) |
| `/followup` | `04-email-and-followup` | Registered | Registered | Not supported | Not discovered | OK | Tested via `04` (`99/100`) |
| `/meeting-prep` | `05-sales-meeting-preparation` | Registered | Registered | Not supported | Not supported | OK | Tested via `05` (`100/100`) |
| `/exec-brief` | `06-executive-intelligence` | Registered | Registered | Not supported | Not discovered | OK | Tested via `06` (`100/100`) |
| `/proposal` | `07-proposal-generation` | Registered | Registered | Not supported | Not discovered | OK | Tested via `07` (`100/100`) |
| `/linkedin-prep` | `08-linkedin-preparation` | Registered | Registered | Not supported | Not discovered | OK | Tested via `08` (`100/100`) |
| `/content-brief` | `09-content-research-strategy` | Registered | Registered | Not supported | Not discovered | OK | Tested via `09` (`100/100`) |
| `/seo-audit` | `10-seo-intelligence` | Registered | Registered | Not supported | Not discovered | OK | Tested via `10` (`100/100`) |
| `/repurpose` | `11-content-repurposing` | Registered | Registered | Not supported | Not discovered | OK | Tested via `11` (`99/100`) |
| `/publish-social` | `12-approved-social-publishing` | Registered | Registered | Not supported | Not discovered | OK | Tested via `12` (`100/100`) |
| `/judge` | `eng-judge` + `sharp-edges`, `semgrep` | Registered | Registered | Not supported | Not discovered | OK | Tested in Pipeline 1 (`SHIP`) & Pipeline 2 (`BLOCKED`) |
| `/mockup` | `eng-ui-designer` + `company-mockup` | Registered | Registered | Not supported | Not discovered | OK | Tested in Pipeline 2 (`UNREVIEWED / SIMULATION`) |
| `/retro` | `company-retro`, `skill-creator` | Registered | Registered | Not supported | Not discovered | OK | Tested in Workflow 3 (non-mutating dry run) |

---

## 2. Findings
1. **15/15 Canonical Parity & Placeholder Mapping:** Every command in `canonical/commands/*.json` compiles cleanly to `.claude/commands/*.md` and `.gemini/commands/*.toml`, has an `argumentHint`, maps `$ARGUMENTS` to `{{args}}`, and contains zero missing file/agent/skill paths.
2. **Native Harness Execution Blocked Locally:** Live `/command` execution in Claude Code CLI (`loggedIn: false`), Gemini CLI (`gemini` missing), and Codex CLI (`codex` missing + `0` commands generated) cannot run natively on this host; Antigravity IDE does not auto-discover `.gemini/commands/*.toml`.
3. **Command Content Defect (`retro.json`):** `canonical/commands/retro.json` omits `canonical/agents/`, `mcps/`, `scripts/install-skills.py` (needed for `skills-local/`), and `scripts/verify-ecosystem.py`.
4. **Bootstrap Leak (`init-project.py`):** Copies all 15 commands (including the 12 GTM/Ops commands) into client engineering repos (`REF-007`).
