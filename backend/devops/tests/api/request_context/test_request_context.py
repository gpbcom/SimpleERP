from __future__ import annotations

import logging
import re
from typing import Callable, Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.utils.log_context.context import LogContext
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId
from tests.api.request_context.helpers import FAILURE_TEXT, build_probe, build_real, call


class TestRequestContext:
    """The tests of the middleware that binds the request id, the company, the feature and the endpoint to the logs."""

    def messages(self, caplog: pytest.LogCaptureFixture) -> str:
        """Join the messages and arguments of every captured record.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.

        Returns:
            The text of all the records, one per line.
        """
        return "\n".join(f"{record.getMessage()} {record.args}" for record in caplog.records)

    def test_the_headers_and_the_pattern_are_the_documented_ones(self) -> None:
        """Check that the middleware reads the documented headers and accepts the documented identifier pattern."""
        assert RequestContextMiddleware.REQUEST_HEADER == "X-Request-ID"
        assert RequestContextMiddleware.COMPANY_HEADER == "X-SimpleERP-Company"
        assert RequestContextMiddleware.ACCEPTED_PATTERN == r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"

    @pytest.mark.parametrize("request_id", ["req-1", "a", "A.b_c:d-e", "9" * 10, "x" * 128])
    async def test_an_accepted_request_id_is_kept_and_sent_back(
        self, request_id: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a well-formed request id is bound unchanged and returned in the response header.

        Args:
            request_id (str): The request id to send.
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": request_id})
        assert response.headers["X-Request-ID"] == request_id
        assert seen[0]["request"] == request_id

    async def test_a_missing_request_id_is_replaced_by_a_new_hexadecimal_one(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a call without a request id gets a new 32-digit hexadecimal one, bound and returned.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/things")
        assert re.fullmatch(r"[0-9a-f]{32}", response.headers["X-Request-ID"])
        assert seen[0]["request"] == response.headers["X-Request-ID"]

    async def test_two_requests_without_an_id_get_two_ids(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that two calls without a request id get two different ids.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        application = build_probe(seen, logger)
        first = await call(application, "/v1/things")
        second = await call(application, "/v1/things")
        assert first.headers["X-Request-ID"] != second.headers["X-Request-ID"]

    @pytest.mark.parametrize(
        "rejected", ["", "   ", "x" * 129, "bad id", "-leading-dash", ".leading-dot", "semi;colon", "slash/slash"]
    )
    async def test_a_blank_over_long_or_badly_formed_request_id_is_replaced(
        self, rejected: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a blank, over-long or badly formed request id is replaced by a new hexadecimal one.

        Args:
            rejected (str): The refused request id.
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": rejected})
        assert response.headers["X-Request-ID"] != rejected
        assert re.fullmatch(r"[0-9a-f]{32}", response.headers["X-Request-ID"])
        assert seen[0]["request"] == response.headers["X-Request-ID"]

    @pytest.mark.parametrize("rejected", ["bad id", "x" * 129, "semi;colon", "-leading-dash"])
    async def test_a_rejected_request_id_is_never_logged(
        self, rejected: str, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a refused request id appears in no captured log record.

        Args:
            rejected (str): The refused request id.
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.set_level(logging.DEBUG)
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": rejected})
        assert rejected not in self.messages(caplog)

    async def test_the_inner_application_gets_one_request_id_header_which_is_the_bound_id(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that the inner application receives one ``X-Request-ID`` header, equal to the bound id.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "req-1"})
        assert seen[0]["inner-request-ids"] == "req-1"

    async def test_the_inner_application_gets_the_new_id_when_the_incoming_one_is_refused(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that the inner application receives the new id when the incoming one is refused.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "bad id"})
        assert seen[0]["inner-request-ids"] == response.headers["X-Request-ID"]

    async def test_the_inner_application_gets_a_request_id_header_when_none_was_sent(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that the inner application receives the generated id when the caller sent none.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/things")
        assert seen[0]["inner-request-ids"] == response.headers["X-Request-ID"]

    async def test_an_accepted_company_is_bound(self, seen: List[Dict[str, str]], logger: logging.Logger) -> None:
        """Check that a well-formed company header is bound as the company tag.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": "C-12"})
        assert seen[0]["company"] == "C-12"

    @pytest.mark.parametrize("rejected", ["", "   ", "bad company", "x" * 129, "semi;colon"])
    async def test_a_refused_company_is_not_bound(
        self, rejected: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a blank or badly formed company header leaves the company tag at a dash.

        Args:
            rejected (str): The refused company.
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": rejected})
        assert seen[0]["company"] == "-"

    async def test_a_request_without_a_company_binds_a_dash(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a call without a company header leaves the company tag at a dash.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things")
        assert seen[0]["company"] == "-"

    async def test_a_company_is_never_logged_by_the_middleware(
        self, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that the company of a call appears in no captured log record.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.set_level(logging.DEBUG)
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": "C-secret-77"})
        assert "C-secret-77" not in self.messages(caplog)

    async def test_the_feature_and_the_endpoint_of_the_matched_route_are_bound_before_the_endpoint_runs(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that the tag of the matched route and the name of its endpoint are bound as feature and endpoint.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things")
        assert (seen[0]["feature"], seen[0]["endpoint"]) == ("things", "list_things")

    @pytest.mark.parametrize(
        ("path", "feature", "endpoint"),
        [
            ("/v1/agent-runs?request=1", "agent-runs", "list_runs"),
            ("/v1/agent-rights?repository=gpbcom/SimpleERP", "agent-rights", "list_rights"),
        ],
    )
    async def test_the_feature_and_the_endpoint_are_bound_for_tags_set_on_the_decorators(
        self,
        path: str,
        feature: str,
        endpoint: str,
        devops_config: DevOpsConfig,
        written: Callable[[], List[Dict[str, JsonValue]]],
    ) -> None:
        """Check that every ``Start`` line of a real route carries the feature and the endpoint of its decorator.

        Args:
            path (str): The path to call.
            feature (str): The expected feature.
            endpoint (str): The expected endpoint.
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        await call(build_real(devops_config), path)
        starts = [line for line in written() if str(line["message"]).startswith("Start") and line["request"] != "-"]
        assert starts
        assert {(line["feature"], line["endpoint"]) for line in starts} == {(feature, endpoint)}

    async def test_an_unknown_path_binds_no_feature_and_no_endpoint(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that an unknown path is answered with 404 and binds a dash as feature and endpoint.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/unknown")
        assert response.status_code == 404
        assert (seen[0]["feature"], seen[0]["endpoint"]) == ("-", "-")

    async def test_an_unknown_path_still_gets_a_request_id(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that an unknown path still binds and returns the request id sent.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), "/v1/unknown", {"X-Request-ID": "req-404"})
        assert response.headers["X-Request-ID"] == "req-404"
        assert seen[0]["request"] == "req-404"

    @pytest.mark.parametrize(
        ("path", "endpoint"),
        [("/mcp/ping", "mcp"), ("/assistant/mcp/ping", "assistant/mcp"), ("/a2a/ping", "a2a")],
    )
    async def test_a_mounted_application_binds_its_mount_path_as_endpoint_and_no_feature(
        self, path: str, endpoint: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a call under a mount binds the mount path as endpoint, no feature and the request id.

        Args:
            path (str): The path to call.
            endpoint (str): The expected endpoint.
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        response = await call(build_probe(seen, logger), path, {"X-Request-ID": "req-mount"})
        assert response.status_code == 200
        assert (seen[0]["feature"], seen[0]["endpoint"], seen[0]["request"]) == ("-", endpoint, "req-mount")

    async def test_the_previous_context_is_restored_after_a_nested_call(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that the tags bound before a call are the same after it.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        token = LogContext.enter(
            LogTags(
                company=CompanyId(value="C-outer"),
                request=RequestId(value="outer"),
                feature="audit",
                endpoint="list_audit",
            )
        )
        try:
            await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "inner"})
            assert (LogContext.tags().company, LogContext.tags().request) == (
                CompanyId(value="C-outer"),
                RequestId(value="outer"),
            )
            assert (LogContext.tags().feature, LogContext.tags().endpoint) == ("audit", "list_audit")
        finally:
            LogContext.leave(token)

    async def test_the_context_is_unbound_again_after_a_request(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that no request id stays bound once the call is over.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "req-1"})
        assert LogContext.tags().request is None

    async def test_a_failure_is_raised_again_and_the_previous_context_is_restored(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        """Check that a failing route raises its exception again and that the tags bound before the call are restored.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
        """
        token = LogContext.enter(LogTags(request=RequestId(value="outer")))
        try:
            with pytest.raises(RuntimeError):
                await call(build_probe(seen, logger), "/v1/things/failing")
            assert LogContext.tags().request == RequestId(value="outer")
        finally:
            LogContext.leave(token)

    async def test_a_failure_is_logged_at_error_by_its_type_and_never_by_its_text(
        self, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a failure is logged once at ``ERROR`` with its type name, and that its text appears in no record.

        Args:
            seen (List[Dict[str, str]]): The list that records the tags of each call.
            logger (logging.Logger): The logger of the middleware.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.set_level(logging.DEBUG)
        with pytest.raises(RuntimeError):
            await call(build_probe(seen, logger), "/v1/things/failing")
        errors = [record for record in caplog.records if record.levelno == logging.ERROR and record.name == logger.name]
        assert len(errors) == 1
        assert "RuntimeError" in errors[0].getMessage()
        assert FAILURE_TEXT not in self.messages(caplog)
