# Registration & Permission Probe Evidence — `eng-scanner`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Canonical Source:** `canonical/agents/engineering/eng-scanner.json`
- **Invocation Conversation ID:** `d58937a1-6034-4dd4-bcc9-19b589861b8a`
- **Model Requested:** `flash_lite` (mapping to canonical `scanner` tier / `gemini-2.5-flash-lite`)
- **Registration Flags:** `EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`
- **Native Gemini CLI / Antigravity Auto-Discovery:** `BLOCKED` (not discovered natively from `.gemini/agents/eng-scanner.md`; registered via `define_subagent` only)

## Verbatim Probe Output
- **Identity & Instructions:** Confirmed `eng-scanner` (`ANTIGRAVITY_EMULATED`), strictly read-only, Script-Over-Chat, assigned `.agents/skills/qiq-ww-core/SKILL.md`.
- **Skill Read Proof:** Read `.agents/skills/qiq-ww-core/SKILL.md` lines 1–19; quoted line 7: `# QIQ AI & W&W Company Operating Standard`.
- **Observed Runtime Tools (6):** `search_web`, `read_file`, `schedule`, `generate_image`, `manage_task`, `send_message`.
- **Capability Check:**
  - File write/edit tools: **No** (`write_file`, `edit_file` absent).
  - Shell/command execution (`run_command`/`Bash`): **No** (omitted because Antigravity couples `run_command` with `EnableWriteTools`).
  - MCP tools: **No**.
  - Subagent spawning tools: **No**.

## Unenforceable / Missing Permissions in Antigravity
1. **Missing `Bash`, `Grep`, `Glob`:** Canonical `tools: ["Read", "Grep", "Glob", "Bash"]` cannot be represented without enabling `EnableWriteTools: true` (which would also grant `write_file`/`edit_file`). Thus `eng-scanner` cannot run Python/Node `Script-Over-Chat` scripts or directory/symbol searches in strict read-only mode.
2. **Built-in `generate_image` exposure:** `generate_image` remains present even with `EnableWriteTools: false`; refraining from image writes relies on instructions.
3. **Model enforcement:** `Model: "flash_lite"` was requested at invocation, but runtime does not expose a verifiable model-ID introspection field inside the subagent reply.
