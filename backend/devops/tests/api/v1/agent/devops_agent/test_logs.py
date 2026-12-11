from __future__ import annotations

import logging
from typing import List

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.agent.devops_agent.helpers import (
    OTHER_CUSTOMER,
    OWN_CUSTOMER,
    REPOSITORY,
    a_read_request,
    a_right_change,
    a_run,
)


class TestDevOpsAgentEndpointLogs:
    def start_lines(self, caplog: pytest.LogCaptureFixture) -> List[str]:
        return [
            record.getMessage()
            for record in caplog.records
            if record.levelno == logging.INFO and record.getMessage().startswith("Start ")
        ]

    @pytest.mark.parametrize(
        "endpoint",
        ["record-run", "list-runs", "read-run", "authorise-read", "change-right", "list-rights"],
    )
    def test_each_endpoint_logs_an_info_start_line(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, endpoint: str
    ) -> None:
        client.post("/v1/agent-runs", json=a_run())
        caplog.clear()

        with caplog.at_level(logging.DEBUG):
            match endpoint:
                case "record-run":
                    client.post("/v1/agent-runs", json=a_run("run-0002"))
                case "list-runs":
                    client.get("/v1/agent-runs", params={"request": 313})
                case "read-run":
                    client.get("/v1/agent-runs/run-0001")
                case "authorise-read":
                    client.post("/v1/agent-runs/reads", json=a_read_request())
                case "change-right":
                    client.post("/v1/agent-rights", json=a_right_change("issues"))
                case _:
                    client.get("/v1/agent-rights", params={"repository": REPOSITORY})

        assert self.start_lines(caplog)

    def test_no_message_holds_a_customer_reference(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))

        with caplog.at_level(logging.DEBUG):
            client.post("/v1/agent-runs", json=a_run(customer_ref=OWN_CUSTOMER))
            client.post(
                "/v1/agent-runs/reads",
                json=a_read_request("masked-copy", "copy-b", OWN_CUSTOMER, OTHER_CUSTOMER),
            )

        assert OWN_CUSTOMER not in caplog.text
        assert OTHER_CUSTOMER not in caplog.text

    @pytest.mark.parametrize("run_id", ["run-9999", "%20", "%20%20"])
    def test_an_unknown_or_blank_run_answers_404(self, client: TestClient, run_id: str) -> None:
        assert client.get(f"/v1/agent-runs/{run_id}").status_code == 404

    def test_the_customer_references_of_a_read_are_compared_as_today(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))

        own = client.post(
            "/v1/agent-runs/reads", json=a_read_request("masked-copy", "copy-a", OWN_CUSTOMER, OWN_CUSTOMER)
        )
        other = client.post(
            "/v1/agent-runs/reads", json=a_read_request("masked-copy", "copy-b", OWN_CUSTOMER, OTHER_CUSTOMER)
        )

        assert (own.status_code, other.status_code) == (200, 403)

    def test_a_refused_repository_appears_in_no_log_message(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            response = client.get("/v1/agent-rights", params={"repository": "forged\nINFO fake-line"})

        assert response.status_code == 422
        assert not any(
            "forged" in record.getMessage() for record in caplog.records if record.name.startswith("erp_devops")
        )
