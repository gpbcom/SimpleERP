from __future__ import annotations

# Standard library imports
from typing import List

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestRecord


class RequestListOptions(RepositoryOptions, total=False):
    """The options of ``RequestRepository.list``.

    Attributes:
        record (RequestRecord): The kind of record to list, where no record means the main record.
        request (int): The number of the ticket whose reporters are listed.
        tickets (List[int]): The numbers of the tickets whose filings are listed.
        features (List[int]): The numbers of the features whose filings are listed.
    """

    record: RequestRecord
    request: int
    tickets: List[int]
    features: List[int]
