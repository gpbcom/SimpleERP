# Graph Report - models

## Corpus Check
- 161 files · ~20,375 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1097 nodes · 2278 edges · 81 communities (32 shown, 49 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 30 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- erp_models/exceptions/__init__.py
- refusal_code.py
- configuration/exceptions/__init__.py
- postgres/exceptions/__init__.py
- problems/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- error_catalog.py
- FrozenErpModel
- codes
- SEInvalidEventEnvelopeException
- contracts/exceptions/__init__.py
- stand_in_answer.py
- money.py
- cursor_page.py
- paid_call.py
- PaidCall
- health_status.py
- stand_in_request.py
- RuleVersion
- utc_timestamp.py
- event_envelope.py
- usage_event.py
- settlement_exceptions.py
- UsageEvent
- CountryPack
- countries/exceptions/__init__.py
- request_context_exceptions.py
- user_context_exceptions.py
- CompanyId
- stand_in_route.py
- StandInRequest
- StandInRoute
- country_pack.py
- country_rule.py
- CountryRule
- context/exceptions/__init__.py
- SEInvalidModelException
- synthetic_user.py
- responses/metering/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- yaml_catalog.py
- opaque_id.py
- SyntheticCompany
- Money
- SEInvalidOpaqueIdException
- typing
- SEIdempotencyKeyInvalidValue
- ContractChangeKind

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 59 edges
2. `SEInvalidModelException` - 59 edges
3. `CompanyId` - 20 edges
4. `Money` - 20 edges
5. `SEError` - 16 edges
6. `PaidCall` - 15 edges
7. `RefusalCode` - 14 edges
8. `RefusalReason` - 14 edges
9. `YamlCatalog` - 12 edges
10. `SEInvalidPaidCallException` - 12 edges

## Surprising Connections (you probably didn't know these)
- `CountryPack` --uses--> `CountryRule`  [INFERRED]
  src/erp_models/catalogs/countries/country_pack.py → src/erp_models/catalogs/countries/country_rule.py
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/countries/country_rule.py → src/erp_models/catalogs/countries/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/countries/rule_version.py → src/erp_models/money/money.py
- `SEAccessError` --uses--> `RefusalReason`  [INFERRED]
  src/erp_models/exceptions/errors/access_errors.py → src/erp_models/context/enums.py
- `UserContext` --uses--> `CompanyId`  [INFERRED]
  src/erp_models/context/user_context.py → src/erp_models/ids/company_id.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (81 total, 49 thin omitted)

### Community 0 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (31): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+23 more)

### Community 1 - "refusal_code.py"
Cohesion: 0.05
Nodes (17): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+9 more)

### Community 2 - "configuration/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException (+6 more)

### Community 3 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 4 - "problems/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 5 - "synthetic/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+8 more)

### Community 6 - "error_catalog.py"
Cohesion: 0.09
Nodes (11): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference (+3 more)

### Community 7 - "FrozenErpModel"
Cohesion: 0.11
Nodes (10): ErpModel, FrozenErpModel, NoPayload, ContextConfig, CountryRulesConfig, ContractChange, ContractReport, BudgetCheck (+2 more)

### Community 8 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 9 - "SEInvalidEventEnvelopeException"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 10 - "contracts/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 11 - "stand_in_answer.py"
Cohesion: 0.13
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 12 - "money.py"
Cohesion: 0.17
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 13 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 14 - "paid_call.py"
Cohesion: 0.23
Nodes (8): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId

### Community 16 - "health_status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 17 - "stand_in_request.py"
Cohesion: 0.16
Nodes (6): HttpMethod, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 19 - "utc_timestamp.py"
Cohesion: 0.15
Nodes (3): SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 20 - "event_envelope.py"
Cohesion: 0.21
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 21 - "usage_event.py"
Cohesion: 0.29
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 22 - "settlement_exceptions.py"
Cohesion: 0.18
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 25 - "countries/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 26 - "request_context_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 27 - "user_context_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 29 - "stand_in_route.py"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 32 - "country_pack.py"
Cohesion: 0.27
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 33 - "country_rule.py"
Cohesion: 0.27
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 35 - "context/exceptions/__init__.py"
Cohesion: 0.36
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 36 - "SEInvalidModelException"
Cohesion: 0.25
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidModelException

### Community 37 - "synthetic_user.py"
Cohesion: 0.24
Nodes (4): EventEnvelope, RecordId, SyntheticCatalog, SyntheticUser

### Community 38 - "responses/metering/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 39 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

## Knowledge Gaps
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `refusal_code.py`, `problems/exceptions/__init__.py`, `error_catalog.py`, `money.py`, `cursor_page.py`, `paid_call.py`, `PaidCall`, `health_status.py`, `RuleVersion`, `utc_timestamp.py`, `event_envelope.py`, `usage_event.py`, `settlement_exceptions.py`, `UsageEvent`, `countries/exceptions/__init__.py`, `CompanyId`, `country_rule.py`, `CountryRule`, `context/exceptions/__init__.py`, `synthetic_user.py`, `yaml_catalog.py`, `opaque_id.py`, `SyntheticCompany`, `Money`, `typing`?**
  _High betweenness centrality (0.283) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyId` (e.g. with `RecordRef` and `UserContext`) actually correct?**
  _`CompanyId` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_models/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05759493670886076 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `country_pack.py`, `country_rule.py`, `configuration/exceptions/__init__.py`, `refusal_code.py`, `context/exceptions/__init__.py`, `erp_models/exceptions/__init__.py`, `error_catalog.py`, `responses/metering/exceptions/__init__.py`, `problems/exceptions/__init__.py`, `synthetic/exceptions/__init__.py`, `contracts/exceptions/__init__.py`, `paid_call.py`, `health_status.py`, `usage_event.py`, `settlement_exceptions.py`, `countries/exceptions/__init__.py`, `request_context_exceptions.py`, `user_context_exceptions.py`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Should `refusal_code.py` be split into smaller, more focused modules?**
  _Cohesion score 0.050721954831543875 - nodes in this community are weakly interconnected._
- **Why does `RefusalCode` connect `refusal_code.py` to `FrozenErpModel`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `configuration/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05048076923076923 - nodes in this community are weakly interconnected._