from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.logs.entry_logs.entry_log_scanner import EntryLogScanner
from tests.conventions.logs.entry_logs.helpers import (
    MODELS_FILE,
    MOUNTED_FILE,
    REPOSITORY_FILE,
    ROUTER,
    SERVICE_FILE,
    SHARED_SERVICE_FILE,
    class_with_method,
    endpoint_file,
    mounted_class,
    write_tree,
)


class TestEntryLogScanner:
    REASON: ClassVar[str] = "the first statement is not an INFO log that starts with Start"
    START: ClassVar[str] = "        self.logger.info('Start reading.')\n        return 1\n"
    DOC: ClassVar[str] = '        """Read."""\n'
    SILENT: ClassVar[str] = "        return 1\n"
    AFTER: ClassVar[str] = "        x = 1\n        self.logger.info('Start reading.')\n"
    DEBUG: ClassVar[str] = "        self.logger.debug('Start reading.')\n"
    FSTRING: ClassVar[str] = "        self.logger.info(f'Start {self}.')\n"
    NOT_START: ClassVar[str] = "        self.logger.info('Reading.')\n"
    BREACHING: ClassVar[List[str]] = [SILENT, AFTER, DEBUG, FSTRING, NOT_START]
    BREACH_IDS: ClassVar[List[str]] = ["no-log", "log-after-a-statement", "debug", "f-string", "no-start"]
    NO_DOC_YET: ClassVar[List[str]] = ["", DOC]
    DOC_IDS: ClassVar[List[str]] = ["without-a-docstring", "with-a-docstring"]

    def breaches(self, root: Path, under: str = "") -> List[str]:
        return EntryLogScanner(root).breaches(under)

    def service(
        self, body: str, doc: str = "", method: str = "async def read(self) -> int", decorator: str = ""
    ) -> str:
        return class_with_method("ItemService", method, body, decorator=decorator, doc=doc)

    @pytest.mark.parametrize("body", BREACHING, ids=BREACH_IDS)
    def test_a_service_method_whose_first_statement_is_no_start_log_is_reported(
        self, tmp_path: Path, body: str
    ) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: self.service(body)})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].startswith(f"{SERVICE_FILE}:")
        assert found[0].endswith(f" ItemService.read: {self.REASON}")

    @pytest.mark.parametrize("body", BREACHING, ids=BREACH_IDS)
    def test_a_repository_method_whose_first_statement_is_no_start_log_is_reported(
        self, tmp_path: Path, body: str
    ) -> None:
        text = class_with_method("ItemRepository", "def read(self) -> int", body)
        root = write_tree(tmp_path, {REPOSITORY_FILE: text})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].endswith(f" ItemRepository.read: {self.REASON}")

    @pytest.mark.parametrize("body", BREACHING, ids=BREACH_IDS)
    def test_a_decorated_endpoint_whose_first_statement_is_no_start_log_is_reported(
        self, tmp_path: Path, body: str
    ) -> None:
        root = write_tree(tmp_path, {ROUTER: endpoint_file(body)})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].startswith(f"{ROUTER}:")
        assert found[0].endswith(f" read: {self.REASON}")

    @pytest.mark.parametrize("body", BREACHING, ids=BREACH_IDS)
    def test_a_mounted_application_method_whose_first_statement_is_no_start_log_is_reported(
        self, tmp_path: Path, body: str
    ) -> None:
        root = write_tree(tmp_path, {MOUNTED_FILE: mounted_class("async def handle(self) -> int", body)})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].endswith(f" Demo.handle: {self.REASON}")

    @pytest.mark.parametrize("body", BREACHING, ids=BREACH_IDS)
    def test_a_public_method_of_a_shared_library_service_is_reported(self, tmp_path: Path, body: str) -> None:
        root = write_tree(tmp_path, {SHARED_SERVICE_FILE: self.service(body)})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].startswith(f"{SHARED_SERVICE_FILE}:")

    @pytest.mark.parametrize("doc", NO_DOC_YET, ids=DOC_IDS)
    def test_a_service_method_that_starts_with_the_info_log_passes(self, tmp_path: Path, doc: str) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: self.service(self.START, doc)})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("doc", NO_DOC_YET, ids=DOC_IDS)
    def test_a_repository_method_that_starts_with_the_info_log_passes(self, tmp_path: Path, doc: str) -> None:
        text = class_with_method("ItemRepository", "async def read(self) -> int", self.START, doc=doc)
        root = write_tree(tmp_path, {REPOSITORY_FILE: text})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("doc", NO_DOC_YET, ids=DOC_IDS)
    def test_a_mounted_application_method_that_starts_with_the_info_log_passes(self, tmp_path: Path, doc: str) -> None:
        text = mounted_class("async def handle(self) -> int", self.START, doc)
        root = write_tree(tmp_path, {MOUNTED_FILE: text})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("doc", NO_DOC_YET, ids=DOC_IDS)
    def test_a_decorated_endpoint_that_starts_with_the_info_log_passes(self, tmp_path: Path, doc: str) -> None:
        root = write_tree(tmp_path, {ROUTER: endpoint_file(self.START, doc)})
        assert self.breaches(root) == []

    def test_a_public_sync_method_of_a_service_is_an_entry_point(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: self.service(self.SILENT, method="def read(self) -> int")})
        assert len(self.breaches(root)) == 1

    @pytest.mark.parametrize(
        ("method", "decorator"),
        [
            ("def value(self) -> int", "    @property\n"),
            ("def value(self) -> int", "    @abstractmethod\n"),
            ("def __init__(self) -> None", ""),
            ("def _helper(self) -> int", ""),
            ("async def _helper(self) -> int", ""),
        ],
        ids=["property", "abstract-method", "init", "underscore", "async-underscore"],
    )
    def test_a_method_that_is_not_an_entry_point_is_left_out(self, tmp_path: Path, method: str, decorator: str) -> None:
        text = self.service(self.SILENT, method=method, decorator=decorator)
        root = write_tree(tmp_path, {SERVICE_FILE: text})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("name", ["ItemHelper", "ItemServiceFactory", "Item"])
    def test_a_class_that_ends_neither_in_service_nor_in_repository_is_left_out(
        self, tmp_path: Path, name: str
    ) -> None:
        text = class_with_method(name, "async def read(self) -> int", self.SILENT)
        root = write_tree(tmp_path, {SERVICE_FILE: text, REPOSITORY_FILE: text})
        assert self.breaches(root) == []

    def test_a_repository_class_in_the_service_folder_is_left_out(self, tmp_path: Path) -> None:
        text = class_with_method("ItemRepository", "async def read(self) -> int", self.SILENT)
        root = write_tree(tmp_path, {SERVICE_FILE: text})
        assert self.breaches(root) == []

    def test_a_service_class_in_the_storage_folder_is_left_out(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {REPOSITORY_FILE: self.service(self.SILENT)})
        assert self.breaches(root) == []

    def test_a_mounted_application_method_that_runs_for_every_event_is_left_out(self, tmp_path: Path) -> None:
        doc = (
            '        """Handle one event.\n\n'
            "        - Runs for every event: the outcome is logged elsewhere.\n"
            '        """\n'
        )
        root = write_tree(tmp_path, {MOUNTED_FILE: mounted_class("async def handle(self) -> int", self.SILENT, doc)})
        assert self.breaches(root) == []

    def test_a_sync_method_of_a_mounted_application_is_left_out(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {MOUNTED_FILE: mounted_class("def handle(self) -> int", self.SILENT)})
        assert self.breaches(root) == []

    def test_a_class_that_does_not_inherit_from_a_mounted_application_is_left_out(self, tmp_path: Path) -> None:
        text = class_with_method("Demo", "async def handle(self) -> int", self.SILENT)
        root = write_tree(tmp_path, {MOUNTED_FILE: text})
        assert self.breaches(root) == []

    def test_a_file_of_erp_models_is_left_out(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {MODELS_FILE: self.service(self.SILENT)})
        assert self.breaches(root) == []

    def test_the_breaches_are_sorted(self, tmp_path: Path) -> None:
        files = {SERVICE_FILE: self.service(self.SILENT), SHARED_SERVICE_FILE: self.service(self.SILENT)}
        found = self.breaches(write_tree(tmp_path, files))
        assert len(found) == 2
        assert found == sorted(found)

    def test_the_under_prefix_keeps_only_the_paths_below_it(self, tmp_path: Path) -> None:
        files = {SERVICE_FILE: self.service(self.SILENT), SHARED_SERVICE_FILE: self.service(self.SILENT)}
        found = self.breaches(write_tree(tmp_path, files), under=SHARED_SERVICE_FILE)
        assert len(found) == 1
        assert found[0].startswith(f"{SHARED_SERVICE_FILE}:")

    def test_a_file_that_does_not_parse_is_skipped(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: "def broken(:\n"})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("decorator", ["    @overload\n", "    @typing.overload\n"], ids=["name", "attribute"])
    def test_an_overload_stub_is_left_out_and_its_implementation_is_judged(
        self, tmp_path: Path, decorator: str
    ) -> None:
        """Check that a stub needs no start log while the silent implementation after it is reported.

        Args:
            tmp_path (Path): The folder of the tree.
            decorator (str): The decorator line of the stub.
        """
        text = (
            self.service("        ...\n", decorator=decorator)
            + "\n    async def read(self) -> int:\n        return 1\n"
        )
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))
        assert len(found) == 1
        assert found[0].endswith(f" ItemService.read: {self.REASON}")

    def test_an_implementation_after_a_stub_that_starts_with_the_log_passes(self, tmp_path: Path) -> None:
        """Check that a stub and a logging implementation together give no breach.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        text = self.service("        ...\n", decorator="    @overload\n") + (
            "\n    async def read(self) -> int:\n" + self.START
        )
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: text})) == []
