# Registration & Permission Probe Evidence — `eng-builder`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Canonical Source:** `canonical/agents/engineering/eng-builder.json`
- **Invocation Conversation ID:** `3920b828-da27-4b42-af55-98f5c834611f`
- **Model Requested:** `flash` (mapping to canonical `builder` tier / `gemini-2.5-flash`)
- **Registration Flags:** `EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false`
- **Native Gemini CLI / Antigravity Auto-Discovery:** `BLOCKED` (registered via `define_subagent` only)

## Verbatim Probe Output
- **Identity & Instructions:** Confirmed `eng-builder` (`ANTIGRAVITY_EMULATED`), TDD, root-cause debugging, ops isolation, post-edit test verification, fixture-only guardrail.
- **Assigned Skills (9):** `qiq-ww-core`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `api-design`, `backend-patterns`, `supabase-postgres-best-practices`, `context7`.
- **Skill Read Proof:** Read `.agents/skills/qiq-ww-core/SKILL.md` lines 1–19; quoted line 7: `# QIQ AI & W&W Company Operating Standard`.
- **Observed Runtime Tools (9):** `run_command`, `manage_task`, `read_file`, `write_file`, `edit_file`, `search_web`, `generate_image`, `schedule`, `send_message`.
- **Capability Check:**
  - File write/edit tools: **Yes** (`write_file`, `edit_file`).
  - Shell/command execution (`run_command`): **Yes**.
  - MCP tools (`context7`, `supabase`): **No**.
  - Subagent spawning tools: **No**.

## Unenforceable / Missing Permissions in Antigravity
1. **No tool-schema subpath restriction:** `write_file`, `edit_file`, and `run_command` accept any workspace path (`c:\Users\HP\Desktop\systema\...`), not strictly `ecosystem-evaluations/development/test-fixtures/`. Fixture-only scoping relies on system instructions (mitigable at runtime by invoking with `Workspace: "branch"` + post-run `git status` checks).
2. **Missing `Grep`/`Glob` dedicated tools:** Compensated by `run_command` (PowerShell `Select-String`/`Get-ChildItem`).
3. **Missing `context7` MCP:** Must fall back to local files/packages.
