from __future__ import annotations

from typing import Dict, List, Optional

from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig

REPOSITORY = "gpbcom/SimpleERP"
OTHER_CUSTOMER = "customer-b"
OWN_CUSTOMER = "customer-a"


def build_client(config: DevOpsConfig) -> TestClient:
    """Build a test client of the DevOps application.

    Args:
        config (DevOpsConfig): The configuration of the DevOps service.

    Returns:
        TestClient: The client of the application built from the configuration.
    """
    return TestClient(AppFactory(config).build())


def a_run(
    run_id: str = "run-0001",
    request: int = 313,
    customer_ref: Optional[str] = None,
    reads: Optional[List[JsonValue]] = None,
    writes: Optional[List[JsonValue]] = None,
) -> Dict[str, JsonValue]:
    """Build the JSON body of one agent run, with the values of the tests unless they are given.

    Args:
        run_id (str): The identifier of the run.
        request (int): The number of the request the run is about.
        customer_ref (Optional[str]): The reference of the customer the run is for.
        reads (Optional[List[JsonValue]]): The reads of the run, one read of the repository by default.
        writes (Optional[List[JsonValue]]): The writes of the run, one pull request by default.

    Returns:
        Dict[str, JsonValue]: The body of the run.
    """
    return {
        "run_id": run_id,
        "repository": REPOSITORY,
        "request": request,
        "workflow": "t1-04-bug-to-pull-request",
        "customer_ref": customer_ref,
        "started_at": "2026-12-01T09:00:00+00:00",
        "ended_at": "2026-12-01T09:12:00+00:00",
        "turns": 12,
        "input_tokens": 18000,
        "output_tokens": 4200,
        "cost_usd": 0.42,
        "reads": reads if reads is not None else [{"target": "repository", "reference": "src/app.py"}],
        "writes": writes if writes is not None else [{"kind": "pull-request", "reference": "pr-77"}],
    }


def a_right_change(permission: str, action: str = "grant", actor: str = "maintainer") -> Dict[str, str]:
    """Build the JSON body of one change of a right of the agent.

    Args:
        permission (str): The permission that changes.
        action (str): The action on the permission.
        actor (str): The person who makes the change.

    Returns:
        Dict[str, str]: The body of the change.
    """
    return {"repository": REPOSITORY, "permission": permission, "action": action, "actor": actor}


def a_read_request(
    target: str = "repository",
    reference: str = "src/app.py",
    run_customer_ref: Optional[str] = None,
    target_customer_ref: Optional[str] = None,
) -> Dict[str, JsonValue]:
    """Build the JSON body of one request to read a target for a run.

    Args:
        target (str): The kind of target to read.
        reference (str): The reference of the target.
        run_customer_ref (Optional[str]): The reference of the customer the run is for.
        target_customer_ref (Optional[str]): The reference of the customer the target belongs to.

    Returns:
        Dict[str, JsonValue]: The body of the read request.
    """
    return {
        "run_id": "run-0001",
        "repository": REPOSITORY,
        "request": 313,
        "run_customer_ref": run_customer_ref,
        "target": target,
        "reference": reference,
        "target_customer_ref": target_customer_ref,
    }
