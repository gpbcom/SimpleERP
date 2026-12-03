from __future__ import annotations

from pathlib import Path

import pytest

from tests.conventions.logs.silent_functions.helpers import (
    HARNESS_FILE,
    HEAD,
    LIBRARY_FILE,
    MODELS_FILE,
    MODELS_PART_FILE,
    SERVICE_FILE,
    TESTS_PART_FILE,
    TWO_STATEMENTS,
    a_class,
    write_tree,
)
from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner


class TestSilentFunctionScanner:
    def test_a_two_statement_method_without_a_log_is_reported_with_its_exact_text(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("")})
        assert SilentFunctionScanner(root).breaches() == [
            f"{LIBRARY_FILE}:4 Thing.run: the function of 2 statements logs nothing"
        ]

    def test_the_statement_count_is_in_the_text(self, tmp_path: Path) -> None:
        body = "        a = 1\n        b = 2\n        c = 3\n        return a + b + c\n"
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body)})
        assert SilentFunctionScanner(root).breaches()[0].endswith("the function of 4 statements logs nothing")

    @pytest.mark.parametrize(
        "body",
        [
            "        self.logger.debug('x')\n        return 1\n",
            "        first = 1\n        if first:\n            self.logger.info('x')\n        return first\n",
            "        first = 1\n        for _ in range(first):\n            try:\n                first = 2\n"
            "            except ValueError:\n                logger.error('x')\n        return first\n",
            "        first = 1\n        self.logger.exception('x')\n        return first\n",
        ],
    )
    def test_a_log_call_anywhere_in_the_body_passes(self, tmp_path: Path, body: str) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body)})
        assert SilentFunctionScanner(root).breaches() == []

    def test_a_module_level_function_is_scanned(self, tmp_path: Path) -> None:
        text = f"{HEAD}def run() -> int:\n    first = 1\n    return first\n"
        root = write_tree(tmp_path, {LIBRARY_FILE: text})
        assert SilentFunctionScanner(root).breaches() == [
            f"{LIBRARY_FILE}:3 run: the function of 2 statements logs nothing"
        ]

    def test_an_async_method_is_scanned(self, tmp_path: Path) -> None:
        text = f"{HEAD}class Thing:\n    async def run(self) -> int:\n{TWO_STATEMENTS}"
        root = write_tree(tmp_path, {LIBRARY_FILE: text})
        assert SilentFunctionScanner(root).breaches() == [
            f"{LIBRARY_FILE}:4 Thing.run: the function of 2 statements logs nothing"
        ]

    def test_a_nested_class_method_is_named_with_its_classes(self, tmp_path: Path) -> None:
        text = (
            f"{HEAD}class Outer:\n    class Inner:\n        def run(self) -> int:\n"
            "            first = 1\n            return first\n"
        )
        root = write_tree(tmp_path, {LIBRARY_FILE: text})
        assert SilentFunctionScanner(root).breaches() == [
            f"{LIBRARY_FILE}:5 Outer.Inner.run: the function of 2 statements logs nothing"
        ]

    def test_a_docstring_does_not_count_as_a_statement(self, tmp_path: Path) -> None:
        body = '        """Return one."""\n        return 1\n'
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body)})
        assert SilentFunctionScanner(root).breaches() == []

    def test_a_docstring_and_two_statements_is_counted_as_two(self, tmp_path: Path) -> None:
        body = '        """Return one."""\n' + TWO_STATEMENTS
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body)})
        assert SilentFunctionScanner(root).breaches()[0].endswith("the function of 2 statements logs nothing")

    def test_a_one_line_getter_passes(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", "        return 1\n")})
        assert SilentFunctionScanner(root).breaches() == []

    def test_a_property_of_one_statement_passes(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", "        return 1\n", "    @property\n")})
        assert SilentFunctionScanner(root).breaches() == []

    def test_an_init_of_several_statements_passes(self, tmp_path: Path) -> None:
        body = "        self.a = 1\n        self.b = 2\n"
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body, name="__init__")})
        assert SilentFunctionScanner(root).breaches() == []

    @pytest.mark.parametrize("decorator", ["    @abstractmethod\n", "    @abc.abstractmethod\n", "    @overload\n"])
    def test_an_abstract_or_overloaded_function_passes(self, tmp_path: Path, decorator: str) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", TWO_STATEMENTS, decorator)})
        assert SilentFunctionScanner(root).breaches() == []

    @pytest.mark.parametrize(
        "header",
        [
            "(NamedTuple)",
            "(TypedDict)",
            "(Protocol)",
            "(Protocol[Item])",
            "(StrEnum)",
            "(enum.Enum)",
            "(BaseModel)",
            "(pydantic.RootModel[int])",
            "(SomethingError)",
            "(ValueError, SomeException)",
            "(Exception)",
        ],
    )
    def test_the_methods_of_a_data_holder_class_pass(self, tmp_path: Path, header: str) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class(header)})
        assert SilentFunctionScanner(root).breaches() == []

    @pytest.mark.parametrize("decorator", ["@dataclass", "@dataclass(frozen=True)", "@dataclasses.dataclass"])
    def test_the_methods_of_a_dataclass_pass(self, tmp_path: Path, decorator: str) -> None:
        text = a_class("").replace("class Thing", f"{decorator}\nclass Thing")
        root = write_tree(tmp_path, {LIBRARY_FILE: text})
        assert SilentFunctionScanner(root).breaches() == []

    def test_the_methods_of_a_class_named_se_pass(self, tmp_path: Path) -> None:
        text = a_class("").replace("class Thing", "class SECustomerGone")
        root = write_tree(tmp_path, {LIBRARY_FILE: text})
        assert SilentFunctionScanner(root).breaches() == []

    def test_a_class_with_an_ordinary_base_is_scanned(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("(Base)")})
        assert len(SilentFunctionScanner(root).breaches()) == 1

    def test_a_function_marked_as_running_for_every_event_passes(self, tmp_path: Path) -> None:
        body = (
            '        """Handle one.\n\n        Notes:\n            - Runs for every event: logged one level up.\n'
            '        """\n' + TWO_STATEMENTS
        )
        root = write_tree(tmp_path, {LIBRARY_FILE: a_class("", body)})
        assert SilentFunctionScanner(root).breaches() == []

    @pytest.mark.parametrize("path", [MODELS_FILE, MODELS_PART_FILE, TESTS_PART_FILE])
    def test_models_and_tests_files_are_left_out(self, tmp_path: Path, path: str) -> None:
        root = write_tree(tmp_path, {path: a_class("")})
        assert SilentFunctionScanner(root).breaches() == []

    def test_a_service_file_is_scanned(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: a_class("")})
        assert [found.split(":")[0] for found in SilentFunctionScanner(root).breaches()] == [SERVICE_FILE]

    def test_a_harness_file_is_scanned(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {HARNESS_FILE: a_class("")})
        assert [found.split(":")[0] for found in SilentFunctionScanner(root).breaches()] == [HARNESS_FILE]

    def test_the_breaches_are_sorted(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: a_class(""), LIBRARY_FILE: a_class(""), HARNESS_FILE: a_class("")})
        found = SilentFunctionScanner(root).breaches()
        assert len(found) == 3
        assert found == sorted(found)

    def test_under_keeps_the_files_that_start_with_the_prefix(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SERVICE_FILE: a_class(""), LIBRARY_FILE: a_class("")})
        found = SilentFunctionScanner(root).breaches(under="backend/shared")
        assert [item.split(":")[0] for item in found] == [LIBRARY_FILE]

    def test_a_file_that_does_not_parse_is_skipped(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {LIBRARY_FILE: "def broken(:\n", SERVICE_FILE: a_class("")})
        assert [found.split(":")[0] for found in SilentFunctionScanner(root).breaches()] == [SERVICE_FILE]
