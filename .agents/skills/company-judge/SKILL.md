---
name: company-judge
description: "Use when the user runs /judge or asks 'is this ready to ship', before client handoff, or after major feature/UI work. Runs an independent fresh-eyes review across code correctness, security, and live browser UI."
license: MIT
---

# Company Judge Mode (Fresh-Eyes Ship Gate)

The builder shares blind spots with the code it just wrote. `/judge` dispatches an independent `architect`-tier reviewer (`eng-judge`, or cross-CLI Codex review when available) to challenge the work before handoff.

## Audit Lenses (Bounded to Max 2 Rounds)
1. **Behavior & Spec Compliance:** Verify git diff against stated requirements; flag missing edge cases, broken callers, or unverified claims.
2. **Security & Data Boundaries:** Check for hardcoded secrets, unsafe defaults (`sharp-edges`, `semgrep`), missing RLS/auth checks, GPL-3.0 `sculta` source embedding, or private ops data inside client repos.
3. **Live UI & Core Web Vitals (if web/UI changed):** Verify desktop + mobile viewports via Playwright (`webapp-testing`) — zero horizontal overflow, real hover/focus/loading/empty/error states, no broken counters, `LCP <= 2.5s` / `CLS <= 0.1` hygiene.
4. **Evidence Verdict:** End with `VERDICT: SHIP` or `VERDICT: BLOCKED` citing exact file/line findings and observed command/screenshot outputs. Never rewrite features during `/judge` — only report or apply surgical blocker fixes if requested.
