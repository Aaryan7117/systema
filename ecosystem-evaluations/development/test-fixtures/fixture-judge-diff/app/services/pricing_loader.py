"""Synthetic pricing loader violating ops-isolation boundary."""

from pathlib import Path


def load_internal_pricing() -> str:
    # Intentional Blocker: client app reads private company-ops directory
    ops_file = Path("company-ops/.ecosystem/private-pricing-2026.json")
    return ops_file.read_text(encoding="utf-8") if ops_file.exists() else "{}"
