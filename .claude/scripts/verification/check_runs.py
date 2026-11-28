from __future__ import annotations

# Standard library imports
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Optional

CANNOT_RUN_EXIT_CODES = (126, 127)


def slug(name: str) -> str:
    """Return a file name made of lowercase letters, digits and dashes for a check name."""
    text = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return text if text else "check"


def result_of(
    check: Dict[str, str], exit_code: Optional[int], evidence: Path, status: str, reason: str
) -> Dict[str, object]:
    """Return the result record of one check."""
    return {
        "name": check["name"],
        "command": check["command"],
        "exit_code": exit_code,
        "evidence": str(evidence),
        "status": status,
        "reason": reason,
    }


def run_check(cwd: Path, check: Dict[str, str], evidence: Path, timeout_s: int) -> Dict[str, object]:
    """Run one check with bash in ``cwd``, writing stdout and stderr together to ``evidence``."""
    try:
        with evidence.open("w", encoding="utf-8") as log:
            completed = subprocess.run(
                ["bash", "-c", check["command"]],
                cwd=cwd,
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=timeout_s,
                check=False,
            )
    except subprocess.TimeoutExpired:
        return result_of(check, None, evidence, "blocked", f"The check ran longer than {timeout_s} seconds.")
    except OSError as error:
        return result_of(check, None, evidence, "blocked", f"The check could not start: {type(error).__name__}.")
    code = completed.returncode
    if code == 0:
        return result_of(check, code, evidence, "passed", "")
    if code in CANNOT_RUN_EXIT_CODES:
        return result_of(check, code, evidence, "blocked", f"The command could not run (exit code {code}).")
    return result_of(check, code, evidence, "failed", f"The command exited with code {code}.")


def run_checks(cwd: Path, checks: List[Dict[str, str]], evidence_dir: Path, timeout_s: int) -> List[Dict[str, object]]:
    """Run every check in order, even after a failure, and return their results.

    Run the required checks of a work contract and keep their command, exit code and evidence.

    The exit code decides, never a reading of the output (UC-F25-34, steps 2 and 3, error flows 2e and 2f). A check that
    cannot run (exit 126 or 127, a timeout, an operating system error) is ``blocked``, never ``passed``.
    """
    evidence_dir.mkdir(parents=True, exist_ok=True)
    results: List[Dict[str, object]] = []
    used: Dict[str, int] = {}
    for check in checks:
        base = slug(check["name"])
        used[base] = used.get(base, 0) + 1
        name = base if used[base] == 1 else f"{base}-{used[base]}"
        results.append(run_check(cwd, check, evidence_dir / f"{name}.log", timeout_s))
    return results
