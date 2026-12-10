from __future__ import annotations

import logging
from decimal import Decimal
from typing import Optional

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.responses.spend.budget.enums import AdmissionDecision
from tests.service.spend.budget.helpers import REQUEST, WORKFLOW, a_run


class TestBudgetServiceCaseLogs:
    @pytest.mark.parametrize(
        ("budget", "cost", "decision"),
        [
            (None, "10.00", AdmissionDecision.ALLOWED),
            ("100.00", "40.00", AdmissionDecision.ALLOWED),
            ("100.00", "85.00", AdmissionDecision.ALLOWED),
            ("100.00", "100.00", AdmissionDecision.STOPPED),
        ],
        ids=["no-budget", "within", "warned", "reached"],
    )
    async def test_each_branch_of_the_admission_logs_its_last_info_line_naming_the_decision(
        self,
        budget_service: BudgetService,
        runs_repository: DevOpsAgentRepository,
        caplog: pytest.LogCaptureFixture,
        budget: Optional[str],
        cost: str,
        decision: AdmissionDecision,
    ) -> None:
        await runs_repository.create(a_run("run-1", cost))
        if budget is not None:
            await budget_service.set_budget(REQUEST, Decimal(budget), ActorRole.MAINTAINER)

        with caplog.at_level(logging.DEBUG):
            admission = await budget_service.admit(REQUEST, WORKFLOW)

        infos = [record for record in caplog.records if record.levelno == logging.INFO]
        assert admission.decision == decision
        assert decision.value in infos[-1].getMessage().lower()
