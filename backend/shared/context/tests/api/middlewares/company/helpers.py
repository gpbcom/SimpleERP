from __future__ import annotations

from functools import partial
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

from fastapi import FastAPI

from erp_context.api.exception_handlers.builder import ProblemBuilder
from erp_context.api.middlewares.company import CompanyContextMiddleware
from erp_context.service.company_context.company_context import CompanyContextService
from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.configuration.context import ContextConfig

COMPANY_HEADER = "X-Company-Id"
USER_HEADER = "X-User-Id"
REQUEST_HEADER = "X-Request-Id"
PUBLIC_PATH = "/health"
PROTECTED_PATH = "/whoami"
SECRET = "Bearer s3cr3t-token-value"
LOGGER_NAME = "erp_context.tests.middleware"


def catalog_path() -> Path:
    """Return the path of the shipped refusal catalogue.

    Returns:
        Path: The catalog path result.
    """
    return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "refusal-codes.yaml"


def load_catalog() -> RefusalCatalog:
    """Load the shipped refusal catalogue.

    Returns:
        RefusalCatalog: The load catalog result.
    """
    return RefusalCatalog.load(catalog_path())


def whoami(calls: List[str], service: CompanyContextService, store: RequestContextStore) -> Dict[str, Optional[str]]:
    """Return the context bound for the call, read through the service layer and through the storage layer.

    Args:
        calls (List[str]): The ``calls`` value.
        service (CompanyContextService): The ``service`` value.
        store (RequestContextStore): The ``store`` fixture.

    Returns:
        Dict[str, Optional[str]]: The whoami result.
    """
    calls.append(PROTECTED_PATH)
    seen_by_service = service.peek()
    seen_by_storage = store.get()
    return {
        "service_company": seen_by_service.user.company_id.value if seen_by_service else None,
        "service_user": str(seen_by_service.user.user_id) if seen_by_service else None,
        "service_request": str(seen_by_service.request_id) if seen_by_service else None,
        "storage_company": seen_by_storage.user.company_id.value if seen_by_storage else None,
        "storage_user": str(seen_by_storage.user.user_id) if seen_by_storage else None,
    }


def health(calls: List[str], store: RequestContextStore) -> Dict[str, Optional[str]]:
    """Return a status and the request id of the context bound for the call, if any.

    Args:
        calls (List[str]): The ``calls`` value.
        store (RequestContextStore): The ``store`` fixture.

    Returns:
        Dict[str, Optional[str]]: The health result.
    """
    calls.append(PUBLIC_PATH)
    seen = store.get()
    return {"status": "ok", "bound": None if seen is None else str(seen.request_id)}


def build_app(logger: Optional[Logger] = None) -> FastAPI:
    """Build a real FastAPI app behind the middleware, with a protected route and a public one.

    Args:
        logger (Optional[Logger]): The ``logger`` value.

    Returns:
        FastAPI: The build app result.
    """
    store = RequestContextStore()
    service = CompanyContextService(store)
    app = FastAPI()
    calls: List[str] = []
    app.state.calls = calls
    app.add_api_route(PROTECTED_PATH, partial(whoami, calls, service, store), methods=["GET"])
    app.add_api_route(PUBLIC_PATH, partial(health, calls, store), methods=["GET"])
    app.add_middleware(
        CompanyContextMiddleware,
        config=ContextConfig(public_paths=[PUBLIC_PATH]),
        context=service,
        builder=ProblemBuilder(load_catalog()),
        logger=logger if logger else getLogger(LOGGER_NAME),
    )
    return app


def valid_headers(company: str = "C-12", user: str = "U-7", request_id: Optional[str] = "req-1") -> Dict[str, str]:
    """Build the headers of a request that carries a company, a user and a secret.

    Args:
        company (str): The ``company`` value.
        user (str): The ``user`` value.
        request_id (Optional[str]): The ``request_id`` value.

    Returns:
        Dict[str, str]: The valid headers result.
    """
    headers = {COMPANY_HEADER: company, USER_HEADER: user, "Authorization": SECRET}
    if request_id is not None:
        headers[REQUEST_HEADER] = request_id
    return headers
