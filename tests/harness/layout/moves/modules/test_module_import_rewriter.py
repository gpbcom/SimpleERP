from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Tuple

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.moves.import_rewriter import ImportRewriter


class TestImportRewriter:
    MODULES: ClassVar[Dict[str, str]] = {
        "a.b": "n.b",
        "a.b.deep": "n.deep",
        "a.old": "n.old",
    }
    NAMES: ClassVar[Dict[Tuple[str, str], str]] = {
        ("a.pkg", "Foo"): "n.foo",
        ("a.pkg", "Bar"): "n.bar",
    }

    def rewriter(self) -> ImportRewriter:
        return ImportRewriter(self.MODULES, self.NAMES)

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("import a.b\n", "import n.b\n"),
            ("import a.b as c\n", "import n.b as c\n"),
            ("import a.b.sub\n", "import n.b.sub\n"),
            ("from a.b import X, Y\n", "from n.b import X, Y\n"),
            ("from a.b import (\n    X,\n    Y,\n)\n", "from n.b import (\n    X,\n    Y,\n)\n"),
            ("from a.b.deep import X\n", "from n.deep import X\n"),
            ("from a.b.other import X\n", "from n.b.other import X\n"),
            ("from a.bc import X\n", "from a.bc import X\n"),
            ("import a.bc\n", "import a.bc\n"),
        ],
    )
    def test_an_import_of_an_old_module_is_rewritten_on_whole_dotted_parts(self, text: str, expected: str) -> None:
        assert self.rewriter().rewrite(text) == expected

    def test_the_longest_old_module_wins(self) -> None:
        assert self.rewriter().rewrite("from a.b.deep.x import X\n") == "from n.deep.x import X\n"

    def test_a_from_import_of_a_name_re_exported_follows_it_to_its_new_module(self) -> None:
        assert self.rewriter().rewrite("from a.pkg import Foo\n") == "from n.foo import Foo\n"

    def test_a_from_import_whose_names_go_to_two_modules_is_split(self) -> None:
        text = "from a.pkg import Foo, Bar\n"
        assert self.rewriter().rewrite(text) == "from n.foo import Foo\nfrom n.bar import Bar\n"

    def test_a_parenthesised_from_import_is_split_too(self) -> None:
        result = self.rewriter().rewrite("from a.pkg import (\n    Foo,\n    Bar,\n)\n")
        assert "from n.foo import" in result
        assert "from n.bar import" in result
        assert result.index("n.foo") < result.index("n.bar")
        assert "a.pkg" not in result

    def test_the_indentation_of_a_split_statement_is_kept(self) -> None:
        text = "def f() -> None:\n    from a.pkg import Foo, Bar\n"
        expected = "def f() -> None:\n    from n.foo import Foo\n    from n.bar import Bar\n"
        assert self.rewriter().rewrite(text) == expected

    def test_the_indentation_of_a_rewritten_import_is_kept(self) -> None:
        assert self.rewriter().rewrite("if True:\n    import a.b\n") == "if True:\n    import n.b\n"

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ('MODULE = "a.old"\n', 'MODULE = "n.old"\n'),
            ("MODULE = 'a.old.sub.leaf'\n", "MODULE = 'n.old.sub.leaf'\n"),
            ('MODULE = "a.oldest"\n', 'MODULE = "a.oldest"\n'),
            ('MODULE = "see a.old here"\n', 'MODULE = "see a.old here"\n'),
        ],
    )
    def test_a_string_literal_naming_an_old_module_is_rewritten(self, text: str, expected: str) -> None:
        assert self.rewriter().rewrite(text) == expected

    @pytest.mark.parametrize(
        "text",
        [
            "from .b import X\n",
            "from . import b\n",
            "from ..a.b import X\n",
            "value = 1\n# a.b is mentioned here\n",
            "import other.module\n",
            "",
        ],
    )
    def test_relative_imports_and_unrelated_text_are_left_as_written(self, text: str) -> None:
        assert self.rewriter().rewrite(text) == text

    def test_a_text_with_no_match_is_returned_equal(self) -> None:
        text = "from __future__ import annotations\n\nimport os\nfrom x.y import Z\n"
        assert self.rewriter().rewrite(text) == text
