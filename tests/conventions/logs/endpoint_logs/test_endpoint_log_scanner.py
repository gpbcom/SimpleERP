from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner
from tests.conventions.logs.endpoint_logs.helpers import (
    NO_DOCKERFILE_ROUTER,
    OTHER_ROUTER,
    ROUTER,
    SERVICE_FILE,
    function_endpoint,
    registered_endpoint,
    write_tree,
)


class TestEndpointLogScanner:
    REASON: ClassVar[str] = "the endpoint logs nothing at INFO"
    SILENT: ClassVar[str] = "    pass\n"
    INFO: ClassVar[str] = "    logger.info('Read.')\n"
    ADD_ROUTE: ClassVar[str] = 'add_api_route("/x", self.handler, methods=["GET"])'
    ADD_ROUTE_KEYWORD: ClassVar[str] = 'add_api_route("/x", endpoint=self.handler, methods=["GET"])'

    def breaches(self, root: Path, under: str = "") -> List[str]:
        return EndpointLogScanner(root).breaches(under)

    def test_a_decorated_endpoint_without_a_log_is_reported(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {ROUTER: function_endpoint(self.SILENT)})
        assert self.breaches(root) == [f"{ROUTER}:8 read: {self.REASON}"]

    def test_a_decorated_endpoint_with_an_info_log_passes(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {ROUTER: function_endpoint(self.INFO)})
        assert self.breaches(root) == []

    def test_an_info_log_of_self_logger_in_a_nested_if_passes(self, tmp_path: Path) -> None:
        body = "    if True:\n        if True:\n            self.logger.info('Read.')\n"
        root = write_tree(tmp_path, {ROUTER: function_endpoint(body)})
        assert self.breaches(root) == []

    @pytest.mark.parametrize("method", ["debug", "warning", "error", "exception", "critical"])
    def test_an_endpoint_logging_only_at_another_level_is_reported(self, tmp_path: Path, method: str) -> None:
        root = write_tree(tmp_path, {ROUTER: function_endpoint(f"    logger.{method}('Read.')\n")})
        assert len(self.breaches(root)) == 1

    @pytest.mark.parametrize("register", [ADD_ROUTE, ADD_ROUTE_KEYWORD], ids=["positional", "keyword"])
    def test_a_registered_method_without_an_info_log_is_reported(self, tmp_path: Path, register: str) -> None:
        root = write_tree(tmp_path, {ROUTER: registered_endpoint(register, "        pass\n")})
        found = self.breaches(root)
        assert len(found) == 1
        assert found[0].startswith(f"{ROUTER}:")
        assert found[0].endswith(f" ItemRouter.handler: {self.REASON}")

    @pytest.mark.parametrize("register", [ADD_ROUTE, ADD_ROUTE_KEYWORD], ids=["positional", "keyword"])
    def test_a_registered_method_with_an_info_log_passes(self, tmp_path: Path, register: str) -> None:
        body = "        self.logger.info('Read.')\n"
        root = write_tree(tmp_path, {ROUTER: registered_endpoint(register, body)})
        assert self.breaches(root) == []

    def test_a_method_that_is_not_registered_is_ignored(self, tmp_path: Path) -> None:
        text = registered_endpoint(self.ADD_ROUTE, "        self.logger.info('Read.')\n")
        text += "\n    async def other(self) -> str:\n        return 'y'\n"
        root = write_tree(tmp_path, {ROUTER: text})
        assert self.breaches(root) == []

    def test_a_file_outside_the_api_folder_is_ignored(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: function_endpoint(self.SILENT)})
        assert self.breaches(root) == []

    def test_a_backend_folder_without_a_dockerfile_is_ignored(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {NO_DOCKERFILE_ROUTER: function_endpoint(self.SILENT)})
        assert self.breaches(root) == []

    def test_the_breaches_are_sorted(self, tmp_path: Path) -> None:
        text = function_endpoint(self.SILENT)
        root = write_tree(tmp_path, {ROUTER: text, OTHER_ROUTER: text})
        found = self.breaches(root)
        assert len(found) == 2
        assert found == sorted(found)

    def test_the_under_prefix_keeps_only_the_paths_below_it(self, tmp_path: Path) -> None:
        text = function_endpoint(self.SILENT)
        root = write_tree(tmp_path, {ROUTER: text, OTHER_ROUTER: text})
        found = self.breaches(root, under=OTHER_ROUTER)
        assert len(found) == 1
        assert found[0].startswith(f"{OTHER_ROUTER}:")

    def test_a_file_that_does_not_parse_is_skipped(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {ROUTER: "def broken(:\n"})
        assert self.breaches(root) == []
