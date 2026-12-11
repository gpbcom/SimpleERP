from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, Pattern, Type

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.devops_agent.exceptions import (
    SEInvalidRightChangeException,
    SERightChangeInvalidAction,
    SERightChangeInvalidActor,
    SERightChangeInvalidPermission,
    SERightChangeInvalidRepository,
)


class RightChange(FrozenErpModel):
    """The request to grant or revoke a permission of the agents on a repository (UC-F25-17).

    Attributes:
        REPOSITORY_PATTERN (Pattern[str]): The shape of a repository name, ``owner/name``.
        REQUIRED (Dict[str, Type[SEInvalidRightChangeException]]): The required fields and the exception of each.
        repository (str): The repository concerned, as ``owner/name``.
        permission (AgentPermission): The permission changed.
        action (RightAction): Whether it is granted or revoked.
        actor (ActorRole): The role of the person who asks (D452).

    Notes:
        - Every field is required.
        - **MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL are accepted here and always refused by the
          service** (BR-F25-05), so that the refusal is audited.
    """

    REPOSITORY_PATTERN: ClassVar[Pattern[str]] = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
    REQUIRED: ClassVar[Dict[str, Type[SEInvalidRightChangeException]]] = {
        "repository": SERightChangeInvalidRepository,
        "permission": SERightChangeInvalidPermission,
        "action": SERightChangeInvalidAction,
        "actor": SERightChangeInvalidActor,
    }

    model_config = ConfigDict(extra="forbid", frozen=True)

    repository: str = Field(description="The repository concerned, as owner/name.")
    permission: AgentPermission = Field(description="The permission changed.")
    action: RightAction = Field(description="Whether the permission is granted or revoked.")
    actor: ActorRole = Field(description="The role of the person who asks.")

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
            SEInvalidRightChangeException: The exception of the first missing field.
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
            SERightChangeInvalidRepository: When it is not an ``owner/name`` text.
        """
        if not isinstance(value, str) or not cls.REPOSITORY_PATTERN.fullmatch(value):
            raise SERightChangeInvalidRepository(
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
            SERightChangeInvalidPermission: When it is not one of the permissions.
        """
        if isinstance(value, AgentPermission):
            return value
        if not isinstance(value, str) or value not in {member.value for member in AgentPermission}:
            raise SERightChangeInvalidPermission(
                f"Invalid permission: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AgentPermission]}."
            )
        return value

    @field_validator("action", mode="before")
    def validate_action(cls, value: JsonValue) -> JsonValue:
        """Validate ``action``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The action, as a ``RightAction`` or its value.

        Raises:
            SERightChangeInvalidAction: When it is not one of the actions.
        """
        if isinstance(value, RightAction):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RightAction}:
            raise SERightChangeInvalidAction(
                f"Invalid action: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in RightAction]}."
            )
        return value

    @field_validator("actor", mode="before")
    def validate_actor(cls, value: JsonValue) -> JsonValue:
        """Validate ``actor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The role, as an ``ActorRole`` or its value.

        Raises:
            SERightChangeInvalidActor: When it is not one of the roles.
        """
        if isinstance(value, ActorRole):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ActorRole}:
            raise SERightChangeInvalidActor(
                f"Invalid actor: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in ActorRole]}."
            )
        return value
