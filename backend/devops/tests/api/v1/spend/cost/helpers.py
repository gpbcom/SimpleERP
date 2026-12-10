from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.configuration.spend.budgets import BudgetsConfig
from tests.api.v1.agent.devops_agent.helpers import a_run

ROLE_HEADER = "X-SimpleERP-Role"
FEATURE_WORKFLOW = "t1-05-feature-to-pull-request"
BUG_WORKFLOW = "t1-04-bug-to-pull-request"
TURN_LIMIT = 30
PROBLEM_KEYS = ["action", "code", "detail", "reference", "status", "title", "type"]


def as_role(role: str) -> Dict[str, str]:
    return {ROLE_HEADER: role}


def build_client(
    folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None
) -> TestClient:
    store = StoreConfig(
        runs_path=f"{folder}/runs.jsonl",
        rights_path=f"{folder}/rights.jsonl",
        audit_path=f"{folder}/audit.jsonl",
    )
    options: Dict[str, JsonValue] = {"store": store}
    if budgets is not None:
        options["budgets"] = budgets
    if quality is not None:
        options["quality"] = quality
    return TestClient(AppFactory(DevOpsConfig(**options)).build())


def a_cost_run(
    run_id: str, request: int = 313, workflow: str = BUG_WORKFLOW, cost: str = "10.00", turns: int = 12
) -> Dict[str, JsonValue]:
    return {**a_run(run_id, request), "workflow": workflow, "cost_usd": cost, "turns": turns}


def money(value: JsonValue) -> Decimal:
    return Decimal(str(value))


def is_problem(response_status: int, content_type: str, body: Dict[str, JsonValue], expected: int) -> bool:
    return (
        response_status == expected
        and content_type.split(";")[0] == "application/problem+json"
        and sorted(key for key in body if key != "fields") == PROBLEM_KEYS
    )
