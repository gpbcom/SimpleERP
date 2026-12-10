from __future__ import annotations

from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Tuple

import pytest

from tests.conventions.entities.operations.entity_operation_scanner import EntityOperationScanner


class TestEntityOperationScanner:
    SALES: ClassVar[str] = "backend/sales/src/erp_sales"
    SHARED: ClassVar[str] = "backend/shared/entities/src/erp_entities"
    LAYERS: ClassVar[Dict[str, Tuple[str, str, str]]] = {
        "service": (f"{SALES}/service/customer/customer.py", "CustomerService(BaseService[str])", "get"),
        "repository": (f"{SALES}/storage/customer/customer.py", "CustomerRepository(BaseRepository[str])", "read"),
        "shared_service_base": (f"{SHARED}/service/base_service.py", "BaseService(Generic[T])", "get"),
        "shared_repository_base": (f"{SHARED}/storage/base_repository.py", "BaseRepository(Generic[T])", "read"),
        "entities_service_base": (f"{SALES}/entities/base_service.py", "BaseService(Generic[T])", "get"),
        "entities_repository_base": (f"{SALES}/entities/base_repository.py", "BaseRepository(Generic[T])", "read"),
        "other": (f"{SHARED}/helper.py", "Helper", ""),
    }
    UNSUPPORTED_HELPER: ClassVar[str] = (
        "    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:\n"
        '        self.logger.warning("Unsupported %s.", operation)\n'
        "        return SEOperationNotSupportedError(operation)\n"
    )
    RAISING_HELPER: ClassVar[str] = (
        "    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:\n"
        "        raise SEOperationNotSupportedError(operation)\n"
    )
    SILENT_HELPER: ClassVar[str] = (
        "    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:\n"
        '        self.logger.warning("Unsupported %s.", operation)\n'
    )
    GOOD_BODY: ClassVar[str] = '    async def update(self) -> None:\n        raise self._unsupported("update")\n'
    DOCUMENTED_BODY: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        """Update one customer."""\n'
        '        raise self._unsupported("update")\n'
    )
    DIRECT_RAISE: ClassVar[str] = (
        '    async def update(self) -> None:\n        raise SEOperationNotSupportedError("update")\n'
    )
    NO_RAISE: ClassVar[str] = '    async def update(self) -> None:\n        self._unsupported("update")\n'
    LOGGED_BODY: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        self.logger.info("Updating.")\n'
        '        raise self._unsupported("update")\n'
    )
    DOCUMENTED_LOGGED_BODY: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        """Update one customer."""\n'
        '        self.logger.info("Updating.")\n'
        '        raise self._unsupported("update")\n'
    )
    EXTRA_STATEMENT: ClassVar[str] = (
        '    async def update(self) -> None:\n        self.count = 1\n        raise self._unsupported("update")\n'
    )
    EXTRA_STATEMENT_AFTER_LOG: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        self.logger.info("Updating.")\n'
        "        self.count = 1\n"
        '        raise self._unsupported("update")\n'
    )
    TWO_LOGS: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        self.logger.info("Updating.")\n'
        '        self.logger.info("Updating again.")\n'
        '        raise self._unsupported("update")\n'
    )
    DEBUG_LOG: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        self.logger.debug("Updating.")\n'
        '        raise self._unsupported("update")\n'
    )
    LOG_AFTER_RAISE: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        raise self._unsupported("update")\n'
        '        self.logger.info("Updating.")\n'
    )
    LOGGED_OTHER_NAME: ClassVar[str] = (
        "    async def update(self) -> None:\n"
        '        self.logger.info("Updating.")\n'
        '        raise self._unsupported("delete")\n'
    )
    OTHER_NAME: ClassVar[str] = '    async def update(self) -> None:\n        raise self._unsupported("delete")\n'
    OLD_HELPER: ClassVar[str] = '    async def update(self) -> None:\n        raise self._not_supported("update")\n'
    OLD_HELPER_ELSEWHERE: ClassVar[str] = '    def other(self) -> None:\n        raise self._not_supported("update")\n'
    # (rule, layer, appended methods, offenders)
    CASES: ClassVar[List[Tuple[str, str, str, int]]] = [
        ("sync_operations", "service", "    def create(self) -> None: ...\n", 1),
        ("sync_operations", "service", "    async def create(self) -> None: ...\n", 0),
        ("sync_operations", "service", "    def helper(self) -> None: ...\n", 0),
        ("sync_operations", "service", "    def read(self) -> None: ...\n", 0),
        ("sync_operations", "repository", "    def read(self) -> None: ...\n", 1),
        ("sync_operations", "repository", "    def get(self) -> None: ...\n", 0),
        ("sync_operations", "repository", "    async def read(self) -> None: ...\n", 0),
        ("sync_operations", "shared_service_base", "    def delete(self) -> None: ...\n", 1),
        ("sync_operations", "shared_repository_base", "    def list(self) -> None: ...\n", 1),
        ("sync_operations", "entities_service_base", "    def update(self) -> None: ...\n", 1),
        ("sync_operations", "entities_repository_base", "    def update(self) -> None: ...\n", 1),
        ("sync_operations", "other", "    def create(self) -> None: ...\n", 0),
        ("misnamed_reads", "service", "    async def read(self) -> None: ...\n", 1),
        ("misnamed_reads", "service", "    async def get(self) -> None: ...\n", 0),
        ("misnamed_reads", "repository", "    async def get(self) -> None: ...\n", 1),
        ("misnamed_reads", "repository", "    async def read(self) -> None: ...\n", 0),
        ("misnamed_reads", "shared_service_base", "    async def read(self) -> None: ...\n", 1),
        ("misnamed_reads", "entities_repository_base", "    async def get(self) -> None: ...\n", 1),
        ("raising_unsupported_helpers", "service", UNSUPPORTED_HELPER, 0),
        ("raising_unsupported_helpers", "service", RAISING_HELPER, 1),
        ("raising_unsupported_helpers", "service", SILENT_HELPER, 1),
        ("raising_unsupported_helpers", "repository", RAISING_HELPER, 1),
        ("raising_unsupported_helpers", "shared_service_base", RAISING_HELPER, 1),
        ("raising_unsupported_helpers", "other", RAISING_HELPER, 1),
        ("raising_unsupported_helpers", "other", UNSUPPORTED_HELPER, 0),
        ("unsupported_bodies", "service", GOOD_BODY, 0),
        ("unsupported_bodies", "service", DOCUMENTED_BODY, 0),
        ("unsupported_bodies", "repository", GOOD_BODY, 0),
        ("unsupported_bodies", "service", DIRECT_RAISE, 1),
        ("unsupported_bodies", "service", NO_RAISE, 1),
        ("unsupported_bodies", "service", LOGGED_BODY, 0),
        ("unsupported_bodies", "service", DOCUMENTED_LOGGED_BODY, 0),
        ("unsupported_bodies", "repository", LOGGED_BODY, 0),
        ("unsupported_bodies", "shared_service_base", LOGGED_BODY, 0),
        ("unsupported_bodies", "service", EXTRA_STATEMENT, 1),
        ("unsupported_bodies", "service", EXTRA_STATEMENT_AFTER_LOG, 1),
        ("unsupported_bodies", "service", TWO_LOGS, 1),
        ("unsupported_bodies", "service", DEBUG_LOG, 1),
        ("unsupported_bodies", "service", LOG_AFTER_RAISE, 1),
        ("unsupported_bodies", "service", LOGGED_OTHER_NAME, 1),
        ("unsupported_bodies", "service", OTHER_NAME, 1),
        ("unsupported_bodies", "service", OLD_HELPER, 1),
        ("unsupported_bodies", "service", OLD_HELPER_ELSEWHERE, 1),
        ("unsupported_bodies", "repository", DIRECT_RAISE, 1),
        ("unsupported_bodies", "repository", OLD_HELPER, 1),
        ("unsupported_bodies", "shared_service_base", NO_RAISE, 1),
        ("unsupported_bodies", "entities_repository_base", OTHER_NAME, 1),
    ]
    RULES: ClassVar[List[str]] = [
        "sync_operations",
        "misnamed_reads",
        "raising_unsupported_helpers",
        "unsupported_bodies",
    ]

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def class_text(self, layer: str, extra: str, file_name: str = "") -> Tuple[str, str]:
        path, header, read = self.LAYERS[layer]
        operations = ["create", read, "update", "delete", "list"] if read else []
        body = "".join(f"    async def {name}(self) -> None: ...\n" for name in operations)
        if not body and not extra:
            body = "    pass\n"
        text = f"from __future__ import annotations\n\n\nclass {header}:\n{body}{extra}"
        if file_name:
            path = str(Path(path).with_name(file_name))
        return path, text

    def tree(self, layer: str = "", extra: str = "", file_name: str = "") -> Dict[str, str]:
        files = {
            "backend/sales/Dockerfile": "FROM scratch\n",
            "backend/sales/pyproject.toml": '[project]\nname = "sales"\n',
            f"{self.SALES}/service/customer/customer.py": self.class_text("service", "")[1],
            f"{self.SALES}/storage/customer/customer.py": self.class_text("repository", "")[1],
        }
        if layer:
            path, text = self.class_text(layer, extra, file_name)
            files[path] = text
        return files

    def scan(self, root: Path, rule: str) -> List[str]:
        method: Callable[[], List[str]] = getattr(EntityOperationScanner(root), rule)
        return method()

    def test_the_conforming_tree_passes_all_four_rules(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.tree())
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    @pytest.mark.parametrize(("rule", "layer", "extra", "count"), CASES)
    def test_each_breach_is_found_and_its_clean_twin_is_not(
        self, tmp_path: Path, rule: str, layer: str, extra: str, count: int
    ) -> None:
        root = self.write(tmp_path, self.tree(layer, extra))
        assert len(self.scan(root, rule)) == count

    @pytest.mark.parametrize(
        ("layer", "folder"),
        [("service", "service/customer"), ("repository", "storage/customer")],
    )
    def test_a_class_is_found_by_its_name_and_its_layer_folder_whatever_its_file_is_called(
        self, tmp_path: Path, layer: str, folder: str
    ) -> None:
        operation = "create" if layer == "service" else "read"
        files = self.tree(layer, f"    def {operation}(self) -> None: ...\n", "anything_at_all.py")
        offenders = self.scan(self.write(tmp_path, files), "sync_operations")
        assert len(offenders) == 1
        assert offenders[0].startswith(f"{self.SALES}/{folder}/anything_at_all.py:")

    def test_a_class_that_is_no_service_in_the_service_folder_is_left_alone(self, tmp_path: Path) -> None:
        files = self.tree()
        files[f"{self.SALES}/service/customer/customer_helper.py"] = (
            "class Helper:\n    def create(self) -> None: ...\n"
        )
        files[f"{self.SALES}/api/customer.py"] = "class CustomerService:\n    def create(self) -> None: ...\n"
        assert self.scan(self.write(tmp_path, files), "sync_operations") == []

    def test_offenders_are_reported_with_their_path_and_line_and_a_reason_sorted(self, tmp_path: Path) -> None:
        extra = "    def update(self) -> None: ...\n    def delete(self) -> None: ...\n"
        offenders = self.scan(self.write(tmp_path, self.tree("service", extra)), "sync_operations")
        assert len(offenders) == 2
        assert offenders == sorted(offenders)
        for text in offenders:
            location, reason = text.split(" ", 1)
            assert location.startswith(f"{self.SALES}/service/customer/customer.py:")
            assert location.rsplit(":", 1)[1].isdigit()
            assert reason

    def test_a_tree_with_no_service_is_clean(self, tmp_path: Path) -> None:
        assert {rule: self.scan(tmp_path, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}
