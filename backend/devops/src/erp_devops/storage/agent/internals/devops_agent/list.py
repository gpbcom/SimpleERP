from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from typing import List

# First-party imports
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.internals.options import RepositoryOptions


class AgentListOptions(RepositoryOptions, total=False):
    """The options of a list of the agent repository.

    Attributes:
        record (AgentRecord): The kind of record to list, the runs when absent.
        repository (str): The repository, as ``owner/name``.
        offset (int): The number of requests to skip.
        limit (int): The most requests to give.
        requests (List[int]): The request numbers.
        eur_per_usd (Decimal): The euros for one US dollar.
        period_from (datetime): The start of the period, included.
        period_to (datetime): The end of the period, excluded.
    """

    record: AgentRecord
    repository: str
    offset: int
    limit: int
    requests: List[int]
    eur_per_usd: Decimal
    period_from: datetime
    period_to: datetime
