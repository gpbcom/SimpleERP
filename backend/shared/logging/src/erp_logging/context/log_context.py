from __future__ import annotations

# Standard library imports
from contextvars import ContextVar
from typing import ClassVar, Optional

# First-party imports
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class LogContext:
    """The company, request, feature and endpoint that the current context is working for.

    Attributes:
        COMPANY (ContextVar[Optional[CompanyId]]): The company, ``None`` when unbound.
        REQUEST (ContextVar[Optional[RequestId]]): The request, ``None`` when unbound.
        FEATURE (ContextVar[Optional[str]]): The feature (first tag of the route), ``None`` when unbound.
        ENDPOINT (ContextVar[Optional[str]]): The endpoint (name of the route), ``None`` when unbound.

    Notes:
        - Values live in ``contextvars``, so each asyncio task and each thread context reads its own values.
        - **A value bound in a child task never leaks to its caller.**
        - This class is silent, because it runs for every request.
    """

    COMPANY: ClassVar[ContextVar[Optional[CompanyId]]] = ContextVar("erp_logging_company", default=None)
    REQUEST: ClassVar[ContextVar[Optional[RequestId]]] = ContextVar("erp_logging_request", default=None)
    FEATURE: ClassVar[ContextVar[Optional[str]]] = ContextVar("erp_logging_feature", default=None)
    ENDPOINT: ClassVar[ContextVar[Optional[str]]] = ContextVar("erp_logging_endpoint", default=None)

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def bind(
        cls,
        company: Optional[CompanyId],
        request: Optional[RequestId],
        feature: Optional[str] = None,
        endpoint: Optional[str] = None,
    ) -> None:
        """Bind the company, the request, the feature and the endpoint to the current context.

        Args:
            company (Optional[CompanyId]): The company.
            request (Optional[RequestId]): The request.
            feature (Optional[str]): The feature.
            endpoint (Optional[str]): The endpoint.

        Notes:
            - Runs for every event: its outcome is logged by the request middleware that binds it.
        """
        cls.COMPANY.set(company)
        cls.REQUEST.set(request)
        cls.FEATURE.set(feature)
        cls.ENDPOINT.set(endpoint)

    @classmethod
    def clear(cls) -> None:
        """Reset every value of the current context.

        Notes:
            - Runs for every event: its outcome is logged by the request middleware that clears it.
        """
        cls.bind(None, None, None, None)

    @classmethod
    def company(cls) -> Optional[CompanyId]:
        """Return the company bound to the current context.

        Returns:
            Optional[CompanyId]: The company, or ``None``.
        """
        return cls.COMPANY.get()

    @classmethod
    def request(cls) -> Optional[RequestId]:
        """Return the request bound to the current context.

        Returns:
            Optional[RequestId]: The request, or ``None``.
        """
        return cls.REQUEST.get()

    @classmethod
    def feature(cls) -> Optional[str]:
        """Return the feature bound to the current context.

        Returns:
            Optional[str]: The feature, or ``None``.
        """
        return cls.FEATURE.get()

    @classmethod
    def endpoint(cls) -> Optional[str]:
        """Return the endpoint bound to the current context.

        Returns:
            Optional[str]: The endpoint, or ``None``.
        """
        return cls.ENDPOINT.get()
