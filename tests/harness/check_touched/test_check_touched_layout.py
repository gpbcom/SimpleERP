from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from tests.harness.check_touched.helpers import (
    add_worktree,
    detector_files,
    git,
    make_repo,
    real_catalogue,
    run_hook,
)


class TestCheckTouchedLayout:
    def dry_run(self, tmp_path: Path, created: List[str], present: List[str]) -> List[str]:
        tmp_path.mkdir(parents=True, exist_ok=True)
        main = make_repo(tmp_path, real_catalogue(), detector_files())
        worker = add_worktree(main, tmp_path)
        for relative in created:
            path = worker / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x = 1\n", encoding="utf-8")
        for relative in present:
            (worker / relative).mkdir(parents=True, exist_ok=True)
        return run_hook(worker, "--dry-run").stdout.splitlines()

    def test_a_service_change_lists_ruff_mypy_and_the_tests_of_its_package(self, tmp_path: Path) -> None:
        source = "backend/sales/src/erp_sales/service/quotes/quote.py"
        before = self.dry_run(tmp_path / "a", [source], [])
        assert any(line.endswith(f"uv run ruff check {source}") for line in before)
        assert any(line.endswith(f"uv run ruff format --check {source}") for line in before)
        assert not any("pytest" in line for line in before)
        after = self.dry_run(tmp_path / "b", [source], ["backend/sales/tests/service/quotes"])
        assert any(
            line.endswith("uv run --all-packages pytest backend/sales/tests -q -n 2 -o verbosity_assertions=2")
            for line in after
        )

    def test_a_file_under_the_old_services_folder_selects_no_service_check(self, tmp_path: Path) -> None:
        source = "backend/services/x/src/erp_x/service/quotes/quote.py"
        lines = self.dry_run(tmp_path, [source], ["backend/services/x/tests"])
        assert not any("backend/x" in line for line in lines)
        assert not any("pytest backend/services" in line or "mypy backend/services" in line for line in lines)

    def test_mypy_runs_on_the_source_folder_as_its_own_module_root(self, tmp_path: Path) -> None:
        lines = self.dry_run(tmp_path, ["backend/shared/lifecycle/src/erp_lifecycle/runnables/runnable.py"], [])
        expected = (
            "mypy backend/shared/lifecycle: MYPYPATH=backend/shared/lifecycle/src "
            "uv run --all-packages mypy backend/shared/lifecycle/src"
        )
        assert expected in lines

    @pytest.mark.parametrize(
        ("source", "package", "tests"),
        [
            ("backend/models/src/erp_models/sales/quote.py", "backend/models", "backend/models/tests/sales"),
            (
                "backend/shared/lifecycle/src/erp_lifecycle/runnables/runnable.py",
                "backend/shared/lifecycle",
                "backend/shared/lifecycle/tests/runnables",
            ),
            ("plugins/shopify/src/erp_shopify/service/sync.py", "plugins/shopify", "plugins/shopify/tests/service"),
            ("sdk/src/erp_sdk/cli/main.py", "sdk", "sdk/tests/cli"),
        ],
    )
    def test_every_package_kind_lists_its_mypy_and_its_tests(
        self, tmp_path: Path, source: str, package: str, tests: str
    ) -> None:
        lines = self.dry_run(tmp_path, [source], [tests])
        assert any(line.endswith(f"uv run --all-packages mypy {package}/src") for line in lines)
        assert any(
            line.endswith(f"uv run --all-packages pytest {package}/tests -q -n 2 -o verbosity_assertions=2")
            for line in lines
        )

    @pytest.mark.parametrize(
        ("test_file", "root"),
        [
            ("backend/sales/tests/service/quotes/test_quote.py", "backend/sales/tests"),
            ("tests/conventions/test_layers.py", "tests"),
        ],
    )
    def test_a_change_only_under_tests_lists_ruff_and_the_collection_but_no_test_run(
        self, tmp_path: Path, test_file: str, root: str
    ) -> None:
        lines = self.dry_run(tmp_path, [test_file], [])
        assert any(line.endswith(f"uv run ruff check {test_file}") for line in lines)
        collect = (
            f"pytest collect {root}: uv run --all-packages pytest --collect-only -q -p no:cacheprovider {test_file}"
        )
        assert collect in lines
        assert not any("pytest" in line and "--collect-only" not in line for line in lines)
        assert not any("mypy" in line for line in lines)

    def test_a_harness_script_is_linted_and_runs_the_convention_tests_not_the_repository_suite(
        self, tmp_path: Path
    ) -> None:
        lines = self.dry_run(
            tmp_path, [".claude/scripts/tickets/checks.py"], ["tests/harness/checks", "tests/conventions"]
        )
        assert any(line.endswith("uv run ruff check .claude/scripts/tickets/checks.py") for line in lines)
        assert any(
            line.endswith("uv run --all-packages pytest tests/conventions -q -n 2 -o verbosity_assertions=2")
            for line in lines
        )
        assert not any(
            line.endswith("uv run --all-packages pytest tests -q -n 2 -o verbosity_assertions=2") for line in lines
        )

    @pytest.mark.parametrize("app", ["frontend/backoffice", "frontend/portals/customer", "frontend/packages/ui"])
    def test_a_front_end_change_lists_its_pnpm_checks(self, tmp_path: Path, app: str) -> None:
        lines = self.dry_run(tmp_path, [f"{app}/src/a.ts", f"{app}/package.json"], [])
        for kind in ("lint", "typecheck", "test"):
            assert any(line.endswith(f"pnpm --filter ./{app} run --if-present {kind}") for line in lines)

    def test_a_playwright_change_lists_lint_and_typecheck_but_not_the_unit_tests(self, tmp_path: Path) -> None:
        app = "frontend/backoffice"
        main = make_repo(tmp_path, real_catalogue())
        (main / app).mkdir(parents=True)
        (main / app / "package.json").write_text("{}", encoding="utf-8")
        git(main, "add", "-A")
        git(main, "commit", "-m", "the app")
        worker = add_worktree(main, tmp_path)
        (worker / app / "e2e").mkdir()
        (worker / app / "e2e" / "quotes.spec.ts").write_text("", encoding="utf-8")
        lines = run_hook(worker, "--dry-run").stdout.splitlines()
        assert any(line.endswith(f"pnpm --filter ./{app} run --if-present typecheck") for line in lines)
        assert not any(line.endswith("run --if-present test") for line in lines)

    def test_an_infra_change_lists_the_terraform_format_check(self, tmp_path: Path) -> None:
        lines = self.dry_run(tmp_path, ["infra/terraform/ovhcloud/main.tf"], [])
        assert any("terraform fmt -check -recursive infra/terraform/ovhcloud" in line for line in lines)
