from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.catalogs.request.security_term_catalog.exceptions.security_term_catalog_exceptions import (
    SEInvalidSecurityTermCatalogException,
    SESecurityTermCatalogInvalidTerms,
    SESecurityTermCatalogUnreadable,
)
from erp_models.catalogs.request.security_term_catalog.security_term_catalog import SecurityTermCatalog


class TestSecurityTermCatalog:
    REAL_FILE = Path(__file__).resolve().parents[5] / "devops" / "conf" / "catalogs" / "security-terms.yaml"

    def test_defaults(self) -> None:
        assert SecurityTermCatalog(terms=["xss"]).terms == ["xss"]

    def test_full_valid_construction(self) -> None:
        catalog = SecurityTermCatalog(terms=["  XSS ", "Mot De Passe"])
        assert catalog.terms == ["xss", "mot de passe"]

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("terms", None, SESecurityTermCatalogInvalidTerms),
            ("terms", [], SESecurityTermCatalogInvalidTerms),
            ("terms", "xss", SESecurityTermCatalogInvalidTerms),
            ("terms", [""], SESecurityTermCatalogInvalidTerms),
            ("terms", ["   "], SESecurityTermCatalogInvalidTerms),
            ("terms", [5], SESecurityTermCatalogInvalidTerms),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            SecurityTermCatalog(**values)
        assert isinstance(raised.value, SEInvalidSecurityTermCatalogException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            SecurityTermCatalog.model_validate({"terms": ["xss"], "unknown": 1})

    def test_round_trip(self) -> None:
        catalog = SecurityTermCatalog(terms=["xss", "csrf"])
        assert SecurityTermCatalog.model_validate(catalog.model_dump()) == catalog
        assert SecurityTermCatalog.model_validate_json(catalog.model_dump_json()) == catalog

    def test_the_unreadable_exception_is_the_catalogs_own(self) -> None:
        assert SecurityTermCatalog.UNREADABLE is SESecurityTermCatalogUnreadable

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SESecurityTermCatalogUnreadable):
            SecurityTermCatalog.load(tmp_path / "missing.yaml")

    def test_a_file_that_is_not_a_mapping_is_unreadable(self, tmp_path: Path) -> None:
        path = tmp_path / "list.yaml"
        path.write_text("- xss\n", encoding="utf-8")
        with pytest.raises(SESecurityTermCatalogUnreadable):
            SecurityTermCatalog.load(path)

    def test_a_valid_file_is_loaded(self, tmp_path: Path) -> None:
        path = tmp_path / "ok.yaml"
        path.write_text("terms:\n  - XSS\n", encoding="utf-8")
        assert SecurityTermCatalog.load(path).terms == ["xss"]

    def test_the_real_file_loads_with_lower_case_terms(self) -> None:
        catalog = SecurityTermCatalog.load(self.REAL_FILE)
        assert len(catalog.terms) >= 1
        assert all(term == term.strip().lower() for term in catalog.terms)

    def test_a_term_matches_the_security_report_example(self) -> None:
        text = "Anyone can read other companies' invoices with this link".lower()
        catalog = SecurityTermCatalog.load(self.REAL_FILE)
        assert any(term in text for term in catalog.terms)

    def test_no_term_matches_the_display_bug_example(self) -> None:
        text = "The total is shown in the wrong colour".lower()
        catalog = SecurityTermCatalog.load(self.REAL_FILE)
        assert not any(term in text for term in catalog.terms)
