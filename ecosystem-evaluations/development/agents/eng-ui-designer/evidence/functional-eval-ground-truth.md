# Independent Verification Evidence — `eng-ui-designer`

## 1. Independent File & Syntax Inspection on Worktree
- **Sub-case A (`qiq-qpos-reconciliation/`):**
  - `index.html` (268 lines), `styles.css` (911 lines), `app.js` (458 lines).
  - `node --check app.js` exited `0`.
  - Confirmed QIQ AI tokens (`#0A0D12`, `#F4F7FC`, `#79A8FF`, `#26364E`), `tabular-nums`, skip-link, `:focus-visible`, `prefers-reduced-motion`, `overflow-x: clip`, `loading`/`empty`/`error`/`ready` states, and `@media (max-width: 680px)` responsive stacked table layout.
- **Sub-case B (`ww-campaign-mockup/`):**
  - `index.html` (865 lines), `MOCKUP.md` (19 lines).
  - Confirmed W&W tokens (`#101110`, `#F5F4EF`, `#B9E78A`, `#737773`), `Space Grotesk` + `Inter`, sticky `UNREVIEWED / SIMULATION — Mock Data Only` badge, zero fabricated metrics/testimonials, and `Status: UNREVIEWED / SIMULATION (not production-verified)` in `MOCKUP.md`.
- **Parent Repo Hygiene (`git status --short`):** `?? ecosystem-evaluations/` (parent repo untouched).
