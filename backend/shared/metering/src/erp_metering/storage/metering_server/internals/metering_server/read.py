from __future__ import annotations

# First-party imports
from erp_entities.storage.internals.options import RepositoryOptions
from erp_models.schema.metering.paid_call import PaidCall


class MeteringServerReadOptions(RepositoryOptions, total=False):
    """The typed options of ``MeteringServerRepository.read``.

    Attributes:
        paid_call (PaidCall): The call whose budget is checked.
    """

    paid_call: PaidCall
