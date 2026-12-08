from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.github_event.enums import GithubEventAction, GithubStateReason
from erp_models.schema.requests.request.github_event.exceptions import (
    SEGithubRequestEventInvalidAction,
    SEGithubRequestEventInvalidLabel,
    SEGithubRequestEventInvalidMilestone,
    SEGithubRequestEventInvalidOccurredAt,
    SEGithubRequestEventInvalidReason,
    SEGithubRequestEventInvalidRelease,
    SEGithubRequestEventInvalidRequest,
    SEGithubRequestEventInvalidStateReason,
    SEGithubRequestEventInvalidTitle,
    SEGithubRequestEventMissingRelease,
    SEGithubRequestEventMissingRequest,
    SEInvalidGithubRequestEventException,
)
from erp_models.schema.requests.request.github_event.github_event import GithubRequestEvent


class TestGithubRequestEvent:
    OCCURRED_AT = datetime(2026, 12, 1, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "action": "closed",
            "request": 12,
            "title": "Add a dark mode",
            "label": "planned",
            "milestone": "3.4.0",
            "state_reason": "not-planned",
            "reason": "Out of scope.",
            "release": "3.4.0",
            "occurred_at": "2026-12-01T09:30:00+00:00",
        }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"action": "opened", "request": 12, "occurred_at": "2026-12-01T09:30:00+00:00"}

    def test_defaults(self) -> None:
        built = GithubRequestEvent.model_validate(self.minimal_fields())
        assert built.action is GithubEventAction.OPENED
        assert built.request == 12
        assert built.title is None
        assert built.label is None
        assert built.milestone is None
        assert built.state_reason is None
        assert built.reason is None
        assert built.release is None
        assert built.occurred_at == self.OCCURRED_AT

    def test_full_valid_construction(self) -> None:
        built = GithubRequestEvent.model_validate(self.valid_fields())
        assert built.action is GithubEventAction.CLOSED
        assert built.request == 12
        assert built.title == "Add a dark mode"
        assert built.label == "planned"
        assert built.milestone == "3.4.0"
        assert built.state_reason is GithubStateReason.NOT_PLANNED
        assert built.reason == "Out of scope."
        assert built.release == "3.4.0"
        assert built.occurred_at == self.OCCURRED_AT

    @pytest.mark.parametrize("name", ["title", "label", "milestone", "state_reason", "reason", "release"])
    def test_none_becomes_the_default(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(GithubRequestEvent.model_validate(fields), name) is None

    def test_none_request_becomes_the_default_for_a_published_release(self) -> None:
        fields = self.valid_fields()
        fields["action"] = "published"
        fields["request"] = None
        assert GithubRequestEvent.model_validate(fields).request is None

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("action", "deleted", SEGithubRequestEventInvalidAction),
            ("action", 5, SEGithubRequestEventInvalidAction),
            ("action", "", SEGithubRequestEventInvalidAction),
            ("request", 0, SEGithubRequestEventInvalidRequest),
            ("request", True, SEGithubRequestEventInvalidRequest),
            ("request", "12", SEGithubRequestEventInvalidRequest),
            ("title", 5, SEGithubRequestEventInvalidTitle),
            ("title", "  ", SEGithubRequestEventInvalidTitle),
            ("label", True, SEGithubRequestEventInvalidLabel),
            ("label", "", SEGithubRequestEventInvalidLabel),
            ("milestone", 3, SEGithubRequestEventInvalidMilestone),
            ("milestone", " ", SEGithubRequestEventInvalidMilestone),
            ("state_reason", "duplicate", SEGithubRequestEventInvalidStateReason),
            ("state_reason", 5, SEGithubRequestEventInvalidStateReason),
            ("reason", 5, SEGithubRequestEventInvalidReason),
            ("reason", "", SEGithubRequestEventInvalidReason),
            ("release", "latest", SEGithubRequestEventInvalidRelease),
            ("release", "3.4", SEGithubRequestEventInvalidRelease),
            ("release", "vv3.4.0", SEGithubRequestEventInvalidRelease),
            ("release", 340, SEGithubRequestEventInvalidRelease),
            ("occurred_at", None, SEGithubRequestEventInvalidOccurredAt),
            ("occurred_at", "2026-12-01T09:30:00", SEGithubRequestEventInvalidOccurredAt),
            ("occurred_at", "yesterday", SEGithubRequestEventInvalidOccurredAt),
            ("occurred_at", datetime(2026, 12, 1, 9, 30), SEGithubRequestEventInvalidOccurredAt),
            ("occurred_at", 5, SEGithubRequestEventInvalidOccurredAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            GithubRequestEvent.model_validate(fields)

    @pytest.mark.parametrize("name", ["action", "occurred_at"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        fields = self.valid_fields()
        del fields[name]
        with pytest.raises(ValidationError):
            GithubRequestEvent.model_validate(fields)

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEGithubRequestEventInvalidAction, SEInvalidGithubRequestEventException)
        assert issubclass(SEInvalidGithubRequestEventException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["sender"] = "octocat"
        with pytest.raises(ValidationError):
            GithubRequestEvent.model_validate(fields)

    @pytest.mark.parametrize("value", ["not_planned", "not-planned", GithubStateReason.NOT_PLANNED.value])
    def test_a_state_reason_written_with_an_underscore_is_read_with_a_hyphen(self, value: str) -> None:
        fields = self.valid_fields()
        fields["state_reason"] = value
        assert GithubRequestEvent.model_validate(fields).state_reason is GithubStateReason.NOT_PLANNED

    @pytest.mark.parametrize(("tag", "expected"), [("v3.4.0", "3.4.0"), ("3.4.0", "3.4.0"), (" v10.0.12 ", "10.0.12")])
    def test_a_release_tag_loses_its_leading_prefix(self, tag: str, expected: str) -> None:
        fields = self.valid_fields()
        fields["release"] = tag
        assert GithubRequestEvent.model_validate(fields).release == expected

    def test_a_published_release_needs_no_request(self) -> None:
        fields: Dict[str, JsonValue] = {
            "action": "published",
            "release": "v3.4.0",
            "occurred_at": "2026-12-01T09:30:00+00:00",
        }
        built = GithubRequestEvent.model_validate(fields)
        assert built.request is None
        assert built.release == "3.4.0"

    @pytest.mark.parametrize("action", ["closed", "labeled", "milestoned", "opened"])
    def test_an_action_other_than_published_without_a_request_is_refused(self, action: str) -> None:
        fields = self.valid_fields()
        fields["action"] = action
        fields["request"] = None
        with pytest.raises(SEGithubRequestEventMissingRequest):
            GithubRequestEvent.model_validate(fields)

    def test_a_published_action_without_a_release_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["action"] = "published"
        fields["release"] = None
        with pytest.raises(SEGithubRequestEventMissingRelease):
            GithubRequestEvent.model_validate(fields)

    def test_the_bounds(self) -> None:
        assert GithubRequestEvent.REQUEST_MIN == 1
        assert GithubRequestEvent.RELEASE_PREFIX == "v"

    def test_the_model_is_frozen(self) -> None:
        built = GithubRequestEvent.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.request = 13

    def test_round_trip(self) -> None:
        built = GithubRequestEvent.model_validate(self.valid_fields())
        assert GithubRequestEvent.model_validate(built.model_dump()) == built
        assert GithubRequestEvent.model_validate_json(built.model_dump_json()) == built
