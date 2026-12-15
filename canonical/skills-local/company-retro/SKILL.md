---
name: company-retro
description: "Use when the user runs /retro or after any repeated mistake, AI-slop UI catch, failed GATE, or bug escape. Captures Harness2-style experience lessons into canonical rules, hooks, or skills."
license: MIT
---

# Company Offline Experience Reflector (/retro)

Captures the improvement loop of recursive harnessing without paying live multi-probe token costs on every developer prompt.

## Workflow
1. **Collect Evidence:** Inspect the failed task, `GATE` rejection, bug, or user correction — identify root cause (missing rule, ambiguous skill trigger, agent tool/contract gap, missing deterministic hook, or wrong model tier).
2. **Propose Minimal Canonical Fix:** Edit ONLY the single canonical source in `canonical/`, `mcps/`, or `scripts/` (never edit generated `.claude/`, `.codex/`, `.gemini/`, `.agents/skills/<local>/`, or `chat-packs/` files directly!):
   - Repeated style/rule miss → tighten `canonical/rules/*.md` (keep slim!).
   - Agent toolsets, permissions, or `IN/DO/OUT/GATE` contract gaps → update `canonical/agents/**/*.json` or `canonical/commands/*.json`.
   - MCP server commands, args, or profile wiring → update `mcps/mcp-profiles.json`.
   - Repeatable multi-step workflow → refine or author a skill in `canonical/skills-local/<name>/SKILL.md` via `skill-creator` (and validate with `quick_validate.py`).
   - Mechanical check or compiler gap → add deterministic validation/rendering in `scripts/sync-ecosystem.py`, `scripts/gate-check.py`, `scripts/install-skills.py`, `scripts/init-project.py`, or `scripts/verify-ecosystem.py`.
3. **Recompile & Verify:**
   - If `canonical/skills-local/` changed, run `python scripts/install-skills.py --local-only` (or let `scripts/sync-ecosystem.py` mirror local skill dirs offline into `.agents/skills/`).
   - Run `python scripts/sync-ecosystem.py`, `python scripts/sync-ecosystem.py --check`, and `python scripts/verify-ecosystem.py` so changes propagate cleanly to Claude Code, Codex, Gemini, and Chat Packs.
   - In non-mutating dry-run or read-only sessions where `Bash`/`run_command` is unavailable, emit proposed canonical diffs only and explicitly disclose unverified commands.
