---
name: qiq-ww-core
description: "Always-on company context and operating discipline for QIQ AI and Why & Whatever (W&W). Use on any QIQ AI engineering/automation/QPOS task or W&W branding/marketing/SEO task to enforce evidence boundaries, anti-slop UI standards, and token-efficient workflows."
license: MIT
---

# QIQ AI & W&W Company Operating Standard

## 1. Company Identity & Scope Boundaries
- **QIQ AI:** Software engineering, AI & n8n automation, CRM/ERP systems, BI, and **QPOS** (Windows POS). Technical aesthetic: Linear / Vercel / Stripe (`#0A0D12`, `#F4F7FC`, `#79A8FF`, `#26364E`).
- **Why & Whatever (W&W):** Branding, marketing strategy, creative, performance marketing, SEO/CRO. Editorial aesthetic: Obsidian `#101110`, Ivory `#F5F4EF`, Accent `#B9E78A`, `Space Grotesk` + `Inter`.
- **Evidence Rule:** Never invent capabilities, clients, testimonials, metrics, certifications, pricing, or foreign offices. Mark unverified demos/simulations `UNREVIEWED / SIMULATION`.

## 2. Token & Verification Discipline
- Load live library docs via `context7` before coding against unfamiliar APIs.
- Keep logs, CSVs, and HTML dumps out of chat: summarize via a short Python/Node script (`Script Over Chat`). If `Bash`/`run_command` is unavailable, explicitly disclose `Script-Over-Chat unavailable — manual unverified estimate only` and never claim eyeballed counts as exact.
- Verify every code or UI change with actual post-edit checks (`tsc`, tests, Playwright `webapp-testing`, or `scripts/gate-check.py`) before claiming completion, distinguishing HTTP/test requests from direct Python call sites and citing exact observed file paths.
- Keep live CRM/sales/client data strictly in the separate Private Ops Workspace (`company-ops/`), never inside engineering/client Git repos.
- Invoke `sculta` strictly via CLI/MCP to output `.glb`/`.png` assets; never embed GPL-3.0 Sculta code in proprietary binaries.
