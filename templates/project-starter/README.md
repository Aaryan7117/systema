# QIQ AI & W&W — Client Project Starter Kit

Initialize any new or existing client repository with the company's cross-harness ecosystem (Claude Code + Codex CLI + Gemini CLI + MCPs + anti-slop UI & engineering guardrails) in one command:

```powershell
# For a QIQ AI software / SaaS / QPOS / automation project:
powershell -File e:\ecosystem\scripts\init-project.ps1 -Target E:\projects\my-app -Company qiq

# For a W&W brand / landing / SEO / growth website:
powershell -File e:\ecosystem\scripts\init-project.ps1 -Target E:\projects\brand-site -Company ww

# For a joint project (optional Supabase MCP + fast local skills junction):
powershell -File e:\ecosystem\scripts\init-project.ps1 -Target E:\projects\portal -Company joint -WithSupabase -LinkSkills
```

## What Gets Installed Into Your Client Repo
- `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` (company & design rules tailored to `qiq`, `ww`, or `joint`)
- `.agents/skills/` (portable skills across Claude Code, Codex, Gemini, Antigravity)
- `.claude/` (`agents/`, `commands/` [`/mockup`, `/judge`, `/retro`], `rules/`, `settings.json` with `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70` & `ENABLE_TOOL_SEARCH=true`)
- `.codex/` (`config.toml`, `agents/*.toml`)
- `.gemini/` (`settings.json`, `agents/*.md`, `commands/*.toml`)
- `.mcp.json` (`context7`, `playwright`, `sculta`, plus optional `supabase`)
- Safe `.gitignore` entries keeping `.ecosystem/`, `.env*`, and local overrides out of Git
