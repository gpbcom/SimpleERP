from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.models.requests.enums import RequestKind
from erp_devops.models.routing.security_term_catalog import SecurityTermCatalog
from erp_devops.service.routing.route_selector import RouteSelector


class TestRouteSelector:
    LEAK: str = "Anyone can read other companies' invoices with this link"

    def submission(
        self,
        text: str = "The total is shown in the wrong colour",
        examples: Optional[List[str]] = None,
        security: bool = False,
        sectors: Optional[List[str]] = None,
    ) -> IntakeSubmission:
        return IntakeSubmission(
            submission_id="sub-1",
            request=BugOrFeatureRequest(company="Acme", reporter="Jean", kind=RequestKind.BUG, text=text),
            examples=examples or [],
            security=security,
            company_sectors=sectors or [],
        )

    def selector(self, hds: bool = False) -> RouteSelector:
        path = Path(__file__).parents[3] / "conf" / "catalogs" / "security_terms.yaml"
        return RouteSelector(IntakeConfig(hds_certified_model_path=hds), SecurityTermCatalog.load(path))

    def test_an_ordinary_report_is_a_public_issue(self) -> None:
        assert self.selector().select(self.submission()) == IntakeRoute.PUBLIC_ISSUE

    def test_a_report_flagged_as_security_is_a_private_advisory(self) -> None:
        assert self.selector().select(self.submission(security=True)) == IntakeRoute.PRIVATE_ADVISORY

    def test_a_security_term_in_the_text_makes_it_a_private_advisory(self) -> None:
        assert self.selector().select(self.submission(text=self.LEAK)) == IntakeRoute.PRIVATE_ADVISORY

    def test_a_security_term_in_an_example_makes_it_a_private_advisory(self) -> None:
        assert self.selector().select(self.submission(examples=[self.LEAK])) == IntakeRoute.PRIVATE_ADVISORY

    def test_a_security_term_is_found_whatever_its_case(self) -> None:
        selector = RouteSelector(IntakeConfig(), SecurityTermCatalog(terms=["leak"]))

        assert selector.select(self.submission(text="A DATA LEAK")) == IntakeRoute.PRIVATE_ADVISORY

    def test_a_medical_practice_goes_to_a_person(self) -> None:
        assert self.selector().select(self.submission(sectors=["SC09"])) == IntakeRoute.PERSON

    def test_a_health_company_with_a_security_report_still_goes_to_a_person(self) -> None:
        submission = self.submission(text=self.LEAK, security=True, sectors=["SC09"])

        assert self.selector().select(submission) == IntakeRoute.PERSON

    @pytest.mark.parametrize(
        ("security", "route"),
        [(False, IntakeRoute.PUBLIC_ISSUE), (True, IntakeRoute.PRIVATE_ADVISORY)],
    )
    def test_a_health_company_follows_the_usual_routes_with_an_hds_certified_path(
        self, security: bool, route: IntakeRoute
    ) -> None:
        submission = self.submission(security=security, sectors=["SC09"])

        assert self.selector(hds=True).select(submission) == route

    def test_a_company_of_another_sector_is_not_sent_to_a_person(self) -> None:
        assert self.selector().select(self.submission(sectors=["SC01"])) == IntakeRoute.PUBLIC_ISSUE

    def test_the_health_sectors_come_from_the_configuration(self) -> None:
        selector = RouteSelector(IntakeConfig(health_sectors=["SC12"]), SecurityTermCatalog(terms=["leak"]))

        assert selector.select(self.submission(sectors=["SC12"])) == IntakeRoute.PERSON
        assert selector.select(self.submission(sectors=["SC09"])) == IntakeRoute.PUBLIC_ISSUE
