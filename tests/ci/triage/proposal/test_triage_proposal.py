from __future__ import annotations

import json
from pathlib import Path
from typing import Iterator, Optional

import pytest

from tests.ci.triage.proposal.helpers import TOKEN, run_proposal, write_decision
from tests.ci.triage.proposal.stand_in_triage_service import StandInTriageService

TRIAGE = {"severity": "S2", "priority": "P1"}


@pytest.fixture
def service(request: pytest.FixtureRequest) -> Iterator[StandInTriageService]:
    stand_in = StandInTriageService(getattr(request, "param", None))
    stand_in.serve()
    yield stand_in
    stand_in.shut_down()


class TestTriageProposal:
    def test_the_proposal_reaches_the_record_with_the_body_and_the_bearer_token(
        self, tmp_path: Path, service: StandInTriageService
    ) -> None:
        result = run_proposal(write_decision(tmp_path, TRIAGE), service.url, TOKEN)
        assert result.returncode == 0, result.stderr
        assert len(service.requests) == 1
        request = service.requests[0]
        assert request["method"] == "POST"
        assert request["path"] == service.PATH
        assert json.loads(str(request["body"])) == {"ticket": 42, "severity": "S2", "priority": "P1"}
        headers = request["headers"]
        assert isinstance(headers, dict)
        assert headers["authorization"] == f"Bearer {TOKEN}"
        assert headers["content-type"] == "application/json"

    def test_no_proposal_means_no_call(self, tmp_path: Path, service: StandInTriageService) -> None:
        result = run_proposal(write_decision(tmp_path, None), service.url, TOKEN)
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip()
        assert not service.requests

    def test_no_proposal_needs_no_variables(self, tmp_path: Path) -> None:
        result = run_proposal(write_decision(tmp_path, None), None, None)
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip()

    @pytest.mark.parametrize(
        ("name", "url_kind", "token"),
        [
            ("DEVOPS_TRIAGE_URL", "missing", TOKEN),
            ("DEVOPS_TRIAGE_URL", "empty", TOKEN),
            ("DEVOPS_TRIAGE_TOKEN", "set", None),
            ("DEVOPS_TRIAGE_TOKEN", "set", ""),
        ],
    )
    def test_a_missing_url_or_token_stops_before_any_call(
        self, tmp_path: Path, service: StandInTriageService, name: str, url_kind: str, token: Optional[str]
    ) -> None:
        urls = {"set": service.url, "empty": "", "missing": None}
        url = urls[url_kind]
        result = run_proposal(write_decision(tmp_path, TRIAGE), url, token)
        assert result.returncode != 0
        assert name in result.stdout + result.stderr
        assert not service.requests

    @pytest.mark.parametrize("service", [[503, 201]], indirect=True)
    def test_a_503_then_a_201_succeeds_after_one_retry(self, tmp_path: Path, service: StandInTriageService) -> None:
        result = run_proposal(write_decision(tmp_path, TRIAGE), service.url, TOKEN)
        assert result.returncode == 0, result.stderr
        assert len(service.requests) == 2

    @pytest.mark.parametrize("service", [[503]], indirect=True)
    def test_four_503_answers_fail_after_three_retries(self, tmp_path: Path, service: StandInTriageService) -> None:
        result = run_proposal(write_decision(tmp_path, TRIAGE), service.url, TOKEN)
        assert result.returncode != 0
        assert len(service.requests) == 4

    @pytest.mark.parametrize("service", [[403]], indirect=True)
    def test_a_403_is_not_retried(self, tmp_path: Path, service: StandInTriageService) -> None:
        result = run_proposal(write_decision(tmp_path, TRIAGE), service.url, TOKEN)
        assert result.returncode != 0
        assert len(service.requests) == 1

    @pytest.mark.parametrize("service", [[201], [403], [503]], indirect=True)
    def test_the_token_is_never_printed(self, tmp_path: Path, service: StandInTriageService) -> None:
        result = run_proposal(write_decision(tmp_path, TRIAGE), service.url, TOKEN)
        assert TOKEN not in result.stdout
        assert TOKEN not in result.stderr
