from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

SCRIPT = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "bugs" / "reproduction_record.py"
COMMIT = "0123456789abcdef0123456789abcdef01234567"
SPEC = "docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md"
SOURCE = "backend/sales/src/erp_sales/service/quotes/quote_service.py"
SOURCE_LINES = 12


def a_checkout(base: Path) -> Path:
    """Build a small fake checkout holding one source file of twelve lines and one specification page."""
    root = base / "checkout"
    source = root / SOURCE
    source.parent.mkdir(parents=True)
    source.write_text("".join(f"line {number}\n" for number in range(1, SOURCE_LINES + 1)), encoding="utf-8")
    page = root / SPEC
    page.parent.mkdir(parents=True)
    page.write_text("# BR-F25-06\n", encoding="utf-8")
    return root


def a_reproduction(outcome: str = "reproduced") -> Dict[str, JsonValue]:
    """Return the reproduce agent's result, with two steps and one piece of evidence unless not reproduced."""
    if outcome == "reproduced":
        return {
            "outcome": outcome,
            "steps": ["Open the quote list.", "Click on Create."],
            "evidence": ["Screenshot of the error banner."],
        }
    return {"outcome": outcome, "steps": [], "evidence": []}


def a_cause(path: str = SOURCE, line: int = 3, spec: str = SPEC, status: str = "found") -> Dict[str, JsonValue]:
    """Return the root-cause agent's result with one located cause."""
    return {
        "status": status,
        "causes": [{"path": path, "line": line, "explanation": "The total is computed before the discount."}],
        "specs": [spec],
    }


def run_record(
    base: Path,
    reproduction: Dict[str, JsonValue],
    cause: Optional[Dict[str, JsonValue]] = None,
    request: str = "42",
) -> Tuple[subprocess.CompletedProcess[str], Optional[Dict[str, JsonValue]]]:
    """Write the input files, run the script and return its result with the record it wrote, or None."""
    root = a_checkout(base)
    reproduction_file = base / "reproduction.json"
    reproduction_file.write_text(json.dumps(reproduction), encoding="utf-8")
    out = base / "record.json"
    command: List[str] = [
        sys.executable,
        str(SCRIPT),
        "--request",
        request,
        "--commit",
        COMMIT,
        "--root",
        str(root),
        "--reproduction",
        str(reproduction_file),
        "--out",
        str(out),
    ]
    if cause is not None:
        cause_file = base / "cause.json"
        cause_file.write_text(json.dumps(cause), encoding="utf-8")
        command += ["--cause", str(cause_file)]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    record: Optional[Dict[str, JsonValue]] = None
    if out.exists():
        record = json.loads(out.read_text(encoding="utf-8"))
    return result, record
