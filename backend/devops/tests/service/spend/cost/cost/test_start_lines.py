from __future__ import annotations

import logging
from decimal import Decimal
from typing import Awaitable, Callable, Optional, Union

import pytest

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.records.spend.cost.run import RunCost
from erp_models.schema.responses.spend.cost.page import RequestCostsPage
from erp_models.schema.responses.spend.cost.request import RequestCosts
from tests.service.spend.cost.helpers import a_costed_run


class TestCostServiceStartLines:
    """The tests of the first log line of every public method of the cost service."""

    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        """Assert that the first captured log record is an ``INFO`` line that starts with ``Start``.

        Args:
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize(
        "call",
        [
            lambda service: service.create(NoPayload()),
            lambda service: service.update(RecordId(value="run-1"), NoPayload()),
            lambda service: service.delete(RecordId(value="run-1")),
        ],
        ids=["create", "update", "delete"],
    )
    async def test_an_unsupported_operation_logs_its_start_line_first_and_is_refused(
        self,
        cost_service: CostService,
        caplog: pytest.LogCaptureFixture,
        call: Callable[[CostService], Awaitable[Optional[RunCost]]],
    ) -> None:
        """Check that ``create``, ``update`` and ``delete`` write the start line first, then raise the refusal.

        Args:
            cost_service (CostService): The service under test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            call (Callable[[CostService], Awaitable[Optional[RunCost]]]): The call of one unsupported method.
        """
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await call(cost_service)

        self.assert_starts_first(caplog)

    @pytest.mark.parametrize(
        "call",
        [
            lambda service: service.get(RecordId(value="run-1")),
            lambda service: service.run_cost(RecordId(value="run-1")),
            lambda service: service.request_costs(313),
            lambda service: service.request_total(313),
            lambda service: service.list((1, 10)),
        ],
        ids=["get", "run-cost", "request-costs", "request-total", "list"],
    )
    async def test_a_read_logs_its_start_line_first(
        self,
        cost_service: CostService,
        runs_repository: DevOpsAgentRepository,
        caplog: pytest.LogCaptureFixture,
        call: Callable[[CostService], Awaitable[Union[RunCost, RequestCosts, RequestCostsPage, Decimal, None]]],
    ) -> None:
        """Check that each read of the service writes an ``INFO`` start line before any other record.

        Args:
            cost_service (CostService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
            caplog (pytest.LogCaptureFixture): The captured log records.
            call (Callable[[CostService], Awaitable[Union[RunCost, RequestCosts, RequestCostsPage, Decimal,
                None]]]): The call of one read.
        """
        await runs_repository.create(a_costed_run("run-1", 313, "triage", "5.00"))

        with caplog.at_level(logging.DEBUG):
            await call(cost_service)

        self.assert_starts_first(caplog)
