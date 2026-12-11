from __future__ import annotations

# Standard library imports
from typing import Optional, Type, Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.context.log.exceptions import (
    SEInvalidLogTagsException,
    SELogTagsInvalidCompany,
    SELogTagsInvalidEndpoint,
    SELogTagsInvalidFeature,
    SELogTagsInvalidRequest,
)
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class LogTags(FrozenErpModel):
    """The tags that every log line of one request carries.

    Attributes:
        company (Optional[CompanyId]): The company of the caller, ``None`` when unknown.
        request (Optional[RequestId]): The identifier of the request, ``None`` outside a request.
        feature (Optional[str]): The feature the route belongs to, ``None`` when unknown.
        endpoint (Optional[str]): The name of the endpoint, ``None`` when unknown.
    """

    company: Optional[CompanyId] = Field(default=None, description="The company of the caller, when known.")
    request: Optional[RequestId] = Field(default=None, description="The identifier of the request, if there is one.")
    feature: Optional[str] = Field(default=None, description="The feature the route belongs to, when known.")
    endpoint: Optional[str] = Field(default=None, description="The name of the endpoint, when known.")

    @field_validator("company", mode="before")
    def validate_company(cls, value: Union[JsonValue, CompanyId]) -> JsonValue:
        """Validate ``company``.

        Args:
            value (Union[JsonValue, CompanyId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped, or ``None``.

        Raises:
            SELogTagsInvalidCompany: When it is neither ``None`` nor a non-empty text.
        """
        text = None if value is None else CompanyId.text_of(value)
        return cls._checked_text("company", text, SELogTagsInvalidCompany, value is None)

    @field_validator("request", mode="before")
    def validate_request(cls, value: Union[JsonValue, RequestId]) -> JsonValue:
        """Validate ``request``.

        Args:
            value (Union[JsonValue, RequestId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped, or ``None``.

        Raises:
            SELogTagsInvalidRequest: When it is neither ``None`` nor a non-empty text.
        """
        text = None if value is None else RequestId.text_of(value)
        return cls._checked_text("request", text, SELogTagsInvalidRequest, value is None)

    @field_validator("feature", mode="before")
    def validate_feature(cls, value: JsonValue) -> JsonValue:
        """Validate ``feature``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text, stripped, or ``None``.

        Raises:
            SELogTagsInvalidFeature: When it is neither ``None`` nor a non-empty text.
        """
        return cls._checked_text("feature", value, SELogTagsInvalidFeature, value is None)

    @field_validator("endpoint", mode="before")
    def validate_endpoint(cls, value: JsonValue) -> JsonValue:
        """Validate ``endpoint``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text, stripped, or ``None``.

        Raises:
            SELogTagsInvalidEndpoint: When it is neither ``None`` nor a non-empty text.
        """
        return cls._checked_text("endpoint", value, SELogTagsInvalidEndpoint, value is None)

    ############################
    # Internal Helpers Methods #
    ############################

    @classmethod
    def _checked_text(
        cls, name: str, value: JsonValue, error: Type[SEInvalidLogTagsException], missing: bool
    ) -> JsonValue:
        """Check the text of one tag.

        Args:
            name (str): The name of the field.
            value (JsonValue): The text of the tag.
            error (Type[SEInvalidLogTagsException]): The exception of the field.
            missing (bool): Whether the tag was given as ``None``.

        Returns:
            JsonValue: The text, stripped, or the default of the field when the tag is missing.

        Raises:
            SEInvalidLogTagsException: The exception of the field, when the value is not a non-empty text.
        """
        if missing:
            return cls.model_fields[name].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise error(
                f"Invalid {name}: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
