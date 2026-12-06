from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.schema.requests.agent.right_change.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.right_change.exceptions import (
    SEInvalidRightChangeException,
    SERightChangeInvalidAction,
    SERightChangeInvalidActor,
    SERightChangeInvalidPermission,
    SERightChangeInvalidRepository,
)
from erp_models.schema.requests.agent.right_change.right_change import RightChange


class TestRightChange:
    def a_change(self, **overrides: JsonValue) -> RightChange:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "action": "grant",
            "actor": "maintainer",
        }
        values.update(overrides)
        return RightChange(**values)

    def test_defaults(self) -> None:
        with pytest.raises(SEInvalidRightChangeException):
            RightChange()

    def test_full_valid_construction(self) -> None:
        change = self.a_change(permission="pull_requests", action="revoke", actor="hosting-engineer")
        assert change.repository == "gpbcom/SimpleERP"
        assert change.permission == AgentPermission.PULL_REQUESTS
        assert change.action == RightAction.REVOKE
        assert change.actor == ActorRole.HOSTING_ENGINEER

    @pytest.mark.parametrize("name", ["repository", "permission", "action", "actor"])
    def test_none_is_refused_because_every_field_is_required(self, name: str) -> None:
        with pytest.raises(SEInvalidRightChangeException):
            self.a_change(**{name: None})

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("repository", "SimpleERP", SERightChangeInvalidRepository),
            ("repository", "a/b/c", SERightChangeInvalidRepository),
            ("repository", "a b/c", SERightChangeInvalidRepository),
            ("repository", "/c", SERightChangeInvalidRepository),
            ("repository", "a/", SERightChangeInvalidRepository),
            ("repository", "", SERightChangeInvalidRepository),
            ("repository", 5, SERightChangeInvalidRepository),
            ("permission", "write", SERightChangeInvalidPermission),
            ("permission", "", SERightChangeInvalidPermission),
            ("permission", 1, SERightChangeInvalidPermission),
            ("action", "remove", SERightChangeInvalidAction),
            ("action", "", SERightChangeInvalidAction),
            ("action", True, SERightChangeInvalidAction),
            ("actor", "agent", SERightChangeInvalidActor),
            ("actor", "admin", SERightChangeInvalidActor),
            ("actor", "", SERightChangeInvalidActor),
            ("actor", 1, SERightChangeInvalidActor),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            self.a_change(**{name: value})
        assert isinstance(raised.value, SEInvalidRightChangeException)

    @pytest.mark.parametrize("name", ["repository", "permission", "action", "actor"])
    def test_a_missing_field_is_refused(self, name: str) -> None:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "action": "grant",
            "actor": "maintainer",
        }
        del values[name]
        with pytest.raises(SEInvalidRightChangeException):
            RightChange(**values)

    @pytest.mark.parametrize("permission", ["merge", "deploy", "set-ready", "remove-approval-label"])
    def test_a_forbidden_permission_can_be_asked_for_at_model_level(self, permission: str) -> None:
        assert self.a_change(permission=permission).permission == AgentPermission(permission)

    @pytest.mark.parametrize("repository", ["a/b", "gpbcom/Simple-ERP_1.x", "A.b/c_d-e"])
    def test_a_well_formed_repository_is_accepted(self, repository: str) -> None:
        assert self.a_change(repository=repository).repository == repository

    @pytest.mark.parametrize(
        "error",
        [
            SERightChangeInvalidRepository,
            SERightChangeInvalidPermission,
            SERightChangeInvalidAction,
            SERightChangeInvalidActor,
        ],
    )
    def test_each_field_exception_is_a_right_change_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRightChangeException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RightChange.model_validate(
                {
                    "repository": "a/b",
                    "permission": "issues",
                    "action": "grant",
                    "actor": "maintainer",
                    "unknown": 1,
                }
            )

    def test_round_trip(self) -> None:
        change = self.a_change(action="revoke")
        assert RightChange.model_validate(change.model_dump()) == change
        assert RightChange.model_validate_json(change.model_dump_json()) == change

    def test_a_right_change_cannot_be_changed(self) -> None:
        change = self.a_change()
        with pytest.raises(ValidationError):
            change.action = RightAction.REVOKE
