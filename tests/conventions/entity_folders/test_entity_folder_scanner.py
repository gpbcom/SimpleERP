from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest

from tests.conventions.entity_folders import entity_folder_scanner as scanner_module
from tests.conventions.entity_folders.entity_folder_scanner import EntityFolderScanner

SALES_SRC = "backend/sales/src/erp_sales"
SALES_TESTS = "backend/sales/tests"


class TestEntityFolderScanner:
    PACKAGES: ClassVar[Dict[str, Dict[str, str]]] = {
        "backend/sales": {"Dockerfile": "FROM scratch\n", "pyproject.toml": '[project]\nname = "sales"\n'},
        "backend/models": {"pyproject.toml": '[project]\nname = "erp-models"\n'},
        "backend/shared/entities": {"pyproject.toml": '[project]\nname = "erp-entities"\n'},
        "plugins/demo": {"pyproject.toml": '[project]\nname = "demo"\n'},
        "sdk": {"pyproject.toml": '[project]\nname = "sdk"\n'},
    }
    BREACHES: ClassVar[List[Tuple[str, str]]] = [
        (f"{SALES_SRC}/service/budgets/run_admission.py", "budgets"),
        (f"{SALES_SRC}/storage/copies/masked_copy.py", "copies"),
        (f"{SALES_SRC}/api/v1/customers/order_router.py", "customers"),
        (f"{SALES_SRC}/models/request_budgets/budget_notice.py", "request_budgets"),
        (f"{SALES_SRC}/models/request_budgets/exceptions/budget_notice_exceptions.py", "request_budgets"),
        (f"{SALES_SRC}/storage/customers/exceptions/order_errors.py", "customers"),
        (f"{SALES_SRC}/service/address/order.py", "address"),
        (f"{SALES_TESTS}/service/customers/test_order.py", "customers"),
        (f"{SALES_TESTS}/service/customers/exceptions/test_order_exceptions.py", "customers"),
        ("backend/models/src/erp_models/ids/company_ids/order_id.py", "company_ids"),
        ("backend/models/tests/ids/company_ids/test_order_id.py", "company_ids"),
        ("backend/shared/entities/src/erp_entities/service/orders/customer.py", "orders"),
        ("backend/shared/entities/tests/storage/orders/test_customer.py", "orders"),
        ("plugins/demo/src/demo/service/orders/customer.py", "orders"),
        ("plugins/demo/tests/service/orders/test_customer.py", "orders"),
        ("backend/models/src/erp_models/schema/requests/paid_calls/settlement_body.py", "paid_calls"),
        ("backend/models/src/erp_models/schema/responses/problems/health_status.py", "problems"),
        ("backend/models/tests/schema/requests/paid_calls/test_settlement_body.py", "paid_calls"),
        ("sdk/src/erp_sdk/api/v1/orders/customer.py", "orders"),
        ("sdk/tests/models/orders/test_customer.py", "orders"),
    ]
    CLEAN: ClassVar[List[str]] = [
        f"{SALES_SRC}/service/customer/customer.py",
        f"{SALES_SRC}/service/customer/customer_lookup.py",
        f"{SALES_SRC}/service/customer/enums.py",
        f"{SALES_SRC}/service/customer/helpers.py",
        f"{SALES_SRC}/service/customer/__init__.py",
        f"{SALES_SRC}/service/customer/conftest.py",
        "backend/sales/tests/service/customer/test_unsupported_operations.py",
        f"{SALES_SRC}/service/audit/audit_entry.py",
        f"{SALES_SRC}/service/audit/audit_page.py",
        f"{SALES_SRC}/service/address/address_line.py",
        f"{SALES_SRC}/service/copy/copy_read.py",
        f"{SALES_SRC}/models/request_budget/request_budget.py",
        f"{SALES_SRC}/models/request_budget/exceptions/request_budget_exceptions.py",
        f"{SALES_SRC}/storage/customer/exceptions/customer_errors.py",
        f"{SALES_SRC}/api/app_factory.py",
        f"{SALES_SRC}/service/service_level.py",
        f"{SALES_SRC}/util/orders/customer.py",
        f"{SALES_TESTS}/service/customer/test_customer.py",
        f"{SALES_TESTS}/service/customer/exceptions/test_customer_exceptions.py",
        f"{SALES_TESTS}/service/customer/helpers.py",
        f"{SALES_TESTS}/service/customer/test_unsupported_operations.py",
        f"{SALES_TESTS}/service/test_anything.py",
        "backend/models/src/erp_models/ids/company_id/company_id.py",
        "backend/models/src/erp_models/schema/requests/paid_call/paid_call_body.py",
        "backend/models/src/erp_models/schema/responses/health_status/health_status.py",
        "backend/models/tests/schema/responses/health_status/test_health_status.py",
        "tests/service/orders/test_customer.py",
        "qa/personas/orders/customer.py",
        ".claude/scripts/erp_harness/orders/customer.py",
    ]
    LISTED_FOLDER: ClassVar[str] = f"{SALES_SRC}/service/runnables"
    LISTED_FILE: ClassVar[str] = f"{LISTED_FOLDER}/job.py"
    REASON: ClassVar[str] = "Runnables are about no entity."

    @pytest.fixture
    def listed(self, monkeypatch: pytest.MonkeyPatch) -> Dict[str, str]:
        """Give the scanner its own empty list for one test, and leave the shared list untouched."""
        own: Dict[str, str] = {}
        monkeypatch.setattr(scanner_module, "NO_ENTITY_FOLDERS", own)
        return own

    def build(self, tmp_path: Path, files: List[str]) -> Path:
        for folder, markers in self.PACKAGES.items():
            for name, text in markers.items():
                (tmp_path / folder / name).parent.mkdir(parents=True, exist_ok=True)
                (tmp_path / folder / name).write_text(text, encoding="utf-8")
        for name in files:
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text("class Thing: ...\n", encoding="utf-8")
        return tmp_path

    @pytest.mark.parametrize(("path", "entity"), BREACHES)
    def test_a_file_that_is_not_of_its_folders_entity_is_reported(self, tmp_path: Path, path: str, entity: str) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).mixed_entity_folders() == [f"{path}: not of {entity}"]

    @pytest.mark.parametrize("path", CLEAN)
    def test_a_file_of_its_folders_entity_or_outside_the_rule_passes(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).mixed_entity_folders() == []

    def test_a_tree_of_one_entity_per_folder_passes(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, self.CLEAN)
        assert EntityFolderScanner(root).mixed_entity_folders() == []

    def test_every_breach_of_a_tree_is_reported_once_and_sorted(self, tmp_path: Path) -> None:
        paths = [path for path, _ in self.BREACHES]
        root = self.build(tmp_path, [*paths, *self.CLEAN])
        found = EntityFolderScanner(root).mixed_entity_folders()
        assert len(found) == len(paths)
        assert found == sorted(found)

    def test_a_folder_about_no_entity_is_skipped(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[self.LISTED_FOLDER] = self.REASON
        root = self.build(tmp_path, [self.LISTED_FILE.replace("job.py", "thing_one.py")])
        assert EntityFolderScanner(root).mixed_entity_folders() == []

    def test_a_folder_beside_a_listed_one_is_still_judged(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[self.LISTED_FOLDER] = self.REASON
        other = f"{SALES_SRC}/service/orders/customer.py"
        root = self.build(tmp_path, [self.LISTED_FILE, other])
        assert EntityFolderScanner(root).mixed_entity_folders() == [f"{other}: not of orders"]

    def test_a_listed_path_that_names_no_folder_is_reported(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[self.LISTED_FOLDER] = self.REASON
        root = self.build(tmp_path, [])
        assert EntityFolderScanner(root).stale_no_entity_folders() == [self.LISTED_FOLDER]

    def test_a_listed_path_that_names_a_folder_is_not_reported(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[self.LISTED_FOLDER] = self.REASON
        root = self.build(tmp_path, [self.LISTED_FILE])
        assert EntityFolderScanner(root).stale_no_entity_folders() == []

    def test_a_listed_path_that_names_a_file_is_reported(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[self.LISTED_FILE] = "A file is no folder."
        root = self.build(tmp_path, [self.LISTED_FILE])
        assert EntityFolderScanner(root).stale_no_entity_folders() == [self.LISTED_FILE]

    def test_stale_listed_paths_are_sorted(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed["sdk/src/z_folder"] = "Reason."
        listed["sdk/src/a_folder"] = "Reason."
        root = self.build(tmp_path, [])
        assert EntityFolderScanner(root).stale_no_entity_folders() == ["sdk/src/a_folder", "sdk/src/z_folder"]

    def test_nothing_is_stale_when_nothing_is_listed(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        root = self.build(tmp_path, [])
        assert listed == {}
        assert EntityFolderScanner(root).stale_no_entity_folders() == []

    PLURALS: ClassVar[List[Tuple[str, str, str]]] = [
        (f"{SALES_SRC}/service/customers/customer.py", f"{SALES_SRC}/service/customers", "customer"),
        (f"{SALES_SRC}/storage/copies/copy.py", f"{SALES_SRC}/storage/copies", "copy"),
        (
            "backend/models/src/erp_models/ids/company_ids/company_id.py",
            "backend/models/src/erp_models/ids/company_ids",
            "company_id",
        ),
        (
            "backend/models/src/erp_models/schema/requests/paid_calls/paid_call_body.py",
            "backend/models/src/erp_models/schema/requests/paid_calls",
            "paid_call",
        ),
        (f"{SALES_TESTS}/service/customers/test_customer.py", f"{SALES_TESTS}/service/customers", "customer"),
        (f"{SALES_SRC}/api/v1/orders/order_router.py", f"{SALES_SRC}/api/v1/orders", "order"),
        ("plugins/demo/src/demo/service/orders/order.py", "plugins/demo/src/demo/service/orders", "order"),
        ("sdk/src/erp_sdk/service/orders/order.py", "sdk/src/erp_sdk/service/orders", "order"),
    ]
    SINGULAR_OR_OWN: ClassVar[List[str]] = [
        f"{SALES_SRC}/service/health_status/health_status.py",
        f"{SALES_SRC}/service/masking_rules/masking_rules.py",
        f"{SALES_SRC}/service/json_lines/json_lines.py",
        f"{SALES_SRC}/api/v1/rights/rights_router.py",
        f"{SALES_SRC}/service/service_level.py",
        f"{SALES_SRC}/service/customers/enums.py",
        f"{SALES_SRC}/service/customers/helpers.py",
        f"{SALES_SRC}/service/customers/__init__.py",
        f"{SALES_SRC}/service/customers/conftest.py",
    ]

    @pytest.mark.parametrize(("path", "folder", "singular"), PLURALS)
    def test_a_folder_named_in_the_plural_of_its_entity_is_reported(
        self, tmp_path: Path, path: str, folder: str, singular: str
    ) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).plural_entity_folders() == [f"{folder}: plural of {singular}"]

    @pytest.mark.parametrize("path", SINGULAR_OR_OWN)
    def test_a_folder_named_after_its_entity_or_holding_exempt_files_is_not_reported(
        self, tmp_path: Path, path: str
    ) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).plural_entity_folders() == []

    def test_a_plural_folder_is_reported_once_and_the_reports_are_sorted(self, tmp_path: Path) -> None:
        files = [
            f"{SALES_SRC}/service/customers/customer.py",
            f"{SALES_SRC}/service/customers/customer_lookup.py",
            f"{SALES_SRC}/service/copies/copy.py",
        ]
        root = self.build(tmp_path, files)
        assert EntityFolderScanner(root).plural_entity_folders() == [
            f"{SALES_SRC}/service/copies: plural of copy",
            f"{SALES_SRC}/service/customers: plural of customer",
        ]

    def test_a_plural_folder_about_no_entity_is_not_reported(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[f"{SALES_SRC}/service/customers"] = self.REASON
        root = self.build(tmp_path, [f"{SALES_SRC}/service/customers/customer.py"])
        assert EntityFolderScanner(root).plural_entity_folders() == []

    def test_files_directly_in_a_layer_are_not_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [f"{SALES_SRC}/service/customer.py", f"{SALES_SRC}/service/customers.py"])
        assert EntityFolderScanner(root).plural_entity_folders() == []

    def test_a_tree_of_singular_folders_has_no_plural_folder(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, self.CLEAN)
        assert EntityFolderScanner(root).plural_entity_folders() == []
