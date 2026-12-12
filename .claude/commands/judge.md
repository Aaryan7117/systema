---
description: "Run an independent fresh-eyes /judge ship-readiness review on current changes"
argument-hint: "[scope or branch]"
---

Delegate to the `eng-judge` subagent (and optionally run a second-opinion `codex review` if available) for `$ARGUMENTS`.

Verify behavior, security (`sharp-edges`/`semgrep`), Playwright desktop+mobile UI screenshots when frontend changed, and output `VERDICT: SHIP` or `VERDICT: BLOCKED`.
