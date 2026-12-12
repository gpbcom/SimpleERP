from __future__ import annotations

# Standard library imports
from decimal import Decimal

# First-party imports
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class AgentReadOptions(RepositoryOptions, total=False):
    """The options of a read of the agent repository.

    Attributes:
        record (AgentRecord): The kind of record to read, the run when absent.
        repository (str): The repository, as ``owner/name``.
        permission (AgentPermission): The permission of a right.
        request (int): The request number.
        eur_per_usd (Decimal): The euros for one US dollar.
    """

    record: AgentRecord
    repository: str
    permission: AgentPermission
    request: int
    eur_per_usd: Decimal
