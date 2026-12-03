# Graph Report - models

## Corpus Check
- 188 files · ~20,468 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1124 nodes · 2320 edges · 89 communities (31 shown, 58 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 69 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- erp_models/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- problems/exceptions/__init__.py
- postgres/exceptions/__init__.py
- refusal_code.py
- country_pack.py
- SEInvalidModelException
- YamlCatalog
- pydantic
- re
- user_context.py
- rule_version.py
- codes
- rights_decision.py
- money.py
- record_ref.py
- paid_call.py
- cursor_page.py
- event_envelope.py
- health_status.py
- Settlement
- usage_event.py
- typing
- country_rules_config.py
- EventEnvelope
- UsageEvent
- stand_in/exceptions/__init__.py
- stand_in_route.py
- StandInRequest
- StandInRoute
- stand_in_answer.py
- OpaqueId
- StandInAnswer
- idempotency_key.py
- CompanyId
- SEStandInServerError
- FrozenErpModel
- opaque_id.py
- Money
- HttpMethod

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 59 edges
2. `SEInvalidModelException` - 59 edges
3. `PaidCall` - 23 edges
4. `CompanyId` - 21 edges
5. `Money` - 20 edges
6. `SEError` - 16 edges
7. `RuleVersion` - 15 edges
8. `RefusalCode` - 14 edges
9. `RefusalReason` - 14 edges
10. `EventEnvelope` - 13 edges

## Surprising Connections (you probably didn't know these)
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/countries/country_rule.py → src/erp_models/catalogs/rule_versions/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/rule_versions/rule_version.py → src/erp_models/money/money/money.py
- `RightsDecision` --uses--> `RefusalReason`  [INFERRED]
  src/erp_models/context/rights_decisions/rights_decision.py → src/erp_models/context/enums.py
- `SEAccessError` --uses--> `RefusalReason`  [INFERRED]
  src/erp_models/exceptions/errors/access_errors.py → src/erp_models/context/enums.py
- `RecordRef` --uses--> `CompanyId`  [INFERRED]
  src/erp_models/context/record_refs/record_ref.py → src/erp_models/ids/company_ids/company_id.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (89 total, 58 thin omitted)

### Community 0 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (31): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+23 more)

### Community 1 - "synthetic/exceptions/__init__.py"
Cohesion: 0.05
Nodes (19): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+11 more)

### Community 2 - "problems/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+8 more)

### Community 3 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 4 - "refusal_code.py"
Cohesion: 0.07
Nodes (15): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+7 more)

### Community 5 - "country_pack.py"
Cohesion: 0.06
Nodes (13): CountryPack, CountryRule, SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule (+5 more)

### Community 6 - "SEInvalidModelException"
Cohesion: 0.06
Nodes (13): SEInvalidModelException, ContractChange, ContractReport, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges (+5 more)

### Community 7 - "YamlCatalog"
Cohesion: 0.07
Nodes (12): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction (+4 more)

### Community 8 - "pydantic"
Cohesion: 0.09
Nodes (10): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, BudgetCheck (+2 more)

### Community 9 - "re"
Cohesion: 0.09
Nodes (7): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 10 - "user_context.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 11 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 12 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 13 - "rights_decision.py"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 14 - "money.py"
Cohesion: 0.17
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 15 - "record_ref.py"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 16 - "paid_call.py"
Cohesion: 0.23
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 17 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 18 - "event_envelope.py"
Cohesion: 0.24
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 19 - "health_status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 21 - "Settlement"
Cohesion: 0.21
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 22 - "usage_event.py"
Cohesion: 0.29
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 24 - "country_rules_config.py"
Cohesion: 0.21
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 27 - "stand_in/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 28 - "stand_in_route.py"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 31 - "stand_in_answer.py"
Cohesion: 0.24
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 32 - "OpaqueId"
Cohesion: 0.26
Nodes (4): OpaqueId, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 34 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 35 - "CompanyId"
Cohesion: 0.31
Nodes (3): CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException

### Community 36 - "SEStandInServerError"
Cohesion: 0.27
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 37 - "FrozenErpModel"
Cohesion: 0.25
Nodes (3): FrozenErpModel, NoPayload, UtcTimestamp

## Knowledge Gaps
- **58 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `synthetic/exceptions/__init__.py`, `problems/exceptions/__init__.py`, `refusal_code.py`, `country_pack.py`, `SEInvalidModelException`, `YamlCatalog`, `pydantic`, `user_context.py`, `rule_version.py`, `rights_decision.py`, `money.py`, `record_ref.py`, `paid_call.py`, `cursor_page.py`, `event_envelope.py`, `health_status.py`, `Settlement`, `usage_event.py`, `typing`, `country_rules_config.py`, `EventEnvelope`, `UsageEvent`, `OpaqueId`, `opaque_id.py`, `Money`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `PaidCall` (e.g. with `UsageEvent` and `CompanyId`) actually correct?**
  _`PaidCall` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_models/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05759493670886076 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `erp_models/exceptions/__init__.py`, `synthetic/exceptions/__init__.py`, `problems/exceptions/__init__.py`, `refusal_code.py`, `country_pack.py`, `YamlCatalog`, `pydantic`, `re`, `user_context.py`, `rule_version.py`, `rights_decision.py`, `record_ref.py`, `paid_call.py`, `health_status.py`, `Settlement`, `usage_event.py`, `country_rules_config.py`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Should `synthetic/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05160662122687439 - nodes in this community are weakly interconnected._
- **Why does `RefusalCode` connect `refusal_code.py` to `FrozenErpModel`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `problems/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06442307692307692 - nodes in this community are weakly interconnected._