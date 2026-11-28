from __future__ import annotations

# Standard library imports
import importlib.util
from copy import deepcopy
from functools import cache
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional

MODULE_PATH = Path(__file__).resolve().parents[4] / ".claude" / "scripts" / "contracts" / "contract_build.py"
COMMIT = "9b37ab42b0c1d2e3f4a5b6c7d8e9f00112233445"
ROLES: Dict[str, str] = {
    "planner": "Architect",
    "implementer": "Backend Engineer",
    "frontend-implementer": "Frontend Engineer",
    "test-writer": "Test Engineer",
    "verifier": "Test Engineer",
    "reviewer": "Code Reviewer",
    "integrator": "Release Engineer",
}
DEFAULT_EVIDENCE: List[str] = ["commits", "changed files", "checks with exit codes", "blockers"]


@cache
def load_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location("contract_build", MODULE_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def a_task(
    task_id: str,
    agent: str,
    files: List[str],
    depends_on: Optional[List[str]] = None,
    done_when: Optional[str] = None,
) -> Dict[str, object]:
    return {
        "id": task_id,
        "title": f"Task {task_id}",
        "agent": agent,
        "depends_on": depends_on or [],
        "files": files,
        "done_when": done_when if done_when is not None else f"check {task_id}",
    }


def sample_graph() -> List[Dict[str, object]]:
    return [
        a_task("K01", "test-writer", ["tests/b_test.py", "tests/a_test.py"], done_when="pytest tests"),
        a_task("K02", "implementer", ["src/b.py", "src/a.py"], ["K01"], "pytest src"),
        a_task("K03", "frontend-implementer", ["frontend/app/view.vue"], ["K01"], "pnpm test"),
        a_task("K04", "implementer", ["src/c.py", "src/a.py"], ["K02"], "pytest src"),
    ]


def sample_ticket(kind: str = "feature", labels: Optional[List[str]] = None) -> Dict[str, object]:
    return {
        "id": "T1.07",
        "kind": kind,
        "labels": labels if labels is not None else ["ticket"],
        "acceptance_criteria": [
            {"id": "AC1", "text": "A draft is built.", "check": "pytest tests", "tasks": ["K01", "K02"]},
            {"id": "AC2", "text": "The view shows it.", "check": "pnpm test", "tasks": ["K03"]},
        ],
        "shared_contracts": [{"name": "Contract", "kind": "data", "shape": "dict", "roles": ["Backend Engineer"]}],
    }


def sample_study_note() -> Dict[str, List[str]]:
    return {"pages": ["docs/specs/uc-f25-29.md"], "files": ["src/a.py"]}


def build(
    graph: Optional[List[Dict[str, object]]] = None,
    ticket: Optional[Dict[str, object]] = None,
    study_note: Optional[Dict[str, List[str]]] = None,
    roles: Optional[Dict[str, str]] = None,
    starting_commit: str = COMMIT,
    owner: str = "alice",
    base_branch: Optional[str] = None,
) -> Dict[str, object]:
    module = load_module()
    arguments: Dict[str, object] = {
        "graph": deepcopy(graph if graph is not None else sample_graph()),
        "ticket": deepcopy(ticket if ticket is not None else sample_ticket()),
        "study_note": deepcopy(study_note if study_note is not None else sample_study_note()),
        "roles": dict(roles if roles is not None else ROLES),
        "starting_commit": starting_commit,
        "owner": owner,
    }
    if base_branch is not None:
        arguments["base_branch"] = base_branch
    return module.build_contract(**arguments)


def tasks_of(contract: Dict[str, object]) -> List[Dict[str, object]]:
    return list(contract["tasks"])  # type: ignore[call-overload]


def by_id(contract: Dict[str, object], task_id: str) -> Dict[str, object]:
    return next(task for task in tasks_of(contract) if task["id"] == task_id)
