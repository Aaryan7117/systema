# Engineering & Vibe-Coding Workflow Rules

## 1. Match Ceremony to Blast Radius
- **1-line localized edit:** Read target + callers, apply minimal fix, run targeted check.
- **Multi-file feature or unfamiliar module:** Brainstorm/clarify ambiguities → write a short plan → isolate in a Git worktree (`using-git-worktrees`) for broad changes → implement with TDD → run full verification before completion.

## 2. Debugging & Review Discipline
- **Root-Cause First:** Follow `systematic-debugging` — reproduce and diagnose the root cause before patching code. Never exact-retry a failed fix.
- **Security Hygiene:** Check for hardcoded secrets, missing auth/RLS checks, permissive CORS, and unsafe defaults (`sharp-edges`, `semgrep`).
- **Critical Stateful / Money Logic (QPOS, Billing, CRM Sync, Pricing):** Require property/invariant checks (`property-based-testing`), idempotency keys, and an independent `/judge` or `differential-review` pass before merge.

## 3. Clean Code & Repo Boundaries
- Never store private sales leads, client pricing, or CRM records inside application/client Git repos — keep live ops state in the isolated Ops Workspace.
- Preserve existing comments and docstrings unrelated to your changes.
