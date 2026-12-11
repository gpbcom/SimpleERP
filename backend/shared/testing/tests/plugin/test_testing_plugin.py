from __future__ import annotations

import json
import logging
import urllib.request

import psycopg

from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId
from erp_models.ids.user_id import UserId
from erp_models.testing.stand_in.answer import StandInAnswer
from erp_models.testing.stand_in.enums import HttpMethod
from erp_models.testing.stand_in.route import StandInRoute
from erp_models.testing.synthetic.catalog import SyntheticCatalog
from erp_models.testing.synthetic.company import SyntheticCompany
from erp_models.testing.synthetic.user import SyntheticUser
from erp_testing.context.synthetic_company_context import SyntheticCompanyContext
from erp_testing.logs.log_capture import LogCapture
from erp_testing.postgres.postgres_container import PostgresContainer
from erp_testing.stand_in.stand_in_server import StandInServer
from erp_testing.synthetic.company_builder import CompanyBuilder
from erp_testing.synthetic.user_builder import UserBuilder


class TestTestingPlugin:
    """The tests of the fixtures that ``TestingPlugin`` gives to every test."""

    def test_the_stand_in_server_fixture_gives_a_started_server(self, stand_in_server: StandInServer) -> None:
        """Check that the ``stand_in_server`` fixture gives a server that is started and has an HTTP address.

        Args:
            stand_in_server (StandInServer): The fixture under test.
        """
        assert stand_in_server.url.startswith("http://")

    def test_a_route_without_an_answer_replies_with_the_empty_value_of_its_model(
        self, stand_in_server: StandInServer
    ) -> None:
        """Check that a route given no answer replies 200 with its model's empty value.

        Args:
            stand_in_server (StandInServer): The fixture under test.
        """
        stand_in_server.route(StandInRoute(method=HttpMethod.GET, path="/answers", model=StandInAnswer))

        with urllib.request.urlopen(f"{stand_in_server.url}/answers", timeout=5) as response:
            body = json.loads(response.read())

        assert response.status == 200
        assert StandInAnswer.model_validate(body) == StandInAnswer()

    def test_a_many_route_without_an_answer_replies_with_an_empty_list(self, stand_in_server: StandInServer) -> None:
        """Check that a ``many`` route given no answer replies with an empty list.

        Args:
            stand_in_server (StandInServer): The fixture under test.
        """
        stand_in_server.route(StandInRoute(method=HttpMethod.GET, path="/answers", model=StandInAnswer, many=True))

        with urllib.request.urlopen(f"{stand_in_server.url}/answers", timeout=5) as response:
            assert json.loads(response.read()) == []

    def test_the_synthetic_catalog_fixture_is_the_shipped_catalog(self, synthetic_catalog: SyntheticCatalog) -> None:
        """Check that the ``synthetic_catalog`` fixture is the catalog the package ships.

        Args:
            synthetic_catalog (SyntheticCatalog): The fixture under test.
        """
        assert synthetic_catalog == SyntheticCatalog.load(SyntheticCatalog.DEFAULT_PATH)

    def test_the_company_builder_builds_a_company_of_the_first_sector(
        self, company_builder: CompanyBuilder, synthetic_catalog: SyntheticCatalog
    ) -> None:
        """Check that the ``company_builder`` fixture builds a company of the catalog's first sector.

        Args:
            company_builder (CompanyBuilder): The fixture under test.
            synthetic_catalog (SyntheticCatalog): The catalog the builder draws from.
        """
        assert company_builder.build().sector == synthetic_catalog.sectors[0]

    def test_the_user_builder_builds_a_user_on_the_catalog_domain(
        self, user_builder: UserBuilder, synthetic_catalog: SyntheticCatalog
    ) -> None:
        """Check that the ``user_builder`` fixture builds a user whose email is on the catalog's domain.

        Args:
            user_builder (UserBuilder): The fixture under test.
            synthetic_catalog (SyntheticCatalog): The catalog the builder draws from.
        """
        user = user_builder.build()

        assert isinstance(user, SyntheticUser)
        assert user.email.endswith(f"@{synthetic_catalog.email_domain}")

    def test_the_company_context_fixture_is_the_current_context(self, company_context: SyntheticCompanyContext) -> None:
        """Check that the ``company_context`` fixture sets its context as the current request context.

        Args:
            company_context (SyntheticCompanyContext): The fixture under test.
        """
        current = RequestContextStore().get()

        assert current is not None
        assert current == company_context.context

    def test_the_company_context_fixture_belongs_to_a_synthetic_company(
        self, company_context: SyntheticCompanyContext
    ) -> None:
        """Check that the ``company_context`` fixture is a synthetic company context whose user has a company.

        Args:
            company_context (SyntheticCompanyContext): The fixture under test.
        """
        assert isinstance(company_context, SyntheticCompanyContext)
        assert company_context.context.user.company_id is not None

    def test_the_company_context_fixture_user_belongs_to_the_context_company(
        self, company_context: SyntheticCompanyContext
    ) -> None:
        """Check that the user of the context belongs to the company of the context, so that no test mixes companies.

        Args:
            company_context (SyntheticCompanyContext): The fixture under test.
        """
        assert company_context.user.company_id == company_context.company.id
        assert company_context.company.id == company_context.context.user.company_id

    def test_the_company_context_fixture_holds_typed_ids(self, company_context: SyntheticCompanyContext) -> None:
        """Check that the context holds typed company, user and request ids, never plain text.

        Args:
            company_context (SyntheticCompanyContext): The fixture under test.
        """
        assert isinstance(company_context.company.id, CompanyId)
        assert isinstance(company_context.user.id, UserId)
        assert isinstance(company_context.context.user.user_id, UserId)
        assert isinstance(company_context.context.request_id, RequestId)

    def test_the_log_capture_fixture_captures_a_line_logged_in_the_test(self, log_capture: LogCapture) -> None:
        """Check that the ``log_capture`` fixture captures a line logged during the test, at its level.

        Args:
            log_capture (LogCapture): The fixture under test.
        """
        logging.getLogger("erp_testing_plugin_test").warning("A synthetic line %d.", 7)

        assert log_capture.contains("A synthetic line 7.", logging.WARNING)

    def test_the_postgres_server_fixture_answers_a_query(self, postgres_server: PostgresContainer) -> None:
        """Check that the ``postgres_server`` fixture gives a real server that answers a query.

        Args:
            postgres_server (PostgresContainer): The fixture under test.
        """
        connection = postgres_server.connection

        with psycopg.connect(
            host=connection.host, port=connection.port, dbname=connection.database, user=connection.user
        ) as session:
            assert session.execute("select 1").fetchone() == (1,)

    def test_the_synthetic_company_type_is_the_one_the_builders_give(self, company_builder: CompanyBuilder) -> None:
        """Check that the company builder gives a ``SyntheticCompany``.

        Args:
            company_builder (CompanyBuilder): The fixture under test.
        """
        assert isinstance(company_builder.build(), SyntheticCompany)
