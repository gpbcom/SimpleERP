from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_devops.storage.bases.database import Database
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.spend.budget.notice_page.recording_budget import RecordingBudgetService
from tests.api.v1.spend.cost.helpers import as_role


class TestBudgetNoticePage:
    """The tests of the endpoint that lists the budget notices page by page."""

    @pytest.mark.parametrize(("page", "size"), [(1, 50), (2, 5), (3, 200)])
    def test_the_endpoint_asks_the_service_for_the_page_and_answers_what_it_gives(
        self, devops_config: DevOpsConfig, database: Database, page: int, size: int
    ) -> None:
        """Check that the endpoint passes the page and size to the service and answers what the service returns.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            database (Database): The open database of the test.
            page (int): The page asked for.
            size (int): The size asked for.
        """
        application = AppFactory(devops_config).build()
        service = RecordingBudgetService(devops_config.budgets, database)
        application.state.budget_service = service

        response = TestClient(application).get(
            "/v1/budget-notices", params={"page": page, "size": size}, headers=as_role("maintainer")
        )

        assert response.status_code == 200
        assert service.asked == [(page, size)]
        assert response.json() == {"items": [], "page": page, "size": size, "total": 0}

    def test_the_page_defaults_are_the_first_page_of_fifty(
        self, devops_config: DevOpsConfig, database: Database
    ) -> None:
        """Check that a call without a page and size asks the service for page 1 of 50.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            database (Database): The open database of the test.
        """
        application = AppFactory(devops_config).build()
        service = RecordingBudgetService(devops_config.budgets, database)
        application.state.budget_service = service

        TestClient(application).get("/v1/budget-notices", headers=as_role("maintainer"))

        assert service.asked == [(1, 50)]
