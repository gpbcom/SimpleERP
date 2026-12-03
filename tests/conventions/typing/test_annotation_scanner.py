"""``Any`` and ``object`` are never written in a type annotation, but where a signature is forced (D577)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, FrozenSet, List

import pytest

from tests.conventions.typing.annotation_scanner import AnnotationScanner


class TestAnnotationScanner:
    HEADER: ClassVar[str] = (
        "from __future__ import annotations\n\nfrom typing import Any, ClassVar, Dict, List, Optional\n\n"
    )
    PLACES: ClassVar[List[str]] = [
        "sdk/src/pkg/module.py",
        "sdk/tests/test_module.py",
        "tests/module.py",
        ".claude/scripts/erp_harness/module.py",
        ".github/scripts/erp_ci/module.py",
    ]
    BREACHES: ClassVar[List[str]] = [
        "def f(x: Any) -> None: ...\n",
        "def f() -> object: ...\n",
        "def f(x: Dict[str, object]) -> None: ...\n",
        "def f(x: List[Any]) -> None: ...\n",
        "import typing\n\ndef f(x: typing.Any) -> None: ...\n",
        "class X:\n    LIMIT: ClassVar[object] = 1\n",
        "value: Any = 1\n",
        "class X:\n    def __init__(self) -> None:\n        self.x: object = 1\n",
        "def f(x: 'Optional[object]') -> None: ...\n",
    ]
    BREACH_IDS: ClassVar[List[str]] = [
        "parameter",
        "return",
        "dict",
        "list",
        "dotted",
        "classvar",
        "variable",
        "attribute",
        "string",
    ]

    def write(self, root: Path, place: str, text: str) -> None:
        path = root / place
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.HEADER + text, encoding="utf-8")

    def scan(self, root: Path, place: str, text: str, forced: FrozenSet[str] = frozenset()) -> List[str]:
        self.write(root, place, text)
        return AnnotationScanner(root, forced).any_or_object_annotations()

    @pytest.mark.parametrize("place", PLACES)
    @pytest.mark.parametrize("text", BREACHES, ids=BREACH_IDS)
    def test_any_or_object_in_an_annotation_is_found(self, tmp_path: Path, place: str, text: str) -> None:
        found = self.scan(tmp_path, place, text)
        assert len(found) == 1
        assert found[0].startswith(f"{place}:")

    def test_an_offender_is_reported_with_its_line_and_its_annotation(self, tmp_path: Path) -> None:
        found = self.scan(tmp_path, "tests/module.py", "def f(x: Any) -> None: ...\n")
        assert found == ["tests/module.py:5 Any"]

    def test_offenders_are_sorted(self, tmp_path: Path) -> None:
        self.write(tmp_path, "tests/b.py", "x: Any = 1\n")
        self.write(tmp_path, "tests/a.py", "y: object = 1\n")
        found = AnnotationScanner(tmp_path, frozenset()).any_or_object_annotations()
        assert found == sorted(found)
        assert len(found) == 2

    @pytest.mark.parametrize(
        "text",
        [
            "class X(object): ...\n",
            "SENTINEL = object()\n",
            "ok = isinstance(1, object)\n",
            "def f(x: int) -> Optional[str]: ...\n",
        ],
        ids=["base-class", "value", "isinstance", "plain-types"],
    )
    def test_any_or_object_that_is_no_annotation_passes(self, tmp_path: Path, text: str) -> None:
        assert self.scan(tmp_path, "tests/module.py", text) == []

    def test_a_forced_signature_may_name_object(self, tmp_path: Path) -> None:
        text = "class X:\n    def __eq__(self, other: object) -> bool: ...\n"
        assert self.scan(tmp_path, "tests/module.py", text, frozenset({"__eq__"})) == []

    def test_the_same_signature_is_reported_when_nothing_is_forced(self, tmp_path: Path) -> None:
        text = "class X:\n    def __eq__(self, other: object) -> bool: ...\n"
        assert len(self.scan(tmp_path, "tests/module.py", text, frozenset())) == 1

    def test_installed_and_generated_folders_are_not_read(self, tmp_path: Path) -> None:
        self.write(tmp_path, "tests/node_modules/a.py", "x: Any = 1\n")
        self.write(tmp_path, "tests/.venv/b.py", "x: Any = 1\n")
        assert AnnotationScanner(tmp_path, frozenset()).any_or_object_annotations() == []
