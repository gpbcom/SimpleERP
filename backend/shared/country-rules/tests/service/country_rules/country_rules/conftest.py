from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_country_rules.service.country_rules.country_rules import CountryRules
from erp_country_rules.storage.country_packs.country_pack import CountryPackRepository
from erp_models.configuration.country_rules_configs.country_rules_config import CountryRulesConfig


@pytest.fixture
def country_rules() -> CountryRules:
    return CountryRules(CountryPackRepository(CountryRulesConfig(packs_dir=Path(__file__).parent / "packs")))
