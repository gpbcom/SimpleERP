from __future__ import annotations

import importlib
import importlib.util
from enum import StrEnum
from typing import List, Tuple

import pytest
from pydantic import BaseModel

MODELS: List[Tuple[str, str]] = [
    ("erp_models.configuration.config_sections.config_section", "ConfigSection"),
    ("erp_models.configuration.platform_configs.platform_config", "PlatformConfig"),
    ("erp_models.configuration.context_configs.context_config", "ContextConfig"),
    ("erp_models.configuration.country_rules_configs.country_rules_config", "CountryRulesConfig"),
    ("erp_models.context.request_contexts.request_context", "RequestContext"),
    ("erp_models.context.user_contexts.user_context", "UserContext"),
    ("erp_models.context.record_refs.record_ref", "RecordRef"),
    ("erp_models.context.rights_decisions.rights_decision", "RightsDecision"),
    ("erp_models.catalogs.refusals.refusal_catalog", "RefusalCatalog"),
    ("erp_models.catalogs.refusals.refusal_code", "RefusalCode"),
    ("erp_models.catalogs.countries.country_pack", "CountryPack"),
    ("erp_models.catalogs.countries.country_rule", "CountryRule"),
    ("erp_models.catalogs.rule_versions.rule_version", "RuleVersion"),
    ("erp_models.schema.problems.problem_details", "ProblemDetails"),
    ("erp_models.schema.problems.problem", "Problem"),
    ("erp_models.schema.health_status.health_status", "HealthStatus"),
    ("erp_models.schema.budget_checks.budget_check", "BudgetCheck"),
    ("erp_models.schema.reservations.reservation", "Reservation"),
    ("erp_models.schema.paid_calls.paid_call", "PaidCall"),
    ("erp_models.schema.settlements.settlement", "Settlement"),
    ("erp_models.outputs.contracts.contract_change", "ContractChange"),
    ("erp_models.outputs.contracts.contract_report", "ContractReport"),
    ("erp_models.events.usage_events.usage_event", "UsageEvent"),
    ("erp_models.testing.postgres.postgres_connection", "PostgresConnection"),
    ("erp_models.testing.postgres.postgres_server_config", "PostgresServerConfig"),
    ("erp_models.testing.stand_in.stand_in_answer", "StandInAnswer"),
    ("erp_models.testing.stand_in.stand_in_request", "StandInRequest"),
    ("erp_models.testing.stand_in.stand_in_route", "StandInRoute"),
    ("erp_models.testing.synthetic.synthetic_catalog", "SyntheticCatalog"),
    ("erp_models.testing.synthetic.synthetic_company", "SyntheticCompany"),
    ("erp_models.testing.synthetic.synthetic_user", "SyntheticUser"),
]

ENUMS: List[Tuple[str, str]] = [
    ("erp_models.context.enums", "PolicyEffect"),
    ("erp_models.context.enums", "RefusalReason"),
    ("erp_models.schema.health_status.enums", "HealthState"),
    ("erp_models.outputs.contracts.enums", "ContractChangeKind"),
    ("erp_models.testing.stand_in.enums", "HttpMethod"),
]

ERRORS: List[str] = [
    "SEAccessDeniedError",
    "SEAccessNoCompanyError",
    "SEAccessNoUserError",
    "SECountryRulesError",
    "SECountryRuleNotFoundError",
    "SECountryRuleNotInForceError",
    "SECountryPackNotFoundError",
    "SEMeteringError",
    "SEMeteringBudgetExhaustedError",
    "SEMeteringReservationRefusedError",
    "SEMeteringServerUnavailableError",
    "SEMeteringUsageEventNotWrittenError",
    "SEOutboxError",
    "SEOutboxPublishError",
    "SEOutboxStoreError",
    "SEOpenApiDocumentError",
    "SEOpenApiDocumentUnreadableError",
    "SEAppConfigError",
    "SEAppConfigInvalidError",
    "SEAppConfigUnreadableError",
    "SEAppConfigMissingDefaultError",
    "SEAppConfigUnknownOverrideError",
    "SELoggingSetupError",
    "SELoggingConfigInvalidError",
    "SELoggingConfigUnreadableError",
]

OLD_PACKAGES: List[str] = [
    "erp_config.models",
    "erp_context.models",
    "erp_country_rules.models",
    "erp_logging.models",
    "erp_metering.models",
    "erp_outbox.models",
    "erp_testing.models",
    "erp_platform.models",
]


class TestMovedModels:
    def gone(self, name: str) -> bool:
        try:
            return importlib.util.find_spec(name) is None
        except ModuleNotFoundError:
            return True

    @pytest.mark.parametrize(("module", "name"), MODELS)
    def test_a_moved_model_is_a_pydantic_model_in_erp_models(self, module: str, name: str) -> None:
        cls = getattr(importlib.import_module(module), name)
        assert issubclass(cls, BaseModel)

    @pytest.mark.parametrize(("module", "name"), ENUMS)
    def test_a_moved_enum_is_a_str_enum_in_erp_models(self, module: str, name: str) -> None:
        cls = getattr(importlib.import_module(module), name)
        assert issubclass(cls, StrEnum)

    @pytest.mark.parametrize("name", ERRORS)
    def test_a_moved_error_family_is_exported_by_the_errors_package(self, name: str) -> None:
        cls = getattr(importlib.import_module("erp_models.exceptions.errors"), name)
        assert issubclass(cls, Exception)

    @pytest.mark.parametrize("package", OLD_PACKAGES)
    def test_an_old_models_package_is_gone(self, package: str) -> None:
        assert self.gone(package)

    @pytest.mark.parametrize(("module", "name"), MODELS)
    def test_a_moved_model_has_its_exceptions_package_beside_it(self, module: str, name: str) -> None:
        package = module.rsplit(".", 1)[0]
        assert importlib.import_module(f"{package}.exceptions") is not None
