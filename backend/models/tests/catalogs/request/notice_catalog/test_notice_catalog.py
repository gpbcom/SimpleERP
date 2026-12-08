from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, Dict, Optional, Type

# Third-party imports
import pytest
import yaml
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.catalogs.request.notice_catalog.exceptions import (
    SEInvalidRequestNoticeCatalogException,
    SERequestNoticeCatalogInvalidAiDisclosure,
    SERequestNoticeCatalogInvalidTexts,
    SERequestNoticeCatalogUnreadable,
)
from erp_models.catalogs.request.notice_catalog.notice_catalog import RequestNoticeCatalog


class TestRequestNoticeCatalog:
    DISCLOSURE: ClassVar[str] = "This message comes from the DevOps agents, an AI."
    TEXTS: ClassVar[Dict[str, str]] = {
        "received": "We received your request.",
        "studied": "We studied your request.",
        "planned": "We planned your request.",
        "shipped": "It shipped in {release}.",
        "declined": "We declined it. {reason}",
        "studied-again": "We studied it again.",
        "factory-offer": "We can build it for you.",
        "factory-offer-reason": "We can build it for you. {reason}",
    }

    def catalog(self) -> RequestNoticeCatalog:
        return RequestNoticeCatalog(texts=dict(self.TEXTS), ai_disclosure=self.DISCLOSURE)

    def write(self, path: Path, texts: Dict[str, str]) -> Path:
        path.write_text(yaml.safe_dump({"texts": texts, "ai_disclosure": self.DISCLOSURE}), encoding="utf-8")
        return path

    def test_defaults(self) -> None:
        assert RequestNoticeCatalog.KEYS == (
            "received",
            "studied",
            "planned",
            "shipped",
            "declined",
            "studied-again",
            "factory-offer",
            "factory-offer-reason",
        )
        assert RequestNoticeCatalog.RELEASE_PLACEHOLDER == "{release}"
        assert RequestNoticeCatalog.REASON_PLACEHOLDER == "{reason}"
        assert RequestNoticeCatalog.UNREADABLE is SERequestNoticeCatalogUnreadable

    def test_the_model_is_strict_and_frozen(self) -> None:
        assert RequestNoticeCatalog.model_config["extra"] == "forbid"
        assert RequestNoticeCatalog.model_config["frozen"] is True

    def test_full_valid_construction(self) -> None:
        catalog = self.catalog()
        assert catalog.texts == self.TEXTS
        assert catalog.ai_disclosure == self.DISCLOSURE

    def test_the_sentences_and_the_disclosure_are_stripped(self) -> None:
        catalog = RequestNoticeCatalog(
            texts={**self.TEXTS, "received": "  We got it. \n"}, ai_disclosure="  An AI wrote this.  "
        )
        assert catalog.texts["received"] == "We got it."
        assert catalog.ai_disclosure == "An AI wrote this."

    @pytest.mark.parametrize("name", ["texts", "ai_disclosure"])
    def test_none_is_refused_as_neither_field_has_a_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {"texts": dict(self.TEXTS), "ai_disclosure": self.DISCLOSURE}
        values[name] = None
        with pytest.raises(SEInvalidRequestNoticeCatalogException):
            RequestNoticeCatalog.model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("texts", {}, SERequestNoticeCatalogInvalidTexts),
            ("texts", "received", SERequestNoticeCatalogInvalidTexts),
            ("texts", ["received"], SERequestNoticeCatalogInvalidTexts),
            ("texts", {**TEXTS, "received": ""}, SERequestNoticeCatalogInvalidTexts),
            ("texts", {**TEXTS, "received": "   "}, SERequestNoticeCatalogInvalidTexts),
            ("texts", {**TEXTS, "received": 5}, SERequestNoticeCatalogInvalidTexts),
            ("ai_disclosure", "", SERequestNoticeCatalogInvalidAiDisclosure),
            ("ai_disclosure", "   ", SERequestNoticeCatalogInvalidAiDisclosure),
            ("ai_disclosure", 5, SERequestNoticeCatalogInvalidAiDisclosure),
            ("ai_disclosure", True, SERequestNoticeCatalogInvalidAiDisclosure),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {"texts": dict(self.TEXTS), "ai_disclosure": self.DISCLOSURE}
        values[name] = value
        with pytest.raises(error) as raised:
            RequestNoticeCatalog.model_validate(values)
        assert isinstance(raised.value, SEInvalidRequestNoticeCatalogException)

    def test_a_missing_key_is_refused(self) -> None:
        texts = {key: value for key, value in self.TEXTS.items() if key != "planned"}
        with pytest.raises(SERequestNoticeCatalogInvalidTexts):
            RequestNoticeCatalog(texts=texts, ai_disclosure=self.DISCLOSURE)

    def test_an_extra_key_is_refused(self) -> None:
        with pytest.raises(SERequestNoticeCatalogInvalidTexts):
            RequestNoticeCatalog(texts={**self.TEXTS, "surprise": "A surprise."}, ai_disclosure=self.DISCLOSURE)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RequestNoticeCatalog.model_validate(
                {"texts": dict(self.TEXTS), "ai_disclosure": self.DISCLOSURE, "unknown": 1}
            )

    def test_round_trip(self) -> None:
        catalog = self.catalog()
        assert RequestNoticeCatalog.model_validate(catalog.model_dump()) == catalog
        assert RequestNoticeCatalog.model_validate_json(catalog.model_dump_json()) == catalog

    @pytest.mark.parametrize(
        "error",
        [
            SERequestNoticeCatalogInvalidAiDisclosure,
            SERequestNoticeCatalogInvalidTexts,
            SERequestNoticeCatalogUnreadable,
        ],
    )
    def test_the_exceptions_subclass_the_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestNoticeCatalogException)
        assert issubclass(SEInvalidRequestNoticeCatalogException, Exception)

    def test_a_valid_file_is_loaded(self, tmp_path: Path) -> None:
        catalog = RequestNoticeCatalog.load(self.write(tmp_path / "notices.yaml", dict(self.TEXTS)))
        assert catalog.texts == self.TEXTS
        assert catalog.ai_disclosure == self.DISCLOSURE

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SERequestNoticeCatalogUnreadable):
            RequestNoticeCatalog.load(tmp_path / "missing.yaml")

    @pytest.mark.parametrize("content", ["- received\n", "texts: [unclosed\n"])
    def test_a_broken_file_is_unreadable(self, tmp_path: Path, content: str) -> None:
        path = tmp_path / "broken.yaml"
        path.write_text(content, encoding="utf-8")
        with pytest.raises(SERequestNoticeCatalogUnreadable):
            RequestNoticeCatalog.load(path)

    def test_a_file_with_a_missing_key_is_refused(self, tmp_path: Path) -> None:
        texts = {key: value for key, value in self.TEXTS.items() if key != "shipped"}
        with pytest.raises(SERequestNoticeCatalogInvalidTexts):
            RequestNoticeCatalog.load(self.write(tmp_path / "missing-key.yaml", texts))

    def test_a_file_with_an_extra_key_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SERequestNoticeCatalogInvalidTexts):
            RequestNoticeCatalog.load(self.write(tmp_path / "extra-key.yaml", {**self.TEXTS, "surprise": "Hi."}))

    def test_the_text_replaces_the_release_and_ends_with_the_disclosure(self) -> None:
        assert self.catalog().text("shipped", release="2.4") == f"It shipped in 2.4. {self.DISCLOSURE}"

    def test_the_text_replaces_the_reason(self) -> None:
        text = self.catalog().text("declined", reason="It is out of scope.")
        assert text == f"We declined it. It is out of scope. {self.DISCLOSURE}"

    def test_a_missing_value_becomes_an_empty_string(self) -> None:
        assert self.catalog().text("shipped") == f"It shipped in . {self.DISCLOSURE}"

    @pytest.mark.parametrize("key", RequestNoticeCatalog.KEYS)
    def test_every_key_ends_with_the_disclosure(self, key: str) -> None:
        assert self.catalog().text(key).endswith(f" {self.DISCLOSURE}")

    @pytest.mark.parametrize("release", ["{reason}", "{0}", "{release}"])
    def test_braces_in_a_value_are_kept_as_they_are(self, release: Optional[str]) -> None:
        text = self.catalog().text("shipped", release=release)
        assert text == f"It shipped in {release}. {self.DISCLOSURE}"

    @pytest.mark.parametrize("key", ["unknown", "", "Received"])
    def test_a_key_that_is_unknown_is_refused(self, key: str) -> None:
        with pytest.raises(SERequestNoticeCatalogInvalidTexts):
            self.catalog().text(key)
