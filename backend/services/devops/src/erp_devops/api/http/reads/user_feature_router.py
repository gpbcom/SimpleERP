from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, Optional

# Third-party imports
from fastapi import APIRouter

# First-party imports
from erp_devops.models.reads.list_page import ListPage
from erp_devops.service.reads.issue_reader import IssueReader
from erp_devops.service.reads.list_pager import ListPager


class UserFeatureRouter:
    """The read route of the USER features (S-F25-L02, E-F25-02).

    Attributes:
        reader (IssueReader): Reads the USER features.
        logger (Logger): Logger instance.
        router (APIRouter): The router, with ``GET /intake/user-features``.

    Notes:
        The router holds no business rule: the failures are raised by the reader and answered by the problem handler.
    """

    def __init__(self, reader: IssueReader, logger: Optional[Logger] = None) -> None:
        """Initialise the router.

        Args:
            reader (IssueReader): Reads the USER features.
            logger (Optional[Logger]): Logger instance.
        """
        self.reader = reader
        self.logger = logger if logger else getLogger(__name__)
        self.router = APIRouter()
        self.router.add_api_route(
            "/intake/user-features", self.list_user_features, methods=["GET"], response_model=ListPage
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def list_user_features(
        self,
        cursor: Optional[str] = None,
        limit: int = ListPager.LIMIT_MAX,
        view: Optional[str] = None,
        state: Optional[str] = None,
    ) -> ListPage:
        """Answer ``GET /intake/user-features``.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view.
            state (Optional[str]): Keep the features in this state.

        Returns:
            ListPage: One page of USER features, with the total and the facets.
        """
        filters: Dict[str, str] = {} if state is None else {"state": state}
        self.logger.debug("Listing the USER features with %d filters.", len(filters))
        return await self.reader.list_features(cursor, limit, view, filters)
