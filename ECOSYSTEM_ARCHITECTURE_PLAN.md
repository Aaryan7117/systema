# QIQ AI & W&W — Interconnected Cross-Harness Ecosystem Architecture Plan

> **Purpose:** Blueprint for building one unified, token-efficient, zero-drift AI ecosystem in `e:\ecosystem` that interconnects **Execution Harnesses** (Claude Code, Codex CLI, Gemini CLI / Antigravity), **Chat & Research Systems** (ChatGPT Projects/Custom GPTs, Gemini Web/Gems), **Google Workspace** (Gmail, Docs, Sheets, Drive, Calendar), and a **Private Operations Bus** — empowering **Developers**, **Designers**, and **Non-Technical / GTM / Ops** members simultaneously.

---

## 1. Core Architectural Principle: Write Once, Compile Everywhere, Isolate Client Data

Instead of maintaining separate incompatible prompts/skills for Claude Code, Codex, Gemini, and ChatGPT — or mixing private CRM/sales data inside software project repos — we split the ecosystem into **two clean layers**:

1. **`e:\ecosystem` (Shareable Company Toolkit Repo — Safe for Git & Client Dev Projects)**
   - Holds the **single canonical source of truth** (`canonical/` + portable `.agents/skills/`).
   - Runs a deterministic compiler (`scripts/sync-ecosystem.py`) that auto-generates native configs for **Claude Code**, **Codex CLI**, **Gemini CLI / Antigravity**, and **ChatGPT/Gemini Gems** — so you edit once and never get drift.
2. **Private Ops Workspace (e.g., `e:\company-ops` — Separate Private Folder / Repo)**
   - Holds live operational records: `.ecosystem/` (`inbox/`, `handoffs/`, `evidence-ledgers/`, `approvals/`, `receipts/`) + connected Google Workspace exports.
   - Keeps leads, client pricing, approvals, and outreach logs strictly isolated from engineering and client Git repositories.

---

## 2. How Every System Interconnects & Coexists

```mermaid
flowchart LR
    subgraph Chat["Layer 1: Research & Strategy Chat"]
        GPT["ChatGPT Custom GPTs / Projects"]
        Gem["Gemini Web / Gems"]
    end

    subgraph Ops["Layer 2: Private Ops Bus + Google Ecosystem"]
        Inbox[".ecosystem/inbox & handoffs"]
        Ledger[".ecosystem/evidence-ledgers & approvals"]
        GWS["Google Workspace (Gmail, Docs, Sheets, Drive, Calendar)"]
    end

    subgraph Harness["Layer 3: Execution Harnesses (Skills + Agents + Hooks)"]
        CC["Claude Code (.claude-plugin / .claude)"]
        Codex["Codex CLI (.codex / AGENTS.md)"]
        GCLI["Gemini CLI & Antigravity (.gemini / extension)"]
    end

    subgraph Targets["Layer 4: Deliverables"]
        Code["Client Apps, QPOS, n8n, 3D/UI"]
        GTM["12 GTM Outputs (Proposals, SEO, CRM, Social)"]
    end

    GPT -->|"Structured Handoff Packet"| Inbox
    Gem -->|"Structured Handoff Packet"| Inbox
    Inbox --> CC
    Inbox --> Codex
    Inbox --> GCLI
    CC <-->|"Read/Write via MCP + Gate Check"| Ledger
    Codex <-->|"Read/Write via AGENTS.md"| Ledger
    GCLI <-->|"Read/Write via GEMINI.md"| Ledger
    Ledger <-->|"Google Workspace Adapters"| GWS
    CC --> Code
    Codex --> Code
    CC --> GTM
    GCLI --> GTM
```

### How Coexistence Works in Practice
1. **Chat Systems (ChatGPT & Gemini Web) = Research, Ideation & Strategy**
   - Non-technical staff and strategists use our pre-packaged **Chat Packs** (system instructions + company context + Handoff Schema).
   - Output is never vague prose — every research/strategy chat ends with a standardized **Handoff Packet** (`YAML`/`Markdown` block) containing source URLs, evidence tags, unknowns, and target agent ID.
2. **Execution Harnesses (Claude Code, Codex CLI, Gemini CLI / Antigravity) = Building, Automating & Verified Execution**
   - All execution harnesses read the exact same portable **`.agents/skills/`** standard (`agentskills.io`) and **`AGENTS.md`** context.
   - Native adapters expose subagents, slash commands, MCP servers, and deterministic hooks per harness.
   - **Cross-CLI Coexistence:** Developers can run Claude Code and Codex in parallel on the same repository using isolated **Git worktrees** (`claude -w` / `git worktree`), or use one harness to build and the other as an independent **`/judge` second-opinion reviewer**.
3. **Google Workspace + `.ecosystem/` Bus = Live Operational Memory**
   - Pluggable MCP/CLI adapters connect **Gmail, Google Docs, Google Sheets, Google Drive, and Google Calendar** directly into the 12 workflow agents (with local `.ecosystem/` markdown/JSONL fallback when offline or unconfigured).

---

## 3. Repository Blueprint (`e:\ecosystem`)

```text
e:\ecosystem\
├── QIQ_AI_Company_Context.md          # Existing QIQ AI evidence & brand brief
├── WandW_Company_Context.md           # Existing W&W evidence & brand brief
├── SKILLS_SHORTLIST_REVIEW.md         # Curated skill stack & rules (approved spec)
├── ECOSYSTEM_ARCHITECTURE_PLAN.md     # This master blueprint
│
├── .agents\
│   └── skills\                        # PORTABLE CORE (read by Claude, Codex, Gemini, Antigravity)
│       ├── superpowers\               # Installed/curated daily dev workflow skills
│       ├── ui-ux-pro-max\             # Design intelligence & token generation
│       ├── frontend-design\           # Anti-slop UI craft
│       ├── modern-web-guidance\       # Chrome native CSS/HTML/CWV guidance
│       ├── vercel-web-design\         # React composition & Web Interface Guidelines
│       ├── webapp-testing\            # Playwright visual & functional QA
│       ├── sculta\                    # Headless Rust 3D GLB/PNG asset skill (GPL-isolated)
│       ├── context7\                  # Live version-accurate library docs
│       ├── supabase-postgres\         # Postgres & RLS guardrails
│       ├── api-backend\               # REST idempotency & backend patterns
│       ├── security-audit\            # Trail of Bits insecure-defaults, sharp-edges, static analysis
│       ├── n8n-official\              # Official n8n workflow/expression/AI-node skills
│       ├── mcp-builder\               # Custom MCP server authoring
│       ├── claude-api\                # Anthropic SDK patterns
│       ├── skill-creator\             # Internal skill authoring & offline /retro
│       ├── marketingskills\           # SEO, AEO/AI-SEO, schema, copywriting, CRO, sales, RevOps
│       └── company-modes\             # Custom: mockup, judge, retro, handoff-validator
│
├── canonical\                         # SINGLE SOURCE OF TRUTH (edited here; compiled outward)
│   ├── rules\
│   │   ├── core-company.md            # Evidence boundaries, zero-hallucination, script-over-chat
│   │   ├── dev-workflow.md            # Plan -> worktree -> TDD -> debug -> verify rules
│   │   ├── design-qiq-tech.md         # QIQ AI Linear/Vercel/Stripe technical UI rules
│   │   ├── design-ww-editorial.md     # W&W editorial typography & creative rules
│   │   └── gtm-gates.md               # Human-approval, provenance & no-invented-metrics rules
│   ├── agents\
│   │   ├── 01-inbound-qualification.yaml
│   │   ├── 02-business-intent-monitoring.yaml
│   │   ├── 03-crm-synchronization.yaml
│   │   ├── 04-email-and-followup.yaml
│   │   ├── 05-sales-meeting-preparation.yaml
│   │   ├── 06-executive-intelligence.yaml
│   │   ├── 07-proposal-generation.yaml
│   │   ├── 08-linkedin-preparation.yaml
│   │   ├── 09-content-research-strategy.yaml
│   │   ├── 10-seo-intelligence.yaml
│   │   ├── 11-content-repurposing.yaml
│   │   ├── 12-approved-social-publishing.yaml
│   │   └── engineering\               # Dev & Design specialists: planner, ui-crafter, judge, security
│   ├── commands\                      # Plain-English entrypoints (/qualify, /proposal, /mockup, /judge...)
│   └── schemas\
│       ├── handoff-packet.schema.json # Shared schema connecting ChatGPT/Gemini <-> Harnesses
│       ├── evidence-ledger.schema.json
│       └── approval-receipt.schema.json
│
├── .claude-plugin\                    # GENERATED: Claude Code Plugin + Marketplace manifests
├── .claude\                           # GENERATED: CLAUDE.md, agents/*.md, commands/*.md, rules/, settings.json hooks
├── .codex-plugin\                     # GENERATED: Codex plugin manifest
├── .codex\                            # GENERATED: AGENTS.md, config.toml, agents/*.toml
├── gemini-extension.json              # GENERATED: Gemini CLI / Antigravity extension manifest
├── .gemini\                           # GENERATED: GEMINI.md, agents/*.md, commands/*.toml
├── chat-packs\                        # GENERATED: Ready-to-paste ChatGPT GPTs & Gemini Gems packs
│   ├── chatgpt\
│   └── gemini-gems\
│
├── mcps\
│   ├── mcp-profiles.json              # Core Dev (Context7, Playwright, Sculta), DB (Supabase), Google Workspace
│   └── google-workspace.md            # Setup & auth guide for Gmail, Docs, Sheets, Drive, Calendar
│
├── templates\
│   └── project-starter\               # Copy/sync into any client project in 1 command
│
└── scripts\
    ├── sync-ecosystem.py              # Compiles canonical/ -> Claude, Codex, Gemini, Chat Packs
    ├── install-skills.ps1             # Installs/pins verified upstream skills into .agents/skills/
    ├── init-project.ps1               # Installs toolkit into a client repo (Claude + Codex + Gemini ready)
    ├── init-ops-workspace.ps1         # Initializes private Ops folder (e.g. e:\company-ops)
    └── gate-check.py                  # Deterministic validator for Handoff Packets, hashes & GATEs
```

---

## 4. Abstract Model Tiering (Compiles Cleanly Across Harnesses)

Every canonical agent declares a **role tier** (`architect`, `builder`, or `scanner`) instead of hardcoding one vendor's model name. The compiler maps it automatically:

| Abstract Tier | Purpose | Claude Code | Codex CLI | Gemini CLI / Antigravity |
|---|---|---|---|---|
| **`architect`** | Planning, system design, `/judge`, `#06 Executive Intelligence`, `#07 Proposal Generation` | `opus` (`high` / `opusplan`) | Flagship coding/reasoning model (`high` effort) | Gemini `pro` |
| **`builder`** | Feature implementation, UI craft, `#04 Email`, `#05 Meeting Prep`, `#09 Content`, `#10 SEO`, `#11 Repurposing` | `sonnet` | Standard coding model (`medium` effort) | Gemini `flash` |
| **`scanner`** | Read-only repo search, log/crawl triage, `#01 Inbound`, `#02 Intent`, `#03 CRM Sync`, `#12 Publish Receipt` | `haiku` (<100K prompts) | Mini / fast model (`low` effort) | Gemini `flash-lite` |

### Cross-Harness Token Efficiency Rules
- **Context & Compaction:** `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70` (standard 200K) or `45` (1M windows); mandatory `/clear` between unrelated tasks.
- **Deferred MCP Loading:** `ENABLE_TOOL_SEARCH=true` so Context7, Playwright, Sculta, Supabase, and Google Workspace schemas never bloat turn 1.
- **Deterministic Hooks (0 LLM Tokens):** Formatters, typecheckers, test runners, GPL-3.0 `sculta` boundary guard, and `gate-check.py` run via shell hooks — never as prompt reminders.
- **Script Over Chat:** Large logs, crawl dumps, CSVs, and Google Sheet exports are processed by Python/Node scripts returning concise summaries only.

---

## 5. How the 12 Diagram Agents Connect Across Chat, Harnesses & Google Workspace

| # | Agent Name | Best Entry Point(s) | Tier | Linked Skills & Connectors | Hard `GATE` Rule (Deterministic + Prompt) |
|---|---|---|---|---|---|
| **01** | **Inbound qualification** | Harness (Claude/Codex) | `scanner` | `sales-enablement` · Gmail / Forms MCP | Check consent; ambiguous needs route to clarification task |
| **02** | **Business intent monitoring** | Gemini Gem / ChatGPT → Harness | `scanner` | `marketingskills` · Drive / Docs | Require dated source provenance; unverified signals block outreach |
| **03** | **CRM synchronization** | Harness | `scanner` | `revops`, `api-design` · CRM MCP / Sheets | Version check + idempotent key; conflicts require reconciliation |
| **04** | **Email and follow-up** | Harness | `builder` | `copywriting`, `cold-email` · Gmail MCP | Human approval required; reply/opt-out/bounce stops sequence |
| **05** | **Sales meeting preparation** | Gem / ChatGPT + Harness | `builder` | `sales-enablement`, `docx` · Calendar, Drive, Gmail | Scope retrieval strictly; conflicting facts marked uncertain |
| **06** | **Executive intelligence** | Harness + Gem | `architect` | `analytics`, `xlsx` · Sheets, Drive | **No invented metrics;** missing data stays visibly incomplete |
| **07** | **Proposal generation** | Harness | `architect` | `sales-enablement`, `docx`/`pdf` · Docs, Sheets | Human approves commitments; stale price/availability forces refresh |
| **08** | **LinkedIn preparation** | Gem / ChatGPT + Harness | `builder` | `copywriting`, `social` · Drive / Docs | Human-led personal engagement only; auto-DM/bot actions blocked |
| **09** | **Content research & strategy** | Gem / ChatGPT → Harness | `builder` | `content-strategy`, `copywriting` · Docs, Drive | Editorial review required; weak/unverified claims return to research |
| **10** | **SEO intelligence** | Harness | `builder` | `seo-audit`, `ai-seo`, `schema`, `modern-web` · Sheets | Approve site changes; absent inventory cannot imply availability |
| **11** | **Content repurposing** | Harness | `builder` | `copy-editing`, `social`, `sculta` · Docs, Drive | Recheck altered claims; missing asset rights block release |
| **12** | **Approved social publishing** | Harness | `scanner` | `social` · `gate-check.py` · Drive / Provider API | **SHA-256 hash-bind approval** to exact payload; verify receipt ID |

---

## 6. Cross-Tool Workflow Example (End-to-End Coexistence)

1. **Strategy / Research (Non-Tech Member in Gemini Gem or ChatGPT):**
   - Runs the *W&W / QIQ AI Research Gem* on a UAE hospitality prospect → outputs a validated **Handoff Packet** (with citations, unknowns, and recommended audit angle).
2. **Meeting Prep & Proposal (Harness — Claude Code):**
   - Drops packet into `e:\company-ops\.ecosystem\inbox\` → runs `/meeting-prep` (**Agent 05**, reading Google Calendar + Gmail + Drive) → after discovery call, runs `/proposal` (**Agent 07**, Opus `architect`, pulling approved package ranges & generating a Google Doc / `.docx` packet marked with exact scope assumptions).
3. **Engineering & Design Execution (Developers + Designers in Claude Code & Codex):**
   - Runs `init-project.ps1` in the client project repo → Claude Code (`opusplan`) plans architecture, builds UI with `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` + `sculta` 3D assets, verifies live in Playwright (`webapp-testing`), and calls Codex CLI (or a second Opus subagent) via `/judge` for an independent adversarial review before shipping.
4. **Continuous Improvement (`harness2` Offline Reflector Pattern):**
   - Whenever any agent hits a bug, AI-slop UI issue, or `GATE` catch, the team runs `/retro` (`skill-creator`) once to update `canonical/rules/`, hooks, or skills — and `sync-ecosystem.py` propagates the fix across Claude Code, Codex, Gemini, and Chat Packs automatically.

---

## 7. Phased Implementation Plan

### Phase 1: Canonical Core, Compiler & Portable Skills (`e:\ecosystem`)
- Scaffold `canonical/`, `.agents/skills/`, `scripts/`, `templates/`, and `mcps/`.
- Write `scripts/install-skills.ps1` to pull and pin our verified upstream skill repos cleanly (applying our anti-bloat cherry-picking rules so we don't dump 328-skill collections).
- Write `scripts/sync-ecosystem.py` + `scripts/gate-check.py` and generate native adapters for **Claude Code** (`.claude-plugin/`, `.claude/`), **Codex CLI** (`.codex-plugin/`, `.codex/`, `AGENTS.md`), **Gemini CLI / Antigravity** (`gemini-extension.json`, `.gemini/`, `GEMINI.md`), and **Chat Packs** (`chat-packs/`).

### Phase 2: Engineering & Design Guardrails + Custom Modes
- Build `canonical/rules/` (company truth boundaries, QIQ AI tech vs W&W editorial design standards, dev workflow, GPL-3.0 `sculta` boundary).
- Build custom company modes in `.agents/skills/company-modes/`:
  - `/mockup` (fast clickable concept stamped `UNREVIEWED / SIMULATION`)
  - `/judge` (fresh-eyes Opus/Codex cross-review + Playwright visual check)
  - `/retro` (offline Harness²-style lesson → rule/skill updater)
- Configure deterministic `PostToolUse` / `Stop` hooks + `ENABLE_TOOL_SEARCH=true` + `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70`.
- Build `scripts/init-project.ps1` + `templates/project-starter/` so any developer initializes a new client project in 10 seconds.

### Phase 3: The 12 `IN / DO / OUT / GATE` Agents + Chat Packs + Private Ops Workspace
- Author all **12 canonical agents** (`01` through `12`) with strict `IN / DO / OUT / GATE`, owner/KPI metadata, abstract model tiers (`architect`/`builder`/`scanner`), and plain-English slash commands (`/qualify`, `/intent`, `/crm-sync`, `/followup`, `/meeting-prep`, `/exec-brief`, `/proposal`, `/linkedin-prep`, `/content-brief`, `/seo-audit`, `/repurpose`, `/publish-social`).
- Generate **ChatGPT Custom GPT / Project** and **Gemini Gem** packs (`chat-packs/`) for research/strategy workflows (`#02`, `#05`, `#06`, `#08`, `#09`, plus client discovery).
- Create `scripts/init-ops-workspace.ps1` to initialize the separate private Operations folder (`e:\company-ops` with `.ecosystem/` folders + gitignore/security hygiene).

### Phase 4: Google Workspace Adapters & Company Pilot Verification
- Wire pluggable **Google Workspace MCP/CLI adapters** (Gmail, Docs, Sheets, Drive, Calendar) into `mcps/` with offline `.ecosystem/` fallback.
- Run end-to-end verification tests:
  1. `sync-ecosystem.py` validates zero missing refs/schemas across Claude Code, Codex, Gemini, and Chat Packs.
  2. `gate-check.py` proves `GATE` blocks fail closed (missing consent, unverified metrics, stale proposal price, mismatched social approval hash).
  3. Pilot one **Engineering/Design build** + one **Chat-to-Harness GTM flow**.

---

## Ready to Execute
Approve this architecture plan, and I will immediately execute **Phase 1 → Phase 4** step by step inside `e:\ecosystem`.
