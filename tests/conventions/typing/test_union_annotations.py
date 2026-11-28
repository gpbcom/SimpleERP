"""Unions are written ``Union[...]`` or ``Optional[...]`` everywhere, never ``X | Y`` (AGENT.md, Typing)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.typing.union_scanner import UnionScanner


class TestUnionAnnotations:
    HEADER: ClassVar[str] = "from __future__ import annotations\n\nfrom typing import Optional, Union\n\n"

    def scan(self, root: Path, text: str) -> List[str]:
        (root / "module.py").write_text(self.HEADER + text, encoding="utf-8")
        return UnionScanner(root).pipe_unions()

    def test_no_type_of_the_repository_is_written_with_a_pipe(self) -> None:
        assert not UnionScanner(ROOT).pipe_unions()

    @pytest.mark.parametrize(
        "text",
        [
            "def f(value: int | None) -> None: ...\n",
            "def f() -> str | int: ...\n",
            "def f(*values: int | str) -> None: ...\n",
            "count: int | None = None\n",
            "def f(value: 'int | None') -> None: ...\n",
            "def f(values: list[int | str]) -> None: ...\n",
            "ok = isinstance(1, int | str)\n",
        ],
        ids=["argument", "return", "star-argument", "variable", "string", "nested", "isinstance"],
    )
    def test_a_type_written_with_a_pipe_is_found(self, tmp_path: Path, text: str) -> None:
        assert self.scan(tmp_path, text) == ["module.py:5"]

    @pytest.mark.parametrize(
        "text",
        [
            "def f(value: Optional[int]) -> Union[str, int]: ...\n",
            "both = {1} | {2}\n",
            "merged = {**{}} | {}\n",
            "flags = 1 | 2\n",
            "ok = isinstance(1, (int, str))\n",
        ],
        ids=["typing", "set-union", "dict-merge", "bitwise", "isinstance-tuple"],
    )
    def test_a_pipe_that_is_no_type_and_typing_unions_pass(self, tmp_path: Path, text: str) -> None:
        assert self.scan(tmp_path, text) == []

    def test_installed_and_generated_folders_are_not_read(self, tmp_path: Path) -> None:
        files: Dict[str, str] = {".venv/lib/a.py": "x: int | None\n", "node_modules/b/c.py": "x: int | None\n"}
        for name, text in files.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text, encoding="utf-8")
        assert UnionScanner(tmp_path).pipe_unions() == []
