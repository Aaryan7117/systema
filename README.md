# QIQ AI & Why & Whatever — Unified AI Ecosystem

> **One canonical source (`canonical/` + `.agents/skills/`), compiled cleanly for Claude Code, Codex CLI, Gemini CLI / Antigravity, ChatGPT Projects/GPTs, and Gemini Gems.**

---

## 1. Two-Workspace Rule (Security & Hygiene)
1. **This Toolkit Repository (`./` — e.g., `systema/` or `ecosystem/`)** — Reusable skills, rules, agents, templates, and validators. Safe for Git and client project repos.
2. **Private Ops Workspace (e.g., `../company-ops`)** — Holds live `.ecosystem/` leads, CRM sync records, proposals, evidence ledgers, and SHA-256 approvals. **Never commit or copy Ops data into client engineering repos.**

---

## 2. Quick Start by Team Role

### A. Developers (Client Apps, SaaS, QPOS, n8n, APIs)
1. Bootstrap any new or existing client repo in one command from the toolkit repository root (installs `eng-*` agents and engineering commands `/judge`, `/mockup`, `/retro` by default; pass `--with-gtm` / `-WithGtm` only if GTM workflows are explicitly needed):
   ```powershell
   # QIQ AI software / SaaS / QPOS project:
   powershell -File scripts/init-project.ps1 -Target ../projects/client-app -Company qiq

   # W&W website / SEO / campaign build:
   powershell -File scripts/init-project.ps1 -Target ../projects/brand-site -Company ww

   # Joint build with Supabase MCP & fast local skills link:
   powershell -File scripts/init-project.ps1 -Target ../projects/portal -Company joint -WithSupabase -LinkSkills
   ```
   *(Or install globally as a Claude Code plugin from the toolkit root: `claude plugin marketplace add .` -> `claude plugin install qiq-ww-ecosystem@qiq-ww-marketplace`.)*
2. **How to work efficiently (no wrong prompting):**
   - Use **`/model opusplan`** (plans on Opus, builds on Sonnet) or let `eng-architect` (Opus), `eng-builder` (Sonnet), and `eng-scanner` (Haiku) auto-route subtasks.
   - Use **`/mockup <idea>`** for 15-min clickable concepts (always stamped `UNREVIEWED / SIMULATION`).
   - Use **`/judge`** before client handoff (dispatches fresh-eyes `eng-judge` across logic, security, and live Playwright screenshots; optionally pair with `codex review` for a second model).
   - Run **`/clear`** between unrelated tasks; keep `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70` and `ENABLE_TOOL_SEARCH=true`.
   - *(Optional cost-control layer on multi-session dev repos in Claude Code & Codex)* Install **[Microsoft TokenEconomizer](https://github.com/microsoft/TokenEconomizer)** (`git clone https://github.com/microsoft/TokenEconomizer.git <tools>/TokenEconomizer` -> `claude plugin marketplace add <tools>/TokenEconomizer` -> `claude plugin install tokeneconomizer@tokeneconomizer`, and `codex plugin marketplace add <tools>/TokenEconomizer` -> `codex plugin add tokeneconomizer@tokeneconomizer`). Keep tool pruning off/monitored in `<company-ops>` so `gate-check.py` and GTM tools stay available (`/tokeneconomizer:toolprune` restores pruned tools).

### B. Designers (Zero AI-Slop UI & 3D Assets)
1. **Brand Modes enforced automatically:**
   - **QIQ AI:** Linear / Vercel / Stripe technical precision (`#0A0D12`, `#F4F7FC`, `#79A8FF`, `#26364E`).
   - **Why & Whatever (W&W):** Editorial typography (`Space Grotesk` + `Inter`), `#101110`, `#F5F4EF`, `#B9E78A`, restrained motion, authentic imagery only.
2. **Design Workflow:** Describe the page/component -> `eng-ui-designer` runs `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` -> `sculta` generates `.glb`/`.png` 3D assets if needed (via CLI/MCP only — never embed GPL-3.0 source in proprietary binaries) -> Playwright (`webapp-testing`) verifies desktop & mobile viewports with zero overflow and all states (`loading`, `empty`, `error`, `hover`, `focus`).

### C. Non-Technical, Sales, Marketing & Ops Members
1. **Initialize your Private Ops HQ once (from the toolkit root):**
   ```powershell
   powershell -File scripts/init-ops-workspace.ps1 -Target ../company-ops -WithGoogleWorkspace
   ```
   See [mcps/google-workspace.md](./mcps/google-workspace.md) for Google OAuth setup.
2. **Research in ChatGPT or Gemini Gems:**
   - Copy any prompt from [chat-packs/chatgpt/](./chat-packs/chatgpt/) or [chat-packs/gemini-gems/](./chat-packs/gemini-gems/), attach `QIQ_AI_Company_Context.md` + `WandW_Company_Context.md`, and save the final JSON **Handoff Packet** into `<company-ops>/.ecosystem/inbox/`.
3. **Run Safe Execution Commands in `<company-ops>`:**
   - `/qualify` (01 Inbound Qualification) · `/intent` (02 Business Intent) · `/crm-sync` (03 CRM Sync)
   - `/followup` (04 Email & Follow-Up) · `/meeting-prep` (05 Meeting Prep) · `/exec-brief` (06 Executive Intelligence)
   - `/proposal` (07 Proposal Generation) · `/linkedin-prep` (08 LinkedIn Prep) · `/content-brief` (09 Content Strategy)
   - `/seo-audit` (10 SEO Intelligence) · `/repurpose` (11 Content Repurposing) · `/publish-social` (12 Social Publishing)

---

## 3. Maintenance & Continuous Improvement (`/retro`)
- Never edit generated `.claude/`, `.codex/`, `.gemini/`, or `chat-packs/` files directly.
- Edit `canonical/` (rules, agents, commands, schemas, local skills), `mcps/`, or `canonical/skills-manifest.json`, then run:
  ```powershell
  python scripts/install-skills.py --local-only  # offline local skill refresh (omit flag to fetch upstream)
  python scripts/sync-ecosystem.py
  python scripts/sync-ecosystem.py --check
  python scripts/verify-ecosystem.py
  ```
