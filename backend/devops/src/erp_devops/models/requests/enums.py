from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class RequestKind(StrEnum):
    """What a customer reports to the maintainers.

    Attributes:
        BUG (str): Something that does not work as it should.
        FEATURE (str): Something the customer would like the product to do.
    """

    BUG = "bug"
    FEATURE = "feature"


@unique
class RequestState(StrEnum):
    """Where a customer's request stands, in words the customer reads (BR-F25-09).

    Attributes:
        RECEIVED (str): The request has been received.
        STUDIED (str): The request has been looked at.
        PLANNED (str): The request is planned for a coming release.
        SHIPPED (str): The request is delivered in a release.
        DECLINED (str): The request will not be done.
    """

    RECEIVED = "received"
    STUDIED = "studied"
    PLANNED = "planned"
    SHIPPED = "shipped"
    DECLINED = "declined"
