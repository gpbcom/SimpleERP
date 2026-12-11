from __future__ import annotations

import time
from typing import List

import httpx
import pytest
from pydantic import JsonValue

from tests.api.v1.request.request.helpers import (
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
    """The tests of the submission of a request to the intake endpoint, and of what is sent to GitHub."""

    async def test_a_bug_becomes_one_feature_and_one_bug_ticket_within_five_seconds(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        """Check that a bug is answered 201 within five seconds and filed as a labelled feature and a labelled ticket.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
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
        """Check that no name, amount or company data of the submission reaches the two issues sent to GitHub.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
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
        """Check that the feature is linked to its ticket by one sub-issue request.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
        await client.post(INTAKE_PATH, json=a_submission())
        assert sent_to_github(stand_in, SUB_ISSUES_PATH) == [{"sub_issue_id": 9001}]

    async def test_a_feature_request_gets_its_label_and_a_reference_to_its_reporter(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        """Check that a feature request gets its labels, its ticket names its submission, and it is stored.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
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
        stored = await client.get(INTAKE_PATH)
        assert "sub-feature-7" in [item["reference"] for item in stored.json()["items"]]

    async def test_a_screenshot_never_reaches_github(self, client: httpx.AsyncClient, stand_in: StandInServer) -> None:
        """Check that no request sent to GitHub holds the screenshot of the submission.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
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
        """Check that a possible vulnerability sends the advisory report request only, and no issue or sub-issue.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
            security (bool): Whether the reporter flagged the submission as a security report.
            text (str): The text of the submission.
        """
        response = await client.post(INTAKE_PATH, json=a_submission(security=security, text=text))
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-0001", "status": "received"}
        assert len(requests_to(stand_in, ADVISORY_PATH)) == 1
        assert requests_to(stand_in, ISSUES_PATH) == []
        assert requests_to(stand_in, SUB_ISSUES_PATH) == []

    async def test_a_company_holding_health_data_makes_no_github_request(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        """Check that a company with health data is answered 201 and nothing, not even a token request, goes to GitHub.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
        sectors: List[JsonValue] = ["SC09"]
        response = await client.post(INTAKE_PATH, json=a_submission(company_sectors=sectors))
        assert response.status_code == 201
        assert response.json() == {"reference": "sub-0001", "status": "received"}
        assert stand_in.requests == []
        assert requests_to(stand_in, TOKEN_PATH) == []

    async def test_the_same_submission_sent_twice_gets_the_same_receipt_and_is_filed_once(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        """Check that the same submission sent twice gets the same receipt and is filed once, as two issues.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in GitHub server, which records the requests it receives.
        """
        first = await client.post(INTAKE_PATH, json=a_submission())
        second = await client.post(INTAKE_PATH, json=a_submission())
        assert first.status_code == second.status_code == 201
        assert first.json() == second.json()
        assert len(requests_to(stand_in, ISSUES_PATH)) == 2
