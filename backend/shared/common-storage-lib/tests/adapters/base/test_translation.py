from __future__ import annotations

from typing import List, Tuple

import pytest

from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.base.translation import TranslationAdapter
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.title_adapter import TitleAdapter
from tests.adapters.base.helpers.title_row import TitleRow


class TestTranslationAdapter:
    """Tests of ``TranslationAdapter``, the adapter of a text in several languages."""

    PAIRS = [("fr", "Bonjour"), ("de", "Hallo"), ("en", "Hello")]
    SORTED = [("de", "Hallo"), ("en", "Hello"), ("fr", "Bonjour")]

    def test_it_is_a_table_adapter(self) -> None:
        """Check that ``TranslationAdapter`` subclasses ``TableAdapter``."""
        assert issubclass(TranslationAdapter, TableAdapter)

    @pytest.mark.parametrize("missing", ["_row", "_pair"])
    def test_a_subclass_leaving_a_hook_abstract_cannot_be_instantiated(self, missing: str) -> None:
        """Check that ``_row`` and ``_pair`` are abstract.

        Args:
            missing (str): The hook the subclass leaves out.
        """
        partial = type("Partial", (TitleAdapter,), {missing: TranslationAdapter.__dict__[missing]})
        with pytest.raises(TypeError):
            partial()

    def test_the_translations_are_title_rows_of_the_parent_sorted_by_language(self) -> None:
        """Check that ``to_translations`` gives one row per pair, sorted by language."""
        rows = TitleAdapter().to_translations(ParentRow(id="p9"), self.PAIRS)
        assert all(isinstance(row, TitleRow) for row in rows)
        assert [(row.language, row.text) for row in rows] == self.SORTED
        assert {row.parent_id for row in rows} == {"p9"}

    def test_the_texts_are_sorted_by_language(self) -> None:
        """Check that ``to_texts`` sorts the pairs whatever the order of the rows."""
        rows = [TitleRow(parent_id="p1", language=language, text=text) for language, text in self.PAIRS]
        assert TitleAdapter().to_texts(rows) == self.SORTED

    @pytest.mark.parametrize("pairs", [[], [("en", "Hello")], PAIRS])
    def test_the_pairs_survive_a_round_trip(self, pairs: List[Tuple[str, str]]) -> None:
        """Check that ``to_texts`` undoes ``to_translations``.

        Args:
            pairs (List[Tuple[str, str]]): The pairs to store.
        """
        adapter = TitleAdapter()
        rows = adapter.to_translations(ParentRow(id="p1"), pairs)
        assert adapter.to_texts(rows) == sorted(pairs)

    def test_the_model_survives_a_round_trip_through_all_the_rows(self) -> None:
        """Check that ``to_model`` undoes ``to_rows`` for a translation table."""
        adapter = TitleAdapter()
        assert adapter.to_model(adapter.to_rows(self.PAIRS)) == self.SORTED
