from __future__ import annotations

# Standard library imports
from datetime import datetime

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_models.paging.listing_query import ListingQuery


class RequestVoteReadOptions(RepositoryOptions, total=False):
    """The options of ``RequestVoteRepository.read``.

    Attributes:
        record (RequestVoteRecord): The kind of record to read, where no key means the vote of a key.
        request (int): The request number, for the count of its votes.
        listing (ListingQuery): The company, the view and the filters, for the counts of its lines.
        since (datetime): The first instant counted, for the count between two dates.
        until (datetime): The first instant not counted, for the count between two dates.
    """

    record: RequestVoteRecord
    request: int
    listing: ListingQuery
    since: datetime
    until: datetime
