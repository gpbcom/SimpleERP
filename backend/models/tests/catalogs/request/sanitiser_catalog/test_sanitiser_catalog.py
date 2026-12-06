from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.catalogs.request.sanitiser_catalog.exceptions.sanitiser_catalog_exceptions import (
    SEInvalidSanitiserCatalogException,
    SESanitiserCatalogInvalidPatterns,
    SESanitiserCatalogInvalidReplacement,
    SESanitiserCatalogUnreadable,
)
from erp_models.catalogs.request.sanitiser_catalog.sanitiser_catalog import SanitiserCatalog


class TestSanitiserCatalog:
    REAL_FILE = Path(__file__).resolve().parents[5] / "devops" / "conf" / "catalogs" / "sanitiser-patterns.yaml"

    def test_defaults(self) -> None:
        catalog = SanitiserCatalog(patterns=[r"\d+"])
        assert catalog.patterns == [r"\d+"]
        assert catalog.replacement == "[removed]"

    def test_full_valid_construction(self) -> None:
        catalog = SanitiserCatalog(patterns=[r"\d+", "[a-z]+@x"], replacement="***")
        assert catalog.patterns == [r"\d+", "[a-z]+@x"]
        assert catalog.replacement == "***"

    def test_none_becomes_the_default(self) -> None:
        assert SanitiserCatalog(patterns=[r"\d+"], replacement=None).replacement == "[removed]"

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("patterns", None, SESanitiserCatalogInvalidPatterns),
            ("patterns", [], SESanitiserCatalogInvalidPatterns),
            ("patterns", "abc", SESanitiserCatalogInvalidPatterns),
            ("patterns", [""], SESanitiserCatalogInvalidPatterns),
            ("patterns", [3], SESanitiserCatalogInvalidPatterns),
            ("patterns", ["(unclosed"], SESanitiserCatalogInvalidPatterns),
            ("replacement", "", SESanitiserCatalogInvalidReplacement),
            ("replacement", "   ", SESanitiserCatalogInvalidReplacement),
            ("replacement", 4, SESanitiserCatalogInvalidReplacement),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {"patterns": [r"\d+"], name: value}
        with pytest.raises(error) as raised:
            SanitiserCatalog(**values)
        assert isinstance(raised.value, SEInvalidSanitiserCatalogException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            SanitiserCatalog.model_validate({"patterns": [r"\d+"], "unknown": 1})

    def test_round_trip(self) -> None:
        catalog = SanitiserCatalog(patterns=[r"\d+"], replacement="***")
        assert SanitiserCatalog.model_validate(catalog.model_dump()) == catalog
        assert SanitiserCatalog.model_validate_json(catalog.model_dump_json()) == catalog

    def test_the_unreadable_exception_is_the_catalogs_own(self) -> None:
        assert SanitiserCatalog.UNREADABLE is SESanitiserCatalogUnreadable

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SESanitiserCatalogUnreadable):
            SanitiserCatalog.load(tmp_path / "missing.yaml")

    def test_a_file_that_is_not_yaml_is_unreadable(self, tmp_path: Path) -> None:
        path = tmp_path / "bad.yaml"
        path.write_text("patterns: [unclosed", encoding="utf-8")
        with pytest.raises(SESanitiserCatalogUnreadable):
            SanitiserCatalog.load(path)

    def test_a_file_with_an_invalid_pattern_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "invalid.yaml"
        path.write_text('patterns:\n  - "(unclosed"\n', encoding="utf-8")
        with pytest.raises(SESanitiserCatalogInvalidPatterns):
            SanitiserCatalog.load(path)

    def test_a_valid_file_is_loaded(self, tmp_path: Path) -> None:
        path = tmp_path / "ok.yaml"
        path.write_text('patterns:\n  - "\\\\d+"\nreplacement: "[x]"\n', encoding="utf-8")
        catalog = SanitiserCatalog.load(path)
        assert catalog.patterns == [r"\d+"]
        assert catalog.replacement == "[x]"

    def test_the_real_file_loads(self) -> None:
        catalog = SanitiserCatalog.load(self.REAL_FILE)
        assert catalog.replacement == "[removed]"
        assert len(catalog.patterns) >= 1

    @pytest.mark.parametrize(
        "text",
        [
            "jean.dupont@acme.fr",
            "+33 6 12 34 56 78",
            "06 12 34 56 78",
            "FR76 3000 6000 0112 3456 7890 189",
            "1 234,56 €",
            "€1,234.56",
            "250 EUR",
            "73282932000074",
        ],
    )
    def test_the_real_patterns_catch_personal_and_company_data(self, text: str) -> None:
        catalog = SanitiserCatalog.load(self.REAL_FILE)
        assert any(re.search(pattern, text) for pattern in catalog.patterns)

    def test_the_real_patterns_leave_plain_prose_alone(self) -> None:
        catalog = SanitiserCatalog.load(self.REAL_FILE)
        text = "The total is shown in the wrong colour"
        assert not any(re.search(pattern, text) for pattern in catalog.patterns)
