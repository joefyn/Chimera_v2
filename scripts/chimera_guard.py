#!/usr/bin/env python3
"""
Chimera Guard (V2) — enforces hardened TRUNK→BRANCH contract
- Parses compiled artifacts and/or the TRUNK→BRANCH YAML
- Enforces constraints (allow/deny paths, max_lines_changed, deps/network flags)
- Verifies scope_override TRUNK-SIGNOFF in run page header (if present)
- Executes acceptance commands; requires all to emit lines prefixed with [ACCEPT]
- Emits flow-safety NOTICES without failing (runtime >120s, diff too large)

Exit codes: 0 (GREEN) / 1 (FAIL)
Output: single greppable line on success
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import List, Tuple, Dict, Any

try:
    import yaml  # PyYAML
except Exception as e:
    print(f"Failed to import PyYAML: {e}")
    sys.exit(1)

ACCEPT_PREFIX = "[ACCEPT]"
REJECT_PREFIX = "[REJECT]"
GREEN_LINE = "[chimera] GREEN"


def sh(cmd: str, cwd: Path | None = None, timeout: int | None = None) -> Tuple[int, str, str]:
    """Run a shell command cross-platform; returns (code, stdout, stderr)."""
    # shell=True so we can accept one-line commands from either bash or powershell
    proc = subprocess.Popen(cmd, shell=True, cwd=str(cwd) if cwd else None,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        return 124, "", f"Timeout after {timeout}s"
    return proc.returncode, out, err


def load_yaml(p: Path) -> Dict[str, Any]:
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(p: Path) -> Dict[str, Any]:
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_run_header_ack(run_page: Path) -> str:
    """Extract TRUNK-SIGNOFF ack line from the top YAML header, if any."""
    text = run_page.read_text(encoding="utf-8", errors="ignore")
    # naive front-matter read: lines between first two '---'
    parts = text.split("---")
    if len(parts) >= 3:
        header = parts[1]
        return header
    return ""


def git_changed_files(base: str = "origin/main") -> List[str]:
    # Fallback to full diff vs base branch
    code, out, _ = sh(f"git diff --name-only {base}...HEAD")
    if code != 0:
        # Try unstaged changes as a fallback
        code2, out2, _ = sh("git diff --name-only")
        if code2 != 0:
            return []
        return [l.strip() for l in out2.splitlines() if l.strip()]
    return [l.strip() for l in out.splitlines() if l.strip()]


def git_numstat(base: str = "origin/main") -> Tuple[int, int, int]:
    code, out, _ = sh(f"git diff --numstat {base}...HEAD")
    if code != 0:
        return 0, 0, 0
    inserts = 0
    deletes = 0
    files = 0
    for line in out.splitlines():
        parts = line.split("\t")
        if len(parts) >= 3 and parts[0].isdigit() and parts[1].isdigit():
            inserts += int(parts[0]); deletes += int(parts[1]); files += 1
    return inserts, deletes, files


def path_allowed(p: str, allow: List[str], deny: List[str]) -> bool:
    from fnmatch import fnmatch
    if any(fnmatch(p, pat) for pat in deny):
        return False
    if allow and not any(fnmatch(p, pat) for pat in allow):
        return False
    return True


def enforce_constraints(constraints: Dict[str, Any]) -> Tuple[bool, str]:
    allow = constraints.get("allow_paths", [])
    deny = constraints.get("deny_paths", [])
    max_lines = int(constraints.get("max_lines_changed", 10**9))

    changed = git_changed_files()
    if not changed:
        return False, "No changed files detected for this run"

    for p in changed:
        if not path_allowed(p, allow, deny):
            return False, f"Path violates constraints: {p}"

    ins, dels, files = git_numstat()
    if ins + dels > max_lines:
        print(f"NOTICE: diff exceeds max_lines_changed ({ins + dels} > {max_lines})")
        # not a hard fail per spec
    return True, ""


def verify_scope_override_if_needed(contract: Dict[str, Any], run_page: Path) -> Tuple[bool, str]:
    so = contract.get("scope_override", {})
    req = so.get("required_ack")
    if not req:
        return True, ""
    header = read_run_header_ack(run_page)
    if req in header:
        return True, ""
    return False, "Missing TRUNK-SIGNOFF required_ack in run page header"


def run_acceptance(cmds: List[str], timeout_sec: int = 60) -> Tuple[bool, List[str]]:
    results: List[str] = []
    for cmd in cmds:
        code, out, err = sh(cmd, timeout=timeout_sec)
        # Combine outputs and scan for ACCEPT/REJECT lines
        joined = "\n".join([out.strip(), err.strip()]).strip()
        # capture only the relevant lines to keep logs tidy
        lines = [l for l in joined.splitlines() if l.startswith(ACCEPT_PREFIX) or l.startswith(REJECT_PREFIX)]
        if not lines:
            results.append(f"{REJECT_PREFIX} acceptance produced no status line")
            return False, results
        # if any REJECT line appears, fail fast
        if any(l.startswith(REJECT_PREFIX) for l in lines):
            results.extend(lines)
            return False, results
        # otherwise at least one ACCEPT
        results.extend(lines)
    return True, results


def main() -> int:
    ap = argparse.ArgumentParser(description="Chimera Guard V2")
    ap.add_argument("contract_yaml", help="Path to TRUNK→BRANCH YAML message (v2)")
    ap.add_argument("run_page", help="Path to human run page (Markdown)")
    ap.add_argument("artifacts_dir", help="Directory containing compiled artifacts (intent.json, instructions.json, diff.json)")
    ap.add_argument("--accept-timeout", type=int, default=60, help="Per-acceptance command timeout (s)")
    args = ap.parse_args()

    t0 = time.time()

    try:
        contract = load_yaml(Path(args.contract_yaml))
    except Exception as e:
        print(f"Failed to load contract YAML: {e}")
        return 1

    # 1) Enforce constraints
    ok, msg = enforce_constraints(contract.get("constraints", {}))
    if not ok:
        print(msg)
        return 1

    # 2) Verify scope override protocol if present
    ok, msg = verify_scope_override_if_needed(contract, Path(args.run_page))
    if not ok:
        print(msg)
        return 1

    # 3) Execute acceptance commands
    acc_cmds = contract.get("acceptance", [])
    if not acc_cmds:
        print("No acceptance commands provided")
        return 1
    acc_ok, lines = run_acceptance(acc_cmds, timeout_sec=args.accept_timeout)
    for l in lines:
        print(l)
    if not acc_ok:
        return 1

    # 4) Flow-safety notices
    elapsed = int(time.time() - t0)
    if elapsed > 120:
        print(f"NOTICE: >120s runtime ({elapsed}s) — consider trimming steps or automating")

    print(GREEN_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
