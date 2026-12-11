from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Query, status

# First-party imports
from erp_devops.api.dependencies import get_logger, get_user_feature_service
from erp_devops.service.github.user.feature import UserFeatureService
from erp_models.paging.list_page import ListPage
from erp_models.schema.requests.github.issue.filter import IssueFilter

router = APIRouter(prefix="/v1/intake/user-features", tags=["user-features"])


@router.get("", status_code=status.HTTP_200_OK, response_model=ListPage)
async def list_user_features(
    request: Annotated[IssueFilter, Query()],
    service: Annotated[UserFeatureService, Depends(get_user_feature_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> ListPage:
    """Answer ``GET /v1/intake/user-features``: one page of the USER features (S-F25-L02, E-F25-02).

    \f

    Args:
        request (IssueFilter): The query parameters, bound as one model: the cursor, the size and the view of the
            page, and the ``state`` filter.
        service (UserFeatureService): Reads the USER features.
        logger (Logger): Logger instance.

    Returns:
        ListPage: One page of USER features, with the total and the facets.

    Raises:
        SEInvalidPageFilterException: When a query parameter is not a text, answered with a 422 problem.
        SEReadInvalidCursorError: When the cursor is not one the service gave, answered with a 422 problem.
        SEReadInvalidLimitError: When the limit is outside 1 to 50, answered with a 422 problem.
        SEReadInvalidViewError: When the list has no such view, answered with a 422 problem.
        SEReadSourceNotAnsweringError: When GitHub does not answer, answered with a 503 problem.
        SEReadSourceRefusedError: When GitHub refuses the read, answered with a 502 problem.

    Notes:
        The endpoint holds no business rule: the service raises the failures,
        and the problem handlers the application
        factory registers answer them.
    """
    logger.info("Start listing the USER features.")
    filters = request.filters
    logger.debug("Listing the USER features with %d filters.", len(filters))
    page = await service.list(request)
    logger.info("Answered a page of USER features with %d filters.", len(filters))
    return page
