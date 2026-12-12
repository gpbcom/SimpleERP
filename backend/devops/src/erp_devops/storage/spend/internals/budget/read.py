from __future__ import annotations

# Standard library imports
from decimal import Decimal

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.records.spend.budget.enums import BudgetNoticeKind


class BudgetReadOptions(RepositoryOptions, total=False):
    """The options of ``BudgetRepository.read``.

    Attributes:
        record (BudgetRecord): The kind of record to read, the budget in force when absent.
        request (int): The request number of the notice.
        kind (BudgetNoticeKind): The kind of the notice.
        threshold_pct (int): The threshold of the notice, in percent.
        amount_eur (Decimal): The budget amount of the notice, in euros.
    """

    record: BudgetRecord
    request: int
    kind: BudgetNoticeKind
    threshold_pct: int
    amount_eur: Decimal
