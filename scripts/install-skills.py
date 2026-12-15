#!/usr/bin/env python3
"""Curated, anti-bloat skill installer for QIQ AI & W&W.

Uses shallow sparse Git clones into .cache/upstream/ so only the exact approved
skill directories/files in canonical/skills-manifest.json are fetched and copied
into .agents/skills/.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "canonical" / "skills-manifest.json"
LOCAL_SKILLS_DIR = ROOT / "canonical" / "skills-local"
CACHE_DIR = ROOT / ".cache" / "upstream"
DEST_DIR = ROOT / ".agents" / "skills"
LOCK_PATH = ROOT / "canonical" / "skills-lock.json"


def _handle_remove_readonly(func, path, exc_info):
    """Clear read-only bit on Windows git objects during cleanup."""
    os.chmod(path, stat.S_IWRITE)
    func(path)


def rmtree_safe(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path, onerror=_handle_remove_readonly)


def run_git(args: list[str], cwd: Path | None = None, timeout: int = 90) -> str:
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    res = subprocess.run(
        ["git", *args],
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=timeout,
        env=env,
    )
    if res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed:\n{res.stderr.strip()}")
    return res.stdout.strip()


def sparse_targets_for_repo(entry: dict) -> list[str]:
    paths: list[str] = []
    for pick in entry["picks"]:
        src = pick["source"]
        if pick.get("filesOnly"):
            for rel in pick["filesOnly"]:
                p = rel if src == "." else f"{src}/{rel}"
                paths.append(p)
        elif src != ".":
            paths.append(src)
    return sorted(set(paths))


def sync_repo(entry: dict, refresh: bool) -> tuple[Path, str]:
    repo_id = entry["id"]
    repo_url = entry["repo"]
    repo_dir = CACHE_DIR / repo_id
    sparse_paths = sparse_targets_for_repo(entry)

    # Check if existing cache is valid
    is_valid = repo_dir.exists() and (repo_dir / ".git").exists()
    if is_valid:
        try:
            run_git(["rev-parse", "HEAD"], cwd=repo_dir, timeout=15)
        except Exception:
            is_valid = False

    if is_valid:
        if refresh:
            run_git(["fetch", "--depth", "1", "origin"], cwd=repo_dir)
            run_git(["reset", "--hard", "FETCH_HEAD"], cwd=repo_dir)
    else:
        rmtree_safe(repo_dir)
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        clone_cmd = ["clone", "--depth", "1", "--filter=blob:none", "--sparse", "--quiet", repo_url, str(repo_dir)]
        run_git(clone_cmd, timeout=120)
        if sparse_paths:
            run_git(["sparse-checkout", "set", "--no-cone", *sparse_paths], cwd=repo_dir, timeout=60)
        else:
            run_git(["sparse-checkout", "disable"], cwd=repo_dir, timeout=60)

    commit = run_git(["rev-parse", "HEAD"], cwd=repo_dir, timeout=15)
    return repo_dir, commit


def copy_skill(src_path: Path, dst_path: Path, files_only: list[str] | None = None) -> None:
    if not src_path.exists():
        raise FileNotFoundError(f"Upstream skill path missing: {src_path}")
    rmtree_safe(dst_path)
    if files_only:
        dst_path.mkdir(parents=True, exist_ok=True)
        for rel in files_only:
            fsrc = src_path / rel
            if not fsrc.exists():
                raise FileNotFoundError(f"Expected file missing: {fsrc}")
            shutil.copy2(fsrc, dst_path / Path(rel).name)
    else:
        shutil.copytree(src_path, dst_path)

    skill_md = dst_path / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"Installed skill lacks SKILL.md: {dst_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install curated company skills into .agents/skills/")
    parser.add_argument("--refresh", action="store_true", help="Pull latest HEAD from upstream repos")
    parser.add_argument("--clean", action="store_true", help="Rebuild .agents/skills from scratch")
    parser.add_argument(
        "--local-only",
        action="store_true",
        help="Sync canonical/skills-local/ into .agents/skills/ offline without cloning upstream repos",
    )
    args = parser.parse_args()

    if args.local_only and args.clean:
        parser.error("--clean cannot be used with --local-only")
    if args.local_only and args.refresh:
        parser.error("--refresh cannot be used with --local-only")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if args.clean:
        rmtree_safe(DEST_DIR)
    DEST_DIR.mkdir(parents=True, exist_ok=True)

    installed: list[dict[str, str]] = []

    if LOCAL_SKILLS_DIR.exists():
        for local_dir in sorted(LOCAL_SKILLS_DIR.iterdir()):
            if local_dir.is_dir() and (local_dir / "SKILL.md").exists():
                target_dir = DEST_DIR / local_dir.name
                copy_skill(local_dir, target_dir)
                installed.append(
                    {
                        "name": local_dir.name,
                        "source": f"canonical/skills-local/{local_dir.name}",
                        "category": "local-companion",
                        "license": "MIT",
                        "commit": "local",
                    }
                )
                print(f"[OK] local              -> {local_dir.name}", flush=True)

    if args.local_only:
        existing_upstream: list[dict[str, str]] = []
        local_names = {item["name"] for item in installed}
        if LOCK_PATH.exists():
            prev_lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
            existing_upstream = [
                s
                for s in prev_lock.get("skills", [])
                if s.get("category") != "local-companion" and s.get("name") not in local_names
            ]
        merged = sorted(existing_upstream + installed, key=lambda item: item["name"])
        lock = {
            "manifest_version": manifest["version"],
            "skill_count": len(merged),
            "skills": merged,
        }
        LOCK_PATH.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"\nSynced {len(installed)} local skills offline into {DEST_DIR}", flush=True)
        print(f"Updated lockfile: {LOCK_PATH} ({len(merged)} total skills)", flush=True)
        return 0

    for entry in manifest["repos"]:
        repo_id = entry["id"]
        repo_url = entry["repo"]
        print(f"[..] syncing {repo_id} ({repo_url})", flush=True)
        repo_dir, commit = sync_repo(entry, refresh=args.refresh)
        for pick in entry["picks"]:
            src = repo_dir / pick["source"]
            target_name = pick["target"]
            dst = DEST_DIR / target_name
            copy_skill(src, dst, files_only=pick.get("filesOnly"))
            installed.append(
                {
                    "name": target_name,
                    "source": f"{repo_url}#/{pick['source']}",
                    "category": entry["category"],
                    "license": entry["license"],
                    "commit": commit,
                }
            )
            print(f"[OK] {repo_id:<18} -> {target_name}", flush=True)

    lock = {
        "manifest_version": manifest["version"],
        "skill_count": len(installed),
        "skills": sorted(installed, key=lambda item: item["name"]),
    }
    LOCK_PATH.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"\nInstalled {len(installed)} curated skills into {DEST_DIR}", flush=True)
    print(f"Wrote lockfile: {LOCK_PATH}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
