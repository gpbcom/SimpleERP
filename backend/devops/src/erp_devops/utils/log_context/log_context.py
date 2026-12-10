from __future__ import annotations

# Standard library imports
from contextvars import ContextVar, Token
from typing import ClassVar, Dict, Optional

# First-party imports
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class LogContext:
    """The tags of the request being answered, kept for the task that answers it.

    Attributes:
        UNSET (ClassVar[str]): The text of a tag that is not bound.
        CURRENT (ClassVar[ContextVar[Optional[Dict[str, str]]]]): The tags bound for the current task, or ``None``.

    Notes:
        - **The tags live in a ``ContextVar``**, so two tasks that run at once never see each other's tags.
        - ``enter`` returns the token that ``leave`` gives back, so that a nested context restores the outer one.
    """

    UNSET: ClassVar[str] = "-"
    CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]] = ContextVar("devops-log-context", default=None)

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def enter(
        cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]
    ) -> Token[Optional[Dict[str, str]]]:
        """Bind the tags of a request.

        Args:
            company (Optional[CompanyId]): The company of the caller, when known.
            request (RequestId): The identifier of the request.
            feature (Optional[str]): The feature the route belongs to, when known.
            endpoint (Optional[str]): The name of the endpoint, when known.

        Returns:
            Token[Optional[Dict[str, str]]]: The token that restores the previous tags.

        Notes:
            - Runs for every event: its outcome is logged by the request middleware that binds it.
        """
        tags = {
            "company": str(company) if company is not None else cls.UNSET,
            "request": str(request),
            "feature": feature if feature else cls.UNSET,
            "endpoint": endpoint if endpoint else cls.UNSET,
        }
        return cls.CURRENT.set(tags)

    @classmethod
    def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None:
        """Restore the tags that were bound before ``enter``.

        Args:
            token (Token[Optional[Dict[str, str]]]): The token ``enter`` returned.
        """
        cls.CURRENT.reset(token)

    @classmethod
    def tags(cls) -> Dict[str, str]:
        """Give the tags bound now.

        Returns:
            Dict[str, str]: The ``company``, ``request``, ``feature`` and ``endpoint``, ``UNSET`` for what is not bound.

        Notes:
            - Runs for every event: it never logs, because the log filter calls it for each record.
        """
        current = cls.CURRENT.get()
        unbound = {"company": cls.UNSET, "request": cls.UNSET, "feature": cls.UNSET, "endpoint": cls.UNSET}
        if current is None:
            return unbound
        return {**unbound, **current}

    @classmethod
    def request(cls) -> Optional[RequestId]:
        """Give the identifier of the request being answered.

        Returns:
            Optional[RequestId]: The identifier, or ``None`` outside a request.

        Notes:
            - Runs for every event: its outcome is logged by the request middleware that binds it.
        """
        current = cls.CURRENT.get()
        if current is None:
            return None
        return RequestId(value=current["request"])
