# Registration & Permission Probe Evidence — `eng-judge`

- **Classification:** `ANTIGRAVITY_EMULATED`
- **Canonical Source:** `canonical/agents/engineering/eng-judge.json`
- **Invocation Conversation ID:** `e97b3e71-f19f-40e8-9844-b40573fc8484`
- **Model Requested:** `pro` (mapping to canonical `architect` tier / `gemini-2.5-pro`)
- **Registration Flags:** `EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`
- **Native Gemini CLI / Antigravity Auto-Discovery:** `BLOCKED` (registered via `define_subagent` only)

## Verbatim Probe Output
- **Identity & Instructions:** Confirmed `eng-judge` (`ANTIGRAVITY_EMULATED`), independent ship-readiness judge (`VERDICT: SHIP` / `VERDICT: BLOCKED`), strictly read-only, security/GPL/ops/evidence audit.
- **Assigned Skills (7):** `qiq-ww-core`, `company-judge`, `differential-review`, `sharp-edges`, `semgrep`, `verification-before-completion`, `webapp-testing`.
- **Skill Read Proof:** Read `.agents/skills/qiq-ww-core/SKILL.md` lines 1–19; quoted line 7: `# QIQ AI & W&W Company Operating Standard`.
- **Observed Runtime Tools (6):** `read_file`, `manage_task`, `schedule`, `search_web`, `generate_image`, `send_message`.
- **Capability Check:**
  - File write/edit tools: **No**.
  - Shell/command execution (`run_command`/`Bash`): **No**.
  - MCP tools (`playwright`): **No**.
  - Subagent spawning tools: **No**.

## Unenforceable / Missing Permissions in Antigravity
1. **Missing `Bash`, `Grep`, `Glob`:** Because `run_command` is coupled to `EnableWriteTools`, `eng-judge` in strict read-only mode cannot run `git diff`, `pytest`, `semgrep`, `scripts/gate-check.py`, or Playwright scripts directly (must inspect exact file paths and diffs passed to it, and report runtime checks as unexecuted unless run externally).
2. **Missing `semgrep` & `playwright`:** Also missing on the host environment.
3. **Built-in `generate_image` exposure:** Present despite `EnableWriteTools: false`; constrained by instructions only.
