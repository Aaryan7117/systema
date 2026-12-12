---
name: company-mockup
description: "Use when the user asks for /mockup, 'mock it up', 'quick interactive demo', or wants to see an idea as clickable running UI fast before committing to full engineering. Stamps output UNREVIEWED / SIMULATION."
license: MIT
---

# Company Mockup Mode (Fast Clickable Concept)

Extracted from the best of rapid prototyping workflows — built to show clients or teammates a real, anti-slop clickable interface in ~15 minutes without leaking prototype shortcuts into production.

## Hard Rules
1. **Anti-Slop Still Applies:** Apply QIQ AI (`#0A0D12`, `#F4F7FC`, `#79A8FF`) or W&W (`#101110`, `#F5F4EF`, `#B9E78A`, `Space Grotesk` + `Inter`) typography and layout discipline (`frontend-design`, `modern-web-guidance`). Never ship generic card grids.
2. **Mandatory Simulation Banner:** Every mockup UI MUST display a visible badge/banner reading `UNREVIEWED / SIMULATION — Mock Data Only` and MUST NOT connect to live production APIs, CRMs, or payment gateways.
3. **Isolation:** Put mockup code in a dedicated prototype branch/worktree or `mockup/` folder with a `MOCKUP.md` listing simulated flows and assets to replace before production.
4. **Never Confuse With Production:** End every mockup summary explicitly with `Status: UNREVIEWED / SIMULATION (not production-verified)`. Run `webapp-testing` only for basic desktop/mobile screenshot proof that the clickable moment works.
