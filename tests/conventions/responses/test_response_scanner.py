"""The response rules pass a clean tree and catch each breach (D587)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.responses.response_scanner import ResponseScanner


class TestResponseScanner:
    FOLDER: ClassVar[str] = "backend/demo/src/erp_demo/api/"
    ROUTER: ClassVar[str] = "backend/demo/src/erp_demo/api/v1/items.py"
    RULES: ClassVar[List[str]] = [
        "endpoints_not_returning_a_model",
        "endpoints_building_a_response",
        "none_returns_without_no_content",
    ]
    HEADER: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "from typing import Dict, List\n\n"
        "from fastapi import APIRouter, status\n"
        "from fastapi.responses import JSONResponse, Response\n"
        "from pydantic import JsonValue\n\n"
        "from erp_models.paging.list_page import ListPage\n\n"
        "router = APIRouter(tags=['items'])\n\n\n"
    )

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def offenders(self, root: Path, rule: str) -> List[str]:
        return getattr(ResponseScanner(root), rule)()

    def names(self, root: Path, rule: str) -> List[str]:
        return [line.split(" ")[-1] for line in self.offenders(root, rule)]

    def all_offenders(self, root: Path) -> List[str]:
        return [found for rule in self.RULES for found in self.offenders(root, rule)]

    def test_a_clean_tree_passes_every_rule(self, tmp_path: Path) -> None:
        text = (
            f"{self.HEADER}"
            '@router.get("/a")\nasync def read_a() -> ListPage:\n    return ListPage()\n\n\n'
            '@router.get("/b")\nasync def read_b() -> List[ListPage]:\n    return []\n\n\n'
            '@router.delete("/c", status_code=204)\nasync def remove_c() -> None:\n    return None\n\n\n'
            '@router.delete("/d", status_code=status.HTTP_204_NO_CONTENT)\nasync def remove_d() -> None:\n'
            "    return None\n"
        )
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.all_offenders(root) == []

    @pytest.mark.parametrize(
        "annotation",
        ["Dict[str, JsonValue]", "JsonValue", "JSONResponse", "Response", "LocalModel", "Missing", "List[JsonValue]"],
    )
    def test_an_endpoint_not_returning_a_model_is_reported(self, tmp_path: Path, annotation: str) -> None:
        local = "class LocalModel:\n    pass\n\n\n"
        text = f"{self.HEADER}{local}" + f'@router.get("/items")\nasync def read() -> {annotation}:\n    return {{}}\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        found = self.offenders(root, "endpoints_not_returning_a_model")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")
        assert found[0].endswith(" read")

    def test_an_endpoint_without_a_return_annotation_is_reported(self, tmp_path: Path) -> None:
        text = f'{self.HEADER}@router.get("/items")\nasync def read():\n    return 1\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.names(root, "endpoints_not_returning_a_model") == ["read"]

    def test_a_model_imported_from_a_module_that_cannot_be_imported_is_reported(self, tmp_path: Path) -> None:
        text = (
            "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\n"
            "from erp_models.nothing.here import Ghost\n\nrouter = APIRouter()\n\n\n"
            '@router.get("/items")\nasync def read() -> Ghost:\n    return Ghost()\n'
        )
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.names(root, "endpoints_not_returning_a_model") == ["read"]

    def test_the_line_of_the_def_is_reported(self, tmp_path: Path) -> None:
        text = f'{self.HEADER}@router.get("/items")\nasync def read() -> JsonValue:\n    return 1\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        line = len(self.HEADER.splitlines()) + 2
        assert self.offenders(root, "endpoints_not_returning_a_model") == [f"{self.ROUTER}:{line} read"]

    @pytest.mark.parametrize("call", ["JSONResponse(content={})", "responses.JSONResponse(content={})", "Response()"])
    def test_an_endpoint_building_a_response_is_reported(self, tmp_path: Path, call: str) -> None:
        text = f'{self.HEADER}@router.get("/items")\nasync def read() -> ListPage:\n    return {call}\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.names(root, "endpoints_building_a_response") == ["read"]

    @pytest.mark.parametrize("code", ["", ", status_code=200"])
    def test_a_none_return_without_no_content_is_reported(self, tmp_path: Path, code: str) -> None:
        text = f'{self.HEADER}@router.delete("/items"{code})\nasync def remove() -> None:\n    return None\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.names(root, "none_returns_without_no_content") == ["remove"]

    def test_a_none_return_is_not_reported_as_a_missing_model(self, tmp_path: Path) -> None:
        text = f'{self.HEADER}@router.delete("/items")\nasync def remove() -> None:\n    return None\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.offenders(root, "endpoints_not_returning_a_model") == []

    @pytest.mark.parametrize("folder", ["ai/a2a", "ai/mcp", "ai/tool"])
    def test_an_ai_endpoint_returning_a_dictionary_is_exempt(self, tmp_path: Path, folder: str) -> None:
        """Check that an endpoint returning a dictionary under ``ai/`` is left out.

        Args:
            tmp_path (Path): The temporary tree.
        """
        text = f'{self.HEADER}@router.get("/card")\nasync def card() -> Dict[str, JsonValue]:\n    return {{}}\n'
        root = self.write(tmp_path, {f"{self.FOLDER}{folder}/card.py": text})
        assert self.all_offenders(root) == []

    def test_the_old_a2a_agent_folder_is_no_longer_exempt(self, tmp_path: Path) -> None:
        """Check that an endpoint returning a dictionary under ``a2a_agent/`` is reported.

        Args:
            tmp_path (Path): The temporary tree.
        """
        text = f'{self.HEADER}@router.get("/card")\nasync def card() -> Dict[str, JsonValue]:\n    return {{}}\n'
        root = self.write(tmp_path, {f"{self.FOLDER}a2a_agent/card.py": text})
        assert self.names(root, "endpoints_not_returning_a_model") == ["card"]

    def test_the_exempt_folders_are_ai_and_exception_handlers(self) -> None:
        """Check that the exempt folders are exactly ``ai`` and ``exception_handlers``."""
        assert set(ResponseScanner.EXEMPT_FOLDERS) == {"ai", "exception_handlers"}

    def test_an_exception_handler_building_a_response_is_exempt(self, tmp_path: Path) -> None:
        text = (
            "from __future__ import annotations\n\nfrom fastapi.responses import JSONResponse\n\n\n"
            "async def handle() -> JSONResponse:\n    return JSONResponse(content={})\n"
        )
        root = self.write(tmp_path, {f"{self.FOLDER}exception_handlers/problem.py": text})
        assert self.all_offenders(root) == []

    def test_a_function_without_a_route_decorator_is_no_endpoint(self, tmp_path: Path) -> None:
        text = "from __future__ import annotations\n\n\ndef get_item() -> str:\n    return 'x'\n"
        root = self.write(tmp_path, {f"{self.FOLDER}dependencies.py": text})
        assert self.all_offenders(root) == []

    def test_a_file_that_cannot_be_parsed_is_skipped(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.ROUTER: "def broken(:\n"})
        assert self.all_offenders(root) == []

    def test_offenders_are_sorted(self, tmp_path: Path) -> None:
        bad = f'{self.HEADER}@router.get("/items")\nasync def read() -> JsonValue:\n    return 1\n'
        files = {self.ROUTER: bad, f"{self.FOLDER}v1/another.py": bad}
        root = self.write(tmp_path, files)
        found = self.offenders(root, "endpoints_not_returning_a_model")
        assert len(found) == 2
        assert found == sorted(found)
