from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, List

# Third-party imports
import pytest

# First-party imports
from tests.harness.check_plan.helpers import (
    APPROVED,
    TICKET_ID,
    a_task,
    json_block,
    plan_text,
    run_script,
    write_plan_text,
)


class TestCheckPlanCompose:
    COMPOSE: ClassVar[str] = "infra/compose/compose.yaml"
    CHART: ClassVar[str] = "infra/helm/charts/devops/values.yaml"

    def problems(self, root: Path, files: List[str], assumption: str = "") -> str:
        tasks = [a_task("K01", "test-writer", 1), a_task("K02", "implementer", 2, ["K01"], files)]
        write_plan_text(root, plan_text(APPROVED, f"{assumption}\n\n{json_block(tasks)}"))
        return run_script(TICKET_ID, "--root", str(root)).stdout

    @pytest.mark.parametrize("deployed", ["backend/devops/Dockerfile", "frontend/portals/customer/Dockerfile", CHART])
    def test_an_image_or_a_chart_changed_without_compose_is_refused(self, tmp_path: Path, deployed: str) -> None:
        found = self.problems(tmp_path, [deployed])
        assert "TKT-34" in found
        assert deployed in found

    @pytest.mark.parametrize("deployed", ["backend/devops/Dockerfile", CHART])
    def test_a_plan_that_changes_the_compose_file_too_passes(self, tmp_path: Path, deployed: str) -> None:
        assert self.problems(tmp_path, [deployed, self.COMPOSE]) == ""

    def test_a_plan_that_says_why_compose_needs_no_change_passes(self, tmp_path: Path) -> None:
        assert self.problems(tmp_path, [self.CHART], "- No Compose change: only a network policy changes.") == ""

    @pytest.mark.parametrize("assumption", ["- No Compose change:", "- No Compose change: <why>"])
    def test_an_empty_reason_is_refused(self, tmp_path: Path, assumption: str) -> None:
        assert "TKT-34" in self.problems(tmp_path, [self.CHART], assumption)

    @pytest.mark.parametrize(
        "added", ["infra/compose/compose.sales.yaml", "docker-compose.yml", "backend/x/compose.yaml"]
    )
    def test_another_compose_file_is_refused(self, tmp_path: Path, added: str) -> None:
        assert "another Compose file" in self.problems(tmp_path, [self.COMPOSE, added])

    @pytest.mark.parametrize(
        "other", ["infra/helm/charts/devops/README.md", "backend/devops/src/erp_devops/api/app.py", "qa/compose.yaml"]
    )
    def test_a_plan_that_deploys_nothing_new_needs_no_compose_change(self, tmp_path: Path, other: str) -> None:
        assert "TKT-34" not in self.problems(tmp_path, [other])
