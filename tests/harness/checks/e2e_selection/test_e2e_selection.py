"""The checks run the stack and Playwright exactly when CI does: when CI's selection says ``e2e=true`` (TKT-6)."""

from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from erp_harness.checks.kinds.infra.e2e_checks import E2eChecks
from erp_harness.layout.ci_selection import CiSelection

REPOSITORY = Path(__file__).resolve().parents[4]
SERVICE = "backend/platform"
APP = "frontend/backoffice"
SERVICE_SOURCE = f"{SERVICE}/src/erp_platform/service/companies/company.py"
OPENAPI = f"{SERVICE}/openapi.json"
SCREEN = f"{APP}/src/App.vue"
FILES = [
    f"{SERVICE}/pyproject.toml",
    f"{SERVICE}/Dockerfile",
    SERVICE_SOURCE,
    OPENAPI,
    f"{APP}/package.json",
    f"{APP}/Dockerfile",
    SCREEN,
]


def a_repository(tmp_path: Path) -> Path:
    root = tmp_path / "root"
    for name in FILES:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("{}\n" if name.endswith(".json") else "x\n", encoding="utf-8")
    return root


class TestE2eSelection:
    @pytest.mark.parametrize(
        ("changed", "runs"),
        [
            ([SERVICE_SOURCE], False),
            ([f"{SERVICE}/Dockerfile"], False),
            (["docs/specs/x.md"], False),
            ([SCREEN], True),
            ([OPENAPI], True),
            (["compose.e2e.yaml"], True),
            ([SERVICE_SOURCE, SCREEN], True),
        ],
    )
    def test_the_checks_run_playwright_when_ci_s_selection_does(
        self, tmp_path: Path, changed: List[str], runs: bool
    ) -> None:
        root = a_repository(tmp_path)
        assert CiSelection(scripts=REPOSITORY).e2e(root, changed) is runs
        assert E2eChecks(ci=CiSelection(scripts=REPOSITORY)).e2e_changed(changed, root) is runs

    def test_without_ci_s_selection_a_back_end_change_still_runs_the_stack(self, tmp_path: Path) -> None:
        root = a_repository(tmp_path)
        ci = CiSelection(scripts=tmp_path / "no-scripts")
        assert ci.e2e(root, [SERVICE_SOURCE]) is None
        assert E2eChecks(ci=ci).e2e_changed([SERVICE_SOURCE], root) is True
