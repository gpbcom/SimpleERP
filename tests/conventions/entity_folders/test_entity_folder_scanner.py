from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Tuple

import pytest

from tests.conventions.entity_folders import entity_folder_scanner as scanner_module
from tests.conventions.entity_folders.entity_folder_scanner import EntityFolderScanner
from tests.conventions.helpers import DOMAIN_AREAS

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
        ("backend/shared/entities/src/erp_entities/service/orders/customer.py", "orders"),
        ("backend/shared/entities/tests/storage/orders/test_customer.py", "orders"),
        ("plugins/demo/src/demo/service/orders/customer.py", "orders"),
        ("plugins/demo/tests/service/orders/test_customer.py", "orders"),
        ("sdk/src/erp_sdk/api/v1/orders/customer.py", "orders"),
        ("sdk/tests/models/orders/test_customer.py", "orders"),
    ]
    SHARED_BREACHES: ClassVar[List[Tuple[str, str]]] = [
        ("backend/models/src/erp_models/outputs/contract/contract_change.py", "contract_"),
        ("backend/models/tests/outputs/contract/test_contract_change.py", "contract_"),
        ("backend/models/src/erp_models/testing/postgres/server/postgres_connection.py", "postgres_"),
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
        f"{SALES_SRC}/api/app.py",
        f"{SALES_SRC}/service/service_level.py",
        f"{SALES_SRC}/util/orders/customer.py",
        f"{SALES_TESTS}/service/customer/test_customer.py",
        f"{SALES_TESTS}/service/customer/exceptions/test_customer_exceptions.py",
        f"{SALES_TESTS}/service/customer/helpers.py",
        f"{SALES_TESTS}/service/customer/test_unsupported_operations.py",
        f"{SALES_TESTS}/service/test_anything.py",
        "backend/models/src/erp_models/ids/company_id.py",
        "backend/models/src/erp_models/outputs/contract/change.py",
        "backend/models/tests/outputs/contract/test_change.py",
        "backend/models/src/erp_models/outputs/contract/exceptions/contract_change_exceptions.py",
        "backend/models/src/erp_models/testing/postgres/postgres.py",
        "backend/models/src/erp_models/ids/company_ids/order_id.py",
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

    @pytest.mark.parametrize(("path", "prefix"), SHARED_BREACHES)
    def test_a_shared_model_file_that_repeats_a_folders_prefix_is_reported(
        self, tmp_path: Path, path: str, prefix: str
    ) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).mixed_entity_folders() == [f"{path}: repeats {prefix}"]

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

    AREA: ClassVar[str] = f"{SALES_SRC}/service"
    TESTS_AREA: ClassVar[str] = f"{SALES_TESTS}/service"
    DOMAINS: ClassVar[FrozenSet[str]] = frozenset({"github", "request", "budget_set"})
    BELOW_AREA: ClassVar[List[str]] = [
        f"{AREA}/github/user/ticket/order.py",
        f"{AREA}/requests/request.py",
        f"{AREA}/github/issues/issue_draft.py",
        f"{TESTS_AREA}/github/customers/test_order.py",
    ]
    REAL_AREA_FILES: ClassVar[List[str]] = [
        "backend/models/src/erp_models/schema/requests/paid_calls/settlement_body.py",
        "backend/models/src/erp_models/schema/requests/paid_calls/paid_call_body.py",
        "backend/models/tests/schema/requests/paid_calls/test_settlement_body.py",
        "backend/models/src/erp_models/schema/responses/problems/health_status.py",
    ]

    def areas(self) -> Dict[str, FrozenSet[str]]:
        return {self.AREA: self.DOMAINS, self.TESTS_AREA: self.DOMAINS}

    @pytest.mark.parametrize("path", BELOW_AREA)
    def test_files_below_a_domain_area_are_not_judged_by_the_d580_rules(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        scanner = EntityFolderScanner(root, areas=self.areas())
        assert scanner.mixed_entity_folders() == []
        assert scanner.plural_entity_folders() == []

    @pytest.mark.parametrize("path", BELOW_AREA)
    def test_files_below_an_area_are_judged_again_when_no_area_is_given(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        scanner = EntityFolderScanner(root, areas={})
        assert scanner.mixed_entity_folders() != [] or scanner.plural_entity_folders() != []

    @pytest.mark.parametrize("path", REAL_AREA_FILES)
    def test_files_below_the_real_domain_areas_are_not_judged_by_the_d580_rules(
        self, tmp_path: Path, path: str
    ) -> None:
        assert any(path.startswith(f"{area}/") for area in DOMAIN_AREAS)
        root = self.build(tmp_path, [path])
        scanner = EntityFolderScanner(root)
        assert scanner.mixed_entity_folders() == []
        assert scanner.plural_entity_folders() == []

    PREFIXED: ClassVar[List[Tuple[str, str]]] = [
        (f"{AREA}/request/request_triage.py", "request_"),
        (f"{TESTS_AREA}/request/test_request_triage.py", "request_"),
        (f"{AREA}/github/github_issue/__init__.py", "github_"),
        (f"{AREA}/github/issue/issue_draft.py", "issue_"),
        (f"{AREA}/github/user/user_ticket/ticket.py", "user_"),
    ]
    UNPREFIXED: ClassVar[List[str]] = [
        f"{AREA}/request/request.py",
        f"{AREA}/github/user/ticket/ticket.py",
        f"{AREA}/github/user/feature.py",
        f"{AREA}/request/exceptions/request_triage_errors.py",
        f"{AREA}/request/exceptions/__init__.py",
        f"{AREA}/request/enums.py",
        f"{AREA}/request/conftest.py",
        f"{TESTS_AREA}/request/test_request.py",
        f"{SALES_SRC}/service/other/other_thing.py",
    ]

    @pytest.mark.parametrize(("path", "prefix"), PREFIXED)
    def test_a_name_repeating_its_domain_folder_is_reported(self, tmp_path: Path, path: str, prefix: str) -> None:
        root = self.build(tmp_path, [path])
        reported = path if path.endswith(".py") and not path.endswith("__init__.py") else str(Path(path).parent)
        found = EntityFolderScanner(root, areas=self.areas()).repeated_prefixes()
        assert found == [f"{reported}: repeats {prefix}"]

    @pytest.mark.parametrize("path", UNPREFIXED)
    def test_a_name_equal_to_its_folder_or_exempt_or_below_exceptions_passes(self, tmp_path: Path, path: str) -> None:
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root, areas=self.areas()).repeated_prefixes() == []

    def test_repeated_prefixes_are_reported_once_each_and_sorted(self, tmp_path: Path) -> None:
        paths = [path for path, _ in self.PREFIXED]
        root = self.build(tmp_path, [*paths, *self.UNPREFIXED])
        found = EntityFolderScanner(root, areas=self.areas()).repeated_prefixes()
        assert len(found) == len(paths)
        assert found == sorted(found)

    def test_repeated_prefixes_are_not_judged_without_an_area(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [path for path, _ in self.PREFIXED])
        assert EntityFolderScanner(root, areas={}).repeated_prefixes() == []

    def test_an_area_that_does_not_exist_has_no_repeated_prefix(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [])
        assert EntityFolderScanner(root, areas=self.areas()).repeated_prefixes() == []

    def test_a_flat_row_of_entity_folders_below_an_area_is_reported(self, tmp_path: Path) -> None:
        files = [f"{self.AREA}/user_ticket/user_ticket.py", f"{self.AREA}/budget/budget.py"]
        root = self.build(tmp_path, [*files, f"{self.AREA}/github/user.py"])
        found = EntityFolderScanner(root, areas=self.areas()).flat_domain_rows()
        assert found == [
            f"{self.AREA}/budget: not a domain of {self.AREA}",
            f"{self.AREA}/user_ticket: not a domain of {self.AREA}",
        ]

    def test_the_decided_domain_folders_pass(self, tmp_path: Path) -> None:
        files = [f"{self.AREA}/{name}/{name}.py" for name in sorted(self.DOMAINS)]
        root = self.build(tmp_path, [*files, f"{self.AREA}/request/__pycache__/x.py", f"{self.AREA}/.hidden/x.py"])
        assert EntityFolderScanner(root, areas=self.areas()).flat_domain_rows() == []

    def test_a_flat_row_is_judged_in_the_tests_area_too(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [f"{self.TESTS_AREA}/budget/test_budget.py"])
        found = EntityFolderScanner(root, areas=self.areas()).flat_domain_rows()
        assert found == [f"{self.TESTS_AREA}/budget: not a domain of {self.TESTS_AREA}"]

    def test_an_area_that_names_no_folder_is_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [f"{self.AREA}/github/user.py"])
        found = EntityFolderScanner(root, areas=self.areas()).stale_domain_areas()
        assert found == [f"{self.TESTS_AREA} names no folder"]

    def test_stale_areas_are_sorted_and_an_existing_area_is_not_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [f"{self.AREA}/github/user.py"])
        areas = {"z/area": self.DOMAINS, "a/area": self.DOMAINS, self.AREA: self.DOMAINS}
        found = EntityFolderScanner(root, areas=areas).stale_domain_areas()
        assert found == ["a/area names no folder", "z/area names no folder"]

    def test_no_area_is_stale_when_none_is_given(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, [])
        assert EntityFolderScanner(root, areas={}).stale_domain_areas() == []

    INTERNALS: ClassVar[List[str]] = [
        f"{SALES_SRC}/storage/internals/enums.py",
        f"{SALES_SRC}/storage/internals/options.py",
        f"{SALES_SRC}/storage/customer/internals/enums.py",
        f"{SALES_SRC}/storage/customer/internals/read.py",
        f"{SALES_SRC}/storage/customer/internals/list.py",
        f"{SALES_SRC}/storage/metering_server/internals/metering_server/read.py",
        f"{SALES_SRC}/storage/bases/internals/options.py",
        f"{SALES_TESTS}/storage/internals/test_options.py",
        f"{SALES_TESTS}/storage/internals/test_enums.py",
        f"{SALES_TESTS}/storage/customer/internals/test_read.py",
        f"{SALES_TESTS}/storage/metering_server/internals/metering_server/test_read.py",
        f"{SALES_TESTS}/storage/bases/internals/test_options.py",
        "backend/shared/entities/src/erp_entities/storage/internals/options.py",
        "backend/shared/entities/tests/storage/internals/test_options.py",
    ]
    NOT_INTERNALS: ClassVar[List[Tuple[str, str]]] = [
        (f"{SALES_SRC}/service/customer/internals/read.py", "customer"),
        (f"{SALES_SRC}/service/internals/options.py", "internals"),
        (f"{SALES_SRC}/api/v1/internals/options.py", "internals"),
    ]

    @pytest.mark.parametrize("path", INTERNALS)
    def test_an_internals_folder_of_a_storage_layer_is_about_no_entity(self, tmp_path: Path, path: str) -> None:
        """Check that the files of an ``internals`` folder inside a storage layer are not judged.

        Args:
            tmp_path (Path): The temporary tree.
            path (str): A file of the D602 layout.
        """
        root = self.build(tmp_path, [path])
        scanner = EntityFolderScanner(root)
        assert scanner.mixed_entity_folders() == []
        assert scanner.plural_entity_folders() == []

    def test_the_whole_internals_layout_passes_every_rule_together(self, tmp_path: Path) -> None:
        """Check that the D602 layout, built whole, is reported by no rule.

        Args:
            tmp_path (Path): The temporary tree.
        """
        root = self.build(tmp_path, self.INTERNALS)
        scanner = EntityFolderScanner(root)
        assert scanner.mixed_entity_folders() == []
        assert scanner.plural_entity_folders() == []

    @pytest.mark.parametrize(("path", "entity"), NOT_INTERNALS)
    def test_an_internals_folder_outside_a_storage_layer_is_still_judged(
        self, tmp_path: Path, path: str, entity: str
    ) -> None:
        """Check that only a storage layer has the ``internals`` exemption.

        Args:
            tmp_path (Path): The temporary tree.
            path (str): A file of an ``internals`` folder outside ``storage/``.
            entity (str): The entity its folder names.
        """
        root = self.build(tmp_path, [path])
        assert EntityFolderScanner(root).mixed_entity_folders() == [f"{path}: not of {entity}"]

    def test_internals_below_a_domain_area_are_not_flat_rows_nor_repeated_prefixes(self, tmp_path: Path) -> None:
        """Check that an ``internals`` folder in a domain area is no domain row and repeats no prefix.

        Args:
            tmp_path (Path): The temporary tree.
        """
        area = f"{SALES_SRC}/storage"
        files = [
            f"{area}/internals/enums.py",
            f"{area}/internals/options.py",
            f"{area}/github/internals/read.py",
            f"{area}/github/ticket/internals/ticket/read.py",
            f"{area}/bases/internals/options.py",
        ]
        root = self.build(tmp_path, files)
        scanner = EntityFolderScanner(root, areas={area: self.DOMAINS | {"bases"}})
        assert scanner.flat_domain_rows() == []
        assert scanner.repeated_prefixes() == []

    def test_an_internals_folder_of_the_service_layer_is_a_flat_row_of_its_area(self, tmp_path: Path) -> None:
        """Check that the exemption does not reach the ``service`` area.

        Args:
            tmp_path (Path): The temporary tree.
        """
        root = self.build(tmp_path, [f"{self.AREA}/internals/options.py"])
        found = EntityFolderScanner(root, areas=self.areas()).flat_domain_rows()
        assert found == [f"{self.AREA}/internals: not a domain of {self.AREA}"]
