# Design Rules — QIQ AI Technical Mode (Anti-AI-Slop)

Applies to QIQ AI product UIs, SaaS MVPs, dashboards, BI tools, and engineering showcases.

## 1. Visual System
- **Aesthetic:** Precise technical craft inspired by Linear, Vercel, Stripe, and n8n. Avoid generic gradient cards, fake SaaS badges, and cluttered hero sections.
- **Reference Concept Palette (confirm against client/brand guidelines):** `#0A0D12` (canvas), `#F4F7FC` (light surface/text), `#79A8FF` (technical accent), `#26364E` (elevated border/surface).
- **Workflow:** Run `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` before writing UI code. Define typography scale, spacing, and states upfront.

## 2. Implementation & Quality Gates
- Use native modern HTML/CSS (`:has()`, container queries, `<dialog>`/popover, View Transitions) and clean React composition (`composition-patterns`, `react-best-practices`).
- Build ALL UI states: loading, empty, error, disabled, keyboard focus, and mobile overflow.
- Target Core Web Vitals: `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`.
- Verify visually in a real browser (`webapp-testing` / Playwright) across desktop and mobile viewports before declaring UI complete.

## 3. 3D Assets (`sculta`) License Boundary
- Use `sculta` via CLI or MCP strictly to generate `.glb` / `.png` assets.
- **GPL-3.0 Firewall:** Never copy, link, or embed Sculta source code or Rust crates inside proprietary client or QPOS binaries.
