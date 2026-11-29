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
