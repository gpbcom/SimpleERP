"""The data model of the specifications holds together (D596)."""

from __future__ import annotations

import pytest

from tests.conventions.data_model.data_model_scanner import DataModelScanner
from tests.conventions.helpers import ROOT


class TestDataModel:
    @pytest.mark.parametrize(
        "rule",
        [
            "entities_not_placed_once",
            "rows_against_their_kind",
            "fixed_rows_that_change",
            "rows_without_their_company",
            "tables_described_twice",
            "links_to_nowhere",
            "links_across_companies",
            "databases_against_the_catalog",
            "tables_without_sound_keys",
        ],
    )
    def test_the_specifications_follow_the_rule(self, rule: str) -> None:
        assert getattr(DataModelScanner(ROOT), rule)() == []

    def test_the_pages_are_really_read(self) -> None:
        assert list(ROOT.glob(DataModelScanner.ENTITIES))
        assert list((ROOT / DataModelScanner.MODEL).glob("*-database.md"))
