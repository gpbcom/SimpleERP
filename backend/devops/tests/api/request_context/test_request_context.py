from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Callable, Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.utils.log_context.log_context import LogContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId
from tests.api.request_context.helpers import FAILURE_TEXT, build_probe, build_real, call


class TestRequestContext:
    def messages(self, caplog: pytest.LogCaptureFixture) -> str:
        return "\n".join(f"{record.getMessage()} {record.args}" for record in caplog.records)

    def test_the_headers_and_the_pattern_are_the_documented_ones(self) -> None:
        assert RequestContextMiddleware.REQUEST_HEADER == "X-Request-ID"
        assert RequestContextMiddleware.COMPANY_HEADER == "X-SimpleERP-Company"
        assert RequestContextMiddleware.ACCEPTED_PATTERN == r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"

    @pytest.mark.parametrize("request_id", ["req-1", "a", "A.b_c:d-e", "9" * 10, "x" * 128])
    async def test_an_accepted_request_id_is_kept_and_sent_back(
        self, request_id: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": request_id})
        assert response.headers["X-Request-ID"] == request_id
        assert seen[0]["request"] == request_id

    async def test_a_missing_request_id_is_replaced_by_a_new_hexadecimal_one(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        response = await call(build_probe(seen, logger), "/v1/things")
        assert re.fullmatch(r"[0-9a-f]{32}", response.headers["X-Request-ID"])
        assert seen[0]["request"] == response.headers["X-Request-ID"]

    async def test_two_requests_without_an_id_get_two_ids(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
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
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": rejected})
        assert response.headers["X-Request-ID"] != rejected
        assert re.fullmatch(r"[0-9a-f]{32}", response.headers["X-Request-ID"])
        assert seen[0]["request"] == response.headers["X-Request-ID"]

    @pytest.mark.parametrize("rejected", ["bad id", "x" * 129, "semi;colon", "-leading-dash"])
    async def test_a_rejected_request_id_is_never_logged(
        self, rejected: str, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.DEBUG)
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": rejected})
        assert rejected not in self.messages(caplog)

    async def test_the_inner_application_gets_one_request_id_header_which_is_the_bound_id(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "req-1"})
        assert seen[0]["inner-request-ids"] == "req-1"

    async def test_the_inner_application_gets_the_new_id_when_the_incoming_one_is_refused(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        response = await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "bad id"})
        assert seen[0]["inner-request-ids"] == response.headers["X-Request-ID"]

    async def test_the_inner_application_gets_a_request_id_header_when_none_was_sent(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        response = await call(build_probe(seen, logger), "/v1/things")
        assert seen[0]["inner-request-ids"] == response.headers["X-Request-ID"]

    async def test_an_accepted_company_is_bound(self, seen: List[Dict[str, str]], logger: logging.Logger) -> None:
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": "C-12"})
        assert seen[0]["company"] == "C-12"

    @pytest.mark.parametrize("rejected", ["", "   ", "bad company", "x" * 129, "semi;colon"])
    async def test_a_refused_company_is_not_bound(
        self, rejected: str, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": rejected})
        assert seen[0]["company"] == "-"

    async def test_a_request_without_a_company_binds_a_dash(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        await call(build_probe(seen, logger), "/v1/things")
        assert seen[0]["company"] == "-"

    async def test_a_company_is_never_logged_by_the_middleware(
        self, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.DEBUG)
        await call(build_probe(seen, logger), "/v1/things", {"X-SimpleERP-Company": "C-secret-77"})
        assert "C-secret-77" not in self.messages(caplog)

    async def test_the_feature_and_the_endpoint_of_the_matched_route_are_bound_before_the_endpoint_runs(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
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
        tmp_path: Path,
        written: Callable[[], List[Dict[str, JsonValue]]],
    ) -> None:
        await call(build_real(tmp_path), path)
        starts = [line for line in written() if str(line["message"]).startswith("Start")]
        assert starts
        assert {(line["feature"], line["endpoint"]) for line in starts} == {(feature, endpoint)}

    async def test_an_unknown_path_binds_no_feature_and_no_endpoint(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        response = await call(build_probe(seen, logger), "/v1/unknown")
        assert response.status_code == 404
        assert (seen[0]["feature"], seen[0]["endpoint"]) == ("-", "-")

    async def test_an_unknown_path_still_gets_a_request_id(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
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
        response = await call(build_probe(seen, logger), path, {"X-Request-ID": "req-mount"})
        assert response.status_code == 200
        assert (seen[0]["feature"], seen[0]["endpoint"], seen[0]["request"]) == ("-", endpoint, "req-mount")

    async def test_the_previous_context_is_restored_after_a_nested_call(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        token = LogContext.enter(CompanyId(value="C-outer"), RequestId(value="outer"), "audit", "list_audit")
        try:
            await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "inner"})
            assert LogContext.tags() == {
                "company": "C-outer",
                "request": "outer",
                "feature": "audit",
                "endpoint": "list_audit",
            }
        finally:
            LogContext.leave(token)

    async def test_the_context_is_unbound_again_after_a_request(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        await call(build_probe(seen, logger), "/v1/things", {"X-Request-ID": "req-1"})
        assert LogContext.request() is None

    async def test_a_failure_is_raised_again_and_the_previous_context_is_restored(
        self, seen: List[Dict[str, str]], logger: logging.Logger
    ) -> None:
        token = LogContext.enter(None, RequestId(value="outer"), None, None)
        try:
            with pytest.raises(RuntimeError):
                await call(build_probe(seen, logger), "/v1/things/failing")
            assert LogContext.tags()["request"] == "outer"
        finally:
            LogContext.leave(token)

    async def test_a_failure_is_logged_at_error_by_its_type_and_never_by_its_text(
        self, seen: List[Dict[str, str]], logger: logging.Logger, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.DEBUG)
        with pytest.raises(RuntimeError):
            await call(build_probe(seen, logger), "/v1/things/failing")
        errors = [record for record in caplog.records if record.levelno == logging.ERROR and record.name == logger.name]
        assert len(errors) == 1
        assert "RuntimeError" in errors[0].getMessage()
        assert FAILURE_TEXT not in self.messages(caplog)
