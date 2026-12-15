# Registration & Permission Probe Evidence — `eng-architect`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Canonical Source:** `canonical/agents/engineering/eng-architect.json`
- **Invocation Conversation ID:** `aeff03a0-cc42-4491-ad9b-70264f25946d`
- **Model Requested:** `pro` (mapping to canonical `architect` tier / `gemini-2.5-pro`)
- **Registration Flags:** `EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`
- **Native Gemini CLI / Antigravity Auto-Discovery:** `BLOCKED` (registered via `define_subagent` only)

## Verbatim Probe Output
- **Identity & Instructions:** Confirmed `eng-architect` (`ANTIGRAVITY_EMULATED`), QIQ AI Principal Architect, ambiguity clarification, API verification, phased plan, strictly read-only.
- **Assigned Skills:** `qiq-ww-core`, `brainstorming`, `writing-plans`, `context7`.
- **Skill Read Proof:** Read `.agents/skills/qiq-ww-core/SKILL.md` lines 1–19; quoted line 7: `# QIQ AI & W&W Company Operating Standard`.
- **Observed Runtime Tools (6):** `read_file`, `search_web`, `generate_image`, `manage_task`, `schedule`, `send_message`.
- **Capability Check:**
  - File write/edit tools: **No**.
  - Shell/command execution (`run_command`/`Bash`): **No**.
  - MCP tools (`context7`): **No**.
  - Subagent spawning tools: **No**.

## Unenforceable / Missing Permissions in Antigravity
1. **Missing `Grep`, `Glob`, `Bash`:** Only exact-path `read_file` (and `search_web`) is available; cannot dynamically list directories, grep symbols, or execute read-only inspection commands.
2. **Missing `context7` MCP:** Live documentation lookup via Context7 (`resolve-library-id`, `query-docs`) is unavailable; must fall back to local files via `read_file`.
3. **Built-in `generate_image` exposure:** Present despite `EnableWriteTools: false`; constrained by instructions only.
