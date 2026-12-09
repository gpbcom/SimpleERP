from __future__ import annotations


class SEInvalidRequestStatusConfigException(Exception):
    """Exception raised when an invalid RequestStatusConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusConfigInvalidNoticeCatalogPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``notice_catalog_path`` is provided."""


class SERequestStatusConfigInvalidNoticesPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``notices_path`` is provided."""


class SERequestStatusConfigInvalidStatusesPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``statuses_path`` is provided."""


class SERequestStatusConfigInvalidStudiedLabel(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``studied_label`` is provided."""


class SERequestStatusConfigInvalidVoteThreshold(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``vote_threshold`` is provided."""


class SERequestStatusConfigInvalidVotesPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``votes_path`` is provided."""


class SERequestStatusConfigInvalidWebhooksPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``webhooks_path`` is provided."""


class SERequestStatusConfigInvalidCommentsPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``comments_path`` is provided."""


class SERequestStatusConfigInvalidOfferChoicesPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``offer_choices_path`` is provided."""


class SERequestStatusConfigInvalidRatingsPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``ratings_path`` is provided."""
