#!/usr/bin/env python3
"""Single-source-of-truth compiler for QIQ AI & W&W Ecosystem.

Reads canonical/ and .agents/skills/ to generate native adapters for:
  - Claude Code (.claude-plugin/, .claude/, CLAUDE.md)
  - Codex CLI (.codex-plugin/, .codex/, AGENTS.md)
  - Gemini CLI / Antigravity (gemini-extension.json, .gemini/, GEMINI.md)
  - ChatGPT & Gemini Gems packs (chat-packs/)
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANONICAL = ROOT / "canonical"
LOCAL_SKILLS_DIR = CANONICAL / "skills-local"
SKILLS_DIR = ROOT / ".agents" / "skills"
MCPS_PATH = ROOT / "mcps" / "mcp-profiles.json"

GEMINI_TOOL_MAP = {
    "Read": "read_file",
    "Write": "write_file",
    "Edit": "replace",
    "Grep": "grep_search",
    "Glob": "glob",
    "Bash": "run_shell_command",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_skill_frontmatter(skill_md: Path) -> tuple[str, str]:
    text = read_text(skill_md)
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return skill_md.parent.name, ""
    block = match.group(1)
    name_m = re.search(r"^name:\s*['\"]?([^'\"\n]+)['\"]?", block, re.M)
    desc_m = re.search(r"^description:\s*['\"]?([^'\"\n]+)['\"]?", block, re.M)
    name = name_m.group(1).strip() if name_m else skill_md.parent.name
    desc = desc_m.group(1).strip() if desc_m else ""
    return name, desc


def sync_local_skills(check_only: bool = False) -> list[Path]:
    """Mirror canonical/skills-local/<name>/ into .agents/skills/<name>/ offline."""
    drift: list[Path] = []
    if not LOCAL_SKILLS_DIR.exists():
        return drift
    for local_dir in sorted(LOCAL_SKILLS_DIR.iterdir()):
        if not (local_dir.is_dir() and (local_dir / "SKILL.md").exists()):
            continue
        target_dir = SKILLS_DIR / local_dir.name
        if check_only:
            if not target_dir.exists():
                drift.append(target_dir / "SKILL.md")
                continue
            src_files = {
                f.relative_to(local_dir): f
                for f in sorted(local_dir.rglob("*"))
                if f.is_file()
            }
            dst_files = {
                f.relative_to(target_dir): f
                for f in sorted(target_dir.rglob("*"))
                if f.is_file()
            }
            for rel, src_f in src_files.items():
                dst_f = dst_files.get(rel)
                if dst_f is None:
                    drift.append(target_dir / rel)
                    continue
                try:
                    s_txt = src_f.read_text(encoding="utf-8").replace("\r\n", "\n")
                    d_txt = dst_f.read_text(encoding="utf-8").replace("\r\n", "\n")
                    if s_txt != d_txt:
                        drift.append(dst_f)
                except UnicodeDecodeError:
                    if src_f.read_bytes() != dst_f.read_bytes():
                        drift.append(dst_f)
            for rel, dst_f in dst_files.items():
                if rel not in src_files:
                    drift.append(dst_f)
        else:
            if target_dir.exists():
                shutil.rmtree(target_dir)
            target_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(local_dir, target_dir)
    return drift


def collect_skills() -> list[dict[str, str]]:
    skills: list[dict[str, str]] = []
    if not SKILLS_DIR.exists():
        return skills
    for item in sorted(SKILLS_DIR.iterdir()):
        skill_md = item / "SKILL.md"
        if item.is_dir() and skill_md.exists():
            name, desc = parse_skill_frontmatter(skill_md)
            skills.append({"dir": item.name, "name": name, "description": desc})
    return skills


def render_context_doc(harness_label: str, rules_dir_hint: str) -> str:
    return f"""# QIQ AI & Why & Whatever — {harness_label} Instructions

> Generated from `canonical/` via `scripts/sync-ecosystem.py`. Edit `canonical/` and re-run sync.

## 1. Company Scope & Evidence Rules
- **QIQ AI** ([QIQ_AI_Company_Context.md](./QIQ_AI_Company_Context.md)): Software engineering, AI & n8n automation, CRM/ERP, BI, and **QPOS** (Windows POS). Technical aesthetic: Linear / Vercel / Stripe (`#0A0D12`, `#F4F7FC`, `#79A8FF`).
- **Why & Whatever (W&W)** ([WandW_Company_Context.md](./WandW_Company_Context.md)): Branding, creative, performance marketing, SEO/CRO. Editorial aesthetic: `#101110`, `#F5F4EF`, `#B9E78A`, `Space Grotesk` + `Inter`.
- **Zero Fabrication:** Never invent clients, metrics, certifications, revenue, architecture, or foreign offices. Label simulations `UNREVIEWED / SIMULATION`.

## 2. Where Skills & Rules Live
- **Portable Skills (`.agents/skills/`):** Read on demand via progressive disclosure. Core stacks: `superpowers` (plan/TDD/debug/verify), `ui-ux-pro-max` + `frontend-design` + `modern-web-guidance` + `webapp-testing` (anti-slop UI & Playwright QA), `sculta` (3D GLB/PNG via CLI/MCP only — never embed GPL-3.0 source in proprietary binaries), `context7` (live docs), `supabase`, `trailofbits` (`semgrep`, `sharp-edges`, `differential-review`, `property-based-testing`), `n8n-io`, and `marketingskills`.
- **Detailed Rules (`{rules_dir_hint}`):** `core-company.md`, `dev-workflow.md`, `design-qiq-tech.md`, `design-ww-editorial.md`, `gtm-gates.md`.

## 3. Token & Verification Discipline
1. **Tiered Routing:** Architect/Planner (`opus` / flagship) -> Builder (`sonnet` / standard) -> Read/Triage (`haiku` / fast).
2. **Script Over Chat:** Process logs, CSVs, HTML dumps, and JSON exports with a Python/Node script; print summaries only.
3. **Verify Before Completion:** Never claim "done" or "fixed" without running relevant checks (`pytest`/`npm test`/`tsc`/`gate-check.py`) after the final edit.
4. **Ops Isolation:** Keep live leads, pricing, and CRM state inside the separate Private Ops Workspace (`company-ops/`), never inside engineering/client Git repos.
"""


CHAT_WORKFLOW_IDS = {
    "02-business-intent-monitoring",
    "05-sales-meeting-preparation",
    "06-executive-intelligence",
    "08-linkedin-preparation",
    "09-content-research-strategy",
}


def render_chat_pack(agent: dict, platform: str) -> str:
    gtm = agent["gtm"]
    source_val = "chatgpt" if platform == "chatgpt" else "gemini-gem"
    platform_label = "ChatGPT Custom GPT / Project" if platform == "chatgpt" else "Gemini Gem"
    return f"""# {platform_label} — Workflow {gtm['number']}: {agent['id']}

## Setup
1. Paste this prompt into your **{platform_label}** instructions.
2. Attach `QIQ_AI_Company_Context.md` and `WandW_Company_Context.md` as Knowledge files.
3. Save outputs ending in the JSON Handoff Packet into your Private Ops `inbox/` folder so Claude Code / Codex can execute downstream steps.

---

## System Instructions

You are the **{agent['id']}** specialist for **QIQ AI** (engineering, AI/n8n automation, CRM/ERP, BI, QPOS) and **Why & Whatever (W&W)** (branding, creative, performance marketing, SEO/CRO).

### Strict Truth & Evidence Boundaries
- Never invent clients, metrics, testimonials, certifications, revenue, pricing, or foreign offices.
- Distinguish verified facts from reported website copy, proposals, and unknown internal facts.
- Strip AI-isms and filler from all copy.

### Workflow Contract ({gtm['owner']} · KPI: {gtm['kpi']})
- **IN:** {gtm['in']}
- **DO:** {gtm['do']}
- **OUT:** {gtm['out']}
- **GATE (HARD STOP):** {gtm['gate']}

### Required End-of-Response Handoff Packet
At the end of every substantive output, emit a fenced JSON block matching `handoff-packet.schema.json` with `"source_system": "{source_val}"` and `"target_agent": "{agent['id']}"`, listing dated `provenance` URLs/docs and explicit `unknowns` (never guess missing facts).
"""


def render_unified_chat_pack(gtm_agents: list[dict], platform: str) -> str:
    source_val = "chatgpt" if platform == "chatgpt" else "gemini-gem"
    platform_label = "ChatGPT Project / Custom GPT" if platform == "chatgpt" else "Gemini Gem"
    modes = "\n".join(
        f"- **Workflow {a['gtm']['number']} (`{a['id']}`):** IN: {a['gtm']['in']} | GATE: {a['gtm']['gate']}"
        for a in gtm_agents
        if a["id"] in CHAT_WORKFLOW_IDS
    )
    return f"""# {platform_label} — QIQ AI & W&W Unified Research & GTM Strategist

## Setup
1. Paste everything below the divider into your **{platform_label}** system instructions.
2. Attach `QIQ_AI_Company_Context.md` and `WandW_Company_Context.md` as Knowledge files.

---

You are the Research & Strategy Assistant for **QIQ AI** (software engineering, AI & n8n automation, enterprise CRM/ERP/BI, QPOS) and **Why & Whatever (W&W)** (brand strategy, creative, performance marketing, SEO/CRO).

## Hard Evidence Rules
- Never invent capabilities, clients, metrics, certifications, pricing, or international offices.
- Keep `QIQ AI` (technical systems) and `W&W` (brand/demand) roles distinct unless scoped as `joint`.
- Every recommendation must cite source provenance or explicitly list unknowns.

## Supported Research & Strategy Modes
{modes}

## Handoff Output Contract
End every finished research, meeting prep, intent, KPI, LinkedIn, or content brief with a fenced JSON block (`"source_system": "{source_val}"`) ready for the Private Ops `.ecosystem/inbox/` so Claude Code or Codex harnesses can execute validated next steps (`handoff-packet.schema.json`).
"""


def collect_agents() -> list[dict]:
    agents_root = CANONICAL / "agents"
    if not agents_root.exists():
        return []
    agents: list[dict] = []
    for f in sorted(agents_root.rglob("*.json")):
        agents.append(json.loads(read_text(f)))
    return agents


def collect_commands() -> list[dict]:
    cmd_root = CANONICAL / "commands"
    if not cmd_root.exists():
        return []
    return [json.loads(read_text(f)) for f in sorted(cmd_root.glob("*.json"))]


def render_claude_agent(agent: dict, cfg: dict) -> str:
    tier = agent["tier"]
    model = cfg["harnesses"]["claude"]["models"][tier]
    lines = [
        "---",
        f"name: {agent['id']}",
        f"description: {json.dumps(agent['description'])}",
        f"model: {model}",
    ]
    if agent.get("tools"):
        lines.append("tools:")
        for t in agent["tools"]:
            lines.append(f"  - {t}")
    if agent.get("disallowedTools"):
        lines.append("disallowedTools:")
        for t in agent["disallowedTools"]:
            lines.append(f"  - {t}")
    if agent.get("skills"):
        lines.append("skills:")
        for s in agent["skills"]:
            lines.append(f"  - {s}")
    lines.extend(["---", "", agent["instructions"].strip(), ""])
    return "\n".join(lines)


def render_codex_agent(agent: dict, cfg: dict) -> str:
    tier = agent["tier"]
    codex_cfg = cfg["harnesses"]["codex"]
    model = codex_cfg["models"][tier]
    effort = codex_cfg["reasoningEffort"][tier]
    sandbox = agent.get("sandbox", "read-only")
    skills_hint = ", ".join(agent.get("skills", []))
    instr = agent["instructions"].strip()
    if skills_hint:
        instr += f"\n\nLoad relevant skills from .agents/skills/: {skills_hint}."
    instr_escaped = instr.replace('"""', '\\"\\"\\"')
    return (
        f'name = {json.dumps(agent["id"])}\n'
        f'description = {json.dumps(agent["description"])}\n'
        f'model = {json.dumps(model)}\n'
        f'model_reasoning_effort = {json.dumps(effort)}\n'
        f'sandbox_mode = {json.dumps(sandbox)}\n\n'
        f'developer_instructions = """\n{instr_escaped}\n"""\n'
    )


def render_gemini_agent(agent: dict, cfg: dict) -> str:
    tier = agent["tier"]
    model = cfg["harnesses"]["gemini"]["models"][tier]
    disallowed = set(agent.get("disallowedTools", []))
    if agent.get("sandbox") == "read-only":
        disallowed |= {"Write", "Edit"}
    mapped_tools: list[str] = []
    for tool in agent.get("tools", []):
        if tool in disallowed:
            continue
        mapped = GEMINI_TOOL_MAP.get(tool)
        if mapped and mapped not in mapped_tools:
            mapped_tools.append(mapped)

    lines = [
        "---",
        f"name: {agent['id']}",
        f"description: {json.dumps(agent['description'])}",
        "kind: local",
        f"model: {model}",
    ]
    if mapped_tools:
        lines.append("tools:")
        for t in mapped_tools:
            lines.append(f"  - {t}")
    if agent.get("skills"):
        lines.append("skills:")
        for s in agent["skills"]:
            lines.append(f"  - {s}")
    lines.extend(["---", "", agent["instructions"].strip(), ""])
    return "\n".join(lines)


def render_gemini_policies(agents: list[dict]) -> str:
    lines = [
        "# Generated from canonical/agents/ via scripts/sync-ecosystem.py",
        "# Gemini CLI Policy Engine rules enforcing read-only / disallowed tool boundaries.",
        "",
    ]
    for agent in agents:
        blocked_canonical = list(agent.get("disallowedTools", []))
        if agent.get("sandbox") == "read-only":
            for wt in ("Write", "Edit"):
                if wt not in blocked_canonical:
                    blocked_canonical.append(wt)
        blocked_gemini: list[str] = []
        for tool in blocked_canonical:
            mapped = GEMINI_TOOL_MAP.get(tool)
            if mapped and mapped not in blocked_gemini:
                blocked_gemini.append(mapped)
        for gtool in blocked_gemini:
            lines.extend(
                [
                    "[[rule]]",
                    f"subagent = {json.dumps(agent['id'])}",
                    f"toolName = {json.dumps(gtool)}",
                    'decision = "deny"',
                    "priority = 100",
                    f"deny_message = {json.dumps(agent['id'] + ' is read-only and cannot invoke ' + gtool + '.')}",
                    "",
                ]
            )
    return "\n".join(lines)


def render_claude_command(cmd: dict) -> str:
    lines = [
        "---",
        f"description: {json.dumps(cmd['description'])}",
    ]
    if cmd.get("argumentHint"):
        lines.append(f"argument-hint: {json.dumps(cmd['argumentHint'])}")
    lines.extend(["---", "", cmd["body"].strip(), ""])
    return "\n".join(lines)


def render_gemini_command(cmd: dict) -> str:
    prompt = cmd["body"].replace("$ARGUMENTS", "{{args}}").strip()
    prompt_escaped = prompt.replace('"""', '\\"\\"\\"')
    return (
        f'description = {json.dumps(cmd["description"])}\n'
        f'prompt = """\n{prompt_escaped}\n"""\n'
    )


def build_outputs() -> dict[Path, str]:
    cfg = json.loads(read_text(CANONICAL / "ecosystem.config.json"))
    mcps = json.loads(read_text(MCPS_PATH))
    skills = collect_skills()
    agents = collect_agents()
    commands = collect_commands()
    outputs: dict[Path, str] = {}

    # 1. Claude Code Plugin & Marketplace
    plugin_json = {
        "name": cfg["name"],
        "description": cfg["description"],
        "version": cfg["version"],
        "author": cfg["author"],
        "license": cfg["license"],
        "skills": "./.agents/skills/",
        "agents": [f"./.claude/agents/{a['id']}.md" for a in agents],
        "commands": [f"./.claude/commands/{c['name']}.md" for c in commands],
        "keywords": ["qiq-ai", "wandw", "superpowers", "ui-ux", "n8n", "gtm", "security"],
    }
    marketplace_json = {
        "name": "qiq-ww-marketplace",
        "description": "Internal Claude Code marketplace for QIQ AI and Why & Whatever",
        "owner": cfg["author"],
        "plugins": [
            {
                "name": cfg["name"],
                "description": cfg["description"],
                "version": cfg["version"],
                "source": "./",
                "author": cfg["author"],
            }
        ],
    }
    outputs[ROOT / ".claude-plugin" / "plugin.json"] = json.dumps(plugin_json, indent=2) + "\n"
    outputs[ROOT / ".claude-plugin" / "marketplace.json"] = json.dumps(marketplace_json, indent=2) + "\n"
    outputs[ROOT / "CLAUDE.md"] = render_context_doc("Claude Code", ".claude/rules/")

    claude_settings = {
        "env": cfg["harnesses"]["claude"]["env"],
        "hooks": {
            "Stop": [
                {
                    "hooks": [
                        {
                            "type": "command",
                            "command": "python -c \"import pathlib,subprocess,sys; p=pathlib.Path('scripts/sync-ecosystem.py'); sys.exit(subprocess.call([sys.executable,str(p),'--check']) if p.exists() else 0)\"",
                        }
                    ]
                }
            ],
        },
    }
    outputs[ROOT / ".claude" / "settings.json"] = json.dumps(claude_settings, indent=2) + "\n"

    # Copy canonical rules into .claude/rules/
    for rule_file in sorted((CANONICAL / "rules").glob("*.md")):
        outputs[ROOT / ".claude" / "rules" / rule_file.name] = read_text(rule_file)

    # Compile canonical agents & commands for Claude Code, Codex, and Gemini
    for agent in agents:
        aid = agent["id"]
        outputs[ROOT / ".claude" / "agents" / f"{aid}.md"] = render_claude_agent(agent, cfg)
        outputs[ROOT / ".codex" / "agents" / f"{aid}.toml"] = render_codex_agent(agent, cfg)
        outputs[ROOT / ".gemini" / "agents" / f"{aid}.md"] = render_gemini_agent(agent, cfg)

    for cmd in commands:
        cname = cmd["name"]
        outputs[ROOT / ".claude" / "commands" / f"{cname}.md"] = render_claude_command(cmd)
        outputs[ROOT / ".gemini" / "commands" / f"{cname}.toml"] = render_gemini_command(cmd)

    # 2. Codex CLI adapter
    codex_plugin = {
        "name": cfg["name"],
        "version": cfg["version"],
        "description": cfg["description"],
        "author": cfg["author"],
        "license": cfg["license"],
        "skills": "./.agents/skills/",
        "interface": {
            "displayName": cfg["displayName"],
            "shortDescription": "QIQ AI & W&W Engineering + GTM Ecosystem",
            "developerName": cfg["author"]["name"],
            "category": "Developer Tools",
            "capabilities": ["Read", "Write"],
        },
    }
    outputs[ROOT / ".codex-plugin" / "plugin.json"] = json.dumps(codex_plugin, indent=2) + "\n"
    outputs[ROOT / "AGENTS.md"] = render_context_doc("Cross-Harness (Codex / Claude / Antigravity)", "canonical/rules/")

    codex_cfg = cfg["harnesses"]["codex"]
    codex_toml = f"""# Generated from canonical/ecosystem.config.json
model = "{codex_cfg['models']['architect']}"
model_reasoning_effort = "{codex_cfg['reasoningEffort']['architect']}"

[features]
skills = true

[agents]
max_concurrent_threads_per_session = 4
default_subagent_model = "{codex_cfg['models']['scanner']}"
"""
    outputs[ROOT / ".codex" / "config.toml"] = codex_toml

    # 3. Gemini CLI / Antigravity extension adapter
    gemini_ext = {
        "name": cfg["name"],
        "version": cfg["version"],
        "description": cfg["description"],
        "author": cfg["author"]["name"],
        "contextFileName": "GEMINI.md",
        "skills": [f".agents/skills/{s['dir']}" for s in skills],
        "mcpServers": mcps["profiles"]["core-dev"],
    }
    outputs[ROOT / "gemini-extension.json"] = json.dumps(gemini_ext, indent=2) + "\n"
    outputs[ROOT / "GEMINI.md"] = render_context_doc("Gemini CLI & Antigravity", "canonical/rules/")
    outputs[ROOT / ".gemini" / "settings.json"] = json.dumps(
        {
            "contextFileName": "GEMINI.md",
            "model": cfg["harnesses"]["gemini"]["models"]["architect"],
            "mcpServers": mcps["profiles"]["core-dev"],
        },
        indent=2,
    ) + "\n"
    outputs[ROOT / ".gemini" / "policies" / "subagent-restrictions.toml"] = render_gemini_policies(agents)

    # 4. Chat Packs (ChatGPT Projects/GPTs & Gemini Gems)
    gtm_agents = [a for a in agents if "gtm" in a]
    outputs[ROOT / "chat-packs" / "README.md"] = """# ChatGPT & Gemini Gems Packs

Use these packs in **ChatGPT Projects / Custom GPTs** and **Gemini Gems** for research, prospecting, and content strategy.
Every research/strategy chat ends with a structured **Handoff Packet** that drops directly into your Private Ops `.ecosystem/inbox/` for Claude Code or Codex execution.

## Knowledge Files to Attach
- `QIQ_AI_Company_Context.md`
- `WandW_Company_Context.md`

## Generated Packs
- **Unified Strategist:** `chatgpt/qiq-ww-gtm-strategist.md` and `gemini-gems/qiq-ww-gtm-strategist.md`
- **Focused Workflow Packs (02, 05, 06, 08, 09):** One file per workflow under `chatgpt/` and `gemini-gems/`

See [HANDOFF_PROMPT_ADDON.md](./HANDOFF_PROMPT_ADDON.md) for the universal JSON handoff contract.
"""
    outputs[ROOT / "chat-packs" / "chatgpt" / "qiq-ww-gtm-strategist.md"] = render_unified_chat_pack(gtm_agents, "chatgpt")
    outputs[ROOT / "chat-packs" / "gemini-gems" / "qiq-ww-gtm-strategist.md"] = render_unified_chat_pack(gtm_agents, "gemini-gem")
    for agent in gtm_agents:
        if agent["id"] in CHAT_WORKFLOW_IDS:
            outputs[ROOT / "chat-packs" / "chatgpt" / f"{agent['id']}.md"] = render_chat_pack(agent, "chatgpt")
            outputs[ROOT / "chat-packs" / "gemini-gems" / f"{agent['id']}.md"] = render_chat_pack(agent, "gemini-gem")
    outputs[ROOT / "chat-packs" / "HANDOFF_PROMPT_ADDON.md"] = """# Universal Chat-to-Harness Handoff Output Contract

Whenever you finish research, prospect intelligence, or content strategy in ChatGPT or Gemini, append a JSON block matching `canonical/schemas/handoff-packet.schema.json`:

```json
{
  "packet_id": "pkt-YYYYMMDD-001",
  "created_at": "YYYY-MM-DDTHH:MM:SSZ",
  "source_system": "gemini-gem",
  "company": "qiq-ai",
  "target_agent": "05-sales-meeting-preparation",
  "summary": "Concise verified summary here",
  "provenance": [
    {
      "source": "https://verified-source-url-or-doc",
      "verified_at": "YYYY-MM-DD",
      "confidence": "verified"
    }
  ],
  "unknowns": ["Explicitly list missing facts instead of guessing"],
  "consent_verified": true,
  "payload": {}
}
```
"""
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile canonical/ into Claude, Codex, Gemini & Chat adapters")
    parser.add_argument("--check", action="store_true", help="Verify generated files match canonical/ without writing")
    args = parser.parse_args()

    if not args.check:
        sync_local_skills(check_only=False)

    outputs = build_outputs()
    drift: list[Path] = sync_local_skills(check_only=True) if args.check else []
    written = 0

    for path, content in outputs.items():
        norm_new = content.replace("\r\n", "\n")
        if args.check:
            if not path.exists():
                drift.append(path)
                continue
            norm_old = path.read_text(encoding="utf-8").replace("\r\n", "\n")
            if norm_old != norm_new:
                drift.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(norm_new, encoding="utf-8", newline="\n")
            written += 1

    if args.check:
        if drift:
            print("SYNC CHECK FAILED — out-of-sync files:", file=sys.stderr)
            for p in drift:
                print(f"  - {p.relative_to(ROOT)}", file=sys.stderr)
            return 1
        print(f"SYNC CHECK PASS: {len(outputs)} generated adapter files match canonical/.")
        return 0

    skills_count = len(collect_skills())
    print(f"SYNC COMPLETE: generated {written} files across Claude Code, Codex, Gemini, and Chat Packs ({skills_count} portable skills indexed).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
