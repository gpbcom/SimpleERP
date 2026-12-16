from __future__ import annotations

from typing import Callable, Dict, List

from fastapi import FastAPI
from pydantic import JsonValue

from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.middlewares.context.helpers import build_real, call


class TestRequestContextFailure:
    """The tests of the answer and the log of an unexpected failure behind the request context middleware.

    Attributes:
        REQUEST (str): The request id sent with each failing call.
    """

    REQUEST = "fail-0003"

    def failing(self, config: DevOpsConfig) -> FastAPI:
        """Build the real application with one extra route that always fails.

        Args:
            config (DevOpsConfig): The configuration of the test service.

        Returns:
            The application with the route ``/v1/boom``.
        """
        application = build_real(config)
        application.add_api_route("/v1/boom", self.boom, tags=["things"], name="break-things")
        return application

    async def boom(self) -> Dict[str, str]:
        """Fail with a text no response may hold.

        Returns:
            Nothing, because it always raises.

        Raises:
            RuntimeError: Always, with a secret text.
        """
        raise RuntimeError("secret-failure-text")

    async def test_an_unexpected_failure_answers_500_with_the_request_id_sent(
        self, devops_config: DevOpsConfig
    ) -> None:
        """Check that an unexpected failure is answered with 500, the request id sent and none of the failure text.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
        """
        response = await call(
            self.failing(devops_config), "/v1/boom", {"X-Request-ID": self.REQUEST}, raise_errors=False
        )
        assert response.status_code == 500
        assert response.headers["X-Request-ID"] == self.REQUEST
        assert "secret-failure-text" not in response.text

    async def test_an_unexpected_failure_without_a_request_id_gets_a_new_one(self, devops_config: DevOpsConfig) -> None:
        """Check that an unexpected failure without a request id is answered with 500 and a new 32-character id.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
        """
        response = await call(self.failing(devops_config), "/v1/boom", raise_errors=False)
        assert response.status_code == 500
        assert len(response.headers["X-Request-ID"]) == 32

    async def test_the_failure_is_logged_with_the_request_of_the_failed_call(
        self, devops_config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        """Check that every line that reports the failure carries the request id of the failed call.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        await call(self.failing(devops_config), "/v1/boom", {"X-Request-ID": self.REQUEST}, raise_errors=False)
        failures = [line for line in written() if "The request failed with" in str(line["message"])]
        assert failures
        assert {line["request"] for line in failures} == {self.REQUEST}
