from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.refresh.exceptions.refresh_request_exceptions import (
    SERefreshRequestInvalidCompanyId,
    SERefreshRequestInvalidRunId,
)


class RefreshRequest(BaseModel):
    """The body of a request to refresh the masked copy of one company for one run (E-F25-07, BR-F25-04).

    Attributes:
        run_id (str): The run the copy is built for.
        company_id (str): The company whose copy is refreshed.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    run_id: str = Field(description="The run the copy is built for.")
    company_id: str = Field(description="The company whose copy is refreshed.")

    ##############
    # Validators #
    ##############

    @field_validator("run_id", mode="before")
    def validate_run_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERefreshRequestInvalidRunId: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SERefreshRequestInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERefreshRequestInvalidCompanyId: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SERefreshRequestInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
