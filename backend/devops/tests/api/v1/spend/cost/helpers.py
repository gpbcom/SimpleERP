from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.spend.budgets import BudgetsConfig
from tests.api.v1.agent.devops_agent.helpers import a_run

ROLE_HEADER = "X-SimpleERP-Role"
FEATURE_WORKFLOW = "t1-05-feature-to-pull-request"
BUG_WORKFLOW = "t1-04-bug-to-pull-request"
TURN_LIMIT = 30
PROBLEM_KEYS = ["action", "code", "detail", "reference", "status", "title", "type"]


def as_role(role: str) -> Dict[str, str]:
    """Build the header that gives a call a role.

    Args:
        role (str): The role of the caller.

    Returns:
        The headers of the call.
    """
    return {ROLE_HEADER: role}


def build_client(
    config: DevOpsConfig, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None
) -> TestClient:
    """Build a test client of the application, with the budgets and quality sections replaced when given.

    Args:
        config (DevOpsConfig): The configuration to start from.
        budgets (Optional[BudgetsConfig]): The budgets section to use, or ``None`` to keep the configured one.
        quality (Optional[QualityConfig]): The quality section to use, or ``None`` to keep the configured one.

    Returns:
        The test client of the application.
    """
    update: Dict[str, JsonValue] = {}
    if budgets is not None:
        update["budgets"] = budgets
    if quality is not None:
        update["quality"] = quality
    return TestClient(AppFactory(config.model_copy(update=update)).build())


def a_cost_run(
    run_id: str, request: int = 313, workflow: str = BUG_WORKFLOW, cost: str = "10.00", turns: int = 12
) -> Dict[str, JsonValue]:
    """Build the body of an agent run with a workflow, a cost and a number of turns.

    Args:
        run_id (str): The identifier of the run.
        request (int): The number of the request.
        workflow (str): The workflow of the run.
        cost (str): The cost of the run in US dollars.
        turns (int): The number of turns of the run.

    Returns:
        The run, as a JSON object.
    """
    return {**a_run(run_id, request), "workflow": workflow, "cost_usd": cost, "turns": turns}


def money(value: JsonValue) -> Decimal:
    """Read an amount of money from a JSON value.

    Args:
        value (JsonValue): The value to read.

    Returns:
        The value as a decimal number.
    """
    return Decimal(str(value))


def is_problem(response_status: int, content_type: str, body: Dict[str, JsonValue], expected: int) -> bool:
    """Tell whether a response is a problem document of the expected status.

    Args:
        response_status (int): The status of the response.
        content_type (str): The content type of the response.
        body (Dict[str, JsonValue]): The JSON body of the response.
        expected (int): The status the problem must have.

    Returns:
        ``True`` when the status and the content type are the expected ones and the body has the keys of a problem.
    """
    return (
        response_status == expected
        and content_type.split(";")[0] == "application/problem+json"
        and sorted(key for key in body if key != "fields") == PROBLEM_KEYS
    )
