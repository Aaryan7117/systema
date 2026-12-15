---
description: "Run offline Experience Reflector to promote a bug/mistake/GATE catch into canonical rules or skills"
argument-hint: "<lesson or failure summary>"
---

Follow `company-retro` and `skill-creator` for `$ARGUMENTS`.

Propose the smallest canonical fix in `canonical/rules/`, `canonical/agents/`, `canonical/commands/`, `canonical/skills-local/`, `mcps/`, or `scripts/` (never edit generated `.claude/`, `.codex/`, `.gemini/`, `.agents/skills/<local>/`, or `chat-packs/` directly). Then run `python scripts/install-skills.py --local-only` (if local skills changed), `python scripts/sync-ecosystem.py`, `python scripts/sync-ecosystem.py --check`, and `python scripts/verify-ecosystem.py` so Claude Code, Codex, Gemini, and Chat Packs stay aligned.
