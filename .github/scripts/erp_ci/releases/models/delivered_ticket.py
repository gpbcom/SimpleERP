from __future__ import annotations

# Standard library imports
from typing import List, NamedTuple


class DeliveredTicket(NamedTuple):
    """A roadmap ticket whose ``EXPLAIN.md`` arrived with the release.

    Attributes:
        ticket (str): The ID of the ticket, ``T1.07``.
        title (str): The title of its ``TICKET.md``.
        features (List[str]): The features, use cases, business rules and requirements its ``TICKET.md`` links.
    """

    ticket: str
    title: str
    features: List[str]
