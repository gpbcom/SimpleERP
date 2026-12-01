from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.api.dependencies import get_agent_rights_service, get_logger
from erp_devops.models.rights.agent_right import AgentRight
from erp_devops.models.rights.exceptions import SEInvalidRightChangeException
from erp_devops.models.rights.right_change import RightChange
from erp_devops.service.agent_rights.agent_rights_service import AgentRightsService
from erp_devops.service.agent_rights.exceptions import SEAgentRightForbiddenError

router = APIRouter(prefix="/v1/agent-rights", tags=["agent-rights"])


@router.post("", response_model=AgentRight)
async def change_right(
    body: Annotated[Dict[str, JsonValue], Body()],
    service: Annotated[AgentRightsService, Depends(get_agent_rights_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> AgentRight:
    """Answer ``POST /v1/agent-rights``: grant or revoke one permission of the agents (UC-F25-17).

    \f

    Args:
        body (Dict[str, JsonValue]): The change asked.
        service (AgentRightsService): Saves the change and audits it.
        logger (Logger): Logger instance.

    Returns:
        AgentRight: The right saved.

    Raises:
        HTTPException: 422 for an invalid body, 403 for a grant that BR-F25-05 forbids.

    Notes:
        - No business rule is here: the service refuses and audits a forbidden grant (BR-F25-05).
        - The body is validated in the endpoint, so that the SE exceptions of the model, which Pydantic lets through,
          are answered with 422 like a ``ValidationError``.
    """
    try:
        change = RightChange.model_validate(body)
    except (ValidationError, SEInvalidRightChangeException) as error:
        logger.warning("Refused an invalid rights request: %s.", type(error).__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=type(error).__name__) from error
    try:
        return await service.create(change)
    except SEAgentRightForbiddenError as error:
        logger.warning("Refused a forbidden grant on %s.", change.repository)
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail=type(error).__name__) from error


@router.get("", response_model=List[AgentRight])
async def list_rights(
    repository: Annotated[str, Query()],
    service: Annotated[AgentRightsService, Depends(get_agent_rights_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[AgentRight]:
    """Answer ``GET /v1/agent-rights``: list the rights in force on one repository (UC-F25-17).

    \f

    Args:
        repository (str): The repository, as ``owner/name``.
        service (AgentRightsService): Reads the rights.
        logger (Logger): Logger instance.

    Returns:
        List[AgentRight]: The last saved right of each permission.

    Raises:
        HTTPException: 422 when the repository is not written ``owner/name``.
    """
    if not RightChange.REPOSITORY_PATTERN.fullmatch(repository):
        logger.warning("Refused an invalid rights request: %s.", ValueError.__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ValueError.__name__)
    return await service.list(repository)
