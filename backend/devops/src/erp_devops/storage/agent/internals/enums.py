from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class AgentRecord(StrEnum):
    """The kinds of record the agent repository gives besides its main one.

    Attributes:
        COST: The cost of each run of some requests.
        COST_TOTAL: The total cost of one request.
        QUALITY_TOTALS: The quality totals of a period.
        REQUEST_COUNT: The number of requests that have a run.
        REQUEST_NUMBER: The request numbers, latest first.
        RIGHT: The rights of the agents.
    """

    COST = "cost"
    COST_TOTAL = "cost-total"
    QUALITY_TOTALS = "quality-totals"
    REQUEST_COUNT = "request-count"
    REQUEST_NUMBER = "request-number"
    RIGHT = "right"
