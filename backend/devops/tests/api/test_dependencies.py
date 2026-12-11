from __future__ import annotations

from logging import getLogger
from typing import Callable

import pytest
from fastapi import FastAPI, HTTPException, Request
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_devops.api.dependencies import (
    get_audit_query,
    get_audit_service,
    get_company,
    get_copy_service,
    get_cost_service,
    get_devops_agent_service,
    get_health_service,
    get_logger,
    get_quality_service,
    get_reference,
    get_request_service,
    get_run_id,
    get_user_feature_service,
    get_user_ticket_service,
    get_voter,
    get_vulnerability_case_service,
)
from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.platform.audit.query import AuditQuery
from erp_models.schema.requests.request.vote.exceptions import SERequestVoteQueryInvalidVoter


class TestDependencies:
    def a_request(self, application: FastAPI) -> Request:
        return Request({"type": "http", "app": application, "headers": []})

    @pytest.mark.parametrize(
        ("provider", "name"),
        [
            (get_logger, "logger"),
            (get_health_service, "health_service"),
            (get_request_service, "request_service"),
            (get_user_ticket_service, "user_ticket_service"),
            (get_user_feature_service, "user_feature_service"),
            (get_devops_agent_service, "devops_agent_service"),
            (get_audit_service, "audit_service"),
            (get_copy_service, "copy_service"),
            (get_cost_service, "cost_service"),
            (get_quality_service, "quality_service"),
            (get_vulnerability_case_service, "vulnerability_case_service"),
        ],
    )
    def test_each_provider_hands_out_what_the_factory_stored(
        self, provider: Callable[[Request], JsonValue], name: str
    ) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert provider(self.a_request(application)) is getattr(application.state, name)

    @pytest.mark.parametrize(
        ("provider", "name"),
        [
            (get_copy_service, "copy_service"),
            (get_cost_service, "cost_service"),
            (get_quality_service, "quality_service"),
            (get_vulnerability_case_service, "vulnerability_case_service"),
        ],
    )
    def test_a_new_provider_hands_out_the_service_of_a_bare_state(
        self, provider: Callable[[Request], JsonValue], name: str
    ) -> None:
        application = FastAPI()
        sentinel = object()
        setattr(application.state, name, sentinel)
        assert provider(self.a_request(application)) is sentinel

    @pytest.mark.parametrize("name", ["copy_service", "cost_service", "quality_service", "vulnerability_case_service"])
    def test_the_factory_stores_the_new_services_on_the_state(self, name: str) -> None:
        assert getattr(AppFactory(DevOpsConfig()).build().state, name) is not None

    def a_request_with_company(self, application: FastAPI, value: str) -> Request:
        headers = [(b"x-simpleerp-company", value.encode("utf-8"))]
        return Request({"type": "http", "app": application, "headers": headers})

    def test_the_company_is_read_and_stripped(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        company = get_company(self.a_request_with_company(application, "  acme "))
        assert isinstance(company, CompanyId)
        assert str(company) == "acme"
        assert company == CompanyId(value="acme")

    def test_a_missing_company_is_refused(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        with pytest.raises(HTTPException) as caught:
            get_company(self.a_request(application))
        assert caught.value.status_code == 403
        assert caught.value.detail == "SECompanyMissing"

    def test_a_blank_company_is_refused(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        with pytest.raises(HTTPException) as caught:
            get_company(self.a_request_with_company(application, "   "))
        assert caught.value.status_code == 403

    def test_two_requests_of_one_application_share_the_same_service(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert get_request_service(self.a_request(application)) is get_request_service(self.a_request(application))

    def test_the_run_id_is_typed_and_stripped(self) -> None:
        run_id = get_run_id("  run-0001 ", getLogger("devops.tests"))
        assert isinstance(run_id, RecordId)
        assert str(run_id) == "run-0001"

    def test_a_blank_run_id_is_not_found(self) -> None:
        with pytest.raises(SEReadNotFoundError):
            get_run_id("   ", getLogger("devops.tests"))

    def test_the_reference_is_typed_and_stripped(self) -> None:
        reference = get_reference(" src/app.py ", getLogger("devops.tests"))
        assert isinstance(reference, RecordId)
        assert str(reference) == "src/app.py"

    def test_a_blank_reference_is_not_found(self) -> None:
        with pytest.raises(SEReadNotFoundError):
            get_reference("", getLogger("devops.tests"))

    def test_the_voter_is_typed_and_stripped(self) -> None:
        voter = get_voter(getLogger("devops.tests"), " C-12 ")
        assert isinstance(voter, CompanyId)
        assert str(voter) == "C-12"

    def test_no_voter_stays_none(self) -> None:
        assert get_voter(getLogger("devops.tests"), None) is None

    def test_a_blank_voter_is_refused(self) -> None:
        with pytest.raises(SERequestVoteQueryInvalidVoter):
            get_voter(getLogger("devops.tests"), "   ")

    def test_the_audit_query_is_built_from_its_parts(self) -> None:
        query = get_audit_query(getLogger("devops.tests"), None, 313, "run-0001", None, None, 2, 10)
        assert isinstance(query, AuditQuery)
        assert (query.request, str(query.run_id), query.offset, query.limit) == (313, "run-0001", 2, 10)

    def test_an_audit_query_that_the_model_refuses_is_a_422(self) -> None:
        with pytest.raises(HTTPException) as caught:
            get_audit_query(
                getLogger("devops.tests"), None, None, None, "2026-12-02T00:00:00+00:00", "2026-12-01T00:00:00+00:00"
            )
        assert caught.value.status_code == 422

    def test_the_factory_adds_the_request_context_middleware(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert RequestContextMiddleware in [middleware.cls for middleware in application.user_middleware]
