from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Optional, Tuple, Type

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.catalogs.request.notice_catalog.exceptions import (
    SERequestNoticeCatalogInvalidAiDisclosure,
    SERequestNoticeCatalogInvalidTexts,
    SERequestNoticeCatalogUnreadable,
)
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class RequestNoticeCatalog(YamlCatalog):
    """The plain-words notices sent to the customer about a request, with the AI disclosure (BR-F25-09, BR-F25-01).

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        KEYS (Tuple[str, ...]): The keys every catalogue holds, and no others.
        RELEASE_PLACEHOLDER (str): The placeholder replaced by the release.
        REASON_PLACEHOLDER (str): The placeholder replaced by the reason.
        texts (Dict[str, str]): The sentence of every key.
        ai_disclosure (str): The sentence that tells the reader the notice comes from the DevOps agents, an AI.

    Notes:
        - The data is in ``conf/catalogs/request-notices.yaml``, never in code.
        - **The placeholders are replaced with ``str.replace``, never ``str.format``**, so that braces in a value
          stay as they are.
        - The sentence is split on the reason placeholder first, so that a value is never replaced again.
    """

    UNREADABLE: ClassVar[Type[Exception]] = SERequestNoticeCatalogUnreadable
    KEYS: ClassVar[Tuple[str, ...]] = (
        "received",
        "studied",
        "planned",
        "shipped",
        "declined",
        "studied-again",
        "factory-offer",
        "factory-offer-reason",
    )
    RELEASE_PLACEHOLDER: ClassVar[str] = "{release}"
    REASON_PLACEHOLDER: ClassVar[str] = "{reason}"

    texts: Dict[str, str] = Field(description="The sentence of every notice key.")
    ai_disclosure: str = Field(description="The sentence that tells the reader an AI wrote the notice.")

    @field_validator("texts", mode="before")
    def validate_texts(cls, value: JsonValue) -> JsonValue:
        """Validate ``texts``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The texts, stripped.

        Raises:
            SERequestNoticeCatalogInvalidTexts: When the keys are not exactly ``KEYS`` or a sentence is empty.
        """
        if not isinstance(value, dict) or set(value) != set(cls.KEYS):
            raise SERequestNoticeCatalogInvalidTexts(
                "Invalid texts. "  # noqa: E501
                f"Must hold exactly the keys {list(cls.KEYS)!r}."
            )
        texts: Dict[str, JsonValue] = {}
        for key, sentence in value.items():
            if not isinstance(sentence, str) or not sentence.strip():
                raise SERequestNoticeCatalogInvalidTexts(
                    f"Invalid texts: {key!r}. "  # noqa: E501
                    "Each one must be a non-empty text."
                )
            texts[key] = sentence.strip()
        return texts

    @field_validator("ai_disclosure", mode="before")
    def validate_ai_disclosure(cls, value: JsonValue) -> JsonValue:
        """Validate ``ai_disclosure``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped sentence.

        Raises:
            SERequestNoticeCatalogInvalidAiDisclosure: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SERequestNoticeCatalogInvalidAiDisclosure(
                f"Invalid ai_disclosure: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    ############################
    # Publicly Exposed Methods #
    ############################

    def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str:
        """Return the notice of one key, followed by the AI disclosure.

        Args:
            key (str): One of ``KEYS``.
            release (Optional[str]): The release that replaces the release placeholder.
            reason (Optional[str]): The reason that replaces the reason placeholder.

        Returns:
            str: The sentence, a space and the disclosure.

        Raises:
            SERequestNoticeCatalogInvalidTexts: When the key is not one of ``KEYS``.
        """
        if key not in self.KEYS:
            raise SERequestNoticeCatalogInvalidTexts(
                f"Invalid key: {key!r}. "  # noqa: E501
                f"Must be one of {list(self.KEYS)!r}."
            )
        parts = [
            part.replace(self.RELEASE_PLACEHOLDER, release or "")
            for part in self.texts[key].split(self.REASON_PLACEHOLDER)
        ]
        sentence = (reason or "").join(parts)
        return f"{sentence} {self.ai_disclosure}"
