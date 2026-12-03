from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from typing import ClassVar, Dict, Optional, Pattern, Type, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.devops_agent_rights.exceptions.devops_agent_right_exceptions import (
    SEDevopsAgentRightInvalidChangedAt,
    SEDevopsAgentRightInvalidChangedBy,
    SEDevopsAgentRightInvalidGranted,
    SEDevopsAgentRightInvalidPermission,
    SEDevopsAgentRightInvalidRepository,
    SEInvalidDevopsAgentRightException,
)
from erp_devops.models.rights.enums import AgentPermission


class DevopsAgentRight(BaseModel):
    """The current state of one permission of the agents on a repository (UC-F25-17).

    Attributes:
        REPOSITORY_PATTERN (Pattern[str]): The shape of a repository name, ``owner/name``.
        REQUIRED (Dict[str, Type[SEInvalidDevopsAgentRightException]]): The required fields and the exception of each.
        repository (str): The repository concerned, as ``owner/name``.
        permission (AgentPermission): The permission concerned.
        granted (bool): Whether the agents hold it.
        changed_by (ActorRole): The role of the person who last changed it (D452).
        changed_at (datetime): When it was last changed, timezone-aware.

    Notes:
        - Every field is required, and ``granted`` must be a real boolean.
        - A date is accepted as a timezone-aware ``datetime`` or as ISO 8601 text with its offset.
    """

    REPOSITORY_PATTERN: ClassVar[Pattern[str]] = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
    REQUIRED: ClassVar[Dict[str, Type[SEInvalidDevopsAgentRightException]]] = {
        "repository": SEDevopsAgentRightInvalidRepository,
        "permission": SEDevopsAgentRightInvalidPermission,
        "granted": SEDevopsAgentRightInvalidGranted,
        "changed_by": SEDevopsAgentRightInvalidChangedBy,
        "changed_at": SEDevopsAgentRightInvalidChangedAt,
    }

    model_config = ConfigDict(extra="forbid", frozen=True)

    repository: str = Field(description="The repository concerned, as owner/name.")
    permission: AgentPermission = Field(description="The permission concerned.")
    granted: bool = Field(description="Whether the agents hold the permission.")
    changed_by: ActorRole = Field(description="The role of the person who last changed it.")
    changed_at: datetime = Field(description="When it was last changed, timezone-aware.")

    ##############
    # Validators #
    ##############

    @model_validator(mode="before")
    @classmethod
    def validate_required(cls, value: JsonValue) -> JsonValue:
        """Refuse a missing field with the exception of that field.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The input.

        Raises:
            SEInvalidDevopsAgentRightException: The exception of the first missing field.
        """
        if isinstance(value, dict):
            for name, error in cls.REQUIRED.items():
                if name not in value:
                    raise error(f"Invalid {name}: missing. Must be given.")  # noqa: E501
        return value

    @field_validator("repository", mode="before")
    def validate_repository(cls, value: JsonValue) -> JsonValue:
        """Validate ``repository``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The repository.

        Raises:
            SEDevopsAgentRightInvalidRepository: When it is not an ``owner/name`` text.
        """
        if not isinstance(value, str) or not cls.REPOSITORY_PATTERN.fullmatch(value):
            raise SEDevopsAgentRightInvalidRepository(
                f"Invalid repository: {value!r}. "  # noqa: E501
                "Must be written owner/name."
            )
        return value

    @field_validator("permission", mode="before")
    def validate_permission(cls, value: JsonValue) -> JsonValue:
        """Validate ``permission``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The permission, as an ``AgentPermission`` or its value.

        Raises:
            SEDevopsAgentRightInvalidPermission: When it is not one of the permissions.
        """
        if isinstance(value, AgentPermission):
            return value
        if not isinstance(value, str) or value not in {member.value for member in AgentPermission}:
            raise SEDevopsAgentRightInvalidPermission(
                f"Invalid permission: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AgentPermission]}."
            )
        return value

    @field_validator("granted", mode="before")
    def validate_granted(cls, value: JsonValue) -> JsonValue:
        """Validate ``granted``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The boolean.

        Raises:
            SEDevopsAgentRightInvalidGranted: When it is not a real boolean.
        """
        if not isinstance(value, bool):
            raise SEDevopsAgentRightInvalidGranted(
                f"Invalid granted: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("changed_by", mode="before")
    def validate_changed_by(cls, value: JsonValue) -> JsonValue:
        """Validate ``changed_by``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The role, as an ``ActorRole`` or its value.

        Raises:
            SEDevopsAgentRightInvalidChangedBy: When it is not one of the roles.
        """
        if isinstance(value, ActorRole):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ActorRole}:
            raise SEDevopsAgentRightInvalidChangedBy(
                f"Invalid changed_by: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in ActorRole]}."
            )
        return value

    @field_validator("changed_at", mode="before")
    def validate_changed_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``changed_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date.

        Raises:
            SEDevopsAgentRightInvalidChangedAt: When it is not a timezone-aware date.
        """
        parsed = cls.aware_date(value)
        if parsed is None:
            raise SEDevopsAgentRightInvalidChangedAt(
                f"Invalid changed_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def aware_date(cls, value: JsonValue) -> Optional[datetime]:
        """Read a timezone-aware date.

        Args:
            value (JsonValue): A ``datetime`` or ISO 8601 text.

        Returns:
            Optional[datetime]: The date, or ``None`` when the input is no timezone-aware date.
        """
        parsed: Optional[datetime] = None
        if isinstance(value, datetime):
            parsed = value
        elif isinstance(value, str) and value.strip():
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError:
                parsed = None
        if parsed is None or parsed.utcoffset() is None:
            return None
        return parsed
