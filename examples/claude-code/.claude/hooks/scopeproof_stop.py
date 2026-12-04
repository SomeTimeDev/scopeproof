"""Claude Code Stop hook: run ScopeProof before Claude finishes a turn.

If the working tree drifted outside the task scope, the report is sent back to
Claude (exit code 2 + stderr) so it can fix the drift or explain it. The hook
blocks at most once per stop: when Claude Code is already continuing because of
a stop hook (`stop_hook_active`), it lets the turn end.

By default it checks uncommitted changes against HEAD. Set SCOPEPROOF_BASE (for
example to origin/main) to also cover changes the agent has already committed.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        event = {}
    if event.get("stop_hook_active"):
        return 0

    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or Path.cwd())
    if not (project_dir / "scopeproof.yml").exists():
        return 0

    executable = shutil.which("scopeproof")
    command = [executable] if executable else [sys.executable, "-m", "scopeproof"]
    result = subprocess.run(
        [*command, "check", "--base", os.environ.get("SCOPEPROOF_BASE", "HEAD")],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    if result.returncode == 1:
        sys.stderr.write(
            "ScopeProof found scope drift in the current changes. Fix it, or tell the user "
            "why the extra changes are needed.\n\n"
        )
        sys.stderr.write(result.stdout)
        return 2
    if result.returncode != 0:
        # Config or Git problem: show it to the user without blocking Claude.
        sys.stderr.write(result.stderr or result.stdout)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
