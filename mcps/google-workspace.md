# Google Workspace & Analytics Setup Guide (Phase 4)

Our ecosystem connects **Gmail, Google Docs, Google Sheets, Google Drive, and Google Calendar** directly into the Private Ops Workspace (`company-ops/`) via MCP — while keeping offline `.ecosystem/` markdown/JSONL fallback ready whenever unauthenticated or offline.

## 1. Prerequisites
- `uv` / `uvx` installed (verified available on Windows at `%USERPROFILE%\.local\bin\uvx.exe`)
- Google Cloud project with OAuth 2.0 Desktop/Web credentials (`GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET`)

## 2. Enable in Your Private Ops Workspace
1. From the toolkit repository root, bootstrap the isolated Ops Workspace with Google Workspace enabled:
   ```powershell
   powershell -File scripts/init-ops-workspace.ps1 -Target ../company-ops -WithGoogleWorkspace
   ```
2. Copy `.env.example` from the toolkit root to `../company-ops/.env` (gitignored) and fill `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET`.
3. Keep `ENABLE_TOOL_SEARCH=true` in `.claude/settings.json` so Google Workspace tool schemas load lazily on demand instead of consuming turn-1 tokens.

## 3. Recommended Least-Privilege Rollout
- **Week 1 (Read-Only Pilot):** Enable read scopes first for Calendar, Drive, Docs, Sheets, and Gmail search (`Agent 05 Meeting Prep`, `Agent 06 Executive Intelligence`, `Agent 10 SEO Intelligence`).
- **Week 2 (Drafting Only):** Allow creating Google Doc proposals (`Agent 07`) and Gmail *drafts* (`Agent 04`) — never direct send without human `GATE` approval.
- **Google Search Console & GA4:** Export weekly CSV/JSON snapshots into `<company-ops>/.ecosystem/inbox/` and let `Agent 06` / `Agent 10` process them via Python scripts (`Script Over Chat`).

## 4. Agent-to-Google Connector Map
- **Gmail:** Agent 01 (Inbound intake), Agent 04 (Approved email drafts & reply/bounce/opt-out suppression), Agent 05 (Permitted account threads)
- **Google Calendar:** Agent 05 (Confirmed discovery meeting lookup & agenda prep)
- **Google Drive & Docs:** Agent 05 (Account brief), Agent 07 (Versioned proposal packet), Agent 09 (Editorial brief), Agent 11 (Approved asset lineage)
- **Google Sheets:** Agent 03 (CRM reconciliation tracker), Agent 06 (KPI snapshots & evidence drill-down), Agent 10 (SEO crawl/conversion backlog)

## 5. Security & Isolation Guardrails
1. Never store exported Gmail threads, Drive docs, or client pricing sheets inside client engineering Git repositories.
2. External sends (Gmail) and site updates require an explicit human approval receipt validated by `python scripts/gate-check.py approval ...`.
