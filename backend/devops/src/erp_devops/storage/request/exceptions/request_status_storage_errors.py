from __future__ import annotations


class SERequestStatusStorageError(Exception):
    """Base class for every error raised while storing a request status or one of its records."""


class SERequestStatusTicketMissingError(SERequestStatusStorageError):
    """Raised when a request status is stored for a ticket that does not exist."""


class SERequestOfferChoiceAlreadyStoredError(SERequestStatusStorageError):
    """Raised when an offer choice is stored again for a request that already has one."""
