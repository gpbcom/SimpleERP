from __future__ import annotations

from typing import AsyncIterator

import pytest

from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.ai.tool.runner.helpers import ToolHarness
from tests.api.v1.ticket_filing import TicketFiling


@pytest.fixture
async def harness(devops_config: DevOpsConfig, tickets: TicketFiling) -> AsyncIterator[ToolHarness]:
    """Start the application of the tool runner with its lifespan and serve it to the test.

    Args:
        devops_config (DevOpsConfig): The configuration of the DevOps service.
        tickets (TicketFiling): The fake filing of tickets the application files into.

    Yields:
        ToolHarness: The harness whose application is serving.
    """
    started = ToolHarness(devops_config, tickets)
    async with started.application.router.lifespan_context(started.application):
        yield started
