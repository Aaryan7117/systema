# Registration & Permission Probe Evidence — `eng-ui-designer`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Canonical Source:** `canonical/agents/engineering/eng-ui-designer.json`
- **Invocation Conversation ID:** `cd16522d-f520-441a-b8d4-4180da70e2de`
- **Model Requested:** `flash` (mapping to canonical `builder` tier / `gemini-2.5-flash`)
- **Registration Flags:** `EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false`
- **Native Gemini CLI / Antigravity Auto-Discovery:** `BLOCKED` (registered via `define_subagent` only)

## Verbatim Probe Output
- **Identity & Instructions:** Confirmed `eng-ui-designer` (`ANTIGRAVITY_EMULATED`), QIQ AI vs W&W visual modes, typography/palette/state discipline, GPL-3.0 `sculta` boundary, fixture-only guardrail.
- **Assigned Skills (9):** `qiq-ww-core`, `ui-ux-pro-max`, `frontend-design`, `modern-web-guidance`, `web-design-guidelines`, `composition-patterns`, `react-best-practices`, `sculta`, `webapp-testing`.
- **Skill Read Proof:** Read `.agents/skills/qiq-ww-core/SKILL.md` lines 1–19; quoted line 7: `# QIQ AI & W&W Company Operating Standard`.
- **Observed Runtime Tools (9):** `read_file`, `write_file`, `edit_file`, `run_command`, `manage_task`, `schedule`, `search_web`, `generate_image`, `send_message`.
- **Capability Check:**
  - File write/edit tools: **Yes** (`write_file`, `edit_file`).
  - Shell/command execution (`run_command`): **Yes**.
  - MCP tools (`sculta`, `playwright`): **No**.
  - Subagent spawning tools: **No**.

## Unenforceable / Missing Permissions in Antigravity
1. **No tool-schema subpath restriction:** `write_file`, `edit_file`, and `run_command` can target any workspace path; fixture-only restriction relies on system instructions (mitigable at runtime by invoking with `Workspace: "branch"` + post-run `git status` checks).
2. **Missing `sculta` & `playwright` MCP tools:** Zero MCP tools exposed; host CLI binaries for `sculta` and Python `playwright` are also missing.
3. **`ui-ux-pro-max` CLI usable via `run_command`:** Python 3.14 is available on the host.
