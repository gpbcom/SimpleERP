from __future__ import annotations

from typing import Dict, List, Optional

from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig

REPOSITORY = "gpbcom/SimpleERP"
OTHER_CUSTOMER = "customer-b"
OWN_CUSTOMER = "customer-a"


def build_client(folder: str) -> TestClient:
    store = StoreConfig(
        runs_path=f"{folder}/runs.jsonl",
        rights_path=f"{folder}/rights.jsonl",
        audit_path=f"{folder}/audit.jsonl",
    )
    return TestClient(AppFactory(DevOpsConfig(store=store)).build())


def a_run(
    run_id: str = "run-0001",
    request: int = 313,
    customer_ref: Optional[str] = None,
    reads: Optional[List[JsonValue]] = None,
    writes: Optional[List[JsonValue]] = None,
) -> Dict[str, JsonValue]:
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
    return {"repository": REPOSITORY, "permission": permission, "action": action, "actor": actor}


def a_read_request(
    target: str = "repository",
    reference: str = "src/app.py",
    run_customer_ref: Optional[str] = None,
    target_customer_ref: Optional[str] = None,
) -> Dict[str, JsonValue]:
    return {
        "run_id": "run-0001",
        "repository": REPOSITORY,
        "request": 313,
        "run_customer_ref": run_customer_ref,
        "target": target,
        "reference": reference,
        "target_customer_ref": target_customer_ref,
    }
