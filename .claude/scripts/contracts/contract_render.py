"""Render a work contract as the Markdown comment of its ticket, and read it back.

The comment shows the contract to a person (UC-F25-30) and ends with a machine-readable marker holding the whole
contract as JSON (UC-F25-29, E-F25-19), so that the comment is the copy the ticket keeps.

Notes:
    - **Escaping.** The JSON is written with the comment opener as ``<\\u0021--`` and the comment closer as
      ``--\\u003e``. Both are valid JSON string escapes, so ``json.loads`` gives back the original text, while the
      marker can neither be closed early nor be reopened by text inside the contract.
    - The contract holds no customer data (E-F25-19).
"""

from __future__ import annotations

# Standard library imports
import json
from typing import Dict, List, Optional

MARKER = "<!-- work-contract"
CLOSER = "-->"
OPENER = "<!--"


def cell(value: object) -> str:
    """Make a value safe for a Markdown table cell.

    Args:
        value (object): The value to show.

    Returns:
        str: The text, with the pipe escaped and line breaks folded.
    """
    return str(value).replace("|", "\\|").replace("\n", " ")


def names(value: object) -> List[str]:
    """Read a list of strings from a contract field.

    Args:
        value (object): A list, or anything else.

    Returns:
        List[str]: The items as text, empty when the value is no list.
    """
    return [str(item) for item in value] if isinstance(value, list) else []


def records(value: object) -> List[Dict[str, object]]:
    """Read a list of records from a contract field.

    Args:
        value (object): A list of dictionaries, or anything else.

    Returns:
        List[Dict[str, object]]: The dictionaries, empty when the value is no list.
    """
    return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []


def bullets(items: List[str]) -> List[str]:
    """Write items as a bullet list.

    Args:
        items (List[str]): The items.

    Returns:
        List[str]: One line per item, or a line saying there is none.
    """
    return [f"- {item}" for item in items] if items else ["- None."]


def file_rows(contract: Dict[str, object]) -> List[str]:
    """Write one table row per file of the study note and of the ownership map.

    Args:
        contract (Dict[str, object]): The contract.

    Returns:
        List[str]: The rows, files sorted, each with its owner, its gap or its overlap.
    """
    owners: Dict[str, List[str]] = {}
    ownership = contract.get("file_ownership")
    if isinstance(ownership, dict):
        for role, files in ownership.items():
            for path in names(files):
                owners.setdefault(path, []).append(str(role))
    study = contract.get("study_note")
    if isinstance(study, dict):
        for path in names(study.get("files")):
            owners.setdefault(path, [])
    rows: List[str] = []
    for path in sorted(owners):
        roles = owners[path]
        if not roles:
            status = "no owner (gap)"
        elif len(roles) > 1:
            status = "overlap: " + ", ".join(roles)
        else:
            status = roles[0]
        rows.append(f"| {cell(path)} | {cell(status)} |")
    return rows


def flag_line(flag: Dict[str, object]) -> str:
    """Write one flag as a bullet.

    Args:
        flag (Dict[str, object]): The flag.

    Returns:
        str: The bullet, with the acceptance and its reason when the flag is accepted.
    """
    accepted = flag.get("accepted")
    line = f"- {flag.get('kind')} `{flag.get('code')}`: {flag.get('message')}"
    if isinstance(accepted, dict):
        return f"{line} Accepted by {accepted.get('by')} on {accepted.get('on')}: {accepted.get('reason')}"
    return f"{line} Not accepted."


def render_markdown(contract: Dict[str, object]) -> str:
    """Render a contract as the Markdown comment of its ticket.

    Args:
        contract (Dict[str, object]): The contract.

    Returns:
        str: The comment, ending with the work-contract marker that holds the contract as JSON.
    """
    lines: List[str] = [
        f"## Work contract of {contract.get('ticket')}",
        "",
        f"- State: {contract.get('state')}",
        f"- Version: {contract.get('version')}",
        f"- Starting commit: {contract.get('starting_commit')}",
        "",
        "### Acceptance criteria",
        "",
    ]
    criteria = []
    for criterion in records(contract.get("acceptance_criteria")):
        tasks = ", ".join(names(criterion.get("tasks")))
        criteria.append(
            f"{criterion.get('id')}: {criterion.get('text')} Check: `{criterion.get('check')}`. Tasks: {tasks}."
        )
    lines += bullets(criteria)
    lines += ["", "### Shared contracts", ""]
    shared = [
        f"{item.get('name')} ({item.get('kind')}): {item.get('shape')}. Roles: {', '.join(names(item.get('roles')))}."
        for item in records(contract.get("shared_contracts"))
    ]
    lines += bullets(shared)
    lines += ["", "### Files and their owners", "", "| File | Owner |", "| --- | --- |", *file_rows(contract)]
    lines += ["", "### Tasks, in order", ""]
    tasks_out = []
    for task in records(contract.get("tasks")):
        deps = ", ".join(names(task.get("depends_on"))) or "none"
        files = ", ".join(names(task.get("files")))
        tasks_out.append(
            f"{task.get('id')} {task.get('title')} ({task.get('role')}). Depends on: {deps}. "
            f"Files: {files}. Check: `{task.get('check')}`."
        )
    lines += bullets(tasks_out)
    lines += [
        "",
        "### Required checks",
        "",
        *bullets([f"`{check}`" for check in names(contract.get("required_checks"))]),
    ]
    lines += ["", "### Handoff evidence", "", *bullets(names(contract.get("handoff_evidence")))]
    lines += ["", "### Flags", "", *bullets([flag_line(flag)[2:] for flag in records(contract.get("flags"))])]
    body = json.dumps(contract, indent=2, ensure_ascii=False)
    body = body.replace(OPENER, "<\\u0021--").replace(CLOSER, "--\\u003e")
    lines += ["", MARKER, body, CLOSER, ""]
    return "\n".join(lines)


def read_markdown(text: str) -> Optional[Dict[str, object]]:
    """Read the contract back from the comment that holds it.

    Args:
        text (str): The text of a comment.

    Returns:
        Optional[Dict[str, object]]: The contract, or None when the text has no marker or its JSON is unreadable.
    """
    start = text.rfind(MARKER + "\n")
    if start < 0:
        return None
    rest = text[start + len(MARKER) :]
    end = rest.rfind(CLOSER)
    if end < 0:
        return None
    try:
        value = json.loads(rest[:end])
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None
