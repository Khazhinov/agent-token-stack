#!/usr/bin/env python3
"""Adapt RTK's Claude PreToolUse hook output to Codex hooks."""
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path


def preserve(command: str) -> bool:
    # RTK can remove significant whitespace, lines and final report markers.
    # Only optimize simple commands. A shell pipeline may consume their output.
    if any(char in command for char in "\n|&;<>\x60$()"):
        return True
    try:
        words = shlex.split(command)
    except ValueError:
        return True
    if not words or words[0] in {"command", "hc", "wc"}:
        return True
    if any(w in {"--json", "--json-lines", "--null", "--null-data", "--porcelain", "-0", "-z"}
           or w.startswith(("--porcelain=", "--format=", "--pretty=")) for w in words):
        return True
    if "git" in words:
        if "show" in words or "diff" in words:
            return True
        short = any(w.startswith("-") and not w.startswith("--") and "s" in w for w in words)
        return "status" in words and ("--short" in words or short)
    return False


def main() -> int:
    payload = sys.stdin.read()
    try:
        command = json.loads(payload)["tool_input"]["command"]
    except (KeyError, TypeError, ValueError):
        return 0
    if not isinstance(command, str) or preserve(command):
        return 0
    binary = shutil.which("rtk") or str(Path.home() / ".local/bin/rtk")
    try:
        proc = subprocess.run([binary, "hook", "claude"], input=payload, text=True,
                              capture_output=True, timeout=3, check=False)
        if proc.returncode or not proc.stdout.strip():
            return 0
        output = json.loads(proc.stdout)
        specific = output["hookSpecificOutput"]
        updated = specific["updatedInput"]["command"]
    except (KeyError, TypeError, ValueError, OSError, subprocess.TimeoutExpired):
        return 0
    if isinstance(updated, str) and updated.strip() and updated != command:
        specific.setdefault("permissionDecision", "allow")
        print(json.dumps(output, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
