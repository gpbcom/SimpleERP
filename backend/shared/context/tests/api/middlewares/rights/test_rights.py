from __future__ import annotations

import pytest

from erp_context.api.middlewares.rights import RightsGuard
from erp_context.service.company_context.company_context import CompanyContextService
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.context.enums import RefusalReason
from erp_models.exceptions.errors import SEAccessDeniedError, SEAccessNoCompanyError
from tests.api.allow_action_policy.allow_action_policy import AllowActionPolicy
from tests.api.middlewares.rights.helpers import OTHER_COMPANY_ID, a_record, build_rights


class TestRightsGuard:
    """Test the behaviour of ``RightsGuard``."""

    def test_a_check_passes_when_the_action_is_allowed(
        self, catalog: RefusalCatalog, bound_context: CompanyContextService
    ) -> None:
        """Check that a check passes when the action is allowed.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
            bound_context (CompanyContextService): The ``bound_context`` value.
        """
        guard = RightsGuard(build_rights([AllowActionPolicy("invoice.read")], catalog), bound_context)
        assert guard.check("invoice.read", a_record()) is None

    def test_a_check_raises_access_denied_when_no_policy_allows(
        self, catalog: RefusalCatalog, bound_context: CompanyContextService
    ) -> None:
        """Check that a check raises access denied when no policy allows.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
            bound_context (CompanyContextService): The ``bound_context`` value.
        """
        guard = RightsGuard(build_rights([], catalog), bound_context)
        with pytest.raises(SEAccessDeniedError) as raised:
            guard.check("invoice.read", a_record())
        assert raised.value.reason == RefusalReason.NO_POLICY

    def test_a_check_raises_access_denied_for_a_record_of_another_company(
        self, catalog: RefusalCatalog, bound_context: CompanyContextService
    ) -> None:
        """Check that a check raises access denied for a record of another company.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
            bound_context (CompanyContextService): The ``bound_context`` value.
        """
        guard = RightsGuard(build_rights([AllowActionPolicy("invoice.read")], catalog), bound_context)
        with pytest.raises(SEAccessDeniedError) as raised:
            guard.check("invoice.read", a_record(OTHER_COMPANY_ID))
        assert raised.value.reason == RefusalReason.OTHER_COMPANY

    def test_a_check_without_a_bound_context_raises_no_company(
        self, catalog: RefusalCatalog, context_service: CompanyContextService
    ) -> None:
        """Check that a check without a bound context raises no company.

        Args:
            catalog (RefusalCatalog): The ``catalog`` fixture.
            context_service (CompanyContextService): The ``context_service`` value.
        """
        guard = RightsGuard(build_rights([AllowActionPolicy("invoice.read")], catalog), context_service)
        with pytest.raises(SEAccessNoCompanyError):
            guard.check("invoice.read", a_record())
