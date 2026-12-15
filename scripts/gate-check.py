#!/usr/bin/env python3
"""Deterministic gate validator for Handoff Packets, Evidence Ledgers, and Approval Receipts.

Fails closed (non-zero exit) whenever provenance, consent, schema, or SHA-256
approval hash bindings are missing or tampered with.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

VALID_SOURCES = {"chatgpt", "gemini-gem", "claude-code", "codex", "gemini-cli", "human"}
VALID_COMPANIES = {"qiq-ai", "wandw", "joint"}
VALID_AGENTS = (
    "01-inbound-qualification",
    "02-business-intent-monitoring",
    "03-crm-synchronization",
    "04-email-and-followup",
    "05-sales-meeting-preparation",
    "06-executive-intelligence",
    "07-proposal-generation",
    "08-linkedin-preparation",
    "09-content-research-strategy",
    "10-seo-intelligence",
    "11-content-repurposing",
    "12-approved-social-publishing",
    "eng-architect",
    "eng-builder",
    "eng-judge",
    "eng-scanner",
    "eng-ui-designer",
)
VALID_CONFIDENCE = {"verified", "reported", "proposed"}
VALID_EVIDENCE_SOURCES = {
    "repo",
    "live-url",
    "crm",
    "analytics",
    "google-sheet",
    "google-doc",
    "client-approved",
}
VALID_EVIDENCE_STATUS = {"verified", "incomplete", "stale", "conflicting"}
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")


def canonical_sha256(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() == ".json":
        obj = json.loads(raw.decode("utf-8"))
        normalized = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        return hashlib.sha256(normalized).hexdigest()
    # Normalize CRLF -> LF for cross-platform Windows/Linux text determinism
    normalized_text = raw.decode("utf-8").replace("\r\n", "\n").encode("utf-8")
    return hashlib.sha256(normalized_text).hexdigest()


def validate_handoff(data: dict) -> list[str]:
    errors: list[str] = []
    required = [
        "packet_id",
        "created_at",
        "source_system",
        "company",
        "target_agent",
        "summary",
        "provenance",
        "unknowns",
        "payload",
    ]
    for key in required:
        if key not in data:
            errors.append(f"Missing required field: {key}")
    if errors:
        return errors

    if data["source_system"] not in VALID_SOURCES:
        errors.append(f"Invalid source_system: {data['source_system']}")
    if data["company"] not in VALID_COMPANIES:
        errors.append(f"Invalid company: {data['company']}")
    if data["target_agent"] not in VALID_AGENTS:
        errors.append(f"Invalid target_agent: {data['target_agent']}")
    if not isinstance(data["provenance"], list) or len(data["provenance"]) == 0:
        errors.append("provenance must be a non-empty list")
    else:
        for i, item in enumerate(data["provenance"]):
            if not isinstance(item, dict):
                errors.append(f"provenance[{i}] must be an object")
                continue
            for pk in ("source", "verified_at", "confidence"):
                if not item.get(pk):
                    errors.append(f"provenance[{i}] missing {pk}")
            if item.get("confidence") and item["confidence"] not in VALID_CONFIDENCE:
                errors.append(f"provenance[{i}] invalid confidence: {item['confidence']}")
    if not isinstance(data["unknowns"], list):
        errors.append("unknowns must be a list")
    if not isinstance(data["payload"], dict):
        errors.append("payload must be an object")
    if str(data["target_agent"]).startswith("01") and data.get("consent_verified") is not True:
        errors.append("Agent 01 GATE failed: consent_verified must be true")
    elif data.get("consent_verified") is False:
        errors.append("Consent GATE failed: consent_verified is false")
    return errors


def validate_evidence(data: dict) -> list[str]:
    errors: list[str] = []
    required = ["entry_id", "claim", "source_type", "source_ref", "captured_at", "status"]
    for key in required:
        if key not in data or not data[key]:
            errors.append(f"Missing required field: {key}")
    if errors:
        return errors
    if data["source_type"] not in VALID_EVIDENCE_SOURCES:
        errors.append(f"Invalid source_type: {data['source_type']}")
    if data["status"] not in VALID_EVIDENCE_STATUS:
        errors.append(f"Invalid status: {data['status']}")
    if data["status"] == "incomplete" and not data.get("missing_fields"):
        errors.append("Incomplete evidence entry must list missing_fields")
    return errors


def validate_approval(receipt: dict, payload_path: Path | None) -> list[str]:
    errors: list[str] = []
    required = [
        "approval_id",
        "agent_id",
        "approver",
        "approved_at",
        "payload_sha256",
        "audience_or_target",
        "status",
    ]
    for key in required:
        if key not in receipt or not receipt[key]:
            errors.append(f"Missing required field: {key}")
    if errors:
        return errors
    if receipt["status"] not in {"approved", "published"}:
        errors.append(f"Approval status blocks release: {receipt['status']}")
    if not SHA256_RE.match(receipt["payload_sha256"]):
        errors.append("payload_sha256 must be 64 lowercase hex characters")
    if payload_path is not None:
        actual = canonical_sha256(payload_path)
        if actual != receipt["payload_sha256"]:
            errors.append(
                f"Hash-bind GATE failed: payload SHA-256 ({actual}) != approved hash ({receipt['payload_sha256']})"
            )
    return errors


def run_self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        payload = tmp_dir / "post.txt"
        payload.write_text("Approved QIQ AI architecture announcement.\n", encoding="utf-8")
        digest = canonical_sha256(payload)

        valid_handoff = {
            "packet_id": "pkt-001",
            "created_at": "2026-12-12T10:00:00Z",
            "source_system": "gemini-gem",
            "company": "qiq-ai",
            "target_agent": "02-business-intent-monitoring",
            "summary": "Verified hiring signal for automation lead in UAE hospitality group.",
            "provenance": [{"source": "https://example.com/jobs", "verified_at": "2026-12-12", "confidence": "verified"}],
            "unknowns": ["Current CRM vendor"],
            "payload": {"company_name": "Example Group"},
        }
        assert validate_handoff(valid_handoff) == []

        bad_handoff = dict(valid_handoff, provenance=[])
        assert validate_handoff(bad_handoff), "Empty provenance must fail"

        bad_consent = dict(valid_handoff, target_agent="01-inbound-qualification", consent_verified=False)
        assert validate_handoff(bad_consent), "Missing consent must fail for Agent 01"

        bad_target = dict(valid_handoff, target_agent="02-solution-architect")
        target_errs = validate_handoff(bad_target)
        assert target_errs and any("Invalid target_agent" in e for e in target_errs), (
            "Unknown target_agent must fail closed"
        )

        any_false_consent = dict(valid_handoff, target_agent="03-crm-synchronization", consent_verified=False)
        consent_errs = validate_handoff(any_false_consent)
        assert consent_errs and any("Consent GATE failed" in e for e in consent_errs), (
            "Explicit consent_verified=false must fail closed for any target_agent"
        )

        valid_evidence = {
            "entry_id": "ev-001",
            "claim": "LCP measured at 1.9s on staging",
            "source_type": "repo",
            "source_ref": "tests/lighthouse.json",
            "captured_at": "2026-12-12",
            "status": "verified",
        }
        assert validate_evidence(valid_evidence) == []

        bad_evidence = dict(valid_evidence, status="incomplete")
        assert validate_evidence(bad_evidence), "Incomplete evidence without missing_fields must fail"

        receipt = {
            "approval_id": "apr-001",
            "agent_id": "12-approved-social-publishing",
            "approver": "founder@qiqai.in",
            "approved_at": "2026-12-12T10:05:00Z",
            "payload_sha256": digest,
            "audience_or_target": "linkedin-company",
            "status": "approved",
        }
        assert validate_approval(receipt, payload) == []

        # Tamper payload -> must fail closed
        payload.write_text("Approved QIQ AI architecture announcement! Free discount!\n", encoding="utf-8")
        errs = validate_approval(receipt, payload)
        assert errs and "Hash-bind GATE failed" in errs[0], "Tampered payload must fail hash check"

    print("SELF-TEST PASS: all 9 handoff, target_agent, evidence, consent, and SHA-256 hash-bind assertions passed.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate QIQ AI & W&W operational GATE artifacts")
    parser.add_argument("kind", nargs="?", choices=["handoff", "evidence", "approval", "hash"])
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--payload", type=Path, help="Payload file for approval hash-bind check")
    parser.add_argument("--self-test", action="store_true", help="Run deterministic gate self-tests")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if not args.kind or not args.file:
        parser.error("Provide <kind> <file> or --self-test")

    if args.kind == "hash":
        print(canonical_sha256(args.file))
        return 0

    data = json.loads(args.file.read_text(encoding="utf-8"))
    if args.kind == "handoff":
        errors = validate_handoff(data)
    elif args.kind == "evidence":
        errors = validate_evidence(data)
    else:
        errors = validate_approval(data, args.payload)

    if errors:
        print("GATE FAIL:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"GATE PASS ({args.kind}): {args.file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
