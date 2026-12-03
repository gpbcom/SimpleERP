from __future__ import annotations

from erp_context.service.policies.policy import Policy
from erp_models.context.enums import PolicyEffect
from erp_models.context.record_refs.record_ref import RecordRef
from erp_models.context.user_contexts.user_context import UserContext


class AllowActionPolicy(Policy):
    """A real policy that allows one action and abstains on every other."""

    def __init__(self, action: str) -> None:
        self.action = action

    def vote(self, user: UserContext, action: str, record: RecordRef) -> PolicyEffect:
        if action == self.action:
            return PolicyEffect.ALLOW
        return PolicyEffect.ABSTAIN
