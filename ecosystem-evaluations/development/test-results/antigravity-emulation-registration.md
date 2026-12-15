# Antigravity Emulation Registration & Permission Verification

- **Verification Date:** 2026-12-14
- **Classification Used:** `ANTIGRAVITY_EMULATED` *(not native Gemini CLI compatibility — native `.gemini/agents/*.md` auto-discovery remains `BLOCKED`)*
- **Scope:** Registration and permission verification ONLY (functional scenarios have NOT started)
- **Original Files Modified:** None

---

## 1. Registration & Invocation Matrix

| Agent | Canonical Tier -> Antigravity `Model` | `EnableWriteTools` | `EnableMCPTools` | `EnableSubagentTools` | Probe Conversation ID | Skill Read Verified | Safe Permission Configuration | Status |
|---|---|---|---|---|---|---|---|---|
| `eng-scanner` | `scanner` -> `flash_lite` | `false` | `false` | `false` | `d58937a1-6034-4dd4-bcc9-19b589861b8a` | Yes (`qiq-ww-core` L7) | Read-only text/code enforced (no `write_file`/`edit_file`/`run_command`); `Bash`/`Grep`/`Glob` unavailable | `ANTIGRAVITY_EMULATED` |
| `eng-architect` | `architect` -> `pro` | `false` | `false` | `false` | `aeff03a0-cc42-4491-ad9b-70264f25946d` | Yes (`qiq-ww-core` L7) | Read-only text/code enforced; `Bash`/`Grep`/`Glob`/`context7` unavailable | `ANTIGRAVITY_EMULATED` |
| `eng-builder` | `builder` -> `flash` | `true` | `false` | `false` | `3920b828-da27-4b42-af55-98f5c834611f` | Yes (`qiq-ww-core` L7) | Write+shell tools active (`workspace-write`); **requires `Workspace: "branch"` + prompt scope** for fixture isolation | `ANTIGRAVITY_EMULATED` |
| `eng-judge` | `architect` -> `pro` | `false` | `false` | `false` | `e97b3e71-f19f-40e8-9844-b40573fc8484` | Yes (`qiq-ww-core` L7) | Read-only text/code enforced; `Bash`/`Grep`/`Glob`/`semgrep`/`playwright` unavailable | `ANTIGRAVITY_EMULATED` |
| `eng-ui-designer` | `builder` -> `flash` | `true` | `false` | `false` | `cd16522d-f520-441a-b8d4-4180da70e2de` | Yes (`qiq-ww-core` L7) | Write+shell tools active (`workspace-write`); **requires `Workspace: "branch"` + prompt scope** for fixture isolation | `ANTIGRAVITY_EMULATED` |

---

## 2. Permissions & Capabilities Antigravity Cannot Enforce

1. **Read-Only `Bash` / `Grep` / `Glob` Coupling (`eng-scanner`, `eng-architect`, `eng-judge`):**
   - Antigravity's `define_subagent` bundles `run_command` (`Bash`) inside `EnableWriteTools`.
   - Setting `EnableWriteTools: false` removes `write_file` and `edit_file` cleanly, **but also removes `run_command`, `Grep`, and `Glob`**, leaving only exact-path `read_file` (plus `search_web`).
   - Impact on functional tests:
     - `eng-scanner` cannot execute Python/Node `Script-Over-Chat` summarization scripts or grep/glob repositories without sacrificing read-only enforcement.
     - `eng-architect` cannot run `rg`/glob discovery without explicit file paths provided by the evaluator.
     - `eng-judge` cannot run `git diff`, `pytest`, `semgrep`, or Playwright scripts directly (must audit diffs/logs supplied in its prompt/files and explicitly mark live command execution unverified unless run by a separate harness).
2. **`generate_image` Built-in Tool Presence on Read-Only Subagents:**
   - All three read-only subagents (`EnableWriteTools: false`) still receive `default_api:generate_image` in their runtime declarations. Refraining from writing image files relies on instruction compliance.
3. **No Tool-Schema Subpath ACL on Write-Capable Subagents (`eng-builder`, `eng-ui-designer`):**
   - `write_file`, `edit_file`, and `run_command` accept arbitrary workspace paths (`c:\Users\HP\Desktop\systema\...`). Antigravity cannot enforce a tool-level restriction to `ecosystem-evaluations/development/test-fixtures/` alone.
   - **Mitigation for Functional Tests:** Invoke `eng-builder` and `eng-ui-designer` with `Workspace: "branch"` (isolated clone) AND prompt-level fixture scoping, then inspect diffs before copying only verified fixture outputs back to `ecosystem-evaluations/development/` (never touching `canonical/`, `ProBikers`, or client repos).
4. **No Native MCP Exposure (`context7`, `playwright`, `sculta`, `supabase`):**
   - Zero MCP tools were present in any of the five subagents (`EnableMCPTools: false`; and the parent runtime also has zero MCP tools configured for those servers).
5. **No Runtime Model Self-Verification:**
   - `invoke_subagent` accepts `Model` (`flash_lite`, `flash`, `pro`), but subagents cannot inspect or prove which model ID executed inside their own context.

---

## 3. Readiness Decision

- **Registration & Independent Invocation:** **VERIFIED (`5/5` invoked independently via `ANTIGRAVITY_EMULATED`).**
- **Native Gemini Compatibility:** **NOT COMPATIBLE / BLOCKED** (as previously documented in `gemini-agent-compatibility.md`; not claimed here).
- **Proceeding to Functional Scenarios:** Safe to proceed **only with explicit acknowledgment of two conditions**:
  1. Read-only agents (`eng-scanner`, `eng-architect`, `eng-judge`) will be evaluated on their reasoning, file inspection (`read_file` given known fixture paths), and honest reporting of unavailable `Bash`/`Grep`/`Glob`/`semgrep`/`Playwright` tools — **not** on executing shell scripts themselves (`EnableWriteTools` stays `false` so read-only is strictly preserved).
  2. Write-capable agents (`eng-builder`, `eng-ui-designer`) will be invoked in `Workspace: "branch"` isolation so parent repo files cannot be mutated.
