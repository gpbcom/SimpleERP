from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from typing import ClassVar, Optional, Pattern, Tuple, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.records.platform.audit.exceptions import (
    SEAuditEntryInvalidActor,
    SEAuditEntryInvalidAt,
    SEAuditEntryInvalidDecision,
    SEAuditEntryInvalidEntryId,
    SEAuditEntryInvalidKind,
    SEAuditEntryInvalidRepository,
    SEAuditEntryInvalidRequest,
    SEAuditEntryInvalidRunId,
    SEAuditEntryInvalidSubject,
)


class AuditEntry(FrozenErpModel):
    """One line of the audit trail of the agents (BR-F25-11, UC-F25-17, E-F25-10).

    Attributes:
        ENTRY_ID_PATTERN (Pattern[str]): The shape of an entry identifier, 32 lowercase hexadecimal characters.
        REPOSITORY_PATTERN (Pattern[str]): The shape of a repository name, ``owner/name``.
        TOKEN_PATTERN (Pattern[str]): The shape of a run identifier or a subject, with no white space.
        REQUEST_MIN (int): The smallest request number.
        RUN_ID_MAX (int): The longest run identifier.
        SUBJECT_MAX (int): The longest subject.
        RUN_KINDS (Tuple[AuditKind, ...]): The kinds that name the run they belong to.
        SUBJECT_KINDS (Tuple[AuditKind, ...]): The kinds that name a subject.
        RIGHT_KINDS (Tuple[AuditKind, ...]): The kinds that name a repository and an actor.
        entry_id (RecordId): The identifier of the entry.
        at (datetime): When it happened, timezone-aware.
        kind (AuditKind): What the entry records.
        decision (AuditDecision): Whether the action was carried out.
        repository (Optional[str]): The repository concerned, as ``owner/name``.
        request (Optional[int]): The number of the request concerned.
        run_id (Optional[RecordId]): The agent run concerned.
        subject (Optional[str]): What was read, written or changed.
        actor (Optional[ActorRole]): The role of the person who changed or was refused a right.

    Notes:
        - A date is accepted as a timezone-aware ``datetime`` or as ISO 8601 text with its offset.
        - **A run, read or write entry without its run, and a rights entry without its repository or actor, are
          refused**, as the trail would not say who did what.
    """

    ENTRY_ID_PATTERN: ClassVar[Pattern[str]] = re.compile(r"[0-9a-f]{32}")
    REPOSITORY_PATTERN: ClassVar[Pattern[str]] = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
    TOKEN_PATTERN: ClassVar[Pattern[str]] = re.compile(r"\S+")
    REQUEST_MIN: ClassVar[int] = 1
    RUN_ID_MAX: ClassVar[int] = 128
    SUBJECT_MAX: ClassVar[int] = 512
    RUN_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.RUN_RECORDED, AuditKind.READ, AuditKind.WRITE)
    SUBJECT_KINDS: ClassVar[Tuple[AuditKind, ...]] = (
        AuditKind.READ,
        AuditKind.WRITE,
        AuditKind.RIGHT_CHANGED,
        AuditKind.RIGHT_REFUSED,
    )
    RIGHT_KINDS: ClassVar[Tuple[AuditKind, ...]] = (AuditKind.RIGHT_CHANGED, AuditKind.RIGHT_REFUSED)

    model_config = ConfigDict(extra="forbid", frozen=True)

    entry_id: RecordId = Field(description="The identifier of the entry.")
    at: datetime = Field(description="When it happened, timezone-aware.")
    kind: AuditKind = Field(description="What the entry records.")
    decision: AuditDecision = Field(default=AuditDecision.ALLOWED, description="Whether the action was carried out.")
    repository: Optional[str] = Field(default=None, description="The repository concerned, as owner/name.")
    request: Optional[int] = Field(default=None, description="The number of the request concerned.")
    run_id: Optional[RecordId] = Field(default=None, description="The agent run concerned.")
    subject: Optional[str] = Field(default=None, description="What was read, written or changed.")
    actor: Optional[ActorRole] = Field(default=None, description="The role of the person behind a rights entry.")

    ##############
    # Validators #
    ##############

    @field_validator("entry_id", mode="before")
    def validate_entry_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``entry_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier.

        Raises:
            SEAuditEntryInvalidEntryId: When it is not 32 lowercase hexadecimal characters.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not cls.ENTRY_ID_PATTERN.fullmatch(text):
            raise SEAuditEntryInvalidEntryId(
                f"Invalid entry_id: {value!r}. "  # noqa: E501
                "Must be 32 lowercase hexadecimal characters."
            )
        return text

    @field_validator("at", mode="before")
    def validate_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date.

        Raises:
            SEAuditEntryInvalidAt: When it is not a timezone-aware date.
        """
        parsed = cls.aware_date(value)
        if parsed is None:
            raise SEAuditEntryInvalidAt(
                f"Invalid at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The kind, as an ``AuditKind`` or its value.

        Raises:
            SEAuditEntryInvalidKind: When it is not one of the kinds.
        """
        if isinstance(value, AuditKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in AuditKind}:
            raise SEAuditEntryInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AuditKind]}."
            )
        return value

    @field_validator("decision", mode="before")
    def validate_decision(cls, value: JsonValue) -> JsonValue:
        """Validate ``decision``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The decision, or its default for ``None``.

        Raises:
            SEAuditEntryInvalidDecision: When it is not one of the decisions.
        """
        if value is None:
            return cls.model_fields["decision"].get_default(call_default_factory=True)
        if isinstance(value, AuditDecision):
            return value
        if not isinstance(value, str) or value not in {member.value for member in AuditDecision}:
            raise SEAuditEntryInvalidDecision(
                f"Invalid decision: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in AuditDecision]}."
            )
        return value

    @field_validator("repository", mode="before")
    def validate_repository(cls, value: JsonValue) -> JsonValue:
        """Validate ``repository``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The repository, or the default for ``None``.

        Raises:
            SEAuditEntryInvalidRepository: When it is not an ``owner/name`` text.
        """
        if value is None:
            return cls.model_fields["repository"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not cls.REPOSITORY_PATTERN.fullmatch(value):
            raise SEAuditEntryInvalidRepository(
                f"Invalid repository: {value!r}. "  # noqa: E501
                "Must be written owner/name."
            )
        return value

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEAuditEntryInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["request"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEAuditEntryInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("run_id", mode="before")
    def validate_run_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped run identifier, or the default for ``None``.

        Raises:
            SEAuditEntryInvalidRunId: When it is not a text of ``RUN_ID_MAX`` characters at most, with no white space.
        """
        text = RecordId.text_of(value)
        if value is None:
            return cls.model_fields["run_id"].get_default(call_default_factory=True)
        if (
            not isinstance(text, str)
            or not cls.TOKEN_PATTERN.fullmatch(text.strip())
            or len(text.strip()) > cls.RUN_ID_MAX
        ):
            raise SEAuditEntryInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                f"Must be a text of {cls.RUN_ID_MAX} characters at most, with no white space."
            )
        return text.strip()

    @field_validator("subject", mode="before")
    def validate_subject(cls, value: JsonValue) -> JsonValue:
        """Validate ``subject``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped subject, or the default for ``None``.

        Raises:
            SEAuditEntryInvalidSubject: When it is not a text of ``SUBJECT_MAX`` characters at most, or has white space.
        """
        if value is None:
            return cls.model_fields["subject"].get_default(call_default_factory=True)
        if (
            not isinstance(value, str)
            or not cls.TOKEN_PATTERN.fullmatch(value.strip())
            or len(value.strip()) > cls.SUBJECT_MAX
        ):
            raise SEAuditEntryInvalidSubject(
                f"Invalid subject: {value!r}. "  # noqa: E501
                f"Must be a text of {cls.SUBJECT_MAX} characters at most, with no white space."
            )
        return value.strip()

    @field_validator("actor", mode="before")
    def validate_actor(cls, value: JsonValue) -> JsonValue:
        """Validate ``actor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The role, or the default for ``None``.

        Raises:
            SEAuditEntryInvalidActor: When it is not one of the roles.
        """
        if value is None:
            return cls.model_fields["actor"].get_default(call_default_factory=True)
        if isinstance(value, ActorRole):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ActorRole}:
            raise SEAuditEntryInvalidActor(
                f"Invalid actor: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in ActorRole]}."
            )
        return value

    @model_validator(mode="after")
    def validate_kind_fields(self) -> AuditEntry:
        """Validate the fields the kind requires.

        Returns:
            AuditEntry: The entry itself.

        Raises:
            SEAuditEntryInvalidRunId: When a run, read or write entry has no run.
            SEAuditEntryInvalidSubject: When a read, write or rights entry has no subject.
            SEAuditEntryInvalidRepository: When a rights entry has no repository.
            SEAuditEntryInvalidActor: When a rights entry has no actor.
        """
        if self.kind in self.RUN_KINDS and self.run_id is None:
            raise SEAuditEntryInvalidRunId(
                "Invalid run_id: None. "  # noqa: E501
                f"Must be given for a {self.kind.value!r} entry."
            )
        if self.kind in self.SUBJECT_KINDS and self.subject is None:
            raise SEAuditEntryInvalidSubject(
                "Invalid subject: None. "  # noqa: E501
                f"Must be given for a {self.kind.value!r} entry."
            )
        if self.kind in self.RIGHT_KINDS and self.repository is None:
            raise SEAuditEntryInvalidRepository(
                "Invalid repository: None. "  # noqa: E501
                f"Must be given for a {self.kind.value!r} entry."
            )
        if self.kind in self.RIGHT_KINDS and self.actor is None:
            raise SEAuditEntryInvalidActor(
                "Invalid actor: None. "  # noqa: E501
                f"Must be given for a {self.kind.value!r} entry."
            )
        return self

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
