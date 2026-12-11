from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional

import pytest

from tests.conventions.signatures.signature_scanner import SignatureScanner


class TestSignatureScanner:
    SERVICE: ClassVar[str] = "backend/demo/src/erp_demo/service/items/item.py"
    ROUTER: ClassVar[str] = "backend/demo/src/erp_demo/api/v1/items/item.py"
    STORAGE: ClassVar[str] = "backend/demo/src/erp_demo/storage/items/item.py"
    HEADER: ClassVar[str] = (
        "from __future__ import annotations\n\n"
        "from typing import Annotated, Dict, List, Mapping, Optional, Union\n\n"
        "from fastapi import APIRouter, Body\n"
        "from pydantic import JsonValue, RootModel, field_validator, model_validator\n\n"
        "from erp_entities.storage.base_repository import BaseRepository\n\n"
        "router = APIRouter(tags=['items'])\n\n\n"
    )
    DICTIONARY_METHOD: ClassVar[str] = "def read(self, data: Dict[str, JsonValue]) -> None"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def methods(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> List[str]:
        return SignatureScanner(root, forced).methods_with_json_dictionaries()

    def endpoints(self, root: Path) -> List[str]:
        return SignatureScanner(root).endpoints_with_json_dictionaries()

    def bases(self, root: Path) -> List[str]:
        return SignatureScanner(root).bases_with_json_dictionaries()

    def method_class(self, signature: str, prefix: str = "") -> str:
        return f"{self.HEADER}{prefix}class Item:\n    {signature}:\n        return None\n"

    @pytest.mark.parametrize(
        "signature",
        [
            "def read(self, data: Dict[str, JsonValue]) -> None",
            "def read(self) -> Dict[str, JsonValue]",
            "def read(self, data: Optional[Dict[str, JsonValue]] = None) -> None",
            "def read(self, data: List[Dict[str, JsonValue]]) -> None",
            "def read(self, data: Union[Dict[str, JsonValue], str]) -> None",
            "def read(self, data: Mapping[str, JsonValue]) -> None",
            "def read(self, data: 'Dict[str, JsonValue]') -> None",
            "def read(self, data: typing.Dict[str, JsonValue]) -> None",
            "async def read(self, data: dict[str, JsonValue]) -> None",
        ],
    )
    def test_a_public_method_with_a_json_dictionary_is_reported(self, tmp_path: Path, signature: str) -> None:
        root = self.write(tmp_path, {self.SERVICE: self.method_class(signature)})
        assert self.methods(root) == [f"{self.SERVICE}:{len(self.HEADER.splitlines()) + 2} Item.read"]

    @pytest.mark.parametrize(
        "alias", ["JsonObject = Dict[str, JsonValue]", "JsonObject: TypeAlias = Dict[str, JsonValue]"]
    )
    def test_a_method_using_a_module_level_alias_is_reported(self, tmp_path: Path, alias: str) -> None:
        text = self.method_class("def read(self, data: JsonObject) -> None", f"{alias}\n\n\n")
        root = self.write(tmp_path, {self.SERVICE: text})
        assert [line.split(" ")[-1] for line in self.methods(root)] == ["Item.read"]

    def test_a_private_method_with_a_json_dictionary_is_not_reported(self, tmp_path: Path) -> None:
        text = self.method_class("def _build(self, data: Dict[str, JsonValue]) -> Dict[str, JsonValue]")
        root = self.write(tmp_path, {self.SERVICE: text})
        assert self.methods(root) == []

    def test_a_private_class_is_not_reported(self, tmp_path: Path) -> None:
        text = f"{self.HEADER}class _Item:\n    {self.DICTIONARY_METHOD}:\n        return None\n"
        root = self.write(tmp_path, {self.SERVICE: text})
        assert self.methods(root) == []

    @pytest.mark.parametrize(
        "decorator",
        [
            "@field_validator('data', mode='before')",
            "@model_validator(mode='after')",
            "@pydantic.field_validator('data')",
        ],
    )
    def test_a_validator_taking_a_json_dictionary_is_not_reported(self, tmp_path: Path, decorator: str) -> None:
        text = (
            f"{self.HEADER}class Item:\n    {decorator}\n"
            "    def validate_data(self, data: Dict[str, JsonValue]) -> Dict[str, JsonValue]:\n        return data\n"
        )
        root = self.write(tmp_path, {self.SERVICE: text})
        assert self.methods(root) == []

    def test_a_method_named_in_the_forced_list_is_not_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.SERVICE: self.method_class(self.DICTIONARY_METHOD)})
        assert self.methods(root, frozenset({"read"})) == []

    def test_a_method_not_in_the_forced_list_is_still_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.SERVICE: self.method_class(self.DICTIONARY_METHOD)})
        assert len(self.methods(root, frozenset({"other"}))) == 1

    def test_the_default_forced_list_is_the_one_of_the_helpers(self, tmp_path: Path) -> None:
        scanner = SignatureScanner(tmp_path)
        assert scanner.root == tmp_path
        assert "__eq__" in scanner.forced

    def test_a_dictionary_of_strings_is_not_reported(self, tmp_path: Path) -> None:
        text = self.method_class("def read(self, data: Dict[str, str], other: Mapping[str, int]) -> Dict[str, str]")
        root = self.write(tmp_path, {self.SERVICE: text})
        assert self.methods(root) == []

    def test_a_file_that_cannot_be_parsed_is_skipped(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.SERVICE: "def (:\n"})
        assert self.methods(root) == []
        assert self.endpoints(root) == []
        assert self.bases(root) == []

    def test_a_file_under_tests_is_not_scanned(self, tmp_path: Path) -> None:
        text = self.method_class(self.DICTIONARY_METHOD)
        root = self.write(tmp_path, {"backend/demo/tests/service/items/test_item.py": text})
        assert self.methods(root) == []

    def test_the_methods_are_sorted(self, tmp_path: Path) -> None:
        text = (
            f"{self.HEADER}class Item:\n"
            "    def zeta(self, data: Dict[str, JsonValue]) -> None:\n        return None\n\n"
            "    def alpha(self, data: Dict[str, JsonValue]) -> None:\n        return None\n"
        )
        root = self.write(tmp_path, {self.SERVICE: text, "backend/demo/src/erp_demo/service/items/a.py": text})
        found = self.methods(root)
        assert len(found) == 4
        assert found == sorted(found)

    @pytest.mark.parametrize(
        ("parameter", "returns"),
        [("data: Annotated[Dict[str, JsonValue], Body()]", "None"), ("", "Dict[str, JsonValue]")],
    )
    @pytest.mark.parametrize("keyword", ["async def", "def"])
    def test_an_endpoint_with_a_json_dictionary_is_reported(
        self, tmp_path: Path, parameter: str, returns: str, keyword: str
    ) -> None:
        text = f'{self.HEADER}@router.post("/items")\n{keyword} create({parameter}) -> {returns}:\n    return None\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.endpoints(root) == [f"{self.ROUTER}:{len(self.HEADER.splitlines()) + 2} create"]

    def test_an_endpoint_with_a_model_is_not_reported(self, tmp_path: Path) -> None:
        text = f'{self.HEADER}@router.post("/items")\nasync def create(data: str) -> List[str]:\n    return []\n'
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.endpoints(root) == []

    def test_a_function_without_a_route_decorator_is_not_an_endpoint(self, tmp_path: Path) -> None:
        text = f"{self.HEADER}async def create(data: Dict[str, JsonValue]) -> None:\n    return None\n"
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.endpoints(root) == []

    def test_an_endpoint_is_not_reported_as_a_method(self, tmp_path: Path) -> None:
        text = (
            f'{self.HEADER}@router.post("/items")\n'
            + "async def create(data: Dict[str, JsonValue]) -> None:\n    return None\n"
        )
        root = self.write(tmp_path, {self.ROUTER: text})
        assert self.methods(root) == []

    def test_a_base_with_a_json_dictionary_is_reported(self, tmp_path: Path) -> None:
        text = (
            f"{self.HEADER}class R(BaseRepository[Dict[str, JsonValue], str, NoPayload, NoPayload, NoPayload]):\n"
            "    pass\n"
        )
        root = self.write(tmp_path, {self.STORAGE: text})
        assert self.bases(root) == [f"{self.STORAGE}:{len(self.HEADER.splitlines()) + 1} R"]

    def test_a_root_model_base_is_not_reported(self, tmp_path: Path) -> None:
        text = f"{self.HEADER}class Doc(RootModel[Dict[str, JsonValue]]):\n    pass\n"
        root = self.write(tmp_path, {self.STORAGE: text})
        assert self.bases(root) == []

    def test_a_base_without_a_json_dictionary_is_not_reported(self, tmp_path: Path) -> None:
        text = f"{self.HEADER}class R(BaseRepository[Dict[str, str], str]):\n    pass\n"
        root = self.write(tmp_path, {self.STORAGE: text})
        assert self.bases(root) == []
