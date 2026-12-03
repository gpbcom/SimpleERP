from __future__ import annotations

import pytest

from erp_context.service.policies.policy import Policy
from erp_models.context.enums import PolicyEffect
from erp_models.context.record_refs.record_ref import RecordRef
from erp_models.context.user_contexts.user_context import UserContext
from tests.service.allow_action_policies.allow_action_policy import AllowActionPolicy


class TestPolicy:
    def test_a_policy_without_vote_cannot_be_instantiated(self) -> None:
        no_vote = type("NoVote", (Policy,), {})

        with pytest.raises(TypeError):
            no_vote()

    def test_a_policy_with_vote_can_be_instantiated(self, user: UserContext, record: RecordRef) -> None:
        assert AllowActionPolicy("write").vote(user, "read", record) is PolicyEffect.ABSTAIN

    def test_the_base_class_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            Policy()  # type: ignore[abstract]
