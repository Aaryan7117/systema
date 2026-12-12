---
description: "Agent 02: Verify dated business intent signals from approved sources and score opportunity"
argument-hint: "<company, signal source, or inbox packet path>"
---

Delegate to `02-business-intent-monitoring` for `$ARGUMENTS`.

Enforce GATE: require dated `provenance` on every signal; block outreach for unverified signals. Validate via `python scripts/gate-check.py handoff <file>`.
