from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class BudgetRecord(StrEnum):
    """The kinds of record, besides the budget itself, that ``BudgetRepository`` reads and lists.

    Attributes:
        NOTICE (str): A budget notice.
        NOTICE_COUNT (str): The number of notices stored.
        REQUEST_NOTICE (str): The notices of one request.
    """

    NOTICE = "notice"
    NOTICE_COUNT = "notice-count"
    REQUEST_NOTICE = "request-notice"
