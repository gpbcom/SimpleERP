from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class NoticeChannel(StrEnum):
    """Where a notice reaches the person.

    Attributes:
        APP (str): In the application.
        EMAIL (str): By e-mail.
    """

    APP = "app"
    EMAIL = "email"


@unique
class NoticeKind(StrEnum):
    """What a notice tells.

    Attributes:
        FACTORY_OFFER (str): The offer to build it in the feature factory.
        SHIPPED (str): The request is shipped.
        STATUS_CHANGED (str): The status of the request changed.
        STUDIED_AGAIN (str): The request is studied again.
    """

    FACTORY_OFFER = "factory-offer"
    SHIPPED = "shipped"
    STATUS_CHANGED = "status-changed"
    STUDIED_AGAIN = "studied-again"
