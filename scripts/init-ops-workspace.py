#!/usr/bin/env python3
"""Initialize a separate Private Operations Workspace for QIQ AI & W&W's 12 GTM/Ops agents.

Keeps live leads, CRM records, proposals, evidence ledgers, and hash-bound approvals
strictly separated from engineering and client Git repositories.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from ecosystem_common import ECOSYSTEM_ROOT, copy_dir_clean, ensure_gitignore, link_or_copy_skills

OPS_SUBDIRS = [
    ".ecosystem/inbox",
    ".ecosystem/handoffs",
    ".ecosystem/evidence-ledgers",
    ".ecosystem/approvals",
    ".ecosystem/receipts",
    ".ecosystem/archive",
]


def render_ops_context(harness: str) -> str:
    return f"""# QIQ AI & W&W Private Operations Workspace ({harness})

> Bootstrapped from `{ECOSYSTEM_ROOT.name}` toolkit. Keep this workspace PRIVATE — never copy `.ecosystem/` data into client dev repos.

## 1. Role & Evidence Discipline
- Follow [QIQ_AI_Company_Context.md](./QIQ_AI_Company_Context.md) and [WandW_Company_Context.md](./WandW_Company_Context.md).
- Every claim, KPI, price, and outreach action MUST obey its `IN / DO / OUT / GATE` contract (`gtm-gates.md`).
- Validate Handoff Packets, Evidence Ledgers, and Hash-Bound Approvals using `python scripts/gate-check.py`.

## 2. Plain-English Commands (Workflows 01–12)
- `/qualify` (01 Inbound Qualification) · `/intent` (02 Business Intent) · `/crm-sync` (03 CRM Sync)
- `/followup` (04 Email & Follow-Up) · `/meeting-prep` (05 Meeting Prep) · `/exec-brief` (06 Executive Intelligence)
- `/proposal` (07 Proposal Generation) · `/linkedin-prep` (08 LinkedIn Prep) · `/content-brief` (09 Content Strategy)
- `/seo-audit` (10 SEO Intelligence) · `/repurpose` (11 Content Repurposing) · `/publish-social` (12 Social Publishing)

## 3. Workspace Bus Folders
- `.ecosystem/inbox/` — Drop Handoff Packets exported from ChatGPT or Gemini Gems here.
- `.ecosystem/handoffs/` — Validated briefs routed between agents.
- `.ecosystem/evidence-ledgers/` — Source-verified claim and KPI records.
- `.ecosystem/approvals/` — Signed SHA-256 human approval receipts.
- `.ecosystem/receipts/` — CRM write receipts and email/social provider IDs.
"""


def render_ops_readme() -> str:
    return f"""# QIQ AI & W&W Operations HQ — Quick Start for Team Members

## For Non-Technical / GTM / Sales / Marketing Staff
1. **Research in ChatGPT or Gemini Gems:** Paste a pack from `{ECOSYSTEM_ROOT.name}/chat-packs/`, run your research, and save the JSON Handoff Packet into `.ecosystem/inbox/`.
2. **Execute with Safety Gates:** Open Claude Code, Codex, or Gemini CLI in this folder and run any plain-English command:
   - `/qualify`, `/intent`, `/crm-sync`, `/followup`, `/meeting-prep`, `/exec-brief`
   - `/proposal`, `/linkedin-prep`, `/content-brief`, `/seo-audit`, `/repurpose`, `/publish-social`
3. **Approve Before External Send:** Agents 04 (Email), 07 (Proposals), 10 (Site Changes), and 12 (Social Publishing) block until a human approval receipt passes `python scripts/gate-check.py approval ...`.
"""


def init_ops_workspace(target: Path, with_google_workspace: bool = False, link_skills: bool = False) -> dict[str, str]:
    target = target.resolve()
    target.mkdir(parents=True, exist_ok=True)

    for rel in OPS_SUBDIRS:
        (target / rel).mkdir(parents=True, exist_ok=True)

    # Copy company context docs & gate-check script so agents work standalone
    for fname in ("QIQ_AI_Company_Context.md", "WandW_Company_Context.md"):
        shutil.copy2(ECOSYSTEM_ROOT / fname, target / fname)

    (target / "scripts").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ECOSYSTEM_ROOT / "scripts" / "gate-check.py", target / "scripts" / "gate-check.py")

    (target / "README.md").write_text(render_ops_readme(), encoding="utf-8", newline="\n")
    (target / "CLAUDE.md").write_text(render_ops_context("Claude Code"), encoding="utf-8", newline="\n")
    (target / "AGENTS.md").write_text(render_ops_context("Codex / Antigravity / Cross-Harness"), encoding="utf-8", newline="\n")
    (target / "GEMINI.md").write_text(render_ops_context("Gemini CLI"), encoding="utf-8", newline="\n")

    skills_mode = link_or_copy_skills(
        ECOSYSTEM_ROOT / ".agents" / "skills",
        target / ".agents" / "skills",
        use_link=link_skills,
    )

    copy_dir_clean(ECOSYSTEM_ROOT / ".claude" / "rules", target / ".claude" / "rules")
    copy_dir_clean(ECOSYSTEM_ROOT / ".claude" / "agents", target / ".claude" / "agents")
    copy_dir_clean(ECOSYSTEM_ROOT / ".claude" / "commands", target / ".claude" / "commands")
    copy_dir_clean(ECOSYSTEM_ROOT / ".codex", target / ".codex")
    copy_dir_clean(ECOSYSTEM_ROOT / ".gemini", target / ".gemini")

    cfg = json.loads((ECOSYSTEM_ROOT / "canonical" / "ecosystem.config.json").read_text(encoding="utf-8"))
    (target / ".claude" / "settings.json").write_text(
        json.dumps({"env": cfg["harnesses"]["claude"]["env"]}, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    mcps_cfg = json.loads((ECOSYSTEM_ROOT / "mcps" / "mcp-profiles.json").read_text(encoding="utf-8"))
    mcp_servers = {
        "context7": mcps_cfg["profiles"]["core-dev"]["context7"],
        "playwright": mcps_cfg["profiles"]["core-dev"]["playwright"],
    }
    if with_google_workspace:
        mcp_servers["google-workspace"] = mcps_cfg["profiles"]["google-workspace"]["google-workspace"]

    (target / ".mcp.json").write_text(
        json.dumps({"mcpServers": mcp_servers}, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (target / ".gemini" / "settings.json").write_text(
        json.dumps(
            {
                "contextFileName": "GEMINI.md",
                "model": cfg["harnesses"]["gemini"]["models"]["architect"],
                "mcpServers": mcp_servers,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
        newline="\n",
    )

    ensure_gitignore(target)

    return {
        "target": str(target),
        "skills_mode": skills_mode,
        "google_workspace": str(with_google_workspace),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap a separate Private Operations Workspace")
    parser.add_argument("--target", required=True, type=Path, help="Private Ops directory (e.g., ../company-ops)")
    parser.add_argument("--with-google-workspace", action="store_true", help="Include Google Workspace MCP connector in .mcp.json")
    parser.add_argument("--link-skills", action="store_true", help="Use directory junction/symlink for .agents/skills")
    args = parser.parse_args()

    result = init_ops_workspace(
        target=args.target,
        with_google_workspace=args.with_google_workspace,
        link_skills=args.link_skills,
    )
    print(
        f"OPS WORKSPACE INITIALIZED: {result['target']} "
        f"(skills={result['skills_mode']}, google_workspace={result['google_workspace']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
