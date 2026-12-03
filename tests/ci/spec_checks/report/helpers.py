from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes

ROOT = Path(__file__).resolve().parents[4]
SCRIPT = ROOT / ".github" / "scripts" / "spec_checks" / "report.py"
SPEC_IDS = ROOT / ".claude" / "skills" / "ticket" / "scripts" / "spec_ids.py"
PULL_REQUEST = "owner/name#418"
COMMENT_MARKER = "<!-- spec-check-report -->"
PAGE = "docs/specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md"
OTHER_PAGE = "docs/specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md"
DECIDED_PAGE = "docs/specs/06-decisions/vision/d443-paid-plugins-sell-support-updates-hosting.md"
OPEN_PAGE = "docs/specs/06-decisions/vision/d900-an-open-question.md"
SEATS = "Each company pays for seats per user."
HOURS = "A maintainer answers within 48 hours."

DECISION_TEMPLATE = "# {title}\n\n**Status:** {status}\n\n## Choice\n\nSupport, updates and hosting only: no seats.\n"


def write_specs(root: Path) -> None:
    """Write a fixture ``docs/specs/``: D443 decided and D900 still open."""
    for page, title, status in (
        (DECIDED_PAGE, "D443 Paid plugins sell support", "✅ decided"),
        (OPEN_PAGE, "D900 An open question", "🔄 open"),
    ):
        path = root / page
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(DECISION_TEMPLATE.format(title=title, status=status), encoding="utf-8")


def tool_check(
    name: str = "links", passed: bool = True, findings: Optional[List[JsonTypes.Object]] = None
) -> JsonTypes.Object:
    return {"name": name, "passed": passed, "findings": findings or []}


def broken_link_check() -> JsonTypes.Object:
    finding = {"page": PAGE, "line": 9, "message": "The link ../missing.md is broken."}
    return tool_check("links", False, [finding])


def statement(page: str = PAGE, line: int = 12, text: str = SEATS, proposed: bool = False) -> JsonTypes.Object:
    return {"page": page, "line": line, "text": text, "sources": [], "proposed": proposed, "value": text}


def unsourced(page: str = PAGE, line: int = 12, text: str = SEATS) -> JsonTypes.Object:
    return {"page": page, "line": line, "statement": text}


def contradiction(decision: str = "D443", page: str = PAGE, line: int = 12, text: str = SEATS) -> JsonTypes.Object:
    return {"page": page, "line": line, "statement": text, "decision": decision, "reason": "D443 sells no seats."}


def findings(
    unsourced_items: Optional[List[JsonTypes.Object]] = None,
    contradictions: Optional[List[JsonTypes.Object]] = None,
) -> JsonTypes.Object:
    return {"unsourced": unsourced_items or [], "contradictions": contradictions or []}


def run_report(
    tmp_path: Path,
    tools: Optional[List[JsonTypes.Object]] = None,
    statements: Optional[List[JsonTypes.Object]] = None,
    unsourced_by_tools: Optional[List[JsonTypes.Object]] = None,
    ai_findings: Optional[JsonTypes.Object] = None,
    findings_file: str = "given",
) -> Tuple[subprocess.CompletedProcess[str], JsonTypes.Object, str]:
    """Run ``report.py`` on fixture inputs and return the process, the report and the comment.

    ``findings_file`` is ``given`` (written from ``ai_findings``, empty when ``None``), ``missing`` (no
    ``--findings`` option) or ``unreadable`` (a file that is not JSON).
    """
    write_specs(tmp_path)
    tools_file = tmp_path / "tools.json"
    statements_file = tmp_path / "statements.json"
    findings_path = tmp_path / "findings.json"
    out = tmp_path / "report.json"
    comment = tmp_path / "comment.md"
    checks = tools if tools is not None else [tool_check()]
    tools_file.write_text(json.dumps({"tool_checks": checks}), encoding="utf-8")
    statements_file.write_text(
        json.dumps({"statements": statements or [], "unsourced": unsourced_by_tools or []}), encoding="utf-8"
    )
    arguments = [
        "--root", str(tmp_path),
        "--pull-request", PULL_REQUEST,
        "--tools", str(tools_file),
        "--statements", str(statements_file),
        "--out", str(out),
        "--comment", str(comment),
    ]  # fmt: skip
    if findings_file == "given":
        content = json.dumps(ai_findings if ai_findings is not None else findings())
        findings_path.write_text(content, encoding="utf-8")
        arguments += ["--findings", str(findings_path)]
    elif findings_file == "unreadable":
        findings_path.write_text("{not json", encoding="utf-8")
        arguments += ["--findings", str(findings_path)]
    return run_arguments(arguments, out, comment)


def run_arguments(
    arguments: List[str], out: Path, comment: Path
) -> Tuple[subprocess.CompletedProcess[str], JsonTypes.Object, str]:
    """Run ``report.py`` with raw arguments and read back what it wrote, when it wrote it."""
    assert SCRIPT.exists(), "report.py is not written yet."
    result = subprocess.run([sys.executable, str(SCRIPT), *arguments], capture_output=True, text=True, check=False)
    report = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    text = comment.read_text(encoding="utf-8") if comment.exists() else ""
    return result, report, text
