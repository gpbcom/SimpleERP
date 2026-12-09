from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class OfferChoice(StrEnum):
    """The owner's choice on the feature-factory offer (BR-F25-10).

    Attributes:
        ACCEPTED (str): The owner accepts the offer.
        DECLINED (str): The owner declines the offer.
    """

    ACCEPTED = "accepted"
    DECLINED = "declined"
