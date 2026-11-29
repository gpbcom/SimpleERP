from __future__ import annotations

import time
from pathlib import Path
from typing import List

import httpx
import pytest
from pydantic import JsonValue

from tests.api.v1.intake.requests.helpers import (
    ADVISORY_PATH,
    AMOUNT,
    COMPANY,
    EMAIL,
    FEATURE_TEXT,
    IBAN,
    INTAKE_PATH,
    ISSUES_PATH,
    PHONE,
    REPORTER,
    SECURITY_TEXT,
    SUB_ISSUES_PATH,
    TOKEN_PATH,
    a_screenshot,
    a_submission,
    label_sets,
    requests_to,
    sent_to_github,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestRequestsSubmit:
    async def test_a_bug_becomes_one_feature_and_one_bug_ticket_within_five_seconds(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        started = time.perf_counter()
        response = await client.post(INTAKE_PATH, json=a_submission())
        elapsed_s = time.perf_counter() - started
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-0001", "status": "received"}
        assert elapsed_s < 5
        feature, ticket = label_sets(stand_in)
        assert feature == ["USER"]
        assert sorted(ticket) == ["USER-REPORTED-BUG", "needs-maintainer-approval"]
        assert len(requests_to(stand_in, SUB_ISSUES_PATH)) == 1

    async def test_the_ticket_holds_no_name_amount_or_company_data(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        await client.post(INTAKE_PATH, json=a_submission())
        issues = sent_to_github(stand_in, ISSUES_PATH)
        assert len(issues) == 2
        for issue in issues:
            sent = f"{issue['title']} {issue['body']}"
            for private in (COMPANY, REPORTER, EMAIL, PHONE, IBAN, AMOUNT):
                assert private not in sent

    async def test_the_feature_is_linked_to_its_ticket_as_a_sub_issue(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        await client.post(INTAKE_PATH, json=a_submission())
        assert sent_to_github(stand_in, SUB_ISSUES_PATH) == [{"sub_issue_id": 9001}]

    async def test_a_feature_request_gets_its_label_and_a_reference_to_its_reporter(
        self, client: httpx.AsyncClient, stand_in: StandInServer, records_dir: Path
    ) -> None:
        body = a_submission(submission_id="sub-feature-7", kind="feature", text=FEATURE_TEXT)
        response = await client.post(INTAKE_PATH, json=body)
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-feature-7", "status": "received"}
        feature, ticket = label_sets(stand_in)
        assert feature == ["USER"]
        assert sorted(ticket) == ["USER-FEATURE-REQUEST", "needs-maintainer-approval"]
        ticket_body = sent_to_github(stand_in, ISSUES_PATH)[1]["body"]
        assert isinstance(ticket_body, str)
        assert "sub-feature-7" in ticket_body
        assert list(records_dir.glob("sub-feature-7*"))

    async def test_a_screenshot_never_reaches_github(self, client: httpx.AsyncClient, stand_in: StandInServer) -> None:
        screenshot = a_screenshot()
        response = await client.post(INTAKE_PATH, json=a_submission(screenshot=screenshot))
        assert response.status_code == 201
        png_base64 = screenshot["png_base64"]
        assert isinstance(png_base64, str)
        assert stand_in.requests
        for request in stand_in.requests:
            assert png_base64 not in request.body
            assert "png_base64" not in request.body

    @pytest.mark.parametrize(
        ("security", "text"),
        [
            pytest.param(True, "The login page shows a stack trace.", id="flagged-by-the-reporter"),
            pytest.param(False, SECURITY_TEXT, id="matching-a-security-term"),
        ],
    )
    async def test_a_possible_vulnerability_makes_only_the_advisory_report_request(
        self, client: httpx.AsyncClient, stand_in: StandInServer, security: bool, text: str
    ) -> None:
        response = await client.post(INTAKE_PATH, json=a_submission(security=security, text=text))
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-0001", "status": "received"}
        assert len(requests_to(stand_in, ADVISORY_PATH)) == 1
        assert requests_to(stand_in, ISSUES_PATH) == []
        assert requests_to(stand_in, SUB_ISSUES_PATH) == []

    async def test_a_company_holding_health_data_makes_no_github_request(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        sectors: List[JsonValue] = ["SC09"]
        response = await client.post(INTAKE_PATH, json=a_submission(company_sectors=sectors))
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-0001", "status": "received"}
        assert stand_in.requests == []
        assert requests_to(stand_in, TOKEN_PATH) == []

    async def test_the_same_submission_sent_twice_gets_the_same_receipt_and_is_filed_once(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        first = await client.post(INTAKE_PATH, json=a_submission())
        second = await client.post(INTAKE_PATH, json=a_submission())
        assert first.status_code == second.status_code == 201
        assert first.json() == second.json()
        assert len(requests_to(stand_in, ISSUES_PATH)) == 2
