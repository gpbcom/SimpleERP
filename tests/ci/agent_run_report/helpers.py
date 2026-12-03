from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes

SECRET_SENTENCE = "Acme Holdings owes invoice 4471 to Jane Roe of Lyon."
RUNNER_NAME = "erp-runner-7"
RUNNER_ENVIRONMENT = "self-hosted"


def result_message(subtype: str, num_turns: int = 12, total_cost_usd: float = 0.42) -> JsonTypes.Object:
    return {"type": "result", "subtype": subtype, "num_turns": num_turns, "total_cost_usd": total_cost_usd}


def assistant_message(text: str = SECRET_SENTENCE) -> JsonTypes.Object:
    return {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}


def write_execution(tmp_path: Path, messages: List[JsonTypes.Object]) -> Path:
    path = tmp_path / "execution.json"
    path.write_text(json.dumps(messages), encoding="utf-8")
    return path


def run_script(tmp_path: Path, *args: str) -> Tuple[subprocess.CompletedProcess[str], Dict[str, str], str]:
    """Run ``agent_run_report.py`` and return the process, the parsed GITHUB_OUTPUT and the step summary."""
    output = tmp_path / "github_output"
    summary = tmp_path / "step_summary"
    output.write_text("", encoding="utf-8")
    summary.write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agents" / "agent_run_report.py"
    env = {
        **os.environ,
        "GITHUB_OUTPUT": str(output),
        "GITHUB_STEP_SUMMARY": str(summary),
        "RUNNER_NAME": RUNNER_NAME,
        "RUNNER_ENVIRONMENT": RUNNER_ENVIRONMENT,
    }
    result = subprocess.run([sys.executable, str(script), *args], env=env, capture_output=True, text=True, check=False)
    values: Dict[str, str] = {}
    for line in output.read_text(encoding="utf-8").splitlines():
        key, _, value = line.partition("=")
        values[key] = value
    return result, values, summary.read_text(encoding="utf-8")


def run_report(
    tmp_path: Path, outcome: str, execution_file: Optional[Path], max_turns: int = 30
) -> Tuple[subprocess.CompletedProcess[str], Dict[str, str], str]:
    target = execution_file if execution_file is not None else tmp_path / "missing.json"
    return run_script(
        tmp_path, "run", "--outcome", outcome, "--execution-file", str(target), "--max-turns", str(max_turns)
    )


def run_verdict(
    tmp_path: Path, result: str, stop_reason: str, max_turns: int = 30
) -> Tuple[subprocess.CompletedProcess[str], Dict[str, str], str]:
    return run_script(
        tmp_path, "verdict", "--result", result, "--stop-reason", stop_reason, "--max-turns", str(max_turns)
    )
