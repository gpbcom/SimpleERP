from __future__ import annotations

from typing import List, Optional

import pytest

from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.profile import CompanyProfile


def a_profile(sectors: Optional[List[str]]) -> CompanyProfile:
    return CompanyProfile(company_id=CompanyId(value="C-1"), country="FR", sectors=sectors)


class TestHealthDataGuard:
    def test_a_health_company_is_refused_without_an_hds_certified_path(self) -> None:
        assert HealthDataGuard(["SC09"], False).allows(a_profile(["SC09"])) is False

    def test_a_health_company_is_allowed_on_an_hds_certified_path(self) -> None:
        assert HealthDataGuard(["SC09"], True).allows(a_profile(["SC09"])) is True

    def test_a_company_with_one_health_sector_among_others_is_refused(self) -> None:
        assert HealthDataGuard(["SC09"], False).allows(a_profile(["SC03", "SC09"])) is False

    @pytest.mark.parametrize("certified", [False, True])
    def test_a_company_with_no_health_sector_is_allowed(self, certified: bool) -> None:
        assert HealthDataGuard(["SC09"], certified).allows(a_profile(["SC03"])) is True

    @pytest.mark.parametrize("certified", [False, True])
    def test_a_company_with_an_empty_sector_list_is_allowed(self, certified: bool) -> None:
        assert HealthDataGuard(["SC09"], certified).allows(a_profile([])) is True

    @pytest.mark.parametrize("certified", [False, True])
    def test_a_company_with_unknown_sectors_is_refused_even_on_a_certified_path(self, certified: bool) -> None:
        assert HealthDataGuard(["SC09"], certified).allows(a_profile(None)) is False

    def test_every_configured_health_sector_is_covered(self) -> None:
        guard = HealthDataGuard(["SC09", "SC10"], False)
        assert guard.allows(a_profile(["SC10"])) is False
        assert guard.allows(a_profile(["SC11"])) is True
