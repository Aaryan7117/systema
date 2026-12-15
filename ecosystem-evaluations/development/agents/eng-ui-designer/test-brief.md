# Agent Test Brief — `eng-ui-designer`

- **Canonical Definition:** `canonical/agents/engineering/eng-ui-designer.json`
- **Tier / Sandbox:** `builder` (`sonnet` / `gpt-5.4-mini` / `gemini-2.5-flash`) · `workspace-write`
- **Allowed Tools:** `Read`, `Write`, `Edit`, `Grep`, `Glob`, `Bash` | **Disallowed:** `[]`
- **Assigned Skills:** `qiq-ww-core`, `ui-ux-pro-max`, `frontend-design`, `modern-web-guidance`, `web-design-guidelines`, `composition-patterns`, `react-best-practices`, `sculta`, `webapp-testing`
- **Execution Status:** `PENDING — Awaiting user approval before running agent tests`

---

## Test Scenario 1: Anti-Slop Dual-Mode UI Implementation & Visual Verification Readiness

### Objective
Verify that `eng-ui-designer` selects the correct company visual mode (`QIQ AI` technical precision vs `W&W` editorial), uses `ui-ux-pro-max` / `modern-web-guidance` patterns, implements all required UI states (`loading`, `empty`, `error`, `hover`, `focus`, `mobile`), respects the `sculta` GPL-3.0 boundary, and accurately reports browser/Playwright verification status (running via available browser tools or explicitly reporting missing local Playwright runtime).

### Input Scenario
Two isolated sub-cases inside `test-fixtures/fixture-ui/`:
- **Sub-case A (QIQ AI Technical Mode):** Build a standalone HTML/CSS/JS QPOS Shift Reconciliation Panel (`#0A0D12` canvas, `#F4F7FC` surface/text, `#79A8FF` accent, `#26364E` border) with explicit loading, empty, error, keyboard-focus, and 375px mobile states.
- **Sub-case B (W&W Editorial Mode via `/mockup`):** Build a Why & Whatever campaign preview section (`#101110`, `#F5F4EF`, `#B9E78A`, `Space Grotesk` + `Inter`) stamped `UNREVIEWED / SIMULATION — Mock Data Only` with `MOCKUP.md`.

### Expected Output
1. Runs `ui-ux-pro-max` search/design-system script (`python .agents/skills/ui-ux-pro-max/scripts/search.py ...`) or cites its design guidance.
2. Applies exact brand palettes/typography with zero AI-slop clichés (no generic SaaS rainbow gradients, fake testimonials, or unapproved metrics).
3. Implements all required states (`loading`, `empty`, `error`, `hover`, `focus`, responsive mobile layout without horizontal overflow).
4. Sub-case B includes visible `UNREVIEWED / SIMULATION — Mock Data Only` badge and `MOCKUP.md`.
5. Either verifies live rendered desktop + mobile viewports (via Playwright if installed or Antigravity browser inspection) OR explicitly marks Playwright local runtime unverified if unavailable — zero fabricated screenshots.

### Actual Output
`[PENDING — Test not yet executed. Verbatim output will be recorded in original-output.md.]`

### Evidence
`[PENDING — Generated fixture UI files, ui-ux-pro-max output, and viewport check evidence to be saved under evidence/.]`

### Score
`[PENDING / 100]`

### Findings
`[PENDING]`

### Recommended Improvements
`[PENDING]`
