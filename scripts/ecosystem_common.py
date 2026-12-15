"""Shared filesystem and harness-bootstrapping helpers for QIQ AI & W&W scripts."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

ECOSYSTEM_ROOT = Path(__file__).resolve().parent.parent

GITIGNORE_BLOCK_HEADER = "# --- QIQ-WW Ecosystem Hygiene ---"
GITIGNORE_LINES = [
    GITIGNORE_BLOCK_HEADER,
    ".ecosystem/",
    "company-ops/",
    ".env",
    ".env.*",
    "!.env.example",
    ".claude/settings.local.json",
    ".codex/auth.json",
    ".gemini/oauth_creds.json",
]


def is_link_or_junction(path: Path) -> bool:
    return path.is_symlink() or (os.name == "nt" and hasattr(path, "is_junction") and path.is_junction())


def _remove_path(dst: Path) -> None:
    if dst.exists() or is_link_or_junction(dst):
        if is_link_or_junction(dst):
            dst.unlink()
        else:
            shutil.rmtree(dst)


def copy_dir_clean(src: Path, dst: Path) -> None:
    _remove_path(dst)
    shutil.copytree(src, dst)


def copy_selected_files(src: Path, dst: Path, predicate: Callable[[Path], bool]) -> None:
    _remove_path(dst)
    dst.mkdir(parents=True, exist_ok=True)
    for item in sorted(src.iterdir()):
        if item.is_file() and predicate(item):
            shutil.copy2(item, dst / item.name)


def link_or_copy_skills(src: Path, dst: Path, use_link: bool) -> str:
    _remove_path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if use_link:
        fallback_reason = ""
        if os.name == "nt":
            res = subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(dst), str(src)],
                capture_output=True,
                text=True,
            )
            if res.returncode == 0:
                return "junction"
            fallback_reason = res.stderr.strip() or res.stdout.strip() or f"mklink exit {res.returncode}"
        else:
            try:
                dst.symlink_to(src, target_is_directory=True)
                return "symlink"
            except OSError as exc:
                fallback_reason = str(exc)
        print(
            f"WARNING: --link-skills requested junction/symlink ({dst} -> {src}) "
            f"but fell back to 'copied' ({fallback_reason}).",
            file=sys.stderr,
        )
    shutil.copytree(src, dst)
    return "copied"


def ensure_gitignore(target: Path, extra_lines: list[str] | None = None) -> None:
    gi = target / ".gitignore"
    existing = gi.read_text(encoding="utf-8") if gi.exists() else ""
    if GITIGNORE_BLOCK_HEADER in existing:
        return
    lines = list(GITIGNORE_LINES)
    if extra_lines:
        lines.extend(extra_lines)
    prefix = "" if not existing or existing.endswith("\n") else "\n"
    gi.write_text(existing + prefix + "\n".join(lines) + "\n", encoding="utf-8", newline="\n")
