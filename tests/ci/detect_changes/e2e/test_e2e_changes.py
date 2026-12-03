"""Playwright runs against the real images only when a front-end image is built, or everything is (TKT-6)."""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.detect_changes.helpers import (
    BACKOFFICE,
    CUSTOMER_PORTAL,
    E2E_KEY,
    OPENAPI_DOCUMENT,
    SALES,
    UI,
    detect,
    nothing,
    outputs,
    run_detector,
    write_repo_without_front_ends,
)


class TestE2eChanges:
    @pytest.mark.parametrize(
        "path",
        [
            f"{BACKOFFICE}/src/views/customers/customer_list.vue",
            f"{BACKOFFICE}/e2e/customers/customers.e2e.ts",
            f"{CUSTOMER_PORTAL}/src/main.ts",
            f"{UI}/src/button.ts",
            f"{SALES}/{OPENAPI_DOCUMENT}",
        ],
    )
    def test_a_change_that_builds_a_front_end_image_runs_playwright(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path])[E2E_KEY] == "true"

    @pytest.mark.parametrize(
        "path",
        [
            f"{SALES}/src/erp_sales/service/orders/order.py",
            f"{SALES}/conf/app.yaml",
            f"{SALES}/Dockerfile",
            "plugins/hello/src/hello.py",
            "infra/terraform/modules/network/main.tf",
            "tests/conventions/test_x.py",
            "docs/specs/x.md",
        ],
    )
    def test_a_change_that_leaves_every_screen_and_the_api_as_they_were_runs_no_playwright(
        self, tmp_path: Path, path: str
    ) -> None:
        assert detect(tmp_path, [path])[E2E_KEY] == "false"

    @pytest.mark.parametrize(
        "path",
        [
            f"{BACKOFFICE}/.graphify/graph.svg",
            f"{UI}/.graphify/graph.svg",
            f"{SALES}/.graphify/graph.svg",
            "frontend/.graphify/graph.svg",
            ".graphify/graph.svg",
        ],
    )
    def test_a_redrawn_graph_selects_nothing_since_the_graphs_job_checks_it(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path]) == nothing()

    def test_a_redrawn_graph_beside_a_screen_change_still_runs_playwright(self, tmp_path: Path) -> None:
        changed = [f"{BACKOFFICE}/.graphify/graph.svg", f"{BACKOFFICE}/src/main.ts"]
        assert detect(tmp_path, changed)[E2E_KEY] == "true"

    @pytest.mark.parametrize("path", ["compose.e2e.yaml", ".github/scripts/playwright.sh", "pnpm-lock.yaml"])
    def test_a_shared_path_selects_everything_and_runs_playwright(self, tmp_path: Path, path: str) -> None:
        assert detect(tmp_path, [path])[E2E_KEY] == "true"

    def test_all_runs_playwright(self, tmp_path: Path) -> None:
        assert detect(tmp_path, [], "--all")[E2E_KEY] == "true"

    def test_a_back_end_and_a_front_end_change_together_run_playwright(self, tmp_path: Path) -> None:
        changed = [f"{SALES}/src/erp_sales/service/orders/order.py", f"{BACKOFFICE}/src/main.ts"]
        assert detect(tmp_path, changed)[E2E_KEY] == "true"

    def test_a_repository_without_a_front_end_image_runs_no_playwright_even_for_everything(
        self, tmp_path: Path
    ) -> None:
        write_repo_without_front_ends(tmp_path)
        result = run_detector(tmp_path, [], "--all")
        assert result.returncode == 0, result.stderr
        assert outputs(result)[E2E_KEY] == "false"
