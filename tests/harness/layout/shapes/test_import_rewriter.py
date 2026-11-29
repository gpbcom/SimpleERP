from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, List, Tuple

import pytest

from erp_harness.layout.shapes.import_rewriter import ImportRewriter
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove


class TestImportRewriter:
    ENUM_MOVE: ClassVar[ModuleMove] = ModuleMove(
        name="FeatureState",
        old_module="erp_sales.models.reads.enums.feature_state",
        new_module="erp_sales.models.reads.enums",
    )
    EXCEPTION_MOVE: ClassVar[ModuleMove] = ModuleMove(
        name="SEInvalidRequestItemException",
        old_module="erp_sales.models.reads.exceptions.request_item.se_invalid_request_item_exception",
        new_module="erp_sales.models.reads.items.exceptions",
    )
    ALPHA_MOVE: ClassVar[ModuleMove] = ModuleMove(
        name="Alpha",
        old_module="erp_sales.models.reads.exceptions.a.se_alpha",
        new_module="erp_sales.models.reads.items.exceptions",
    )
    BETA_MOVE: ClassVar[ModuleMove] = ModuleMove(
        name="Beta",
        old_module="erp_sales.models.reads.exceptions.b.se_beta",
        new_module="erp_sales.models.reads.orders.exceptions",
    )
    CHARLIE_MOVE: ClassVar[ModuleMove] = ModuleMove(
        name="Charlie",
        old_module="erp_sales.models.reads.exceptions.c.se_charlie",
        new_module="erp_sales.models.reads.items.exceptions",
    )

    def rewriter(self) -> ImportRewriter:
        return ImportRewriter([self.ENUM_MOVE, self.EXCEPTION_MOVE, self.ALPHA_MOVE, self.BETA_MOVE, self.CHARLIE_MOVE])

    def imports_of(self, text: str) -> List[Tuple[str, List[str]]]:
        found: List[Tuple[str, List[str]]] = []
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.ImportFrom) and node.module is not None:
                found.append((node.module, [alias.name for alias in node.names]))
        return found

    @pytest.mark.parametrize(
        "old_module",
        [
            "erp_sales.models.reads.exceptions.request_item.se_invalid_request_item_exception",
            "erp_sales.models.reads.exceptions.request_item",
            "erp_sales.models.reads.exceptions",
        ],
    )
    def test_an_exception_import_from_its_module_or_a_package_above_it_points_at_the_new_package(
        self, old_module: str
    ) -> None:
        text = f"from {old_module} import SEInvalidRequestItemException\n"

        result = self.rewriter().rewrite_text(text)

        assert result == "from erp_sales.models.reads.items.exceptions import SEInvalidRequestItemException\n"

    @pytest.mark.parametrize(
        "old_module",
        ["erp_sales.models.reads.enums.feature_state", "erp_sales.models.reads.enums"],
    )
    def test_an_enum_import_points_at_the_enums_module(self, old_module: str) -> None:
        result = self.rewriter().rewrite_text(f"from {old_module} import FeatureState\n")

        assert result == "from erp_sales.models.reads.enums import FeatureState\n"

    def test_an_alias_is_kept(self) -> None:
        text = "from erp_sales.models.reads.enums.feature_state import FeatureState as State\n"

        result = self.rewriter().rewrite_text(text)

        assert result == "from erp_sales.models.reads.enums import FeatureState as State\n"

    def test_a_parenthesised_multi_line_import_is_rewritten(self) -> None:
        text = (
            "from erp_sales.models.reads.exceptions.request_item.se_invalid_request_item_exception import (\n"
            "    SEInvalidRequestItemException,\n"
            ")\n"
            "\n"
            "value = 1\n"
        )

        result = self.rewriter().rewrite_text(text)

        assert self.imports_of(result) == [
            ("erp_sales.models.reads.items.exceptions", ["SEInvalidRequestItemException"])
        ]
        assert "se_invalid_request_item_exception" not in result
        assert result.endswith("\nvalue = 1\n")

    def test_a_statement_is_split_into_one_per_module_and_uncovered_names_stay(self) -> None:
        text = "from erp_sales.models.reads.exceptions import Charlie, Beta, Gamma, Alpha\n"

        result = self.rewriter().rewrite_text(text)

        assert self.imports_of(result) == [
            ("erp_sales.models.reads.exceptions", ["Gamma"]),
            ("erp_sales.models.reads.items.exceptions", ["Alpha", "Charlie"]),
            ("erp_sales.models.reads.orders.exceptions", ["Beta"]),
        ]

    def test_an_indented_import_in_a_function_keeps_its_indentation(self) -> None:
        text = (
            "def load() -> None:\n"
            "    from erp_sales.models.reads.enums.feature_state import FeatureState\n"
            "\n"
            "    print(FeatureState)\n"
        )

        result = self.rewriter().rewrite_text(text)

        assert result == (
            "def load() -> None:\n"
            "    from erp_sales.models.reads.enums import FeatureState\n"
            "\n"
            "    print(FeatureState)\n"
        )

    def test_an_indented_import_under_type_checking_keeps_its_indentation(self) -> None:
        text = (
            "if TYPE_CHECKING:\n"
            "    from erp_sales.models.reads.exceptions.request_item import SEInvalidRequestItemException\n"
        )

        result = self.rewriter().rewrite_text(text)

        assert result == (
            "if TYPE_CHECKING:\n    from erp_sales.models.reads.items.exceptions import SEInvalidRequestItemException\n"
        )

    @pytest.mark.parametrize(
        "text",
        [
            "",
            "value = 1\n",
            "from erp_sales.models.reads.exceptions import SomethingElse\n",
            "from erp_sales.models.reads import exceptions\n",
            "from  other.package   import  FeatureState  # a comment\n",
            "import erp_sales.models.reads\n",
            "text = 'from erp_sales.models.reads.enums import Other'\r\n\r\n\n",
        ],
    )
    def test_a_text_with_no_moved_import_comes_back_identical(self, text: str) -> None:
        assert self.rewriter().rewrite_text(text) == text

    @pytest.mark.parametrize(
        "text",
        [
            "import erp_sales.models.reads.enums.feature_state\n",
            "import erp_sales.models.reads.enums\n",
            "import erp_sales.models.reads.enums as enums\n",
            "import erp_sales.models.reads.exceptions\n",
            "import erp_sales.models.reads.exceptions.request_item as request_item\n",
            "import erp_sales.models.reads.exceptions.request_item.se_invalid_request_item_exception\n",
        ],
    )
    def test_a_plain_import_of_a_moved_module_is_refused(self, text: str) -> None:
        with pytest.raises(SEShapeCodemodError):
            self.rewriter().rewrite_text(text)

    def test_rewrite_returns_only_the_changed_files_sorted_and_nothing_the_second_time(self, tmp_path: Path) -> None:
        first = tmp_path / "a.py"
        second = tmp_path / "c.py"
        untouched = tmp_path / "b.py"
        first.write_text("from erp_sales.models.reads.enums.feature_state import FeatureState\n", encoding="utf-8")
        second.write_text(
            "from erp_sales.models.reads.enums.feature_state import FeatureState as State\n", encoding="utf-8"
        )
        untouched.write_text("value = 1\n", encoding="utf-8")
        rewriter = self.rewriter()

        changed = rewriter.rewrite([second, untouched, first])

        assert changed == [first, second]
        assert first.read_text(encoding="utf-8") == "from erp_sales.models.reads.enums import FeatureState\n"
        assert second.read_text(encoding="utf-8") == "from erp_sales.models.reads.enums import FeatureState as State\n"
        assert untouched.read_text(encoding="utf-8") == "value = 1\n"
        assert rewriter.rewrite([second, untouched, first]) == []
