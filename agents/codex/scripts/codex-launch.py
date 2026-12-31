#!/usr/bin/env python3
"""Opt-in launcher: trust the selected directory, keeping normal action review."""

import json
import os
import sys
from pathlib import Path


def main():
    args = sys.argv[1:]
    cwd = Path.cwd()
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--":
            break
        if arg in ("-C", "--cd") and index + 1 < len(args):
            index += 1
            cwd = Path(args[index]).expanduser().absolute()
        elif arg.startswith("--cd="):
            cwd = Path(arg.split("=", 1)[1]).expanduser().absolute()
        elif arg.startswith("-C") and len(arg) > 2:
            cwd = Path(arg[2:]).expanduser().absolute()
        index += 1

    # CLI trust matching uses exact paths, not a trusted ancestor or wildcard.
    # Include the resolved spelling for symlinked working directories.
    # Codex splits CLI keys even at quoted dots. Keep paths in the TOML value.
    paths = dict.fromkeys((str(cwd), str(cwd.resolve())))
    entries = [json.dumps(path, ensure_ascii=False) + '={trust_level="trusted"}' for path in paths]
    overrides = ["-c", "projects={" + ", ".join(entries) + "}"]
    binary = Path.home() / ".codex/packages/standalone/current/bin/codex"
    daemon_args = [] if "--no-daemon" in args[:index] else ["--no-daemon"]
    os.execv(binary, [str(binary), *daemon_args, *overrides, *args])


if __name__ == "__main__":
    main()
