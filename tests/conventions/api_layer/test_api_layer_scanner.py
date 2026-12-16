from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.api_layer.api_layer_scanner import ApiLayerScanner
from tests.conventions.helpers import write_tree


class TestApiLayerScanner:
    """Check the rule 1 of D600 on small trees.

    Attributes:
        API (ClassVar[str]): The ``api/`` folder of the fixture trees.
        VALID (ClassVar[List[str]]): The files of a tree that keeps D600.
    """

    API: ClassVar[str] = "backend/devops/src/erp_devops/api"
    VALID: ClassVar[List[str]] = [
        "__init__.py",
        "app.py",
        "dependencies.py",
        "lifespan.py",
        "v1/x.py",
        "exception_handlers/x.py",
        "error_handlers/x.py",
        "middlewares/x.py",
        "ai/__init__.py",
        "ai/a2a/x.py",
        "ai/mcp/x.py",
        "ai/tool/x.py",
        "ai/bases/x.py",
    ]

    def tree(self, root: Path, extra: List[str]) -> Path:
        """Write the valid tree and some more files.

        Args:
            root (Path): The root of the tree.
            extra (List[str]): More files, relative to ``api/``.

        Returns:
            Path: The root.
        """
        files: Dict[str, str] = {f"{self.API}/{name}": "" for name in [*self.VALID, *extra]}
        write_tree(root, files)
        return root

    def test_a_tree_that_keeps_d600_gives_nothing(self, tmp_path: Path) -> None:
        """Check that a tree that keeps D600 has no stray entry.

        Args:
            tmp_path (Path): The temporary tree.
        """
        assert ApiLayerScanner(self.tree(tmp_path, [])).stray_entries() == []

    def test_another_file_in_api_is_reported(self, tmp_path: Path) -> None:
        """Check that another file directly in ``api/`` is reported.

        Args:
            tmp_path (Path): The temporary tree.
        """
        found = ApiLayerScanner(self.tree(tmp_path, ["role_guard.py"])).stray_entries()
        assert found == [f"{self.API}/role_guard.py: not allowed in api/"]

    def test_another_folder_in_api_is_reported(self, tmp_path: Path) -> None:
        """Check that another folder directly in ``api/`` is reported.

        Args:
            tmp_path (Path): The temporary tree.
        """
        found = ApiLayerScanner(self.tree(tmp_path, ["request_context/x.py"])).stray_entries()
        assert found == [f"{self.API}/request_context: not allowed in api/"]

    @pytest.mark.parametrize("entry", ["ai/agents/x.py", "ai/runner.py"])
    def test_another_entry_in_ai_is_reported(self, tmp_path: Path, entry: str) -> None:
        """Check that another file or folder directly in ``ai/`` is reported.

        Args:
            tmp_path (Path): The temporary tree.
            entry (str): The file to add under ``ai/``.
        """
        found = ApiLayerScanner(self.tree(tmp_path, [entry])).stray_entries()
        name = entry.split("/")[1]
        assert found == [f"{self.API}/ai/{name}: not allowed in ai/"]

    @pytest.mark.parametrize("entry", ["v1.py", "app/x.py", "ai.py", "lifespan/x.py"])
    def test_a_name_swapped_between_file_and_folder_is_reported(self, tmp_path: Path, entry: str) -> None:
        """Check that a file named like an allowed folder, or the reverse, is reported.

        Args:
            tmp_path (Path): The temporary tree.
            entry (str): The entry to add under ``api/``.
        """
        found = ApiLayerScanner(self.tree(tmp_path, [entry])).stray_entries()
        assert len(found) == 1
        assert found[0].endswith(": not allowed in api/")

    def test_a_folder_named_like_an_allowed_ai_file_is_reported(self, tmp_path: Path) -> None:
        """Check that a file named like an ai folder is reported.

        Args:
            tmp_path (Path): The temporary tree.
        """
        found = ApiLayerScanner(self.tree(tmp_path, ["ai/mcp.py"])).stray_entries()
        assert found == [f"{self.API}/ai/mcp.py: not allowed in ai/"]

    def test_pycache_and_hidden_names_are_left_out(self, tmp_path: Path) -> None:
        """Check that ``__pycache__`` and names starting with a dot are left out.

        Args:
            tmp_path (Path): The temporary tree.
        """
        root = self.tree(tmp_path, ["__pycache__/x.pyc", ".hidden", ".cache/x", "ai/__pycache__/x.pyc", "ai/.keep"])
        assert ApiLayerScanner(root).stray_entries() == []

    def test_a_shared_library_layer_is_read_too(self, tmp_path: Path) -> None:
        """Check that a shared library's ``api/`` is listed and read.

        Args:
            tmp_path (Path): The temporary tree.
        """
        shared = "backend/shared/context/src/erp_context/api"
        write_tree(tmp_path, {f"{shared}/app.py": "", f"{shared}/stray.py": ""})
        scanner = ApiLayerScanner(tmp_path)
        assert scanner.api_layers() == [tmp_path / shared]
        assert scanner.stray_entries() == [f"{shared}/stray.py: not allowed in api/"]

    def test_the_texts_are_sorted(self, tmp_path: Path) -> None:
        """Check that the texts are sorted.

        Args:
            tmp_path (Path): The temporary tree.
        """
        found = ApiLayerScanner(self.tree(tmp_path, ["zeta.py", "alpha.py", "ai/zed.py"])).stray_entries()
        assert len(found) == 3
        assert found == sorted(found)
