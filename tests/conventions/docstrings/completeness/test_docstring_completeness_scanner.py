"""The completeness rule reports a missing Args, Returns or Raises section, and passes a complete docstring."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest

from tests.conventions.docstrings.completeness.docstring_completeness_scanner import DocstringCompletenessScanner


class TestDocstringCompletenessScanner:
    LIBRARY: ClassVar[str] = "backend/shared/demo/src/erp_demo/demo_reader.py"
    SERVICE: ClassVar[str] = "backend/billing/src/erp_billing/service/invoice_service.py"
    HARNESS: ClassVar[str] = ".claude/scripts/erp_harness/demo/demo_reader.py"
    CI: ClassVar[str] = ".github/scripts/erp_ci/demo/ci_reader.py"
    SKELETON: ClassVar[Dict[str, str]] = {
        "pyproject.toml": "[tool.ruff]\n",
        "backend/billing/Dockerfile": "FROM scratch\n",
        "backend/billing/pyproject.toml": '[project]\nname = "erp-billing"\n',
        "backend/shared/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
    }
    PLACES: ClassVar[Tuple[str, ...]] = (LIBRARY, SERVICE, HARNESS, CI)
    PLACE_IDS: ClassVar[Tuple[str, ...]] = ("library", "service", "harness", "ci")

    def write(self, root: Path, name: str, text: str) -> None:
        files = {**self.SKELETON, name: text}
        for file, content in files.items():
            (root / file).parent.mkdir(parents=True, exist_ok=True)
            (root / file).write_text(content, encoding="utf-8")

    def scan(self, root: Path, name: str, text: str) -> List[str]:
        self.write(root, name, "from __future__ import annotations\n\n" + text)
        return DocstringCompletenessScanner(root).incomplete_docstrings()

    def test_a_parameter_missing_from_args_is_reported(self, tmp_path: Path) -> None:
        text = (
            "def read(name: str, size: int) -> None:\n"
            '    """Read.\n\n    Args:\n        name (str): The name.\n    """\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Args: missing size"]

    def test_a_function_with_parameters_and_no_args_section_is_reported(self, tmp_path: Path) -> None:
        text = 'def read(name: str, size: int) -> None:\n    """Read."""\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Args: missing name, size"]

    @pytest.mark.parametrize("name", PLACES, ids=PLACE_IDS)
    def test_a_breach_is_reported_in_every_source_place(self, tmp_path: Path, name: str) -> None:
        text = 'def read(size: int) -> None:\n    """Read."""\n'
        assert self.scan(tmp_path, name, text) == [f"{name}:3 read: Args: missing size"]

    def test_keyword_only_and_positional_only_parameters_must_be_listed(self, tmp_path: Path) -> None:
        text = 'def read(first: int, /, second: int, *, third: int) -> None:\n    """Read."""\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Args: missing first, second, third"]

    def test_variadic_parameters_are_listed_by_their_names(self, tmp_path: Path) -> None:
        text = 'def read(*args: int, **kwargs: int) -> None:\n    """Read."""\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Args: missing args, kwargs"]

    def test_variadic_parameters_listed_by_their_names_pass(self, tmp_path: Path) -> None:
        text = (
            'def read(*args: int, **kwargs: int) -> None:\n    """Read.\n\n    Args:\n'
            "        args (Tuple[int, ...]): The values.\n"
            "        kwargs (Dict[str, int]): The options.\n"
            '    """\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_self_and_cls_need_no_entry(self, tmp_path: Path) -> None:
        text = (
            "class Reader:\n"
            '    """One class."""\n\n'
            "    def read(self) -> None:\n"
            '        """Read."""\n\n'
            "    @classmethod\n"
            "    def build(cls) -> None:\n"
            '        """Build."""\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_a_method_reports_its_own_name(self, tmp_path: Path) -> None:
        text = 'class Reader:\n    def read(self, size: int) -> None:\n        """Read."""\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:4 read: Args: missing size"]

    def test_a_returned_value_without_returns_is_reported(self, tmp_path: Path) -> None:
        text = 'def read() -> str:\n    """Read."""\n    return "row"\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Returns: missing"]

    def test_a_coroutine_returning_a_value_without_returns_is_reported(self, tmp_path: Path) -> None:
        text = 'async def read() -> int:\n    """Read."""\n    return 1\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Returns: missing"]

    @pytest.mark.parametrize("section", ["Returns:", "Yields:"])
    def test_returns_or_yields_completes_a_returned_value(self, tmp_path: Path, section: str) -> None:
        text = f'def read() -> str:\n    """Read.\n\n    {section}\n        str: The row.\n    """\n    return "row"\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    @pytest.mark.parametrize("annotation", ["None", "NoReturn"])
    def test_none_and_noreturn_need_no_returns(self, tmp_path: Path, annotation: str) -> None:
        text = f'def read() -> {annotation}:\n    """Read."""\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_a_raise_without_raises_is_reported(self, tmp_path: Path) -> None:
        text = 'def read() -> None:\n    """Read."""\n    raise ValueError("no")\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:3 read: Raises: missing"]

    def test_a_raise_with_raises_passes(self, tmp_path: Path) -> None:
        text = (
            'def read() -> None:\n    """Read.\n\n    Raises:\n        ValueError: When no.\n    """\n'
            '    raise ValueError("no")\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_a_raise_of_a_nested_definition_is_not_the_raise_of_its_owner(self, tmp_path: Path) -> None:
        text = (
            'def read() -> None:\n    """Read."""\n\n'
            "    def inner() -> None:\n"
            '        raise ValueError("no")\n\n'
            "    inner()\n"
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_a_nested_definition_with_a_docstring_is_judged_on_its_own(self, tmp_path: Path) -> None:
        text = (
            'def read() -> None:\n    """Read."""\n\n'
            "    def inner() -> None:\n"
            '        """Inner."""\n'
            '        raise ValueError("no")\n\n'
            "    inner()\n"
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:6 inner: Raises: missing"]

    def test_every_breach_of_one_function_has_its_own_entry(self, tmp_path: Path) -> None:
        text = 'def read(size: int) -> str:\n    """Read."""\n    raise ValueError("no")\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == [
            f"{self.LIBRARY}:3 read: Args: missing size",
            f"{self.LIBRARY}:3 read: Raises: missing",
            f"{self.LIBRARY}:3 read: Returns: missing",
        ]

    def test_reports_are_sorted(self, tmp_path: Path) -> None:
        text = 'def second(a: int) -> None:\n    """Second."""\n\n\ndef first(b: int) -> None:\n    """First."""\n'
        found = self.scan(tmp_path, self.LIBRARY, text)
        assert len(found) == 2
        assert found == sorted(found)

    def test_a_definition_without_a_docstring_is_not_judged(self, tmp_path: Path) -> None:
        text = 'def read(size: int) -> str:\n    raise ValueError("no")\n'
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    def test_a_complete_docstring_passes(self, tmp_path: Path) -> None:
        text = (
            "class Reader:\n"
            "    async def read(self, size: int, *, strict: bool = False) -> str:\n"
            '        """Read one row.\n\n'
            "        Args:\n"
            "            size (int): The size, which\n"
            "                runs on.\n"
            "            strict (bool): Whether to refuse a short row.\n\n"
            "        Returns:\n"
            "            str: The row.\n\n"
            "        Raises:\n"
            "            ValueError: When the row is short.\n"
            '        """\n'
            '        raise ValueError("short")\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []

    @pytest.mark.parametrize(
        "name",
        [
            "backend/shared/demo/tests/test_reader.py",
            "backend/billing/tests/service/test_invoice_service.py",
            "tests/conventions/test_demo.py",
        ],
        ids=["package-tests", "service-tests", "repository-tests"],
    )
    def test_the_same_breach_in_a_tests_folder_is_not_read(self, tmp_path: Path, name: str) -> None:
        assert self.scan(tmp_path, name, 'def read(size: int) -> None:\n    """Read."""\n') == []

    def test_a_file_that_is_no_source_is_not_read(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "scripts/demo.py", 'def read(size: int) -> None:\n    """Read."""\n') == []

    @pytest.mark.parametrize("decorator", ["@overload", "@typing.overload"], ids=["name", "attribute"])
    def test_an_overload_stub_is_judged_like_its_implementation(self, tmp_path: Path, decorator: str) -> None:
        """Check that a stub with a short docstring is reported like its implementation.

        Args:
            tmp_path (Path): The folder of the tree.
            decorator (str): The decorator line of the stub.
        """
        text = (
            f'{decorator}\ndef read(size: int) -> int:\n    """Read."""\n\n\n'
            'def read(size: int) -> int:\n    """Read."""\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == [
            f"{self.LIBRARY}:4 read: Args: missing size",
            f"{self.LIBRARY}:4 read: Returns: missing",
            f"{self.LIBRARY}:8 read: Args: missing size",
            f"{self.LIBRARY}:8 read: Returns: missing",
        ]

    @pytest.mark.parametrize("decorator", ["@overload", "@typing.overload"], ids=["name", "attribute"])
    def test_an_overload_stub_without_a_docstring_is_reported(self, tmp_path: Path, decorator: str) -> None:
        """Check that a stub with no docstring is reported, since ruff's D1 rules leave stubs out.

        Args:
            tmp_path (Path): The folder of the tree.
            decorator (str): The decorator line of the stub.
        """
        text = f"{decorator}\ndef read(size: int) -> int: ...\n"
        assert self.scan(tmp_path, self.LIBRARY, text) == [f"{self.LIBRARY}:4 read: docstring: missing on an overload"]

    @pytest.mark.parametrize("decorator", ["@overload", "@typing.overload"], ids=["name", "attribute"])
    def test_an_overload_stub_with_a_complete_docstring_passes(self, tmp_path: Path, decorator: str) -> None:
        """Check that a stub whose docstring lists its Args and Returns is not reported.

        Args:
            tmp_path (Path): The folder of the tree.
            decorator (str): The decorator line of the stub.
        """
        text = (
            f"{decorator}\ndef read(size: int) -> int:\n"
            '    """Read.\n\n    Args:\n        size (int): The size.\n\n'
            '    Returns:\n        int: The count.\n    """\n'
        )
        assert self.scan(tmp_path, self.LIBRARY, text) == []
