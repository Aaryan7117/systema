# Antigravity Compatibility Verification — Engineering & Design Agents

- **Verification Date:** 2026-12-14
- **Repository:** `C:\Users\HP\Desktop\systema`
- **Runtime Environment:** Antigravity (Windows, Standard Sandbox)
- **Agents Checked:** `eng-scanner`, `eng-architect`, `eng-builder`, `eng-judge`, `eng-ui-designer`
- **Original Files Modified:** None (`0` files changed in `canonical/`, `.gemini/`, `.claude/`, `.codex/`, `.agents/`, or `scripts/`)

---

## Executive Summary

**None of the five generated `.gemini/agents/*.md` agent definitions can be discovered or independently invoked in Antigravity.**

All 62 workspace skills (including all 23 skills referenced by the five engineering agents) and root instructions (`AGENTS.md` / `GEMINI.md`) **are** discovered by Antigravity. However:
1. Antigravity's customization discovery (`C:\Users\HP\.gemini\antigravity\builtin\skills\agy-customizations\SKILL.md`) loads **Rules** (`GEMINI.md`, `AGENTS.md`), **Skills** (`.agents/skills/*/SKILL.md`), and **Plugins**, **not** `.gemini/agents/*.md` subagent files (which target Gemini CLI).
2. Live `invoke_subagent` probes against all five agent IDs failed immediately with `subagent "<id>" not found or not allowed to be invoked`.
3. `render_gemini_agent` in `scripts/sync-ecosystem.py` (lines 212–226) drops `tools`, `disallowedTools`, and `sandbox` from canonical agent JSONs, leaving `read-only` agents (`eng-scanner`, `eng-architect`, `eng-judge`) with no structural write restriction in `.gemini/agents/*.md` (prose instructions only).

---

## Verification Matrix Across All 5 Agents

| Agent | 1. Discovered by Antigravity | 2. Instructions Loaded | 3. Assigned Skills Available | 4. Tools & Permissions Preserved | 5. Read-Only / Write Restriction Represented | 6. Invoked Independently | Classification |
|---|---|---|---|---|---|---|---|
| `eng-scanner` | **No** (absent from `<subagents>`) | **No** (not loaded from `.gemini/agents/eng-scanner.md`) | **Yes** (1/1: `qiq-ww-core` present & listed) | **No** (`tools` & `disallowedTools` omitted by `render_gemini_agent`) | **No** (`sandbox: read-only` & `disallowedTools: [Write, Edit]` dropped; prose only) | **No** (`invoke_subagent` error: not found / not allowed) | **BLOCKED** |
| `eng-architect` | **No** (absent from `<subagents>`) | **No** (not loaded from `.gemini/agents/eng-architect.md`) | **Yes** on disk (4/4: `qiq-ww-core`, `brainstorming`, `writing-plans`, `context7`; live Context7 MCP unconfigured/offline) | **No** (`tools` & `disallowedTools` omitted by `render_gemini_agent`) | **No** (`sandbox: read-only` & `disallowedTools: [Write, Edit]` dropped; prose only) | **No** (`invoke_subagent` error: not found / not allowed) | **BLOCKED** |
| `eng-builder` | **No** (absent from `<subagents>`) | **No** (not loaded from `.gemini/agents/eng-builder.md`) | **Yes** on disk (9/9 present & listed; live Context7 MCP unconfigured/offline) | **No** (`tools` omitted by `render_gemini_agent`) | **No** (`sandbox: workspace-write` omitted) | **No** (`invoke_subagent` error: not found / not allowed) | **BLOCKED** |
| `eng-judge` | **No** (absent from `<subagents>`) | **No** (not loaded from `.gemini/agents/eng-judge.md`) | **Yes** on disk (7/7 present & listed; runtime blockers: `semgrep` binary missing, Python `playwright` missing) | **No** (`tools` & `disallowedTools` omitted by `render_gemini_agent`) | **No** (`sandbox: read-only` & `disallowedTools: [Write, Edit]` dropped; prose only) | **No** (`invoke_subagent` error: not found / not allowed) | **BLOCKED** |
| `eng-ui-designer` | **No** (absent from `<subagents>`) | **No** (not loaded from `.gemini/agents/eng-ui-designer.md`) | **Yes** on disk (9/9 present; frontmatter name mismatch for `vercel-composition-patterns` / `vercel-react-best-practices`; `sculta` & `playwright` missing) | **No** (`tools` omitted by `render_gemini_agent`) | **No** (`sandbox: workspace-write` omitted) | **No** (`invoke_subagent` error: not found / not allowed) | **BLOCKED** |

*(Note on classification: While the shared `.agents/skills/` and `GEMINI.md` layers are **PARTIALLY COMPATIBLE** with Antigravity, each individual agent definition in `.gemini/agents/*.md` is **BLOCKED** for independent discovery, permission preservation, and invocation in Antigravity.)*

---

## Detailed Evidence Observed

### 1. Generated `.gemini/agents/*.md` vs Canonical JSONs (`canonical/agents/engineering/*.json`)
Inspecting `scripts/sync-ecosystem.py` lines 212–226 (`render_gemini_agent`) and all five `.gemini/agents/eng-*.md` files confirms only `name`, `description`, `model`, `skills`, and body instructions are emitted:
- `.gemini/agents/eng-scanner.md` (lines 1–9): `model: gemini-2.5-flash-lite`, `skills: [qiq-ww-core]`. Drops `sandbox: "read-only"`, `tools: ["Read", "Grep", "Glob", "Bash"]`, `disallowedTools: ["Write", "Edit"]`.
- `.gemini/agents/eng-architect.md` (lines 1–12): `model: gemini-2.5-pro`, `skills: [qiq-ww-core, brainstorming, writing-plans, context7]`. Drops `sandbox: "read-only"`, `tools`, `disallowedTools: ["Write", "Edit"]`.
- `.gemini/agents/eng-builder.md` (lines 1–17): `model: gemini-2.5-flash`, 9 skills. Drops `sandbox: "workspace-write"`, `tools`.
- `.gemini/agents/eng-judge.md` (lines 1–15): `model: gemini-2.5-pro`, 7 skills. Drops `sandbox: "read-only"`, `tools`, `disallowedTools: ["Write", "Edit"]`.
- `.gemini/agents/eng-ui-designer.md` (lines 1–17): `model: gemini-2.5-flash`, 9 skills. Drops `sandbox: "workspace-write"`, `tools`.

By contrast, `.claude/agents/*.md` preserves `tools` and `disallowedTools`, and `.codex/agents/*.toml` preserves `sandbox_mode` (`"read-only"` vs `"workspace-write"`).

### 2. Antigravity Discovery & Skill Verification
- Active `<subagents>` in Antigravity context: `self`, `research`, `browser`, `image-generator` only.
- `manage_subagents(Action="list")` returned `[]` (0 active subagents).
- `agy-customizations/SKILL.md` (lines 33–58) & `docs/rules.md` / `docs/plugins.md`: Antigravity discovers `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md`, `.agents/skills/*/SKILL.md`, `skills.json`, `plugins.json`, and `~/.gemini/config/` — **not** `.gemini/agents/*.md` or `.gemini/commands/*.toml`.
- PowerShell disk check confirmed all 23 unique skills referenced by the 5 agents have `SKILL.md` in `.agents/skills/` and appear in Antigravity's `<skills>` registry.
- Frontmatter naming observation: `.agents/skills/composition-patterns/SKILL.md` declares `name: vercel-composition-patterns` (line 2) and `.agents/skills/react-best-practices/SKILL.md` declares `name: vercel-react-best-practices` (line 2), whereas `.gemini/agents/eng-ui-designer.md` lists `composition-patterns` and `react-best-practices`.

### 3. Independent Runtime Invocation Probe (`invoke_subagent`)
Direct `invoke_subagent` calls for all five agents returned identical tool errors:
- `TypeName: "eng-scanner"` -> `Encountered error in tool execution: subagent "eng-scanner" not found or not allowed to be invoked`
- `TypeName: "eng-architect"` -> `Encountered error in tool execution: subagent "eng-architect" not found or not allowed to be invoked`
- `TypeName: "eng-builder"` -> `Encountered error in tool execution: subagent "eng-builder" not found or not allowed to be invoked`
- `TypeName: "eng-judge"` -> `Encountered error in tool execution: subagent "eng-judge" not found or not allowed to be invoked`
- `TypeName: "eng-ui-designer"` -> `Encountered error in tool execution: subagent "eng-ui-designer" not found or not allowed to be invoked`

*(Also note from Step 1 host audit: `gemini` CLI is missing, `codex` CLI is missing, and `claude` CLI is installed (`2.1.332`) but logged out (`"loggedIn": false`).)*

---

## Recommendation: Is It Safe to Proceed with Individual Agent Tests?

**No — it is NOT valid to proceed with native `.gemini/agents/*.md` agent tests in Antigravity as currently configured.**

Running tests now without choosing a verified execution strategy would either fail immediately at invocation or require manually prompting the parent agent, which would **not** test the actual compiled agent definitions, model tiers, or `read-only` vs `workspace-write` tool enforcement.

### Recommended Next Paths (Choose One Before Testing)
1. **Recommended for True Harness Verification (Claude Code):** Authenticate `claude` CLI (`claude auth login`) outside the sandbox. Claude Code CLI (`2.1.332`) is already installed, `.claude-plugin/plugin.json` & `marketplace.json` already pass `claude plugin validate`, and `.claude/agents/*.md` actually preserves `tools`, `disallowedTools`, `model` tiers, and `skills`.
2. **Alternative for Antigravity Prompt/Logic Evaluation Only (Explicitly Labeled Emulation):** Use Antigravity's `define_subagent` at runtime with `EnableWriteTools: false` (for `eng-scanner`, `eng-architect`, `eng-judge`) and `EnableWriteTools: true` (for `eng-builder`, `eng-ui-designer`), injecting each agent's canonical instructions and skill paths. If chosen, all `evaluation-report.md` files must explicitly record `Execution Mode: EMULATED via Antigravity define_subagent (native .gemini/agents/*.md BLOCKED)`.
3. **Prerequisite Bugfix Note for `/retro` Later (Do Not Edit Now):** `scripts/sync-ecosystem.py` (`render_gemini_agent`) should be reviewed after baseline evaluation so Gemini targets don't silently drop `tools`/`disallowedTools`/`sandbox` where supported, and Antigravity compatibility limitations are documented accurately.
