from __future__ import annotations

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_models.schema.requests.platform.audit.query import AuditQuery


class AuditReadOptions(RepositoryOptions, total=False):
    """The options of the read operation of the audit repository.

    Attributes:
        record (AuditRecord): The kind of record to read, where no key means the entry of the key.
        query (AuditQuery): The filters of the record to read.
    """

    record: AuditRecord
    query: AuditQuery
