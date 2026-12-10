from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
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
    SEInvalidAuditEntryException,
)


class TestAuditEntry:
    ENTRY_ID = "0123456789abcdef0123456789abcdef"

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {
            "entry_id": self.ENTRY_ID,
            "at": "2026-12-01T10:00:00+00:00",
            "kind": "read",
            "run_id": "run-1",
            "subject": "issue/5",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "entry_id": self.ENTRY_ID,
            "at": "2026-12-01T10:00:00+00:00",
            "kind": "right-changed",
            "decision": "refused",
            "repository": "gpbcom/SimpleERP",
            "request": 12,
            "run_id": "run-1",
            "subject": "agent/triage",
            "actor": "maintainer",
        }

    def test_an_audit_entry_is_a_pydantic_model(self) -> None:
        assert issubclass(AuditEntry, BaseModel)

    def test_defaults(self) -> None:
        built = AuditEntry.model_validate(self.minimal_fields())
        assert built.entry_id == RecordId(value=self.ENTRY_ID)
        assert built.at == datetime(2026, 12, 1, 10, tzinfo=UTC)
        assert built.kind is AuditKind.READ
        assert built.decision is AuditDecision.ALLOWED
        assert (built.repository, built.request, built.actor) == (None, None, None)

    def test_full_valid_construction(self) -> None:
        built = AuditEntry.model_validate(self.valid_fields())
        assert built.kind is AuditKind.RIGHT_CHANGED
        assert built.decision is AuditDecision.REFUSED
        assert built.repository == "gpbcom/SimpleERP"
        assert built.request == 12
        assert built.run_id == RecordId(value="run-1")
        assert built.subject == "agent/triage"
        assert built.actor is ActorRole.MAINTAINER

    def test_the_entry_is_frozen(self) -> None:
        built = AuditEntry.model_validate(self.minimal_fields())
        with pytest.raises(ValidationError):
            built.subject = "other"

    @pytest.mark.parametrize(
        ("name", "default"),
        [("decision", AuditDecision.ALLOWED), ("repository", None), ("request", None), ("actor", None)],
    )
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.minimal_fields()
        values[name] = None
        assert getattr(AuditEntry.model_validate(values), name) == default

    @pytest.mark.parametrize("subject", ["x", "a" * 512])
    def test_a_subject_within_its_bound_is_accepted(self, subject: str) -> None:
        values = self.minimal_fields()
        values["subject"] = subject
        assert AuditEntry.model_validate(values).subject == subject

    def test_a_run_id_and_a_subject_are_stripped(self) -> None:
        values = self.minimal_fields()
        values["run_id"] = "  run-1 "
        values["subject"] = " issue/5\n"
        built = AuditEntry.model_validate(values)
        assert (built.run_id, built.subject) == (RecordId(value="run-1"), "issue/5")

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("entry_id", "", SEAuditEntryInvalidEntryId),
            ("entry_id", "0123", SEAuditEntryInvalidEntryId),
            ("entry_id", "0123456789ABCDEF0123456789ABCDEF", SEAuditEntryInvalidEntryId),
            ("entry_id", "0123456789abcdef0123456789abcdeg", SEAuditEntryInvalidEntryId),
            ("entry_id", "0123456789abcdef0123456789abcdef0", SEAuditEntryInvalidEntryId),
            ("entry_id", None, SEAuditEntryInvalidEntryId),
            ("entry_id", 5, SEAuditEntryInvalidEntryId),
            ("at", "yesterday", SEAuditEntryInvalidAt),
            ("at", "2026-12-01T10:00:00", SEAuditEntryInvalidAt),
            ("at", None, SEAuditEntryInvalidAt),
            ("at", 5, SEAuditEntryInvalidAt),
            ("kind", "delete", SEAuditEntryInvalidKind),
            ("kind", None, SEAuditEntryInvalidKind),
            ("kind", 3, SEAuditEntryInvalidKind),
            ("decision", "denied", SEAuditEntryInvalidDecision),
            ("decision", 3, SEAuditEntryInvalidDecision),
            ("repository", "", SEAuditEntryInvalidRepository),
            ("repository", "SimpleERP", SEAuditEntryInvalidRepository),
            ("repository", "a/b/c", SEAuditEntryInvalidRepository),
            ("repository", "a b/c", SEAuditEntryInvalidRepository),
            ("repository", 5, SEAuditEntryInvalidRepository),
            ("request", 0, SEAuditEntryInvalidRequest),
            ("request", -1, SEAuditEntryInvalidRequest),
            ("request", True, SEAuditEntryInvalidRequest),
            ("request", "5", SEAuditEntryInvalidRequest),
            ("run_id", "", SEAuditEntryInvalidRunId),
            ("run_id", "   ", SEAuditEntryInvalidRunId),
            ("run_id", "run 1", SEAuditEntryInvalidRunId),
            ("run_id", "r" * 129, SEAuditEntryInvalidRunId),
            ("run_id", 5, SEAuditEntryInvalidRunId),
            ("subject", "", SEAuditEntryInvalidSubject),
            ("subject", "two words", SEAuditEntryInvalidSubject),
            ("subject", "s" * 513, SEAuditEntryInvalidSubject),
            ("subject", 5, SEAuditEntryInvalidSubject),
            ("actor", "owner", SEAuditEntryInvalidActor),
            ("actor", 5, SEAuditEntryInvalidActor),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            AuditEntry.model_validate(values)

    @pytest.mark.parametrize("kind", ["run-recorded", "read", "write"])
    def test_a_run_kind_without_a_run_id_is_refused(self, kind: str) -> None:
        values = self.valid_fields()
        values["kind"] = kind
        del values["run_id"]
        with pytest.raises(SEAuditEntryInvalidRunId):
            AuditEntry.model_validate(values)

    @pytest.mark.parametrize("kind", ["read", "write", "right-changed", "right-refused"])
    def test_a_kind_that_names_a_subject_without_one_is_refused(self, kind: str) -> None:
        values = self.valid_fields()
        values["kind"] = kind
        del values["subject"]
        with pytest.raises(SEAuditEntryInvalidSubject):
            AuditEntry.model_validate(values)

    @pytest.mark.parametrize("kind", ["right-changed", "right-refused"])
    def test_a_rights_kind_without_a_repository_is_refused(self, kind: str) -> None:
        values = self.valid_fields()
        values["kind"] = kind
        del values["repository"]
        with pytest.raises(SEAuditEntryInvalidRepository):
            AuditEntry.model_validate(values)

    @pytest.mark.parametrize("kind", ["right-changed", "right-refused"])
    def test_a_rights_kind_without_an_actor_is_refused(self, kind: str) -> None:
        values = self.valid_fields()
        values["kind"] = kind
        del values["actor"]
        with pytest.raises(SEAuditEntryInvalidActor):
            AuditEntry.model_validate(values)

    def test_a_run_recorded_entry_needs_only_a_run_id(self) -> None:
        built = AuditEntry.model_validate(
            {"entry_id": self.ENTRY_ID, "at": "2026-12-01T10:00:00+00:00", "kind": "run-recorded", "run_id": "run-1"}
        )
        assert built.kind is AuditKind.RUN_RECORDED
        assert built.subject is None

    @pytest.mark.parametrize("field", ["entry_id", "at", "kind"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        values = self.valid_fields()
        del values[field]
        with pytest.raises((ValidationError, SEInvalidAuditEntryException)):
            AuditEntry.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            SEAuditEntryInvalidEntryId,
            SEAuditEntryInvalidAt,
            SEAuditEntryInvalidKind,
            SEAuditEntryInvalidDecision,
            SEAuditEntryInvalidRepository,
            SEAuditEntryInvalidRequest,
            SEAuditEntryInvalidRunId,
            SEAuditEntryInvalidSubject,
            SEAuditEntryInvalidActor,
        ],
    )
    def test_every_field_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidAuditEntryException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            AuditEntry.model_validate(values)

    def test_round_trip(self) -> None:
        built = AuditEntry.model_validate(self.valid_fields())
        assert AuditEntry.model_validate(built.model_dump()) == built
        assert AuditEntry.model_validate(built.model_dump(mode="json")) == built
        assert AuditEntry.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("entry_id", RecordId),
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = AuditEntry.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("entry_id", RecordId),
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = AuditEntry.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert AuditEntry.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("entry_id", RecordId, SEAuditEntryInvalidEntryId),
            ("run_id", RecordId, SEAuditEntryInvalidRunId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            AuditEntry.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = AuditEntry.model_validate({**self.valid_fields(), field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"entry_id": "0123456789abcdef0123456789abcdef", "run_id": "run-7"}
