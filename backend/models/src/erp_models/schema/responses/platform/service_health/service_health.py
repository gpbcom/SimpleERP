from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.platform.service_health.enums import ServiceHealthState
from erp_models.schema.responses.platform.service_health.exceptions import SEServiceHealthInvalidStatus


class ServiceHealth(BaseModel):
    """The body of the health answer of the service.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        status (ServiceHealthState): The state the service reports.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    status: ServiceHealthState = Field(default=ServiceHealthState.OK, description="The state the service reports.")

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The default when ``None``, else the state.

        Raises:
            SEServiceHealthInvalidStatus: When it is neither a ``ServiceHealthState`` nor one of its values.
        """
        if value is None:
            return cls.model_fields["status"].get_default(call_default_factory=True)
        if isinstance(value, ServiceHealthState):
            return value
        if isinstance(value, str) and value in [state.value for state in ServiceHealthState]:
            return value
        raise SEServiceHealthInvalidStatus(
            f"Invalid status: {value!r}. "  # noqa: E501
            "Must be a ServiceHealthState or its value."
        )
