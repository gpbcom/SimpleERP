from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class RequestRecord(StrEnum):
    """The kind of record the request repository reads or lists.

    Attributes:
        COUNTS: The counts of a listing.
        FEATURE_FILING: The filings of feature requests.
        REPORTED: The record a company reported.
        REPORTER: The reporters of a request.
        TICKET_FILING: The filings of tickets.
        WAITING: The oldest request waiting.
    """

    COUNTS = "counts"
    FEATURE_FILING = "feature-filing"
    REPORTED = "reported"
    REPORTER = "reporter"
    TICKET_FILING = "ticket-filing"
    WAITING = "waiting"


@unique
class RequestStatusRecord(StrEnum):
    """The kind of record the request status repository handles.

    Attributes:
        COMMENT: A comment.
        COMPANY_COUNTS: The counts of a company.
        COMPANY_ITEM: One item of a company.
        DECLINED: A declined request.
        DECLINED_COUNT: The count of declined requests.
        NOTICE: A notice.
        NOTICE_COUNT: The count of notices.
        OFFER_CHOICE: A choice of an offer.
        OFFER_NOTICE: The notice of an offer.
        PLANNED: A planned request.
        RATING: A rating.
        WEBHOOK: A webhook.
    """

    COMMENT = "comment"
    COMPANY_COUNTS = "company-counts"
    COMPANY_ITEM = "company-item"
    DECLINED = "declined"
    DECLINED_COUNT = "declined-count"
    NOTICE = "notice"
    NOTICE_COUNT = "notice-count"
    OFFER_CHOICE = "offer-choice"
    OFFER_NOTICE = "offer-notice"
    PLANNED = "planned"
    RATING = "rating"
    WEBHOOK = "webhook"


@unique
class RequestVoteRecord(StrEnum):
    """The kind of record the request vote repository handles.

    Attributes:
        COUNT: The count of votes.
        DATED_COUNT: The count of votes by date.
        LINE: One vote line.
        LINE_COUNTS: The counts of vote lines.
        TALLY: The tally of votes.
    """

    COUNT = "count"
    DATED_COUNT = "dated-count"
    LINE = "line"
    LINE_COUNTS = "line-counts"
    TALLY = "tally"
