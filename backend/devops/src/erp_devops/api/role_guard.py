from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Optional, Tuple

# Third-party imports
from fastapi import HTTPException, Request, status


class RoleGuard:
    """Refuse a caller whose role is not one of those a route allows (D452, UC-F25-17).

    Attributes:
        HEADER (ClassVar[str]): The header that names the role of the caller.
        MAINTAINER (ClassVar[str]): The role of the repository maintainer.
        HOSTING_ENGINEER (ClassVar[str]): The role of the hosting engineer.
        OWNER (ClassVar[str]): The role of an owner, who only reads.
        ADMINISTRATOR (ClassVar[str]): The role of a company administrator.
        allowed (Tuple[str, ...]): The roles the route accepts.
        logger (Logger): Logger instance.

    Notes:
        - **A missing or unknown role is refused with 403**, so a route is never open by default.
        - The value of the header is never logged when it is refused.
    """

    HEADER: ClassVar[str] = "X-SimpleERP-Role"
    MAINTAINER: ClassVar[str] = "maintainer"
    HOSTING_ENGINEER: ClassVar[str] = "hosting-engineer"
    OWNER: ClassVar[str] = "owner"
    ADMINISTRATOR: ClassVar[str] = "administrator"

    def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None:
        """Store the roles a route accepts.

        Args:
            allowed (Tuple[str, ...]): The roles the route accepts.
            logger (Optional[Logger]): Logger instance.
        """
        self.allowed = allowed
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, request: Request) -> str:
        """Check the role of the caller.

        Args:
            request (Request): The request being answered.

        Returns:
            str: The role of the caller, one of the allowed roles.

        Raises:
            HTTPException: 403 when the role is missing or not allowed.
        """
        role = request.headers.get(self.HEADER, "")
        if role not in self.allowed:
            self.logger.error("Refused a caller whose role is not allowed here.")
            raise HTTPException(status.HTTP_403_FORBIDDEN, detail="SERoleForbidden")
        self.logger.debug("Accepted a caller with the role %s.", role)
        return role
