from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Dict

import pytest
from pydantic import JsonValue


class TestPackage:
    @pytest.fixture
    def project(self) -> Dict[str, JsonValue]:
        path = Path(__file__).resolve().parents[1] / "pyproject.toml"
        with path.open("rb") as handle:
            return tomllib.load(handle)["project"]

    def test_the_project_is_named_erp_entities(self, project: Dict[str, JsonValue]) -> None:
        assert project["name"] == "erp-entities"

    def test_the_licence_is_agpl_3_0_only(self, project: Dict[str, JsonValue]) -> None:
        assert project["license"] == "AGPL-3.0-only"

    def test_the_only_dependency_is_erp_models(self, project: Dict[str, JsonValue]) -> None:
        assert project["dependencies"] == ["erp-models"]
