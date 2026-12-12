from __future__ import annotations

from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Optional

import pytest

from tests.conventions.entities.entity_layer_scanner import EntityLayerScanner


class TestEntityLayerScanner:
    RULES: ClassVar[List[str]] = [
        "stray_layer_files",
        "stray_entity_classes",
        "classes_off_their_base",
        "repositories_with_other_public_methods",
    ]
    BASE: ClassVar[str] = "backend/sales/src/erp_sales"
    SERVICE_FILE: ClassVar[str] = "backend/sales/src/erp_sales/service/customer/customer.py"
    REPOSITORY_FILE: ClassVar[str] = "backend/sales/src/erp_sales/storage/customer/customer.py"
    GOOD_SERVICE: ClassVar[str] = (
        "from erp_entities.service.base_service import BaseService\n\n\n"
        "class CustomerService(BaseService[str]):\n    pass\n"
    )
    GOOD_REPOSITORY: ClassVar[str] = (
        "from erp_entities.storage.base_repository import BaseRepository\n\n\n"
        "class CustomerRepository(BaseRepository[str]):\n"
        "    def create(self) -> None: ...\n"
        "    def read(self) -> None: ...\n"
        "    def update(self) -> None: ...\n"
        "    def delete(self) -> None: ...\n"
        "    def list(self) -> None: ...\n"
        "    def _helper(self) -> None: ...\n"
        "    async def _fetch(self) -> None: ...\n"
    )

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def service(self, folder: str = "backend/sales", package: str = "erp_sales", name: str = "sales") -> Dict[str, str]:
        base = f"{folder}/src/{package}"
        files = {f"{base}/{layer}/__init__.py": "" for layer in ["api", "service", "storage"]}
        files[f"{folder}/Dockerfile"] = "FROM scratch\n"
        files[f"{folder}/pyproject.toml"] = f'[project]\nname = "{name}"\n'
        files[f"{base}/service/customer/customer.py"] = self.GOOD_SERVICE
        files[f"{base}/storage/customer/customer.py"] = self.GOOD_REPOSITORY
        files[f"{base}/service/exceptions/se_sales_error.py"] = "class SESalesError(Exception): ...\n"
        files[f"{base}/service/factories/imports/import_job_factory.py"] = "class ImportJobFactory: ...\n"
        files[f"{base}/service/jobs/import_job.py"] = "class ImportJob: ...\n"
        files[f"{base}/storage/customer/exceptions/se_customer_not_found.py"] = "class SECustomerNotFound: ...\n"
        return files

    def scan(self, root: Path, rule: str) -> List[str]:
        method: Callable[[], List[str]] = getattr(EntityLayerScanner(root), rule)
        return method()

    def test_the_conforming_service_passes_all_four_rules_from_its_folders_alone(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.service())
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    @pytest.mark.parametrize(
        ("rule", "name", "change", "count"),
        [
            ("stray_layer_files", "service/customer/customer_validator.py", "x = 1\n", 1),
            ("stray_layer_files", "service/pricing.py", "x = 1\n", 1),
            ("stray_layer_files", "storage/customer/customer_cache.py", "x = 1\n", 1),
            ("stray_entity_classes", "service/customer/customer.py", "append:\n\nclass Extra:\n    pass\n", 1),
            ("stray_entity_classes", "service/customer/customer.py", "rename:ClientService", None),
            ("stray_entity_classes", "service/customer/customer.py", "", 1),
            ("classes_off_their_base", "service/customer/customer.py", "drop:(BaseService[str])", 1),
            ("classes_off_their_base", "storage/customer/customer.py", "drop:(BaseRepository[str])", 1),
            ("classes_off_their_base", "service/customer/customer.py", "foreign:", 1),
            (
                "repositories_with_other_public_methods",
                "storage/customer/customer.py",
                "append:    def find_by_name(self) -> None: ...\n",
                1,
            ),
            (
                "repositories_with_other_public_methods",
                "storage/customer/customer.py",
                "append:    def create_notice(self) -> None: ...\n",
                1,
            ),
        ],
        ids=[
            "helper-in-entity-folder",
            "helper-in-service-root",
            "helper-in-storage-entity-folder",
            "second-class",
            "misnamed-class",
            "empty-entity-file",
            "service-off-base",
            "repository-off-base",
            "foreign-base",
            "extra-public-method",
            "sync-record-method",
        ],
    )
    def test_each_broken_fixture_fails_its_rule_with_the_path_of_the_file(
        self, tmp_path: Path, rule: str, name: str, change: str, count: Optional[int]
    ) -> None:
        files = self.service()
        path = f"{self.BASE}/{name}"
        current = files.get(path, "")
        if change.startswith("append:"):
            files[path] = current + change.removeprefix("append:")
        elif change.startswith("rename:"):
            files[path] = current.replace("CustomerService", change.removeprefix("rename:"))
        elif change.startswith("drop:"):
            files[path] = current.replace(change.removeprefix("drop:"), "")
        elif change == "foreign:":
            files[path] = current.replace("erp_entities.service", "other_lib")
        else:
            files[path] = change
        offenders = self.scan(self.write(tmp_path, files), rule)
        assert offenders
        assert all(offender.startswith(path) for offender in offenders)
        assert offenders == sorted(offenders)
        if count is not None:
            assert len(offenders) == count

    def test_a_base_imported_from_the_services_own_package_is_accepted(self, tmp_path: Path) -> None:
        text = self.GOOD_SERVICE.replace("erp_entities.service", "erp_sales.service")
        root = self.write(tmp_path, {**self.service(), self.SERVICE_FILE: text})
        assert self.scan(root, "classes_off_their_base") == []

    def test_a_base_written_with_its_module_path_is_accepted(self, tmp_path: Path) -> None:
        text = (
            "from erp_entities.service import base_service\n\n\n"
            "class CustomerService(base_service.BaseService):\n    pass\n"
        )
        root = self.write(tmp_path, {**self.service(), self.SERVICE_FILE: text})
        assert self.scan(root, "classes_off_their_base") == []

    def test_private_methods_of_a_repository_are_accepted(self, tmp_path: Path) -> None:
        text = self.GOOD_REPOSITORY + "    def _find(self) -> None: ...\n    async def _load(self) -> None: ...\n"
        root = self.write(tmp_path, {**self.service(), self.REPOSITORY_FILE: text})
        assert self.scan(root, "repositories_with_other_public_methods") == []

    def test_async_methods_on_another_record_are_accepted(self, tmp_path: Path) -> None:
        text = (
            self.GOOD_REPOSITORY
            + "    async def create_notice(self) -> None: ...\n"
            + "    async def read_notice(self) -> None: ...\n"
            + "    async def list_notices(self) -> None: ...\n"
            + "    async def read_copy_read(self) -> None: ...\n"
        )
        root = self.write(tmp_path, {**self.service(), self.REPOSITORY_FILE: text})
        assert self.scan(root, "repositories_with_other_public_methods") == []

    def test_a_second_service_is_checked_too(self, tmp_path: Path) -> None:
        files = self.service("backend/stock", "erp_stock", "stock")
        files["backend/stock/src/erp_stock/service/pricing.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        offenders = self.scan(root, "stray_layer_files")
        assert len(offenders) == 1
        assert offenders[0].startswith("backend/stock/src/erp_stock/service/pricing.py")

    def test_a_file_named_after_the_layer_is_no_entity_file(self, tmp_path: Path) -> None:
        files = self.service()
        files[f"{self.BASE}/service/customer/customer_service.py"] = self.GOOD_SERVICE
        root = self.write(tmp_path, files)
        offenders = self.scan(root, "stray_layer_files")
        assert offenders == [f"{self.BASE}/service/customer/customer_service.py"]

    def test_a_service_class_in_a_file_named_after_the_layer_is_not_read_as_an_entity(self, tmp_path: Path) -> None:
        files = self.service()
        files[f"{self.BASE}/service/customer/customer_service.py"] = "class ClientService: ...\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_entity_classes") == []

    def test_a_broken_devops_service_is_checked_like_any_other(self, tmp_path: Path) -> None:
        files = self.service("backend/devops", "erp_devops", "devops")
        files["backend/devops/src/erp_devops/service/pricing.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_layer_files") == ["backend/devops/src/erp_devops/service/pricing.py"]

    def test_a_domain_tree_of_devops_is_accepted(self, tmp_path: Path) -> None:
        files = self.service("backend/devops", "erp_devops", "devops")
        base = "backend/devops/src/erp_devops"
        files[f"{base}/service/platform/audit.py"] = "x = 1\n"
        files[f"{base}/storage/github/user/ticket/ticket.py"] = "x = 1\n"
        files[f"{base}/storage/github/user/ticket/exceptions/ticket_errors.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_layer_files") == []

    def test_a_domain_tree_is_not_accepted_in_another_service(self, tmp_path: Path) -> None:
        files = self.service()
        files[f"{self.BASE}/service/platform/audit.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_layer_files") == [f"{self.BASE}/service/platform/audit.py"]

    def test_a_file_at_the_root_of_a_devops_layer_is_stray_in_the_domain_tree(self, tmp_path: Path) -> None:
        files = self.service("backend/devops", "erp_devops", "devops")
        files["backend/devops/src/erp_devops/storage/audit.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_layer_files") == ["backend/devops/src/erp_devops/storage/audit.py"]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_shared_libraries_are_not_checked(self, tmp_path: Path, rule: str) -> None:
        files = {
            "backend/shared/logging/Dockerfile": "FROM scratch\n",
            "backend/shared/logging/src/erp_logging/service/pricing.py": "x = 1\n",
            "backend/shared/logging/src/erp_logging/storage/customer/customer.py": "class A: ...\n",
        }
        root = self.write(tmp_path, files)
        assert self.scan(root, rule) == []

    def devops_agent(self, name: str) -> Dict[str, str]:
        files = self.service()
        files[f"{self.BASE}/service/devops_agent/devops_agent.py"] = self.GOOD_SERVICE.replace("CustomerService", name)
        return files

    def test_a_devops_agent_service_is_spelled_with_devops_as_one_word(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.devops_agent("DevOpsAgentService"))
        assert self.scan(root, "stray_entity_classes") == []

    def test_the_old_devops_spelling_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.devops_agent("DevopsAgentService"))
        offenders = self.scan(root, "stray_entity_classes")
        assert offenders
        assert all(offender.startswith(f"{self.BASE}/service/devops_agent/devops_agent.py") for offender in offenders)

    INTERNALS: ClassVar[List[str]] = [
        "storage/internals/enums.py",
        "storage/internals/options.py",
        "storage/customer/internals/enums.py",
        "storage/customer/internals/read.py",
        "storage/customer/internals/list.py",
        "storage/customer/internals/customer/read.py",
        "storage/metering_server/internals/metering_server/read.py",
    ]

    @pytest.mark.parametrize("name", INTERNALS)
    def test_an_internals_file_of_a_storage_layer_is_no_stray_file(self, tmp_path: Path, name: str) -> None:
        """Check that the D602 ``internals`` layout is accepted by every rule.

        Args:
            tmp_path (Path): The temporary tree.
            name (str): A file of the layout, under the package.
        """
        root = self.write(tmp_path, {**self.service(), f"{self.BASE}/{name}": "class Options: ...\n"})
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    def test_the_whole_internals_layout_is_accepted_together(self, tmp_path: Path) -> None:
        """Check that every file of the layout together raises no offender.

        Args:
            tmp_path (Path): The temporary tree.
        """
        files = {**self.service(), **{f"{self.BASE}/{name}": "class Options: ...\n" for name in self.INTERNALS}}
        root = self.write(tmp_path, files)
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    @pytest.mark.parametrize(
        "name",
        ["service/internals/options.py", "service/customer/internals/read.py", "storage/customer/helpers/read.py"],
    )
    def test_an_internals_folder_outside_a_storage_layer_is_still_stray(self, tmp_path: Path, name: str) -> None:
        """Check that only a storage layer has the ``internals`` exemption.

        Args:
            tmp_path (Path): The temporary tree.
            name (str): A file that is not in the storage layer's ``internals``.
        """
        root = self.write(tmp_path, {**self.service(), f"{self.BASE}/{name}": "x = 1\n"})
        assert self.scan(root, "stray_layer_files") == [f"{self.BASE}/{name}"]

    def test_internals_in_a_devops_storage_domain_tree_are_accepted(self, tmp_path: Path) -> None:
        """Check that ``storage/bases/internals/options.py`` passes in the domain tree of devops.

        Args:
            tmp_path (Path): The temporary tree.
        """
        files = self.service("backend/devops", "erp_devops", "devops")
        files["backend/devops/src/erp_devops/storage/bases/internals/options.py"] = "x = 1\n"
        files["backend/devops/src/erp_devops/storage/internals/enums.py"] = "x = 1\n"
        root = self.write(tmp_path, files)
        assert self.scan(root, "stray_layer_files") == []
