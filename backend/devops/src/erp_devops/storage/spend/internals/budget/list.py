from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.spend.internals.enums import BudgetRecord


class BudgetListOptions(RepositoryOptions, total=False):
    """The options of ``BudgetRepository.list``.

    Attributes:
        record (BudgetRecord): The kind of record to list, the versions of a budget when absent.
        offset (int): The number of notices to skip.
        limit (int): The size of the page of notices.
        request (int): The request number of the notices.
    """

    record: BudgetRecord
    offset: int
    limit: int
    request: int
