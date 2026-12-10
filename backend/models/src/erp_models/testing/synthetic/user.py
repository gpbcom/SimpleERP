from __future__ import annotations

# Standard library imports
from typing import Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.ids.user_id import UserId
from erp_models.testing.synthetic.catalog import SyntheticCatalog
from erp_models.testing.synthetic.exceptions import (
    SESyntheticUserInvalidCompanyId,
    SESyntheticUserInvalidEmail,
    SESyntheticUserInvalidId,
    SESyntheticUserInvalidName,
)


class SyntheticUser(FrozenErpModel):
    """One generated user of a generated company, with an invented name and a reserved e-mail address.

    Attributes:
        id (UserId): The identifier of the user.
        company_id (CompanyId): The identifier of the user's company.
        name (str): The invented name, stripped of surrounding spaces.
        email (str): The e-mail address, on a reserved domain.

    Notes:
        - **The address must be on a reserved domain**, checked by ``SyntheticCatalog.is_reserved_domain``, so that
          the rule is written once and no generated address can reach a real mailbox.
        - ``None`` has no default to become, so it is refused with the field's exception.
    """

    id: UserId = Field(description="The identifier of the user.")
    company_id: CompanyId = Field(description="The identifier of the user's company.")
    name: str = Field(description="The invented name of the user.")
    email: str = Field(description="The e-mail address, on a reserved domain.")

    @field_validator("id", mode="before")
    def validate_id(cls, value: Union[JsonValue, UserId]) -> JsonValue:
        """Validate ``id``.

        Args:
            value (Union[JsonValue, UserId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SESyntheticUserInvalidId: When it is not a text, or is empty.
        """
        text = UserId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SESyntheticUserInvalidId(
                f"Invalid id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: Union[JsonValue, CompanyId]) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (Union[JsonValue, CompanyId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SESyntheticUserInvalidCompanyId: When it is not a text, or is empty.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SESyntheticUserInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("name", mode="before")
    def validate_name(cls, value: JsonValue) -> JsonValue:
        """Validate ``name``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The name, stripped.

        Raises:
            SESyntheticUserInvalidName: When it is not a text, or is empty.
        """
        if not isinstance(value, str) or not value.strip():
            raise SESyntheticUserInvalidName(
                f"Invalid name: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("email", mode="before")
    def validate_email(cls, value: JsonValue) -> JsonValue:
        """Validate ``email``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The address, stripped.

        Raises:
            SESyntheticUserInvalidEmail: When it is not a text with one ``@``, a name and a reserved domain.
        """
        if not isinstance(value, str) or value.strip().count("@") != 1:
            raise SESyntheticUserInvalidEmail(
                f"Invalid email: {value!r}. "  # noqa: E501
                "Must be a text with one @."
            )
        local, domain = value.strip().split("@")
        if not local or not SyntheticCatalog.is_reserved_domain(domain):
            raise SESyntheticUserInvalidEmail(
                f"Invalid email: {value!r}. "  # noqa: E501
                "Must have a name before the @ and a reserved domain after it."
            )
        return value.strip()
