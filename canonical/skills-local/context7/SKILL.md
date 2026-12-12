---
name: context7
description: "Use before writing code against external frameworks, SDKs, or fast-changing libraries (Next.js, Tailwind, FastAPI, Drizzle, Supabase, Playwright, etc.) so APIs and syntax are verified against live documentation instead of stale training memory."
license: MIT
---

# Context7 Live Documentation Lookup

Vibe coding across changing client stacks fails when models guess deprecated APIs or invent flags.

## Workflow
1. Identify the exact package/framework and version in the repo (`package.json`, `pyproject.toml`, `Cargo.toml`, `*.csproj`).
2. Call Context7 MCP (`resolve-library-id` -> `query-docs`) for the specific API or pattern you are about to implement.
3. Follow the live documented signature and migration notes; never fall back to guessed legacy syntax without checking.
4. If Context7 MCP is unavailable offline, inspect the installed dependency types/source locally in `node_modules/` or `.venv/` before coding.
