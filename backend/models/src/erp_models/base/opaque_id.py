from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional, Type, Union

# Third-party imports
from pydantic import BaseModel, Field, GetCoreSchemaHandler, GetJsonSchemaHandler, JsonValue, field_validator
from pydantic.json_schema import JsonSchemaValue
from pydantic_core import CoreSchema, core_schema

# First-party imports
from erp_models.base.exceptions import SEOpaqueIdInvalidValue
from erp_models.base.frozen_erp_model import FrozenErpModel


class OpaqueId(FrozenErpModel):
    """A text identifier whose content means nothing to its holder.

    Attributes:
        INVALID_VALUE (Type[Exception]): The exception raised for an invalid ``value``.
        VALUE_MAX (Optional[int]): The longest ``value``, or ``None`` for no bound.
        value (str): The identifier, stripped of surrounding spaces.

    Notes:
        - Subclasses only set their own ``INVALID_VALUE``, so the rule lives in one place.
        - **It is read from a text, from ``{"value": text}`` or from an instance, and written as its text.**
        - Its JSON schema is an inline string, because the wrapping schema carries no reference.
    """

    INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue
    VALUE_MAX: ClassVar[Optional[int]] = None

    value: str = Field(description="The identifier, a non-empty text.")

    @field_validator("value", mode="before")
    def validate_value(cls, value: JsonValue) -> JsonValue:
        """Validate ``value``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            Exception: ``INVALID_VALUE`` when it is not a text, is empty, or is longer than ``VALUE_MAX``.
        """
        if not isinstance(value, str):
            raise cls.INVALID_VALUE(
                f"Invalid value: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        stripped = value.strip()
        if not stripped:
            raise cls.INVALID_VALUE(
                f"Invalid value: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        if cls.VALUE_MAX is not None and len(stripped) > cls.VALUE_MAX:
            raise cls.INVALID_VALUE(
                f"Invalid value: {len(stripped)} characters. "  # noqa: E501
                f"Must be at most {cls.VALUE_MAX} characters."
            )
        return stripped

    def __str__(self) -> str:
        """Give the identifier.

        Returns:
            str: The value.
        """
        return self.value

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    @classmethod
    def _read(cls, value: JsonValue) -> JsonValue:
        """Turn a raw input into what the model schema reads.

        Args:
            value (JsonValue): The raw input, a text, a mapping or an instance.

        Returns:
            JsonValue: The instance itself, a mapping, or a mapping holding the input as its value.

        Raises:
            Exception: ``INVALID_VALUE`` when the input is an id of another kind.
        """
        if isinstance(value, cls):
            return value
        if isinstance(value, OpaqueId):
            raise cls.INVALID_VALUE(
                f"Invalid value: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        if isinstance(value, dict) and set(value) != {"value"}:
            return value
        return {"value": cls.text_of(value)}

    @classmethod
    def _write(cls, value: OpaqueId) -> str:
        """Give the text an identifier is written as.

        Args:
            value (OpaqueId): The identifier.

        Returns:
            str: Its value.
        """
        return value.value

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    @classmethod
    def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue:
        """Give the text an input holds, when it holds one.

        Args:
            value (Union[JsonValue, OpaqueId]): An instance, a mapping or anything else.

        Returns:
            JsonValue: The value of an instance of the class, what a mapping whose only key is ``value`` holds, or the
                input unchanged.
        """
        if isinstance(value, cls):
            return value.value
        if isinstance(value, dict) and set(value) == {"value"}:
            return value["value"]
        return value  # type: ignore[return-value]

    @classmethod
    def __get_pydantic_core_schema__(cls, source: Type[BaseModel], handler: GetCoreSchemaHandler) -> CoreSchema:
        """Wrap the model schema so that the identifier is read and written as a text.

        Args:
            source (Type[BaseModel]): The class.
            handler (GetCoreSchemaHandler): Pydantic's schema handler.

        Returns:
            CoreSchema: The wrapping schema.
        """
        wrapped = core_schema.no_info_before_validator_function(cls._read, handler(source))
        return core_schema.json_or_python_schema(
            json_schema=wrapped,
            python_schema=wrapped,
            serialization=core_schema.plain_serializer_function_ser_schema(
                cls._write, return_schema=core_schema.str_schema()
            ),
        )

    @classmethod
    def __get_pydantic_json_schema__(cls, schema: CoreSchema, handler: GetJsonSchemaHandler) -> JsonSchemaValue:
        """Give the JSON schema of a text.

        Args:
            schema (CoreSchema): The core schema.
            handler (GetJsonSchemaHandler): Pydantic's handler, not called.

        Returns:
            JsonSchemaValue: An inline string schema.
        """
        return {"type": "string"}
