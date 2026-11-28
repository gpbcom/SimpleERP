from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from erp_devops.models.sanitising.sanitiser_catalog import SanitiserCatalog
from erp_devops.service.sanitising.summary_sanitiser import SummarySanitiser


class TestSummarySanitiser:
    KNOWN: List[str] = ["Acme SARL", "Jean Dupont"]
    TEXT: str = (
        "Acme SARL invoices fail for Jean Dupont, jean.dupont@acme.fr, +33 6 12 34 56 78, "
        "1 234,56 €, IBAN FR76 3000 6000 0112 3456 7890 189"
    )

    def catalog(self) -> SanitiserCatalog:
        path = Path(__file__).parents[3] / "conf" / "catalogs" / "sanitiser_patterns.yaml"
        return SanitiserCatalog.load(path)

    def sanitiser(self) -> SummarySanitiser:
        return SummarySanitiser(self.catalog())

    @pytest.mark.parametrize(
        "leaked",
        ["Acme SARL", "Jean Dupont", "jean.dupont@acme.fr", "+33 6 12 34 56 78", "1 234,56", "FR76", "7890 189"],
    )
    def test_no_known_value_nor_personal_data_survives(self, leaked: str) -> None:
        assert leaked not in self.sanitiser().sanitise(self.TEXT, self.KNOWN)

    def test_the_words_that_describe_the_problem_are_kept(self) -> None:
        assert "invoices fail" in self.sanitiser().sanitise(self.TEXT, self.KNOWN)

    def test_a_known_value_is_replaced_whatever_its_case(self) -> None:
        result = self.sanitiser().sanitise("acme sarl and JEAN DUPONT agree", self.KNOWN)

        assert "acme sarl" not in result.lower()
        assert "jean dupont" not in result.lower()

    def test_each_match_becomes_the_catalogue_replacement(self) -> None:
        catalog = self.catalog()
        result = SummarySanitiser(catalog).sanitise("Acme SARL fails", self.KNOWN)

        assert result == f"{catalog.replacement} fails"

    def test_a_text_without_such_data_is_unchanged(self) -> None:
        text = "The total is shown in the wrong colour"

        assert self.sanitiser().sanitise(text, self.KNOWN) == text

    def test_runs_of_whitespace_are_collapsed(self) -> None:
        assert self.sanitiser().sanitise("one  \n\t two", []) == "one two"

    def test_the_title_is_the_sanitised_first_sentence(self) -> None:
        title = self.sanitiser().title("Invoices fail for Acme SARL. Nothing else matters here.", self.KNOWN)

        assert "Acme" not in title
        assert title.startswith("Invoices fail for")
        assert "Nothing" not in title

    @pytest.mark.parametrize("separator", ["!", "?", "\n"])
    def test_the_title_stops_at_the_first_sentence_end(self, separator: str) -> None:
        title = self.sanitiser().title(f"The invoice list is empty{separator} Please look", [])

        assert title.startswith("The invoice list is empty")
        assert "Please" not in title

    def test_the_title_is_cut_at_the_length_limit(self) -> None:
        title = self.sanitiser().title("word " * 100, [])

        assert SummarySanitiser.TITLE_LENGTH_MAX == 120
        assert len(title) <= SummarySanitiser.TITLE_LENGTH_MAX
