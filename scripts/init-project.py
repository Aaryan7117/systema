#!/usr/bin/env python3
"""Initialize any client engineering/design repository with the QIQ AI & W&W toolkit."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from ecosystem_common import (
    ECOSYSTEM_ROOT,
    _remove_path,
    copy_dir_clean,
    copy_selected_files,
    ensure_gitignore,
    link_or_copy_skills,
)

ENG_COMMANDS = {"judge", "mockup", "retro"}


def render_project_context(company: str, harness: str) -> str:
    if company == "qiq":
        brand_line = (
            "- **Visual & Engineering Mode (QIQ AI):** Technical precision inspired by Linear / Vercel / Stripe "
            "(`#0A0D12`, `#F4F7FC`, `#79A8FF`, `#26364E`). See `.claude/rules/design-qiq-tech.md`."
        )
    elif company == "ww":
        brand_line = (
            "- **Visual & Growth Mode (Why & Whatever):** Editorial typography (`Space Grotesk` + `Inter`), "
            "Obsidian `#101110`, Ivory `#F5F4EF`, Accent `#B9E78A`. See `.claude/rules/design-ww-editorial.md`."
        )
    else:
        brand_line = (
            "- **Visual Mode (Joint QIQ AI + W&W):** Use `.claude/rules/design-qiq-tech.md` for app/BI surfaces "
            "and `.claude/rules/design-ww-editorial.md` for brand/marketing pages."
        )

    return f"""# Project AI Instructions ({harness})

> Bootstrapped from `{ECOSYSTEM_ROOT.name}` toolkit (`company={company}`).

## 1. Core Operating Rules
{brand_line}
- **Zero Fabrication:** Never invent metrics, client names, testimonials, certifications, or pricing. Stamp prototypes `UNREVIEWED / SIMULATION`.
- **Verify Before Coding:** Use `context7` (or inspect installed dependencies) before writing code against external SDKs/frameworks.
- **Anti-Slop UI:** Run `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` before building UI; verify desktop + mobile in Playwright (`webapp-testing`) before completion.
- **Sculta GPL-3.0 Firewall:** Invoke `sculta` via CLI/MCP only to generate `.glb`/`.png` assets; never embed Sculta source code inside proprietary binaries.
- **Ops Isolation:** Never store live CRM/leads/pricing inside this repo.

## 2. Commands & Specialists
- `/mockup <idea>` -> fast clickable prototype marked `UNREVIEWED / SIMULATION`
- `/judge [scope]` -> fresh-eyes `eng-judge` audit (logic + security + Playwright UI)
- Subagents: `eng-architect` (Opus), `eng-builder` (Sonnet), `eng-ui-designer` (Sonnet), `eng-scanner` (Haiku, read-only), `eng-judge` (Opus, read-only)

## 3. Token & Verification Discipline
1. Process large logs/CSVs/HTML via Python/Node script (`Script Over Chat`).
2. Run `/clear` between unrelated tasks.
3. Never claim "done" without running tests/typecheck/build checks after the final edit.
"""


def init_project(
    target: Path,
    company: str,
    with_supabase: bool = False,
    link_skills: bool = False,
    with_sculta: bool = True,
    with_gtm: bool = False,
) -> dict[str, str]:
    target = target.resolve()
    target.mkdir(parents=True, exist_ok=True)

    (target / "CLAUDE.md").write_text(render_project_context(company, "Claude Code"), encoding="utf-8", newline="\n")
    (target / "AGENTS.md").write_text(render_project_context(company, "Codex / Antigravity / Cross-Harness"), encoding="utf-8", newline="\n")
    (target / "GEMINI.md").write_text(render_project_context(company, "Gemini CLI"), encoding="utf-8", newline="\n")

    skills_mode = link_or_copy_skills(
        ECOSYSTEM_ROOT / ".agents" / "skills",
        target / ".agents" / "skills",
        use_link=link_skills,
    )

    rules_keep = {"core-company.md", "dev-workflow.md"}
    if company in {"qiq", "joint"}:
        rules_keep.add("design-qiq-tech.md")
    if company in {"ww", "joint"}:
        rules_keep.add("design-ww-editorial.md")

    claude_rules_dir = target / ".claude" / "rules"
    claude_rules_dir.mkdir(parents=True, exist_ok=True)
    for rname in sorted(rules_keep):
        shutil.copy2(ECOSYSTEM_ROOT / "canonical" / "rules" / rname, claude_rules_dir / rname)

    if with_gtm:
        copy_dir_clean(ECOSYSTEM_ROOT / ".claude" / "agents", target / ".claude" / "agents")
        copy_dir_clean(ECOSYSTEM_ROOT / ".claude" / "commands", target / ".claude" / "commands")
    else:
        copy_selected_files(
            ECOSYSTEM_ROOT / ".claude" / "agents",
            target / ".claude" / "agents",
            lambda p: p.name.startswith("eng-") and p.suffix == ".md",
        )
        copy_selected_files(
            ECOSYSTEM_ROOT / ".claude" / "commands",
            target / ".claude" / "commands",
            lambda p: p.stem in ENG_COMMANDS and p.suffix == ".md",
        )

    cfg = json.loads((ECOSYSTEM_ROOT / "canonical" / "ecosystem.config.json").read_text(encoding="utf-8"))
    (target / ".claude" / "settings.json").write_text(
        json.dumps({"env": cfg["harnesses"]["claude"]["env"]}, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    if with_gtm:
        copy_dir_clean(ECOSYSTEM_ROOT / ".codex", target / ".codex")
        copy_dir_clean(ECOSYSTEM_ROOT / ".gemini", target / ".gemini")
    else:
        _remove_path(target / ".codex")
        (target / ".codex").mkdir(parents=True, exist_ok=True)
        shutil.copy2(ECOSYSTEM_ROOT / ".codex" / "config.toml", target / ".codex" / "config.toml")
        copy_selected_files(
            ECOSYSTEM_ROOT / ".codex" / "agents",
            target / ".codex" / "agents",
            lambda p: p.name.startswith("eng-") and p.suffix == ".toml",
        )

        _remove_path(target / ".gemini")
        (target / ".gemini").mkdir(parents=True, exist_ok=True)
        if (ECOSYSTEM_ROOT / ".gemini" / "policies").exists():
            copy_dir_clean(ECOSYSTEM_ROOT / ".gemini" / "policies", target / ".gemini" / "policies")
        copy_selected_files(
            ECOSYSTEM_ROOT / ".gemini" / "agents",
            target / ".gemini" / "agents",
            lambda p: p.name.startswith("eng-") and p.suffix == ".md",
        )
        copy_selected_files(
            ECOSYSTEM_ROOT / ".gemini" / "commands",
            target / ".gemini" / "commands",
            lambda p: p.stem in ENG_COMMANDS and p.suffix == ".toml",
        )

    mcps_cfg = json.loads((ECOSYSTEM_ROOT / "mcps" / "mcp-profiles.json").read_text(encoding="utf-8"))
    mcp_servers = {
        "context7": mcps_cfg["profiles"]["core-dev"]["context7"],
        "playwright": mcps_cfg["profiles"]["core-dev"]["playwright"],
    }
    if with_sculta:
        mcp_servers["sculta"] = mcps_cfg["profiles"]["core-dev"]["sculta"]
    if with_supabase:
        mcp_servers["supabase"] = mcps_cfg["profiles"]["database"]["supabase"]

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
        "company": company,
        "skills_mode": skills_mode,
        "mcp_count": str(len(mcp_servers)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap a client project with the QIQ AI & W&W toolkit")
    parser.add_argument("--target", required=True, type=Path, help="Target client repository directory")
    parser.add_argument("--company", default="joint", choices=["qiq", "ww", "joint"], help="Brand/design ruleset")
    parser.add_argument("--with-supabase", action="store_true", help="Include Supabase MCP in .mcp.json")
    parser.add_argument("--no-sculta", action="store_true", help="Omit Sculta 3D MCP from .mcp.json")
    parser.add_argument("--link-skills", action="store_true", help="Use directory junction/symlink instead of copying .agents/skills")
    parser.add_argument("--with-gtm", action="store_true", help="Also include the 12 GTM/Ops agents and commands (default: engineering only)")
    args = parser.parse_args()

    result = init_project(
        target=args.target,
        company=args.company,
        with_supabase=args.with_supabase,
        link_skills=args.link_skills,
        with_sculta=not args.no_sculta,
        with_gtm=args.with_gtm,
    )
    print(
        f"PROJECT INITIALIZED: {result['target']} "
        f"(company={result['company']}, skills={result['skills_mode']}, mcps={result['mcp_count']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
