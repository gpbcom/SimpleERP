from __future__ import annotations

# Standard library imports
from decimal import Decimal, InvalidOperation
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, Request
from pydantic import JsonValue

# First-party imports
from erp_devops.api.role_guard import RoleGuard
from erp_devops.api.v1.resource_router import ResourceRouter
from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.budgets.budget_notice import BudgetNotice
from erp_devops.models.budgets.budget_status import BudgetStatus
from erp_devops.models.request_budgets.exceptions.request_budget_exceptions import SERequestBudgetInvalidAmountEur
from erp_devops.models.request_budgets.request_budget import RequestBudget
from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.run_admission.run_admission import RunAdmissionService


class BudgetsRouter(ResourceRouter):
    """Serve the budgets of the requests, the admission of their next run and the notices (D398, UC-F25-18).

    Attributes:
        KIND_PATTERN (ClassVar[str]): What a kind of work may be written as.
        PAGE_MIN (ClassVar[int]): The first page.
        SIZE_MIN (ClassVar[int]): The smallest page size.
        SIZE_MAX (ClassVar[int]): The largest page size.
        SIZE_DEFAULT (ClassVar[int]): The page size when none is asked.
        BODY_KEYS (ClassVar[Tuple[str, ...]]): The only keys of the body that sets a budget.
        READERS (ClassVar[Tuple[str, ...]]): The roles that read the budgets: the maintainer, the hosting engineer and
            owners.
        SETTERS (ClassVar[Tuple[str, ...]]): The roles that set a budget: the maintainer and the hosting engineer.
        budgets (BudgetService): Sets and reads the budgets, and lists the notices.
        admission (RunAdmissionService): Decides whether the next run of a request may start.
        logger (Logger): Logger instance.

    Notes:
        - **Only the maintainer and the hosting engineer set a budget**: an owner reads it and changes nothing.
        - No business rule is here: the state, the share and the decision come from the services.
        - A bad body or a bad amount raises ``SERequestBudgetInvalidAmountEur``, answered 422 with a problem by the
          application's handler.
    """

    KIND_PATTERN: ClassVar[str] = r"^[A-Za-z0-9][A-Za-z0-9._-]*$"
    PAGE_MIN: ClassVar[int] = 1
    SIZE_MIN: ClassVar[int] = 1
    SIZE_MAX: ClassVar[int] = 200
    SIZE_DEFAULT: ClassVar[int] = 50
    BODY_KEYS: ClassVar[Tuple[str, ...]] = ("amount_eur",)
    READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)
    SETTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)

    def __init__(self, budgets: BudgetService, admission: RunAdmissionService, logger: Optional[Logger] = None) -> None:
        """Store the services.

        Args:
            budgets (BudgetService): Sets and reads the budgets, and lists the notices.
            admission (RunAdmissionService): Decides whether the next run of a request may start.
            logger (Optional[Logger]): Logger instance.
        """
        self.budgets = budgets
        self.admission = admission
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _status_of(self, status: BudgetStatus) -> Dict[str, JsonValue]:
        """Build the answer of one status.

        Args:
            status (BudgetStatus): Where the request stands.

        Returns:
            Dict[str, JsonValue]: The status, with the request under ``request_id``.
        """
        body = status.model_dump(mode="json")
        body["request_id"] = body.pop("request")
        self.logger.debug("Built the answer of the status of request %s.", body["request_id"])
        return body

    def _notice_of(self, notice: BudgetNotice) -> Dict[str, JsonValue]:
        """Build the answer of one notice.

        Args:
            notice (BudgetNotice): The notice.

        Returns:
            Dict[str, JsonValue]: The notice, with the request under ``request_id`` and its kind under ``kind``.
        """
        body = notice.model_dump(mode="json")
        body["request_id"] = body.pop("request")
        body["kind"] = body.pop("notice_kind")
        self.logger.debug("Built the answer of the notice of request %s.", body["request_id"])
        return body

    def _amount_of(self, payload: Dict[str, JsonValue]) -> Decimal:
        """Read the amount of the body that sets a budget.

        Args:
            payload (Dict[str, JsonValue]): The body.

        Returns:
            Decimal: The amount, in euros.

        Raises:
            SERequestBudgetInvalidAmountEur: If the body is not exactly an amount, or the amount is no number.
        """
        raw = payload.get("amount_eur")
        if sorted(payload) != list(self.BODY_KEYS) or isinstance(raw, bool) or not isinstance(raw, (str, int)):
            self.logger.error("Refused a budget body that is not an amount.")
            raise SERequestBudgetInvalidAmountEur(
                f"Invalid amount_eur: {raw!r}. "  # noqa: E501
                "Must be the only key of the body, a number of euros."
            )
        try:
            return Decimal(str(raw).strip())
        except InvalidOperation as error:
            self.logger.error("Refused a budget that is not a number.")
            raise SERequestBudgetInvalidAmountEur(
                f"Invalid amount_eur: {raw!r}. "  # noqa: E501
                "Must be a number of euros."
            ) from error

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its five routes.

        Returns:
            APIRouter: The router of the budgets, their admission and their notices.
        """
        self.logger.debug("Building the router of the budgets.")
        read = [Depends(RoleGuard(self.READERS, self.logger))]
        write = [Depends(RoleGuard(self.SETTERS, self.logger))]
        router = APIRouter(tags=["Budgets"])
        router.add_api_route(
            "/v1/requests/{request_id}/budget",
            self.set_budget,
            methods=["PUT"],
            dependencies=write,
            summary="Set the budget of a request.",
        )
        router.add_api_route(
            "/v1/requests/{request_id}/budget",
            self.budget,
            methods=["GET"],
            dependencies=read,
            summary="Give where a request stands against its budget.",
        )
        router.add_api_route(
            "/v1/requests/{request_id}/run-admission",
            self.run_admission,
            methods=["GET"],
            dependencies=read,
            summary="Decide whether the next run of a request may start.",
        )
        router.add_api_route(
            "/v1/budget-notices",
            self.notices,
            methods=["GET"],
            dependencies=read,
            summary="Page the notices to the maintainers, newest first.",
        )
        self.logger.info("Built the router of the budgets with %d routes.", len(router.routes))
        return router

    async def set_budget(
        self,
        request: Request,
        request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
        payload: Annotated[Dict[str, JsonValue], Body(description="The budget: its amount in euros.")],
    ) -> Dict[str, JsonValue]:
        """Answer ``PUT /v1/requests/{request_id}/budget``: set the budget of a request.

        Args:
            request (Request): The request being answered, which names the caller's role.
            request_id (int): The request number.
            payload (Dict[str, JsonValue]): The body, ``{"amount_eur": ...}``.

        Returns:
            Dict[str, JsonValue]: The version of the budget kept.

        Raises:
            SERequestBudgetInvalidAmountEur: If the amount is not a valid budget.
        """
        role = ActorRole(request.headers[RoleGuard.HEADER])
        saved = await self.budgets.set_budget(request_id, self._amount_of(payload), role)
        body = saved.model_dump(mode="json")
        body["request_id"] = body.pop("request")
        self.logger.info("Set the budget of request %d as the role %s.", request_id, role.value)
        return body

    async def budget(
        self, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")]
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/requests/{request_id}/budget``: where a request stands against its budget.

        Args:
            request_id (int): The request number.

        Returns:
            Dict[str, JsonValue]: The budget, the spend, the share and the state.
        """
        answer = self._status_of(await self.budgets.status(request_id))
        self.logger.info("Answered the budget of request %d.", request_id)
        return answer

    async def run_admission(
        self,
        request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
        kind: Annotated[
            str, Query(pattern=BudgetsRouter.KIND_PATTERN, description="The kind of work the run would do.")
        ],
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/requests/{request_id}/run-admission``: may the next run start?

        Args:
            request_id (int): The request number.
            kind (str): The kind of work the run would do.

        Returns:
            Dict[str, JsonValue]: The decision, the turn limit of the kind and the status.
        """
        admission = await self.admission.admit(request_id, kind)
        self.logger.info("Answered the run admission of request %d.", request_id)
        return {
            "request_id": admission.request,
            "kind": admission.work_kind,
            "decision": admission.decision.value,
            "turn_limit": admission.turn_limit,
            "status": self._status_of(admission.status),
        }

    async def notices(
        self,
        page: Annotated[int, Query(ge=BudgetsRouter.PAGE_MIN, description="The page, from the first.")] = 1,
        size: Annotated[
            int,
            Query(ge=BudgetsRouter.SIZE_MIN, le=BudgetsRouter.SIZE_MAX, description="How many notices a page holds."),
        ] = SIZE_DEFAULT,
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/budget-notices``: one page of notices, newest first.

        Args:
            page (int): The page, from the first.
            size (int): How many notices a page holds at most.

        Returns:
            Dict[str, JsonValue]: The items, the page, the size and the total.
        """
        every = await self.budgets.notices_repository.list((0, BudgetService.NOTICES_LIMIT))
        start = (page - self.PAGE_MIN) * size
        items: List[JsonValue] = [self._notice_of(notice) for notice in every[start : start + size]]
        self.logger.info("Answered a page of %d notices.", len(items))
        return {"items": items, "page": page, "size": size, "total": len(every)}
