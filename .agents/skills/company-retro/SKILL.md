---
name: company-retro
description: "Use when the user runs /retro or after any repeated mistake, AI-slop UI catch, failed GATE, or bug escape. Captures Harness2-style experience lessons into canonical rules, hooks, or skills."
license: MIT
---

# Company Offline Experience Reflector (/retro)

Captures the improvement loop of recursive harnessing without paying live multi-probe token costs on every developer prompt.

## Workflow
1. **Collect Evidence:** Inspect the failed task, `GATE` rejection, bug, or user correction — identify root cause (missing rule, ambiguous skill trigger, missing deterministic hook, or wrong model tier).
2. **Propose Minimal Canonical Fix:** Edit ONLY the single canonical source in `e:\ecosystem\canonical\` (never edit generated `.claude/`, `.codex/`, or `.gemini/` files directly!):
   - Repeated style/rule miss → tighten `canonical/rules/*.md` (keep slim!).
   - Repeatable multi-step workflow → refine or author skill via `skill-creator`.
   - Mechanical check Claude forgot → add deterministic hook in `scripts/sync-ecosystem.py` or `gate-check.py`.
3. **Recompile & Verify:** Run `python scripts/sync-ecosystem.py` and `python scripts/sync-ecosystem.py --check` so the lesson propagates simultaneously to Claude Code, Codex, Gemini, and Chat Packs.
