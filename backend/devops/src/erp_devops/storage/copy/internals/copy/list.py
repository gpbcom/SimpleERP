from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId


class CopyListOptions(RepositoryOptions, total=False):
    """The options of ``CopyRepository.list``.

    Attributes:
        record (CopyRecord): The kind of record to list.
        run_id (RecordId): The run whose records are listed.
    """

    record: CopyRecord
    run_id: RecordId
