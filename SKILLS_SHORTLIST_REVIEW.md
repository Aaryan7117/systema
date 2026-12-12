# QIQ AI & W&W — Consolidated Claude Code Ecosystem & Skill Stack (Final Curated Spec)

> **Status:** Implemented & verified across Phases 1–4 (`scripts/verify-ecosystem.py` passing; 62 curated skills installed).  
> **Design Goal:** Empower **all three company groups** — **Developers**, **Designers**, and **Non-Technical / GTM / Ops** — using one unified `e:\ecosystem` Claude Code plugin + starter workspace template, taking **only the strengths** of top ecosystem skills while **stripping out token bloat, overlapping friction, and unsafe defaults**.

---

## 1. Executive Architecture: "Best Taken, Cons Removed"

Instead of dumping raw marketplaces into Claude Code (which causes context bloat, model confusion, and token burn), here is our engineering judgment on what to keep, what to extract, and what to block:

| Source | What We TAKE (High-Signal Strengths) | What We REMOVE (Cons Stripped Out) | Who Benefits |
|---|---|---|---|
| **[`obra/superpowers`](https://github.com/obra/superpowers)** (336k ★) | Daily-driver discipline: `brainstorming`, `writing-plans`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `using-git-worktrees`, `subagent-driven-development`. | Over-eager ceremony on tiny 1-line fixes (our `CLAUDE.md` scopes full plan/worktree flow to multi-file or risky work). | **Developers** |
| **[`DeadInternetStudios/100x-engineer-skill`](https://github.com/DeadInternetStudios/100x-engineer-skill)** (6.2k ★) | **3 core patterns extracted:** (1) Fast clickable `/mockup` mode explicitly stamped `UNREVIEWED / SIMULATION`; (2) Fresh-eyes adversarial `/judge` reviewer checking code + real Playwright screenshots before delivery; (3) Hash/invariant verification for critical stateful/money logic. | **Blocked:** Running the heavy 13-skill CLI + 5-round judging loop on everyday tasks (destroys token quota) and letting `100x-mockup`'s "code quality doesn't count" habit leak into production branches. | **Developers + Designers** |
| **[`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** (162k ★) + **[`anthropics/skills`](https://github.com/anthropics/skills)** (`frontend-design`, `webapp-testing`) | Design-system-first workflow (palettes, font pairings, UX rules, layout architecture) + anti-slop visual craft + live Playwright DOM/screenshot checks across mobile/desktop. | Competing duplicate `frontend-design` clones from MCP Market and unverified aesthetic claims without browser screenshot proof. | **Designers + Developers** |
| **[`GoogleChrome/modern-web-guidance`](https://github.com/GoogleChrome/modern-web-guidance)** (30.2k ★) + **[`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills)** (35.8k ★) | Native HTML/CSS/browser APIs (`:has()`, container queries, View Transitions, `<dialog>`) + React composition, Next.js bundle/render speed, and Core Web Vitals targets (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1). | Legacy CSS workarounds, bloated third-party JS dependencies, and "boolean-prop soup" components. | **Designers + Developers** |
| **[`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta)** (18.2k ★, GPL-3.0) | Lightweight headless Rust CLI + ~900-token MCP to generate custom watertight 3D `.glb` assets and zero-GPU studio `.png` renders without Blender. | **License firewall:** Never embed or link Sculta GPL-3.0 source into closed-source client or QPOS binaries; strictly invoke CLI/MCP to output `.glb`/`.png` assets. | **Designers** |
| **[`upstash/context7`](https://github.com/upstash/context7)** + **[`supabase/agent-skills`](https://github.com/supabase/agent-skills)** + **[`trailofbits/skills`](https://github.com/trailofbits/skills)** + `api-design` | Live version-exact docs (zero hallucinated APIs across changing vibe-code stacks), Postgres/RLS security, REST idempotency, Semgrep/static checks, `insecure-defaults`, `sharp-edges`, `property-based-testing`. | Smart-contract-only Trail of Bits plugins (`building-secure-contracts`, etc.) and installing all 328 skills from `everything-claude-code`. | **Developers** |
| **[`n8n-io/skills`](https://github.com/n8n-io/skills)** + `mcp-builder` + `claude-api` + `skill-creator` | Official n8n workflow/expression/error-handling/AI-node patterns + Anthropic SDK & MCP building + internal skill authoring. | Ad-hoc brittle n8n JSON guessing and unvalidated custom tool wrappers. | **Developers + Automation** |
| **[`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills)** (65.8k ★) + **`docx`/`pdf`/`pptx`/`xlsx`** + [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins) patterns | `seo-audit`, `ai-seo`, `schema`, `copywriting`, `copy-editing` (anti-AI-fluff), `cro`, `content-strategy`, `social`, `sales-enablement`, `cold-email`, `revops`, `analytics` + document output skills. | Generic agency buzzwords and unverified metric/client claims (overridden by strict QIQ AI & W&W evidence gates). | **Non-Technical / GTM / Ops** |
| **[`google-research/harness2`](https://github.com/google-research/harness2)** (28k ★) | **Architecture only:** 8-component harness design + offline Experience Reflector retrospective (turn mistakes into permanent rules/hooks/skills). | **Excluded from runtime:** No Linux-only OpenCode/Codex live `Propose–Probe–Compose` multi-run loop (would multiply daily token cost). | **Whole Company** |
| **[`microsoft/TokenEconomizer`](https://github.com/microsoft/TokenEconomizer)** (8.9k ★, MIT) | **Optional Dev Cost-Control Plugin (Claude Code + Codex):** Repo micro-skills, unused tool pruning, and failure-loop redirect guard (18.4%–30.9% lower cost on multi-session repos). | **Guardrail:** Use on multi-session engineering/QPOS repos only; disable or monitor tool pruning in `company-ops/` and 1-day `/mockup` throwaways. | **Developers** |

---

## 2. Role Experience: How Every Team Member Uses This Effortlessly

Nobody in the company needs to memorize 30 skill names. Skills trigger automatically by intent or via simple role commands:

### A. For Developers ("Disciplined Vibe Coding")
- **Everyday Feature / Bug / Refactor:** Describe goal → Claude automatically plans (`writing-plans`), pulls exact library docs (`Context7`), isolates in a worktree if multi-file (`using-git-worktrees`), writes tests (`test-driven-development`), runs root-cause analysis on bugs (`systematic-debugging`), and cannot say "done" until lint/typecheck/tests pass (`verification-before-completion` + deterministic `Stop` hooks).
- **High-Risk Logic (QPOS billing/tax, CRM idempotency, pricing):** Triggers `property-based-testing` + `insecure-defaults` + `differential-review` + hash-verified test gate.
- **Before Client Handoff:** Run `/judge` for a fresh-eyes Opus review across logic, security, and live Playwright behavior.

### B. For Design Members ("Zero AI Slop")
- **Brand & Aesthetic Split Built Into Rules:**
  - **QIQ AI mode:** Linear / Vercel / Stripe technical precision (`#0A0D12`, `#F4F7FC`, `#79A8FF`, `#26364E`, architecture diagrams, real product demos).
  - **W&W mode:** Editorial typography (`Space Grotesk` + `Inter`/`Manrope`, `#101110`, `#F5F4EF`, `#B9E78A`), strong project imagery, restrained motion.
- **Workflow:** Ask for a page/component/site → `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` design the tokens, typography, and layout first → `sculta` generates custom 3D `.glb`/`.png` assets if needed → `webapp-testing` (Playwright) screenshots desktop + mobile viewports to prove zero overflow, full hover/focus/empty/error states, and Core Web Vitals hygiene.
- **Rapid Concepts:** `/mockup` spins up a clickable idea in ~15 minutes, clearly stamped `UNREVIEWED / SIMULATION` so clients or devs never confuse mock data with production.

### C. For Non-Technical & GTM/Ops Members ("Plain-English Commands + Safe Gates")
- Non-technical staff never touch Git, code, or terminal settings — they run simple commands mapped directly to the **12 Agents from Your Diagram** (e.g., `/qualify`, `/intent`, `/crm-sync`, `/followup`, `/meeting-prep`, `/exec-brief`, `/proposal`, `/linkedin-prep`, `/content-brief`, `/seo-audit`, `/repurpose`, `/publish-social`).
- Every agent enforces its exact **`IN / DO / OUT / GATE`** contract and QIQ AI / W&W truth boundaries (*no invented clients, metrics, prices, or certifications; human approval required before sending emails, changing sites, or publishing social posts*).
- Document skills (`docx`, `pdf`, `pptx`, `xlsx`) let sales, marketing, and leadership generate clean proposals, meeting packets, and KPI sheets directly.

---

## 3. Final Curated Skill Stack (Installed Into `e:\ecosystem`)

### Pack 1: Engineering Workflow & Verification (Core — Always Available)
1. `using-superpowers`, `brainstorming`, `writing-plans`, `executing-plans` (`obra/superpowers`)
2. `test-driven-development`, `systematic-debugging`, `verification-before-completion` (`obra/superpowers`)
3. `requesting-code-review`, `receiving-code-review`, `using-git-worktrees`, `finishing-a-development-branch`, `subagent-driven-development` (`obra/superpowers`)
4. **Custom Company Modes (extracted best of `100x-engineer-skill`, zero bloat):** `/mockup` (fast labeled simulation) & `/judge` (fresh-eyes Opus + Playwright ship gate)

### Pack 2: Anti-Slop UI/UX, Web Craft & 3D Assets (Core — Design + Frontend)
5. `ui-ux-pro-max` (`nextlevelbuilder/ui-ux-pro-max-skill`)
6. `frontend-design`, `webapp-testing`, `brand-guidelines`, `theme-factory` (`anthropics/skills` — customized with QIQ AI & W&W brand tokens)
7. `modern-web-guidance` (`GoogleChrome/modern-web-guidance`)
8. `web-design-guidelines`, `composition-patterns`, `react-best-practices` (`vercel-labs/agent-skills`)
9. `sculta` (`wrong-nebula/sculta` — CLI + MCP for `.glb`/`.png` assets; GPL-3.0 boundary enforced)

### Pack 3: Full-Stack, Live Docs, DB & Security (Core — Backend + QPOS + Audits)
10. `Context7` live library docs (`upstash/context7`)
11. `supabase-postgres-best-practices`, `supabase` (`supabase/agent-skills`)
12. `api-design`, `backend-patterns` (`affaan-m/everything-claude-code` — cherry-picked only)
13. `insecure-defaults`, `sharp-edges`, `static-analysis`, `differential-review`, `property-based-testing`, `spec-to-code-compliance` (`trailofbits/skills` — cherry-picked, excluding blockchain-only tools)

### Pack 4: AI Engineering, MCP & n8n Automation (Core — AI & Integrations)
14. `n8n-skills` official pack (`n8n-io/skills`)
15. `mcp-builder`, `claude-api`, `skill-creator` (`anthropics/skills`)

### Pack 5: GTM, SEO, Copywriting, Sales & Executive Docs (Core — W&W + 12 Diagram Agents)
16. `seo-audit`, `ai-seo`, `schema` (`coreyhaines31/marketingskills`)
17. `copywriting`, `copy-editing`, `cro`, `content-strategy`, `social` (`coreyhaines31/marketingskills`)
18. `sales-enablement`, `cold-email`, `revops`, `analytics` (`coreyhaines31/marketingskills`)
19. `docx`, `pdf`, `pptx`, `xlsx` (`anthropics/skills`) + `anthropics/knowledge-work-plugins` ops/sales patterns

### Companion MCPs & Cost-Control Plugin (Deferred via `ENABLE_TOOL_SEARCH=true` — Zero Turn-1 Bloat)
- **Context7 MCP** (`upstash/context7`)
- **Playwright MCP** (`@playwright/mcp`)
- **Sculta MCP** (`wrong-nebula/sculta`)
- **Supabase MCP** (per-project when Postgres/Supabase is used)
- **Google Workspace MCP** (`uvx workspace-mcp` in Private Ops Workspace)
- **Microsoft TokenEconomizer** (`microsoft/TokenEconomizer`, optional per-machine Claude Code + Codex plugin for multi-session dev repos: micro-skills + unused tool pruning + failure-loop guard; avoid aggressive tool pruning in `company-ops/`)

---

## 4. Token-Efficient Harness & 3-Tier Model Routing Standard

Adapted from modern Claude Code best practices + the 8-component taxonomy of `google-research/harness2`:

| Harness Component | Company Standard in `e:\ecosystem` | Why (Eliminates Cons) |
|---|---|---|
| **1. Main Head & Planning** | **Opus (`high` / `opusplan`)** for planning, architecture, `/judge`, **#06 Executive Intelligence**, **#07 Proposal Generation**. | High-leverage reasoning only where mistakes are costly. |
| **2. Build & Creative Workers** | **Sonnet** for feature implementation, anti-slop UI craft, **#04 Email**, **#05 Meeting Prep**, **#09 Content Strategy**, **#10 SEO**, **#11 Repurposing**. | Avoids Haiku coding/UI errors that force expensive Opus retries. |
| **3. Fast Read & Triage Workers** | **Haiku** (`CLAUDE_CODE_SUBAGENT_MODEL=haiku`) for read-only repo search, log parsing, **#01 Inbound Qualification**, **#02 Business Intent**, **#03 CRM Sync**, **#12 Publish Receipt**. | 15x–40x cheaper on bounded extraction/triage; prompts kept <100K tokens. |
| **4. Compaction & Context** | `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70` (standard 200K window) or `45` (if running `1M` window) + mandatory `/clear` between unrelated tasks. | Stops context rot without wiping active edits prematurely. |
| **5. Lazy Tool Loading & Scripts** | `ENABLE_TOOL_SEARCH=true` + "Script over Chat" rule (process logs/HTML/CSVs via Python/Node script, print summary only). | Saves 20K–40K upfront MCP tokens and >90% on log parsing. |
| **6. Slim Instructions & Rules** | Root `CLAUDE.md` <200 lines + path-scoped `.claude/rules/` (UI, backend, GTM, QPOS) + progressive-disclosure `SKILL.md`s. | Zero wasted tokens on irrelevant domains. |
| **7. Deterministic Hooks** | `PostToolUse` / `Stop` hooks run format, typecheck, tests, and secret/evidence checks automatically before completion. | 0 LLM tokens spent asking Claude to remember checks. |
| **8. Offline Experience Reflector & Cost Control** | Weekly/post-mortem `/retro` using `skill-creator` + optional `microsoft/TokenEconomizer` on multi-session dev repos. | Compounds reliability and cuts repeat session/loop waste by ~18.4%–30.9% without live probing cost. |

---

## 5. Next Step After Our Final Discussion

Once we wrap up your remaining questions/thoughts:
1. Build the unified `e:\ecosystem` Claude Code plugin (`.claude-plugin/plugin.json` + `marketplace.json`), project starter `.claude/` template, slim `CLAUDE.md`, path-scoped `.claude/rules/`, and deterministic hooks.
2. Install & wire the curated skill stack + `/mockup`, `/judge`, and `/retro` commands.
3. Build all **12 `IN / DO / OUT / GATE` agents** from your diagram in `.claude/agents/` with role-matched model tiers (`opus` / `sonnet` / `haiku`), plain-English slash commands for non-technical staff, and pluggable file + MCP interfaces.
