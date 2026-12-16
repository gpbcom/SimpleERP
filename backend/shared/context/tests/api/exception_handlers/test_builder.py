from __future__ import annotations

import pytest

from erp_context.api.exception_handlers.builder import ProblemBuilder
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.context.enums import RefusalReason
from erp_models.exceptions.errors import SEAccessError
from erp_models.ids.request_id import RequestId
from tests.api.middlewares.company.helpers import load_catalog


class TestProblemBuilder:
    """Test the behaviour of ``ProblemBuilder``."""

    @pytest.fixture
    def catalog(self) -> RefusalCatalog:
        """Load the catalogue the test reads.

        Returns:
            RefusalCatalog: The catalog result.
        """
        return load_catalog()

    @pytest.mark.parametrize("reason", list(RefusalReason))
    def test_a_problem_is_filled_from_the_catalogue_entry_of_the_reason(
        self, catalog: RefusalCatalog, reason: RefusalReason
    ) -> None:
        """Check that a problem is filled from the catalogue entry of the reason.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
            reason (RefusalReason): The refusal reason under test.
        """
        entry = catalog.code_for(reason)
        problem = ProblemBuilder(catalog).build(SEAccessError(reason, "A refusal."), RequestId(value="req-1"))
        assert problem.title == entry.title_key
        assert problem.detail == entry.why_key
        assert problem.code == entry.code
        assert problem.action == entry.action_key
        assert problem.reference == entry.reference
        assert problem.status == entry.status

    def test_the_instance_is_the_request_id(self, catalog: RefusalCatalog) -> None:
        """Check that the instance is the request id.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
        """
        problem = ProblemBuilder(catalog).build(
            SEAccessError(RefusalReason.NO_COMPANY, "A refusal."), RequestId(value="req-42")
        )
        assert problem.instance == "req-42"

    def test_a_missing_request_id_leaves_no_instance(self, catalog: RefusalCatalog) -> None:
        """Check that a missing request id leaves no instance.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
        """
        problem = ProblemBuilder(catalog).build(SEAccessError(RefusalReason.NO_USER, "A refusal."), None)
        assert problem.instance is None

    def test_the_type_is_about_blank(self, catalog: RefusalCatalog) -> None:
        """Check that the type is about blank.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
        """
        problem = ProblemBuilder(catalog).build(
            SEAccessError(RefusalReason.NO_USER, "A refusal."), RequestId(value="req-1")
        )
        assert problem.type == "about:blank"

    def test_the_error_message_never_reaches_the_problem(self, catalog: RefusalCatalog) -> None:
        """Check that the error message never reaches the problem.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
        """
        error = SEAccessError(RefusalReason.NO_COMPANY, "Bearer s3cr3t-token-value was refused.")
        problem = ProblemBuilder(catalog).build(error, RequestId(value="req-1"))
        assert "s3cr3t" not in problem.model_dump_json()
