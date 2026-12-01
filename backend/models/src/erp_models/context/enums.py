from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class PolicyEffect(StrEnum):
    """The effect of one policy on an action.

    Attributes:
        ALLOW: The policy allows the action.
        DENY: The policy denies the action.
        ABSTAIN: The policy has no opinion on the action.
    """

    ALLOW = "allow"
    DENY = "deny"
    ABSTAIN = "abstain"


@unique
class RefusalReason(StrEnum):
    """Why a request was refused.

    Attributes:
        NO_COMPANY: The request names no company.
        NO_USER: The request has no authenticated user.
        NO_POLICY: No policy covers the action.
        POLICY_DENIED: A policy denied the action.
        OTHER_COMPANY: The record belongs to another company.
    """

    NO_COMPANY = "no-company"
    NO_USER = "no-user"
    NO_POLICY = "no-policy"
    POLICY_DENIED = "policy-denied"
    OTHER_COMPANY = "other-company"
