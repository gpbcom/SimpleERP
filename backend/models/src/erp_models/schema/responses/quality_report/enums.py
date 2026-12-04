from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class KpiName(StrEnum):
    """The key figures that measure the quality of the agents' work (UC-F25-19, BR-F25-16).

    Attributes:
        APPROVAL_RATE (str): The share of requests approved the first time.
        TIME_TO_TRIAGE (str): The time from the request to the user ticket.
        TIME_TO_SHIP (str): The time from the request to the release.
        REPAIR_CYCLES (str): The revision runs per ticket.
        FIRST_PASS_VERIFICATION (str): The share of first candidates that passed verification.
        SPEC_CHECK_PASS_RATE (str): The share of spec checks that passed.
        REWORK (str): The share of candidate commits rejected.
    """

    APPROVAL_RATE = "approval_rate"
    TIME_TO_TRIAGE = "time_to_triage"
    TIME_TO_SHIP = "time_to_ship"
    REPAIR_CYCLES = "repair_cycles"
    FIRST_PASS_VERIFICATION = "first_pass_verification"
    SPEC_CHECK_PASS_RATE = "spec_check_pass_rate"
    REWORK = "rework"
