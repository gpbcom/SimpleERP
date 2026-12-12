from __future__ import annotations

from pathlib import Path
from typing import Dict

import pytest

from tests.conventions.helpers import write_tree
from tests.conventions.type_markers.type_marker_scanner import TypeMarkerScanner

LIBRARY = "backend/shared/entities"
PACKAGE = f"{LIBRARY}/src/erp_entities"


class TestTypeMarkerScanner:
    """The cases of the ``py.typed`` marker rule, each on a small tree."""

    def _library(self, root: Path, files: Dict[str, str]) -> None:
        """Write a shared library with its ``pyproject.toml`` and the files given.

        Args:
            root (Path): The root of the tree.
            files (Dict[str, str]): The text of each other file, by its path relative to the root.
        """
        write_tree(root, {f"{LIBRARY}/pyproject.toml": '[project]\nname = "erp-entities"\n', **files})

    def test_a_package_without_the_marker_is_reported_at_its_path(self, tmp_path: Path) -> None:
        """Check that a package of ``src/`` with no ``py.typed`` is reported by its folder.

        Args:
            tmp_path (Path): The root of the tree written for the case.
        """
        self._library(tmp_path, {f"{PACKAGE}/__init__.py": ""})
        assert TypeMarkerScanner(tmp_path).unmarked_packages() == [PACKAGE]

    def test_a_package_with_the_marker_is_not_reported(self, tmp_path: Path) -> None:
        """Check that a package of ``src/`` holding its ``py.typed`` is not reported.

        Args:
            tmp_path (Path): The root of the tree written for the case.
        """
        self._library(tmp_path, {f"{PACKAGE}/__init__.py": "", f"{PACKAGE}/py.typed": ""})
        assert TypeMarkerScanner(tmp_path).unmarked_packages() == []

    @pytest.mark.parametrize("folder", [f"{LIBRARY}/src/__pycache__", f"{LIBRARY}/src/data"])
    def test_a_folder_that_is_no_import_package_is_not_reported(self, tmp_path: Path, folder: str) -> None:
        """Check that a folder of ``src/`` without an ``__init__.py`` is never judged.

        Args:
            tmp_path (Path): The root of the tree written for the case.
            folder (str): The folder of ``src/`` that holds no ``__init__.py``.
        """
        self._library(tmp_path, {f"{folder}/thing.txt": ""})
        assert TypeMarkerScanner(tmp_path).unmarked_packages() == []
