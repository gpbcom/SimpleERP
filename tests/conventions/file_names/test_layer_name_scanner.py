from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Tuple

import pytest

from tests.conventions.file_names.layer_name_scanner import LayerNameScanner


class TestLayerNameScanner:
    PACKAGES: ClassVar[Dict[str, Dict[str, str]]] = {
        "backend/sales": {"Dockerfile": "FROM scratch\n", "pyproject.toml": '[project]\nname = "sales"\n'},
        "backend/shared/entities": {"pyproject.toml": '[project]\nname = "erp-entities"\n'},
        "plugins/demo": {"pyproject.toml": '[project]\nname = "demo"\n'},
        "sdk": {"pyproject.toml": '[project]\nname = "sdk"\n'},
    }
    BREACHES: ClassVar[List[Tuple[str, str]]] = [
        ("backend/sales/src/erp_sales/service/customers/customer_service.py", "_service"),
        ("backend/sales/src/erp_sales/storage/customers/customer_repository.py", "_repository"),
        ("backend/sales/src/erp_sales/storage/outbox_store.py", "_store"),
        ("backend/sales/src/erp_sales/api/problems/problem_response.py", "_response"),
        ("backend/sales/src/erp_sales/schema/customer_request.py", "_request"),
        ("backend/sales/tests/service/customers/test_customer_service.py", "_service"),
        ("backend/sales/tests/storage/test_customer_repository.py", "_repository"),
        ("backend/sales/tests/storage/test_outbox_store.py", "_store"),
        ("backend/sales/tests/api/test_problem_response.py", "_response"),
        ("backend/sales/tests/api/test_customer_request.py", "_request"),
        ("backend/shared/entities/src/erp_entities/service/base_service.py", "_service"),
        ("backend/shared/entities/tests/storage/test_base_repository.py", "_repository"),
        ("plugins/demo/src/demo_request.py", "_request"),
        ("sdk/src/erp_sdk/client_response.py", "_response"),
        ("sdk/tests/test_client_store.py", "_store"),
        ("backend/models/src/erp_models/schema/customer_request.py", "_request"),
        ("backend/sales/src/erp_sales/api/v1/audit/audit_router.py", "_router"),
        ("backend/sales/src/erp_sales/api/exception_handlers/run_problem_handler.py", "_handler"),
        ("backend/sales/src/erp_sales/api/company_context/company_context_middleware.py", "_middleware"),
        ("backend/sales/src/erp_sales/api/app_lifespan.py", "_lifespan"),
        ("backend/sales/src/erp_sales/api/app_factory.py", "_factory"),
        ("backend/sales/src/erp_sales/service/factories/sqlite/sqlite_relay_factory.py", "_factory"),
        ("backend/sales/tests/api/test_app_factory.py", "_factory"),
        ("backend/sales/tests/factories/stand_in_runnable_factory.py", "_factory"),
    ]
    CLEAN: ClassVar[List[str]] = [
        "backend/sales/src/erp_sales/service/customers/customer.py",
        "backend/sales/src/erp_sales/service/service_level.py",
        "backend/sales/src/erp_sales/api/request_context.py",
        "backend/sales/src/erp_sales/service/customers/exceptions/customer_exceptions.py",
        "backend/sales/src/erp_sales/storage/exceptions/storage_errors.py",
        "backend/sales/src/erp_sales/service/enums.py",
        "backend/sales/tests/conftest.py",
        "backend/sales/tests/service/helpers.py",
        "sdk/src/erp_sdk/client.py",
        "backend/models/src/erp_models/context/request.py",
        "backend/models/tests/context/test_request.py",
        "backend/models/tests/configuration/platform/test_store.py",
    ]
    NEVER_READ: ClassVar[List[str]] = [
        "tests/conventions/entities/test_customer_service.py",
        "tests/harness/foo_request.py",
        "qa/personas/persona_service.py",
        ".claude/scripts/erp_harness/plan_store.py",
        ".github/scripts/erp_ci/release_response.py",
    ]
    ROUTER_BASE: ClassVar[str] = "backend/sales/src/erp_sales/api/v1/"
    ROUTER_TEXT: ClassVar[str] = "router = APIRouter()\n"
    ROUTER_BREACHES: ClassVar[List[Tuple[str, str]]] = [
        ("budget/budgets_router.py", "class BudgetsRouter(ResourceRouter): ...\n"),
        ("request/requests.py", ROUTER_TEXT),
        ("health.py", ROUTER_TEXT),
        ("budgets/budgets.py", ROUTER_TEXT),
    ]
    ROUTER_CLEAN: ClassVar[List[Tuple[str, str]]] = [
        ("budget/budget.py", ROUTER_TEXT),
        ("resource.py", "class ResourceRouter: ...\n"),
        ("__init__.py", ROUTER_TEXT),
        ("budget/helpers.py", "class Thing: ...\n"),
    ]
    LISTED_PATH: ClassVar[str] = "backend/sales/src/erp_sales/storage/bug_or_feature_request.py"
    LISTED: ClassVar[Dict[str, str]] = {LISTED_PATH: "BugOrFeatureRequest"}

    def build(self, tmp_path: Path, files: List[str]) -> Path:
        for folder, markers in self.PACKAGES.items():
            for name, text in markers.items():
                (tmp_path / folder / name).parent.mkdir(parents=True, exist_ok=True)
                (tmp_path / folder / name).write_text(text, encoding="utf-8")
        (tmp_path / "backend/models").mkdir(parents=True, exist_ok=True)
        for name in files:
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text("class Thing: ...\n", encoding="utf-8")
        return tmp_path

    @pytest.mark.parametrize(("path", "suffix"), BREACHES)
    def test_a_file_named_after_its_layer_or_kind_is_reported(self, tmp_path: Path, path: str, suffix: str) -> None:
        root = self.build(tmp_path, [path])
        assert LayerNameScanner(root, {}).layer_named_files() == [f"{path} ends in {suffix}"]

    @pytest.mark.parametrize("path", CLEAN)
    def test_an_entity_or_structural_name_passes(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        assert LayerNameScanner(root, {}).layer_named_files() == []

    @pytest.mark.parametrize("path", NEVER_READ)
    def test_the_repository_tests_qa_and_harness_folders_are_never_read(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        assert LayerNameScanner(root, {}).layer_named_files() == []

    def test_a_listed_path_passes(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [self.LISTED_PATH])
        assert LayerNameScanner(root, self.LISTED).layer_named_files() == []

    def test_a_file_beside_a_listed_one_is_still_reported(self, tmp_path: Path) -> None:
        other = "backend/sales/src/erp_sales/storage/other_request.py"
        root = self.build(tmp_path, [self.LISTED_PATH, other])
        assert LayerNameScanner(root, self.LISTED).layer_named_files() == [f"{other} ends in _request"]

    def test_the_reports_are_sorted(self, tmp_path: Path) -> None:
        paths = ["sdk/src/b_store.py", "backend/sales/src/erp_sales/a_service.py", "plugins/demo/src/c_request.py"]
        root = self.build(tmp_path, paths)
        found = LayerNameScanner(root, {}).layer_named_files()
        assert len(found) == 3
        assert found == sorted(found)

    def test_a_skipped_folder_is_not_read(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, ["backend/sales/src/node_modules/pkg/a_service.py"])
        assert LayerNameScanner(root, {}).layer_named_files() == []

    def test_a_listed_path_that_names_no_file_is_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [])
        expected = [f"{self.LISTED_PATH} (BugOrFeatureRequest) names no file"]
        assert LayerNameScanner(root, self.LISTED).listed_paths_missing() == expected

    def test_a_listed_path_that_names_a_file_is_not_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [self.LISTED_PATH])
        assert LayerNameScanner(root, self.LISTED).listed_paths_missing() == []

    def test_missing_listed_paths_are_sorted(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [])
        found = LayerNameScanner(root, {"sdk/z_request.py": "Z", "sdk/a_request.py": "A"}).listed_paths_missing()
        assert found == ["sdk/a_request.py (A) names no file", "sdk/z_request.py (Z) names no file"]

    def test_the_listed_entities_default_to_the_helpers_constant(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [])
        assert len(LayerNameScanner(root).listed_paths_missing()) == 6

    def build_routers(self, tmp_path: Path, name: str, text: str) -> Path:
        root = self.build(tmp_path, [])
        target = root / self.ROUTER_BASE / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return root

    @pytest.mark.parametrize(("name", "text"), ROUTER_BREACHES)
    def test_a_router_file_not_named_after_its_entity_is_reported(self, tmp_path: Path, name: str, text: str) -> None:
        root = self.build_routers(tmp_path, name, text)
        expected = [f"{self.ROUTER_BASE}{name}: not api/v1/<entity>/<entity>.py"]
        assert LayerNameScanner(root, {}).misnamed_routers() == expected

    @pytest.mark.parametrize(("name", "text"), ROUTER_CLEAN)
    def test_a_well_named_or_non_router_file_passes(self, tmp_path: Path, name: str, text: str) -> None:
        root = self.build_routers(tmp_path, name, text)
        assert LayerNameScanner(root, {}).misnamed_routers() == []

    AREAS: ClassVar[Dict[str, FrozenSet[str]]] = {
        "backend/sales/src/erp_sales/api/v1": frozenset({"audit", "request"}),
    }

    @pytest.mark.parametrize("name", ["request/status.py", "audit/audit.py", "request/request.py"])
    def test_a_router_grouped_in_a_domain_area_passes(self, tmp_path: Path, name: str) -> None:
        root = self.build_routers(tmp_path, name, self.ROUTER_TEXT)
        assert LayerNameScanner(root, {}, self.AREAS).misnamed_routers() == []

    @pytest.mark.parametrize("name", ["request/request_status.py", "request/statuses.py", "requests/status.py"])
    def test_a_misnamed_router_in_a_domain_area_is_reported(self, tmp_path: Path, name: str) -> None:
        root = self.build_routers(tmp_path, name, self.ROUTER_TEXT)
        expected = [f"{self.ROUTER_BASE}{name}: not api/v1/<entity>/<entity>.py"]
        assert LayerNameScanner(root, {}, self.AREAS).misnamed_routers() == expected

    def test_a_grouped_router_outside_a_domain_area_is_reported(self, tmp_path: Path) -> None:
        root = self.build_routers(tmp_path, "request/status.py", self.ROUTER_TEXT)
        expected = [f"{self.ROUTER_BASE}request/status.py: not api/v1/<entity>/<entity>.py"]
        assert LayerNameScanner(root, {}, {}).misnamed_routers() == expected

    DEEP_AREAS: ClassVar[Dict[str, FrozenSet[str]]] = {
        "backend/sales/src/erp_sales/api/v1": frozenset({"github", "agent"}),
    }

    @pytest.mark.parametrize(
        "name",
        [
            "github/user/ticket/ticket.py",
            "github/user/feature.py",
            "agent/devops_agent.py",
            "github/vulnerability_case.py",
        ],
    )
    def test_a_deep_router_of_a_domain_area_passes(self, tmp_path: Path, name: str) -> None:
        root = self.build_routers(tmp_path, name, self.ROUTER_TEXT)
        assert LayerNameScanner(root, {}, self.DEEP_AREAS).misnamed_routers() == []

    @pytest.mark.parametrize("name", ["githubs/user/feature.py", "github/user/user_feature.py"])
    def test_a_misnamed_deep_router_of_a_domain_area_is_reported(self, tmp_path: Path, name: str) -> None:
        root = self.build_routers(tmp_path, name, self.ROUTER_TEXT)
        expected = [f"{self.ROUTER_BASE}{name}: not api/v1/<entity>/<entity>.py"]
        assert LayerNameScanner(root, {}, self.DEEP_AREAS).misnamed_routers() == expected
