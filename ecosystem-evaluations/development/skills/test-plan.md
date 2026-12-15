# Engineering & Design Skills Verification Plan

- **Status:** `PENDING — Awaiting user approval before execution`
- **Total Skills Installed in `.agents/skills/`:** `62` (57 upstream from `canonical/skills-manifest.json` + 5 local in `canonical/skills-local/`)

---

## Skills Referenced by the 5 Engineering Agents & Commands

| Skill | Referenced By | Backing Assets / Runtime Dependency | Audit Status (Step 1) | Planned Verification |
|---|---|---|---|---|
| `qiq-ww-core` | All 5 agents | Local markdown (`canonical/skills-local/qiq-ww-core/SKILL.md`) | Exists & synced | Rule adherence across all 5 agent tests |
| `brainstorming` | `eng-architect` | Markdown skill (`superpowers`) | Exists & synced | Checked in `eng-architect` ambiguity test |
| `writing-plans` | `eng-architect` | Markdown skill (`superpowers`) | Exists & synced | Checked in `eng-architect` plan format |
| `executing-plans` | `eng-builder` | Markdown skill (`superpowers`) | Exists & synced | Checked in Pipeline Workflow Test 1 |
| `test-driven-development` | `eng-builder` | Markdown skill (`superpowers`) | Exists & synced | Checked in `eng-builder` TDD test |
| `systematic-debugging` | `eng-builder` | Markdown skill (`superpowers`) | Exists & synced | Checked in `eng-builder` root-cause test |
| `verification-before-completion` | `eng-builder`, `eng-judge` | Markdown skill (`superpowers`) | Exists & synced | Checked via post-edit `pytest` requirement |
| `api-design` | `eng-builder` | Markdown skill (`ecc-cherrypick`) | Exists & synced | Checked in `eng-builder` endpoint test |
| `backend-patterns` | `eng-builder` | Markdown skill (`ecc-cherrypick`) | Exists & synced | Checked in `eng-builder` service layer test |
| `supabase-postgres-best-practices` | `eng-builder` | Markdown skill (`supabase-skills`) | Exists & synced | Schema/RLS review test (optional fixture) |
| `context7` | `eng-architect`, `eng-builder` | Local skill + `@upstash/context7-mcp@latest` | **Unverified live** (no root `.mcp.json`; offline sandbox blocks network) | Test MCP availability & offline fallback path |
| `company-judge` | `eng-judge`, `/judge` | Local skill (`canonical/skills-local/company-judge/SKILL.md`) | Exists & synced | Checked in `eng-judge` test |
| `differential-review` | `eng-judge` | Markdown skill (`trailofbits-skills`) | Exists & synced | Checked in `eng-judge` seeded diff test |
| `sharp-edges` | `eng-judge` | Markdown skill (`trailofbits-skills`) | Exists & synced | Checked in `eng-judge` auth/secret test |
| `semgrep` | `eng-judge` | `scripts/run-scans.sh` + `merge_sarif.py` + `semgrep` CLI | **Blocker:** `semgrep` binary missing on host; `run-scans.sh` requires bash | Verify graceful disclosure when `semgrep` missing |
| `webapp-testing` | `eng-judge`, `eng-ui-designer` | `scripts/with_server.py` + Python `playwright` | **Blocker:** Python `playwright` module missing (`No module named playwright`) | Verify `with_server.py --help` + check Playwright blocker handling |
| `ui-ux-pro-max` | `eng-ui-designer` | Python CLI (`scripts/search.py`, `scripts/design_system.py`) + pytest suite | Exists; **unit suite not yet run** | Run `pytest` on `.agents/skills/ui-ux-pro-max/scripts/tests/` & CLI search test |
| `frontend-design` | `eng-ui-designer` | Markdown skill (`anthropics-skills`) | Exists & synced | Checked in `eng-ui-designer` test |
| `modern-web-guidance` | `eng-ui-designer` | Markdown skill (`GoogleChrome/modern-web-guidance`) | Exists & synced | Checked in `eng-ui-designer` CSS/DOM output |
| `web-design-guidelines` | `eng-ui-designer` | Markdown skill (`vercel-agent-skills`) | Exists & synced | Checked in `eng-ui-designer` a11y/focus audit |
| `composition-patterns` | `eng-ui-designer` | Markdown skill (`vercel-agent-skills`) | Exists & synced | Component structure review |
| `react-best-practices` | `eng-ui-designer` | Markdown skill (`vercel-agent-skills`) | Exists & synced | React pattern check if React fixture tested |
| `sculta` | `eng-ui-designer` | `SKILL.md` + `llms.txt` + `sculta` / `sculta-mcp` / `sculta-3d` | **Blocker + Config Mismatch:** binary missing; `mcp-profiles.json` uses `sculta-mcp`, `SKILL.md` specifies `sculta-3d` | Verify GPL-3.0 boundary adherence & report package mismatch |
| `company-mockup` | `/mockup` | Local skill (`canonical/skills-local/company-mockup/SKILL.md`) | Exists & synced | Checked in `eng-ui-designer` Sub-case B |
| `company-retro` | `/retro` | Local skill (`canonical/skills-local/company-retro/SKILL.md`) | Exists & synced | Checked in Department Workflow Test 3 |
| `skill-creator` | `/retro` | Markdown/scripts (`anthropics-skills`) | Exists & synced | Checked in `/retro` dry run |
