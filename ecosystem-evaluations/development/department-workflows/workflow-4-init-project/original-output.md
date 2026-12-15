# Workflow 4 — `init-project.ps1` Disposable Test Output

- **Target Script:** `scripts/init-project.ps1` -> `scripts/init-project.py`
- **Disposable Temp Root:** `C:\Users\HP\AppData\Local\Temp\qiq-eval2-4e9934b7` (cleaned up after verification: `TEMP_CLEANED: True`)
- **Evidence Log:** [`evidence/init-project-run.txt`](./evidence/init-project-run.txt)

## Summary of Observed Run Output
- `proj-qiq` (`-Company qiq -WithSupabase`): RC `0`, `mcps=4` (`context7`, `playwright`, `sculta`, `supabase`), rules `['core-company.md', 'design-qiq-tech.md', 'dev-workflow.md']`, `62` skills, `17` `.claude/agents` (`12` GTM + `5` Eng), `gitignore_blocks=1` after idempotent re-run.
- `proj-ww` (`-Company ww -NoSculta`): RC `0`, `mcps=2` (`context7`, `playwright`), rules `['core-company.md', 'design-ww-editorial.md', 'dev-workflow.md']`, `62` skills, `gitignore_blocks=1`.
- `proj-joint` (`-Company joint -LinkSkills`): RC `0`, `mcps=3` (`context7`, `playwright`, `sculta`), rules `['core-company.md', 'design-qiq-tech.md', 'design-ww-editorial.md', 'dev-workflow.md']`, `skills=copied` (`mklink /J` failed with `Access is denied`, `is_junction: False`).
- Generated `CLAUDE.md` provenance line 3 hardcoded `> Bootstrapped from \`e:\ecosystem\` (...)`.
- Zero `.ecosystem/` or `company-ops/` directories created; parent `git status --short` remained `?? ecosystem-evaluations/`.
