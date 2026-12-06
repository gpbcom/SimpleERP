from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime, timedelta
from typing import Dict, Type, Union

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.request.triage_target.triage_target import TriageTarget
from erp_models.records.request.triage.enums import Severity, TriageStage, TriageState
from erp_models.records.request.triage.exceptions import (
    SEInvalidTriageException,
    SETriageAcknowledgeAfterResolve,
    SETriageAmbiguousResolution,
    SETriageInvalidAcknowledgeBy,
    SETriageInvalidPriority,
    SETriageInvalidResolveAtNextRelease,
    SETriageInvalidResolveBy,
    SETriageInvalidSeverity,
    SETriageInvalidStage,
    SETriageInvalidState,
    SETriageInvalidTarget,
    SETriageInvalidTicket,
    SETriageInvalidTimeLeft,
)
from erp_models.records.request.triage.time_left import TriageTimeLeft
from erp_models.records.request.triage.triage import Triage


class TestTriage:
    ACKNOWLEDGE_BY = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)
    RESOLVE_BY = datetime(2026, 11, 14, 9, 0, tzinfo=UTC)

    def a_triage(self, **overrides: Union[JsonValue, datetime]) -> Triage:
        values: Dict[str, Union[JsonValue, datetime]] = {"ticket": 313, "priority": 1}
        values.update(overrides)
        return Triage(**values)

    def a_dated_triage(self) -> Triage:
        return Triage(
            ticket=313,
            severity=Severity.CRITICAL,
            priority=1,
            acknowledge_by=self.ACKNOWLEDGE_BY,
            resolve_by=self.RESOLVE_BY,
            resolve_at_next_release=False,
            target=TriageTarget(acknowledge_within_h=4, resolve_within_h=48, resolve_at_next_release=False),
            time_left=TriageTimeLeft(acknowledge_left_s=3600, resolve_left_s=7200),
        )

    def test_defaults(self) -> None:
        triage = self.a_triage()
        assert triage.severity == Severity.NORMAL
        assert triage.acknowledge_by is None
        assert triage.resolve_by is None
        assert triage.resolve_at_next_release is True
        assert triage.stage == TriageStage.TRIAGED
        assert triage.state == TriageState.ON_TIME
        assert triage.target is None
        assert triage.time_left == TriageTimeLeft()

    def test_full_valid_construction(self) -> None:
        triage = Triage(
            ticket=313,
            severity="critical",
            priority=1,
            acknowledge_by="2026-11-12T13:00:00+00:00",
            resolve_by="2026-11-14T09:00:00Z",
            resolve_at_next_release=False,
            stage="acknowledged",
            state="late",
            target={"acknowledge_within_h": 4, "resolve_within_h": 48, "resolve_at_next_release": False},
            time_left={"acknowledge_left_s": 60, "resolve_left_s": -5},
        )
        assert triage.ticket == 313
        assert triage.severity == Severity.CRITICAL
        assert triage.priority == 1
        assert triage.acknowledge_by == self.ACKNOWLEDGE_BY
        assert triage.resolve_by == self.RESOLVE_BY
        assert triage.resolve_at_next_release is False
        assert triage.stage == TriageStage.ACKNOWLEDGED
        assert triage.state == TriageState.LATE
        assert triage.target == TriageTarget(acknowledge_within_h=4, resolve_within_h=48, resolve_at_next_release=False)
        assert triage.time_left == TriageTimeLeft(acknowledge_left_s=60, resolve_left_s=-5)

    @pytest.mark.parametrize(
        "name",
        [
            "severity",
            "acknowledge_by",
            "resolve_by",
            "resolve_at_next_release",
            "stage",
            "state",
            "target",
            "time_left",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        default = self.a_triage()
        assert getattr(self.a_triage(**{name: None}), name) == getattr(default, name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("ticket", None, SETriageInvalidTicket),
            ("ticket", 0, SETriageInvalidTicket),
            ("ticket", -3, SETriageInvalidTicket),
            ("ticket", True, SETriageInvalidTicket),
            ("ticket", "313", SETriageInvalidTicket),
            ("ticket", 3.5, SETriageInvalidTicket),
            ("severity", "urgent", SETriageInvalidSeverity),
            ("severity", 3, SETriageInvalidSeverity),
            ("severity", "", SETriageInvalidSeverity),
            ("priority", None, SETriageInvalidPriority),
            ("priority", 0, SETriageInvalidPriority),
            ("priority", -1, SETriageInvalidPriority),
            ("priority", True, SETriageInvalidPriority),
            ("priority", "1", SETriageInvalidPriority),
            ("acknowledge_by", "tomorrow", SETriageInvalidAcknowledgeBy),
            ("acknowledge_by", 5, SETriageInvalidAcknowledgeBy),
            ("acknowledge_by", "", SETriageInvalidAcknowledgeBy),
            ("acknowledge_by", "2026-11-12T13:00:00", SETriageInvalidAcknowledgeBy),
            ("acknowledge_by", datetime(2026, 11, 12, 13, 0), SETriageInvalidAcknowledgeBy),
            ("resolve_by", "tomorrow", SETriageInvalidResolveBy),
            ("resolve_by", 5, SETriageInvalidResolveBy),
            ("resolve_by", "", SETriageInvalidResolveBy),
            ("resolve_by", "2026-11-14T09:00:00", SETriageInvalidResolveBy),
            ("resolve_by", datetime(2026, 11, 14, 9, 0), SETriageInvalidResolveBy),
            ("resolve_at_next_release", "yes", SETriageInvalidResolveAtNextRelease),
            ("resolve_at_next_release", 1, SETriageInvalidResolveAtNextRelease),
            ("stage", "done", SETriageInvalidStage),
            ("stage", 1, SETriageInvalidStage),
            ("state", "early", SETriageInvalidState),
            ("state", 1, SETriageInvalidState),
            ("target", "soon", SETriageInvalidTarget),
            ("target", 5, SETriageInvalidTarget),
            ("target", True, SETriageInvalidTarget),
            ("target", ["a"], SETriageInvalidTarget),
            ("time_left", "soon", SETriageInvalidTimeLeft),
            ("time_left", 5, SETriageInvalidTimeLeft),
            ("time_left", True, SETriageInvalidTimeLeft),
            ("time_left", ["a"], SETriageInvalidTimeLeft),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            self.a_triage(**{name: value})
        assert isinstance(raised.value, SEInvalidTriageException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            Triage.model_validate({"ticket": 313, "priority": 1, "unknown": 1})

    def test_round_trip(self) -> None:
        triage = self.a_dated_triage()
        assert Triage.model_validate(triage.model_dump()) == triage
        assert Triage.model_validate_json(triage.model_dump_json()) == triage

    def test_a_triage_cannot_be_changed(self) -> None:
        triage = self.a_triage()
        with pytest.raises(ValidationError):
            triage.priority = 2

    def test_the_bounds_are_one(self) -> None:
        assert Triage.TICKET_MIN == 1
        assert Triage.PRIORITY_MIN == 1

    def test_the_first_ticket_and_the_first_priority_are_accepted(self) -> None:
        triage = self.a_triage(ticket=1, priority=1)
        assert (triage.ticket, triage.priority) == (1, 1)

    def test_a_target_date_and_the_next_release_together_are_ambiguous(self) -> None:
        with pytest.raises(SETriageAmbiguousResolution):
            self.a_triage(resolve_by=self.RESOLVE_BY, resolve_at_next_release=True)

    def test_neither_a_target_date_nor_the_next_release_is_ambiguous(self) -> None:
        with pytest.raises(SETriageAmbiguousResolution):
            self.a_triage(resolve_at_next_release=False)

    def test_the_ambiguous_resolution_is_a_triage_exception(self) -> None:
        with pytest.raises(SETriageAmbiguousResolution) as raised:
            self.a_triage(resolve_at_next_release=False)
        assert isinstance(raised.value, SEInvalidTriageException)

    def test_a_target_date_alone_is_accepted(self) -> None:
        triage = self.a_triage(resolve_by=self.RESOLVE_BY, resolve_at_next_release=False)
        assert triage.resolve_by == self.RESOLVE_BY

    def test_acknowledging_after_the_resolve_date_is_refused(self) -> None:
        with pytest.raises(SETriageAcknowledgeAfterResolve) as raised:
            self.a_triage(
                acknowledge_by=self.RESOLVE_BY + timedelta(hours=1),
                resolve_by=self.RESOLVE_BY,
                resolve_at_next_release=False,
            )
        assert isinstance(raised.value, SEInvalidTriageException)

    def test_acknowledging_at_the_resolve_date_is_accepted(self) -> None:
        triage = self.a_triage(
            acknowledge_by=self.RESOLVE_BY, resolve_by=self.RESOLVE_BY, resolve_at_next_release=False
        )
        assert triage.acknowledge_by == triage.resolve_by

    def test_an_acknowledge_date_with_the_next_release_is_accepted(self) -> None:
        triage = self.a_triage(acknowledge_by=self.ACKNOWLEDGE_BY)
        assert triage.acknowledge_by == self.ACKNOWLEDGE_BY

    def test_datetimes_in_another_offset_are_kept_aware(self) -> None:
        triage = self.a_triage(acknowledge_by="2026-11-12T14:00:00+01:00")
        assert triage.acknowledge_by == self.ACKNOWLEDGE_BY
        assert triage.acknowledge_by is not None
        assert triage.acknowledge_by.utcoffset() is not None

    def test_the_example_of_the_specification_is_a_valid_triage(self) -> None:
        triage = self.a_dated_triage()
        assert triage.ticket == 313
        assert triage.severity == Severity.CRITICAL
        assert triage.priority == 1
        assert triage.state == TriageState.ON_TIME

    def test_a_target_and_a_time_left_given_as_models_are_kept(self) -> None:
        target = TriageTarget(resolve_within_h=24)
        time_left = TriageTimeLeft(resolve_left_s=10)
        triage = self.a_triage(target=target, time_left=time_left)
        assert triage.target == target
        assert triage.time_left == time_left

    def test_the_target_and_the_time_left_errors_are_triage_exceptions(self) -> None:
        assert issubclass(SETriageInvalidTarget, SEInvalidTriageException)
        assert issubclass(SETriageInvalidTimeLeft, SEInvalidTriageException)
