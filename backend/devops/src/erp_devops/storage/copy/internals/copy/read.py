from __future__ import annotations

# Standard library imports
from typing import Optional

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool


class CopyReadOptions(RepositoryOptions, total=False):
    """The options of ``CopyRepository.read``.

    Attributes:
        record (CopyRecord): The kind of record to read, the whole copy of the key when absent.
        run_id (RecordId): The run, for the ``PART`` and ``READ`` records.
        tool (CopyTool): The tool that reads, for the ``PART`` record.
        page (Optional[str]): The record type that ``COPY_BROWSE`` reads, if any, for the ``PART`` record.
    """

    record: CopyRecord
    run_id: RecordId
    tool: CopyTool
    page: Optional[str]
