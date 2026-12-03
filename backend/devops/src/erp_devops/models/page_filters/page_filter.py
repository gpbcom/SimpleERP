from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Optional, Type

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.page_filters.exceptions.page_filter_exceptions import (
    SEInvalidPageFilterException,
    SEPageFilterInvalidCursor,
    SEPageFilterInvalidLimit,
    SEPageFilterInvalidView,
)


class PageFilter(BaseModel):
    """The query parameters of one page of a list: its cursor, its size and its saved view (S-F25-L01 to S-F25-L03).

    Attributes:
        LIMIT_DEFAULT (int): The size of a page when none is asked for, the server page size.
        cursor (Optional[str]): The ``next_cursor`` of the previous page.
        limit (int): The size of the page.
        view (Optional[str]): The id of the saved view.

    Notes:
        - FastAPI binds it from the query string with ``Annotated[PageFilter, Query()]``, one query parameter per
          field, in the order of the fields.
        - **Unknown query parameters are ignored and the texts are kept as they are sent**, as the endpoints did
          before they were bound to a model: ``extra="forbid"`` would answer an unknown parameter with a 422, and a
          stripped or refused empty text would change what the reader receives. The readers check the values: the
          range of ``limit``, the cursor and the view.
        - ``limit`` is left for Pydantic to read from its query text, so that a text that is no number is a
          validation error, answered with the same 422 problem as before.
    """

    LIMIT_DEFAULT: ClassVar[int] = 50

    model_config = ConfigDict(extra="ignore")

    cursor: Optional[str] = Field(default=None, description="The next_cursor of the previous page.")
    limit: int = Field(default=LIMIT_DEFAULT, description="The size of the page, 1 to 50.")
    view: Optional[str] = Field(default=None, description="The id of the saved view.")

    ##############
    # Validators #
    ##############

    @field_validator("cursor", mode="before")
    def validate_cursor(cls, value: JsonValue) -> JsonValue:
        """Validate ``cursor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SEPageFilterInvalidCursor: When it is not a text.
        """
        return cls._checked_text("cursor", value, SEPageFilterInvalidCursor)

    @field_validator("limit", mode="before")
    def validate_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number or its query text, or the default when ``None``.

        Raises:
            SEPageFilterInvalidLimit: When it is a boolean, or neither an integer nor a text.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (int, str)):
            raise SEPageFilterInvalidLimit(
                f"Invalid limit: {value!r}. "  # noqa: E501
                "Must be an integer."
            )
        return value

    @field_validator("view", mode="before")
    def validate_view(cls, value: JsonValue) -> JsonValue:
        """Validate ``view``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SEPageFilterInvalidView: When it is not a text.
        """
        return cls._checked_text("view", value, SEPageFilterInvalidView)

    ############################
    # Internal Helpers Methods #
    ############################

    @classmethod
    def _checked_text(cls, name: str, value: JsonValue, error: Type[SEInvalidPageFilterException]) -> JsonValue:
        """Check one optional text parameter.

        Args:
            name (str): The name of the field.
            value (JsonValue): The raw input.
            error (Type[SEInvalidPageFilterException]): The exception of the field.

        Returns:
            JsonValue: The text as it was sent, or the default of the field when ``None``.

        Raises:
            SEInvalidPageFilterException: The exception of the field, when the value is not a text.
        """
        if value is None:
            return cls.model_fields[name].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise error(
                f"Invalid {name}: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        return value

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def filters(self) -> Dict[str, str]:
        """Return the filters of the list that were sent, by name.

        Returns:
            Dict[str, str]: An empty mapping, since a page alone filters nothing.
        """
        return {}
