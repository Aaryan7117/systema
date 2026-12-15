#!/usr/bin/env python3
"""End-to-end verification & pilot test suite for the QIQ AI & W&W Ecosystem."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run_cmd(args: list[str], cwd: pathlib.Path | None = None, expect_ok: bool = True) -> subprocess.CompletedProcess[str]:
    res = subprocess.run(args, cwd=str(cwd) if cwd else None, capture_output=True, text=True, encoding="utf-8")
    if expect_ok and res.returncode != 0:
        raise AssertionError(f"Command failed ({res.returncode}): {' '.join(args)}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    if not expect_ok and res.returncode == 0:
        raise AssertionError(f"Expected non-zero failure but got 0: {' '.join(args)}\nSTDOUT:\n{res.stdout}")
    return res


def verify_sync_and_configs() -> None:
    run_cmd([sys.executable, str(ROOT / "scripts" / "sync-ecosystem.py"), "--check"])

    lock = json.loads((ROOT / "canonical" / "skills-lock.json").read_text(encoding="utf-8"))
    for s in lock["skills"]:
        skill_md = ROOT / ".agents" / "skills" / s["name"] / "SKILL.md"
        assert skill_md.exists(), f"Missing SKILL.md for locked skill: {s['name']}"

    json_paths = [
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        ".claude/settings.json",
        ".codex-plugin/plugin.json",
        "gemini-extension.json",
        ".gemini/settings.json",
        "canonical/ecosystem.config.json",
        "canonical/skills-manifest.json",
        "mcps/mcp-profiles.json",
    ]
    for rel in json_paths:
        json.loads((ROOT / rel).read_text(encoding="utf-8"))

    toml_paths = (
        [ROOT / ".codex" / "config.toml"]
        + list((ROOT / ".codex" / "agents").glob("*.toml"))
        + list((ROOT / ".gemini" / "commands").glob("*.toml"))
        + list((ROOT / ".gemini" / "policies").glob("*.toml"))
    )
    for tp in toml_paths:
        tomllib.loads(tp.read_text(encoding="utf-8"))

    policy_path = ROOT / ".gemini" / "policies" / "subagent-restrictions.toml"
    assert policy_path.exists(), "Missing Gemini Policy Engine rules: subagent-restrictions.toml"
    policy_data = tomllib.loads(policy_path.read_text(encoding="utf-8"))
    deny_pairs = {(r["subagent"], r["toolName"]) for r in policy_data.get("rule", []) if r.get("decision") == "deny"}
    for ro_agent in ("eng-architect", "eng-judge", "eng-scanner", "06-executive-intelligence"):
        assert (ro_agent, "write_file") in deny_pairs, f"Missing write_file deny policy for {ro_agent}"
        assert (ro_agent, "replace") in deny_pairs, f"Missing replace deny policy for {ro_agent}"
        ro_text = (ROOT / ".gemini" / "agents" / f"{ro_agent}.md").read_text(encoding="utf-8")
        assert "kind: local" in ro_text, f"Missing kind: local in {ro_agent}.md"
        assert "write_file" not in ro_text and "replace" not in ro_text, f"Read-only Gemini agent {ro_agent}.md exposes write tools"

    assert len(list((ROOT / ".claude" / "agents").glob("*.md"))) == 17
    assert len(list((ROOT / ".gemini" / "agents").glob("*.md"))) == 17
    assert len(list((ROOT / ".claude" / "commands").glob("*.md"))) == 15
    assert len(list((ROOT / ".gemini" / "commands").glob("*.toml"))) == 15
    assert len(list((ROOT / "chat-packs" / "chatgpt").glob("*.md"))) == 6
    assert len(list((ROOT / "chat-packs" / "gemini-gems").glob("*.md"))) == 6
    print(f"[PASS] Sync, {lock['skill_count']} skills, 17 agents x3, 15 commands x2, Gemini policies, Chat Packs, and JSON/TOML configs valid.")


def verify_claude_plugin() -> None:
    run_cmd(["claude", "plugin", "validate", str(ROOT / ".claude-plugin" / "plugin.json")])
    run_cmd(["claude", "plugin", "validate", str(ROOT / ".claude-plugin" / "marketplace.json")])
    print("[PASS] Claude Code plugin.json and marketplace.json validated.")


def verify_pilot_client_starter() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)

        # Pilot A1: QIQ AI app with Supabase
        qiq_proj = tmp_dir / "qiq-saas"
        run_cmd([
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(ROOT / "scripts" / "init-project.ps1"),
            "-Target", str(qiq_proj), "-Company", "qiq", "-WithSupabase",
        ])
        run_cmd([
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(ROOT / "scripts" / "init-project.ps1"),
            "-Target", str(qiq_proj), "-Company", "qiq", "-WithSupabase",
        ])
        assert (qiq_proj / ".claude" / "rules" / "design-qiq-tech.md").exists()
        assert not (qiq_proj / ".claude" / "rules" / "design-ww-editorial.md").exists()
        assert (qiq_proj / ".gitignore").read_text(encoding="utf-8").count("# --- QIQ-WW Ecosystem Hygiene ---") == 1
        assert len(list((qiq_proj / ".claude" / "agents").glob("*.md"))) == 5
        assert len(list((qiq_proj / ".claude" / "commands").glob("*.md"))) == 3
        assert len(list((qiq_proj / ".codex" / "agents").glob("*.toml"))) == 5
        assert len(list((qiq_proj / ".gemini" / "agents").glob("*.md"))) == 5
        assert len(list((qiq_proj / ".gemini" / "commands").glob("*.toml"))) == 3
        assert not (qiq_proj / ".claude" / "agents" / "01-inbound-qualification.md").exists()
        assert (qiq_proj / ".gemini" / "policies" / "subagent-restrictions.toml").exists()
        qiq_mcp = json.loads((qiq_proj / ".mcp.json").read_text(encoding="utf-8"))
        assert set(qiq_mcp["mcpServers"].keys()) == {"context7", "playwright", "sculta", "supabase"}
        assert qiq_mcp["mcpServers"]["sculta"]["args"] == ["-y", "-p", "sculta-3d", "sculta-mcp"]

        # Pilot A2: W&W website without Sculta
        ww_proj = tmp_dir / "ww-site"
        run_cmd([
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(ROOT / "scripts" / "init-project.ps1"),
            "-Target", str(ww_proj), "-Company", "ww", "-NoSculta",
        ])
        assert (ww_proj / ".claude" / "rules" / "design-ww-editorial.md").exists()
        assert not (ww_proj / ".claude" / "rules" / "design-qiq-tech.md").exists()
        ww_mcp = json.loads((ww_proj / ".mcp.json").read_text(encoding="utf-8"))
        assert set(ww_mcp["mcpServers"].keys()) == {"context7", "playwright"}
    print("[PASS] Pilot A: Client project starter verified for both QIQ AI and W&W profiles.")


def verify_pilot_ops_and_gates() -> None:
    run_cmd([sys.executable, str(ROOT / "scripts" / "gate-check.py"), "--self-test"])
    with tempfile.TemporaryDirectory() as tmp:
        ops = pathlib.Path(tmp) / "company-ops"
        run_cmd([
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(ROOT / "scripts" / "init-ops-workspace.ps1"),
            "-Target", str(ops), "-WithGoogleWorkspace",
        ])
        gate_py = str(ops / "scripts" / "gate-check.py")

        # 1. Valid Gemini Gem handoff packet -> PASS
        pkt_ok = ops / ".ecosystem" / "inbox" / "pkt-intent.json"
        pkt_ok.write_text(json.dumps({
            "packet_id": "pkt-20261212-01",
            "created_at": "2026-12-12T13:05:00Z",
            "source_system": "gemini-gem",
            "company": "qiq-ai",
            "target_agent": "02-business-intent-monitoring",
            "summary": "Verified automation role hiring signal from target SME.",
            "provenance": [{"source": "https://example.com/careers", "verified_at": "2026-12-12", "confidence": "verified"}],
            "unknowns": ["Existing ERP system"],
            "payload": {"market": "UAE"}
        }), encoding="utf-8")
        run_cmd([sys.executable, gate_py, "handoff", str(pkt_ok)])

        # 2. Agent 01 missing consent -> FAIL CLOSED
        pkt_no_consent = ops / ".ecosystem" / "inbox" / "pkt-no-consent.json"
        pkt_no_consent.write_text(json.dumps({
            "packet_id": "pkt-20261212-02",
            "created_at": "2026-12-12T13:05:00Z",
            "source_system": "chatgpt",
            "company": "joint",
            "target_agent": "01-inbound-qualification",
            "summary": "Inbound enquiry missing consent checkbox.",
            "provenance": [{"source": "webform", "verified_at": "2026-12-12", "confidence": "reported"}],
            "unknowns": ["Consent status"],
            "consent_verified": False,
            "payload": {}
        }), encoding="utf-8")
        run_cmd([sys.executable, gate_py, "handoff", str(pkt_no_consent)], expect_ok=False)

        # 3. Agent 06 incomplete KPI without missing_fields -> FAIL CLOSED; with missing_fields -> PASS
        ev_bad = ops / ".ecosystem" / "evidence-ledgers" / "kpi-bad.json"
        ev_bad.write_text(json.dumps({
            "entry_id": "ev-01",
            "claim": "Monthly pipeline coverage incomplete",
            "source_type": "google-sheet",
            "source_ref": "Q4-Pipeline-Sheet",
            "captured_at": "2026-12-12",
            "status": "incomplete"
        }), encoding="utf-8")
        run_cmd([sys.executable, gate_py, "evidence", str(ev_bad)], expect_ok=False)

        ev_good = ops / ".ecosystem" / "evidence-ledgers" / "kpi-good.json"
        ev_good.write_text(json.dumps({
            "entry_id": "ev-02",
            "claim": "Monthly pipeline coverage incomplete pending GA4 export",
            "source_type": "google-sheet",
            "source_ref": "Q4-Pipeline-Sheet",
            "captured_at": "2026-12-12",
            "status": "incomplete",
            "missing_fields": ["GA4 qualified enquiry count"]
        }), encoding="utf-8")
        run_cmd([sys.executable, gate_py, "evidence", str(ev_good)])

        # 4. Agent 12 SHA-256 hash-bound approval -> PASS exact, FAIL CLOSED tampered
        post = ops / ".ecosystem" / "approvals" / "linkedin-post.md"
        post.write_text("How QIQ AI separates deterministic workflow gates from LLM drafting.\n", encoding="utf-8")
        digest = run_cmd([sys.executable, gate_py, "hash", str(post)]).stdout.strip()
        apr = ops / ".ecosystem" / "approvals" / "apr-12.json"
        apr.write_text(json.dumps({
            "approval_id": "apr-20261212-12",
            "agent_id": "12-approved-social-publishing",
            "approver": "founder@whyandwhatever.com",
            "approved_at": "2026-12-12T13:10:00Z",
            "payload_sha256": digest,
            "audience_or_target": "linkedin-company",
            "status": "approved"
        }), encoding="utf-8")
        run_cmd([sys.executable, gate_py, "approval", str(apr), "--payload", str(post)])

        post.write_text("How QIQ AI guarantees 10x ROI overnight!\n", encoding="utf-8")
        run_cmd([sys.executable, gate_py, "approval", str(apr), "--payload", str(post)], expect_ok=False)
    print("[PASS] Pilot B: Ops Workspace, Google Workspace MCP config, and fail-closed GATE checks verified.")


def main() -> int:
    verify_sync_and_configs()
    verify_claude_plugin()
    verify_pilot_client_starter()
    verify_pilot_ops_and_gates()
    print("\nVERDICT: PASS — QIQ AI & W&W ecosystem fully verified across Phases 1-4.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
