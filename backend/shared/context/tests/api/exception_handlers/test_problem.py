from __future__ import annotations

import json

import pytest
from starlette.responses import JSONResponse

from erp_context.api.exception_handlers.problem import ProblemResponse
from erp_models.schema.problem.problem import Problem


class TestProblemResponse:
    """Test the behaviour of ``ProblemResponse``."""

    @pytest.fixture
    def problem(self) -> Problem:
        """Build the problem the response carries.

        Returns:
            Problem: The problem result.
        """
        return Problem(
            title="errors.no-company.title",
            status=401,
            detail="errors.no-company.why",
            code="CONTEXT-COMPANY-01",
            action="errors.no-company.action",
            reference="CONTEXT-COMPANY-01",
            instance="req-1",
        )

    def test_it_is_a_json_response(self, problem: Problem) -> None:
        """Check that it is a json response.

        Args:
            problem (Problem): The ``problem`` value.
        """
        assert isinstance(ProblemResponse.of(problem), JSONResponse)

    def test_the_media_type_is_problem_json(self, problem: Problem) -> None:
        """Check that the media type is problem json.

        Args:
            problem (Problem): The ``problem`` value.
        """
        response = ProblemResponse.of(problem)
        assert ProblemResponse.media_type == "application/problem+json"
        assert response.headers["content-type"].startswith("application/problem+json")

    def test_the_status_is_the_status_of_the_problem(self, problem: Problem) -> None:
        """Check that the status is the status of the problem.

        Args:
            problem (Problem): The ``problem`` value.
        """
        assert ProblemResponse.of(problem).status_code == problem.status

    def test_the_body_holds_each_field_of_the_problem(self, problem: Problem) -> None:
        """Check that the body holds each field of the problem.

        Args:
            problem (Problem): The ``problem`` value.
        """
        body = json.loads(ProblemResponse.of(problem).body)
        assert body == problem.model_dump(exclude_none=True)
        assert body["type"] == "about:blank"
        assert body["code"] == "CONTEXT-COMPANY-01"
        assert body["instance"] == "req-1"

    def test_an_absent_instance_is_left_out_of_the_body(self, problem: Problem) -> None:
        """Check that an absent instance is left out of the body.

        Args:
            problem (Problem): The ``problem`` value.
        """
        body = json.loads(ProblemResponse.of(problem.model_copy(update={"instance": None})).body)
        assert "instance" not in body
