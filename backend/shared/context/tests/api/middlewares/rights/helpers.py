from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from fastapi import FastAPI, Request

from erp_context.api.exception_handlers.builder import ProblemBuilder
from erp_context.api.exception_handlers.refusal import RefusalHandler
from erp_context.api.middlewares.company import CompanyContextMiddleware
from erp_context.api.middlewares.rights import RightsGuard
from erp_context.service.company_context.company_context import CompanyContextService
from erp_context.service.policy.policy import Policy
from erp_context.service.rights.rights import RightsService
from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.configuration.context import ContextConfig
from erp_models.context.record_ref import RecordRef
from erp_models.context.user import UserContext
from erp_models.exceptions.errors import SEAccessError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.user_id import UserId

USER_ID = "user-9b2c"
COMPANY_ID = "company-7f3a"
OTHER_COMPANY_ID = "company-1d4e"
REQUEST_ID = "req-5e8f"
SECRET_TOKEN = "Bearer secret-token-123"


def load_catalog() -> RefusalCatalog:
    """Load the shipped refusal catalogue, found from this file.

    Returns:
        RefusalCatalog: The load catalog result.
    """
    path = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "refusal-codes.yaml"
    return RefusalCatalog.load(path)


def a_user(company: str = COMPANY_ID) -> UserContext:
    """Build the user of the requests.

    Args:
        company (str): The ``company`` value.

    Returns:
        UserContext: The a user result.
    """
    return UserContext(user_id=UserId(value=USER_ID), company_id=CompanyId(value=company))


def a_record(company: str = COMPANY_ID, record_type: str = "invoice", record_id: str = "R-1") -> RecordRef:
    """Build a record reference of a company.

    Args:
        company (str): The ``company`` value.
        record_type (str): The ``record_type`` value.
        record_id (str): The ``record_id`` value.

    Returns:
        RecordRef: The a record result.
    """
    return RecordRef(record_type=record_type, company_id=CompanyId(value=company), record_id=RecordId(value=record_id))


def request_headers() -> Dict[str, str]:
    """Build the headers of a request that carries a company, a user, a request id and a secret.

    Returns:
        Dict[str, str]: The request headers result.
    """
    return {
        "X-Company-Id": COMPANY_ID,
        "X-User-Id": USER_ID,
        "X-Request-Id": REQUEST_ID,
        "Authorization": SECRET_TOKEN,
    }


async def read_record(request: Request, record_type: str, record_id: str, action: str, company: str) -> Dict[str, str]:
    """Guard a record, then answer 200. ``company`` is the company of the record.

    Args:
        request (Request): The ``request`` value.
        record_type (str): The ``record_type`` value.
        record_id (str): The ``record_id`` value.
        action (str): The ``action`` value.
        company (str): The ``company`` value.

    Returns:
        Dict[str, str]: The read record result.
    """
    guard: RightsGuard = request.app.state.guard
    guard.check(action, a_record(company, record_type, record_id))
    return {"record": record_id}


def build_rights(policies: List[Policy], catalog: RefusalCatalog) -> RightsService:
    """Build the rights service that both the route and the direct calls use.

    Args:
        policies (List[Policy]): The ``policies`` value.
        catalog (RefusalCatalog): The ``catalog`` fixture.

    Returns:
        RightsService: The build rights result.
    """
    return RightsService(policies, catalog)


def build_app(rights: RightsService, catalog: RefusalCatalog) -> FastAPI:
    """Build a real app with the middleware, the refusal handler and the guarded route.

    Args:
        rights (RightsService): The ``rights`` value.
        catalog (RefusalCatalog): The ``catalog`` fixture.

    Returns:
        FastAPI: The build app result.
    """
    context = CompanyContextService(RequestContextStore())
    app = FastAPI()
    app.state.guard = RightsGuard(rights, context)
    app.add_middleware(
        CompanyContextMiddleware,
        config=ContextConfig(),
        context=context,
        builder=ProblemBuilder(catalog),
    )
    app.add_exception_handler(SEAccessError, RefusalHandler(ProblemBuilder(catalog), context))
    app.add_api_route("/records/{record_type}/{record_id}", read_record, methods=["GET"])
    return app
