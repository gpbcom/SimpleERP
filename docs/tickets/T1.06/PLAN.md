# T1.06: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [Repository layout](../../technical/architecture/repository-layout.md)
- [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗃️ E-F25-12 Vulnerability case](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- [Supply chain and licences](../../technical/security/supply-chain-and-licences.md#target-design-specified-in-gh-2-not-built-yet)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [📜 D415 Supply chain controls](../../specs/06-decisions/technical/d415-supply-chain-controls.md)
<!-- /ticket:specs -->

## Summary

T1.06 is planned as 17 tasks in 6 waves. They build the closed `devops` service skeleton in `backend/services/devops` (uv package `devops`, module `erp_devops`). Wave 1 has 8 test-writer tasks, one per behaviour: the request models (E-F25-01, E-F25-09), the GitHub models (E-F25-02, E-F25-03), the vulnerability case (E-F25-12), the configuration and health models, storage and service, the api lifecycle, conf and image, and the AGPL boundary check. Wave 2 is the package scaffold: pyproject, uv.lock, Dockerfile. Wave 3 has 5 tasks: the four models packages and the storage layer. Wave 4 is the service layer with conf/logger.yaml. Wave 5 is the api layer, which also runs the boundary test and the conventions over the whole service. Wave 6 is the doc-writer task for the READMEs and graphify graphs of backend/services/devops, backend/services and backend (TKT-29).

The service imports no SimpleERP package and copies no SimpleERP file (D388, D415), so it carries its own configuration reading and logging setup, on third-party libraries only. The boundary check is a pytest check in the service's tests/boundary/, which CI runs with the service's tests. No front end is touched, so there is no Playwright task (TICKET.md: No screen).

The relayed user request (/issue-plan P1) went to the coordinator; this plan acts only on the brief for T1.06.

## Assumptions

- The closed service lives in a separate private repository (phase page); the ticket graph names its folder `backend/services/devops`. Its tooling and CI hosting are not settled by the specifications.
- Entity pages give few fields (E-F25-01: company, reporter, kind, text), so each model carries only the fields its page lists; none is invented.
- The boundary check's method is not specified; the planner picks the most conservative one, and it must fail on a copied SimpleERP file.
- Roadmap rows carry anchors `t1-06` (ticket) and `s05` (sprint); the epic link uses the table anchor `#epics`.
- `check_ticket.py` could not be run (no shell tool available), so link and heading validity was checked by reading the pages only.
- `tests-evidences/` holds a `.gitkeep` placeholder because no shell was available to create an empty folder.
- Where the work is built: the agents can only write to this checkout, so the closed service is built in `backend/services/devops` here. That is the folder the ticket graph names, and T1.01 does the same for the private GitOps repository. D415 chose separate repositories over folders, so moving the folder to the private repository is the person's step and is outside this ticket. The person should confirm this before approving.
- No linking: D388 says the closed code never links AGPL code. The devops service therefore depends on no SimpleERP package: no `erp_models`, `erp_config`, `erp_logging`, `erp_lifecycle`, `erp_context` or `erp_testing`. Its configuration reading (`ConfigFileRepository`, `ConfigService`) and its logging setup (`LoggingService`) are its own, built on third-party libraries only: fastapi, uvicorn, pydantic, pyyaml, colorlog, and httpx for the tests.
- Licence: `pyproject.toml` declares `license` `LicenseRef-Proprietary`, never AGPL. The final terms are for the owner and the lawyer (D388: a lawyer confirms the boundary before launch).
- Lifecycle: "its lifecycle" means the application's lifecycle. `AppFactory.create()` configures the logs, reads the configuration and refuses an invalid one before serving. The FastAPI lifespan logs the start and the stop. uvicorn serves the factory and the service ends cleanly on SIGTERM. The skeleton runs no job, so it has no `AsyncRunnable`.
- Configuration: the specifications name no setting for the skeleton. `DevopsConfig` therefore has no field (`extra='forbid'`, frozen), `conf/app.yaml` is an empty mapping, and an unknown key stops the service. There are no environment overrides. T1.08 and T1.11 add their settings (for example the triage targets of BR-F25-14).
- Boundary check method, which the specifications leave open (TICKET.md asks for the most conservative choice):
  - It is a pytest check in the service's `tests/boundary/`, which CI runs with the service's tests. AGENT.md says a check is a test.
  - Each line is stripped and blank lines are dropped. The check fails on a file identical to a SimpleERP code or configuration file (5 lines or more), on a run of 20 identical consecutive lines, on an import of a SimpleERP package, or on a dependency on a SimpleERP project.
  - Markdown, `docs/`, lock files and generated folders are left out.
  - The AGPL tree is read from `ERP_AGPL_SOURCES` when set, otherwise from the SimpleERP checkout found above the service. When neither is found, the check fails rather than skips.
- Fields of E-F25-01: company, reporter and text are non-empty texts, since the page gives no identifier type. `kind` is a `RequestKind` of bug or feature, from UC-F25-01 and UC-F25-02.
- Fields of E-F25-02 and E-F25-03: issue and ticket are GitHub issue numbers (int, 1 or more), from the examples #312 and #313. The USER feature's label is the single value `USER` (D433). `component_label` is `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG` (BR-F25-02). `reporters` is a count of 1 or more, from the example 3 and BR-F25-03.
- E-F25-09: `status` takes the plain-words values of BR-F25-09 (received, studied, planned, shipped, declined), which include the states of the page's lifecycle. The page marks `release` as required, but a planned or received request has no release yet, so `release` is optional and required only when the status is shipped. A release is MAJOR.MINOR.PATCH, as the releases are tagged (TKT-26). The decline reason that BR-F25-09 mentions is not among the page's fields, so it is left to T1.26.
- E-F25-12:
  - The early warning, notification and final report dates are refused unless `exploited` is true, from the page's "if exploited".
  - `disclosed` is refused without `fix`, from "after the fix".
  - The dates are optional, because T1.28 computes them.
  - `fix` is a release version, and `advisory` is a non-empty text (the private advisory's link or identifier).
- The service answers `GET /v1/health` with `{'status': 'ok'}`, for the Dockerfile HEALTHCHECK and the lifecycle tests. The health model is named `ServiceHealth` (not `HealthStatus`), so that no file of the closed service matches the platform's word for word.
- The Dockerfile's build stage copies the workspace files uv needs to check the shared `uv.lock`. Only devops and its third-party dependencies are installed in the runtime image. No `openapi.json` is committed: the intake API and its contract come with T1.08.
- The relayed user request (`/issue-plan P1`) was addressed to the coordinator. This plan covers only T1.06 and changes no file for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09) | 1 of 1 |
| 3 | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 5 of 5 |
| 4 | [K15](#k15) | 1 of 1 |
| 5 | [K16](#k16) | 1 of 1 |
| 6 | [K17](#k17) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the request models E-F25-01 and E-F25-09 | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K02](#k02) Tests of the GitHub models E-F25-02 and E-F25-03 | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K03](#k03) Tests of the vulnerability case model E-F25-12 | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K04](#k04) Tests of the configuration and health models | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K05](#k05) Tests of the storage and service layers (configuration, logging, health) | 🧪 test-writer | none | [K14](#k14), [K15](#k15) |
| 1 | [K06](#k06) Tests of the api layer and the service lifecycle | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K07](#k07) Tests of the configuration files and the Dockerfile | 🧪 test-writer | none | [K09](#k09), [K10](#k10), [K15](#k15) |
| 1 | [K08](#k08) AGPL boundary check of the closed service | 🧪 test-writer | none | [K16](#k16), [K17](#k17) |
| 2 | [K09](#k09) Package scaffold of the devops service and its Dockerfile | 🐍 implementer | [K07](#k07) | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) |
| 3 | [K10](#k10) Configuration and health models of the devops service, and conf/app.yaml | 🐍 implementer | [K04](#k04), [K07](#k07), [K09](#k09) | [K15](#k15) |
| 3 | [K11](#k11) Request models E-F25-01 and E-F25-09 | 🐍 implementer | [K01](#k01), [K09](#k09) | [K17](#k17) |
| 3 | [K12](#k12) GitHub models E-F25-02 and E-F25-03 | 🐍 implementer | [K02](#k02), [K09](#k09) | [K17](#k17) |
| 3 | [K13](#k13) Vulnerability case model E-F25-12 | 🐍 implementer | [K03](#k03), [K09](#k09) | [K17](#k17) |
| 3 | [K14](#k14) Storage layer: the configuration file repository | 🐍 implementer | [K05](#k05), [K09](#k09) | [K15](#k15) |
| 4 | [K15](#k15) Service layer: configuration, logging and health, and conf/logger.yaml | 🐍 implementer | [K05](#k05), [K07](#k07), [K10](#k10), [K14](#k14) | [K16](#k16) |
| 5 | [K16](#k16) Api layer: application factory, builder, health router and lifespan | 🐍 implementer | [K06](#k06), [K08](#k08), [K15](#k15) | [K17](#k17) |
| 6 | [K17](#k17) READMEs and graphs of backend/services/devops, backend/services and backend | 📝 doc-writer | [K08](#k08), [K11](#k11), [K12](#k12), [K13](#k13), [K16](#k16) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the request models E-F25-01 and E-F25-09"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the GitHub models E-F25-02 and E-F25-03"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the vulnerability case model E-F25-12"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the configuration and health models"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the storage and service layers (configuration, logging, health)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the api layer and the service lifecycle"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of the configuration files and the Dockerfile"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>AGPL boundary check of the closed service"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Package scaffold of the devops service and its Dockerfile"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K10["K10 · 🐍 implementer<br/>Configuration and health models of the devops service, and conf/app.yaml"]:::implementer
    K11["K11 · 🐍 implementer<br/>Request models E-F25-01 and E-F25-09"]:::implementer
    K12["K12 · 🐍 implementer<br/>GitHub models E-F25-02 and E-F25-03"]:::implementer
    K13["K13 · 🐍 implementer<br/>Vulnerability case model E-F25-12"]:::implementer
    K14["K14 · 🐍 implementer<br/>Storage layer: the configuration file repository"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Service layer: configuration, logging and health, and conf/logger.yaml"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Api layer: application factory, builder, health router and lifespan"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K17["K17 · 📝 doc-writer<br/>READMEs and graphs of backend/services/devops, backend/services and backend"]:::doc_writer
  end
  K07 --> K09
  K04 --> K10
  K07 --> K10
  K09 --> K10
  K01 --> K11
  K09 --> K11
  K02 --> K12
  K09 --> K12
  K03 --> K13
  K09 --> K13
  K05 --> K14
  K09 --> K14
  K05 --> K15
  K07 --> K15
  K10 --> K15
  K14 --> K15
  K06 --> K16
  K08 --> K16
  K15 --> K16
  K08 --> K17
  K11 --> K17
  K12 --> K17
  K13 --> K17
  K16 --> K17
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the request models E-F25-01 and E-F25-09

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/requests/`

**Done when:** The files exist under backend/services/devops/tests/models/requests/. `uv run ruff check backend/services/devops/tests/models/requests` and `uv run ruff format --check backend/services/devops/tests/models/requests` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.requests modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of two models of the closed devops service: BugOrFeatureRequest (E-F25-01, docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md, validation BR-F25-02 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and RequestStatus (E-F25-09, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md, validation BR-F25-09 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md). Each model carries only the fields its page lists.

The contract the tests import (K11 implements it):
- `from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest` has the fields company (str), reporter (str), kind (RequestKind) and text (str). All are required, with no default. Each text is stripped, and an empty, non-text or None value is refused.
- `from erp_devops.models.requests.request_status import RequestStatus` has request (int: the issue number, 1 or more, with bool refused), status (RequestState, required) and release (Optional[str], default None). A release must match MAJOR.MINOR.PATCH in digits, like 3.4.0, once stripped. A status of shipped without a release is refused.
- `from erp_devops.models.requests.enums import RequestKind, RequestState`. RequestKind has BUG='bug' and FEATURE='feature'. RequestState has RECEIVED='received', STUDIED='studied', PLANNED='planned', SHIPPED='shipped' and DECLINED='declined'. Both are StrEnum with @unique.
- `from erp_devops.models.requests.exceptions import ...`:
  - SEInvalidBugOrFeatureRequestException is the base of SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidKind and SEBugOrFeatureRequestInvalidText.
  - SEInvalidRequestStatusException is the base of SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidRelease and SERequestStatusShippedWithoutRelease.
- An unknown key raises pydantic's ValidationError (extra='forbid').

What to test:
- Each model gets the six model tests of AGENT.md, 'Tests': test_defaults (built with its required fields only, the optional fields hold their defaults), test_full_valid_construction, test_none_becomes_the_default (release), test_rejects_bad_values (parametrised: field, value, exception), test_rejects_unknown_keys and test_round_trip (model_dump(mode='json') then model_validate gives an equal model).
- Each enum gets a test of its members and values.
- Layout: one Test&lt;Subject> class per file, no __init__.py, sentence names, specific exceptions, at most five Python files per folder (put the enum tests in tests/models/requests/enums/), no `|` in types, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md, docs/technical/security/supply-chain-and-licences.md):
- Import no SimpleERP package (no erp_models, erp_testing or other erp_* of this repository).
- Copy no SimpleERP test. You may read backend/services/platform/tests/ for the shape, but write every line yourself: the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.
- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k02"></a>K02: Tests of the GitHub models E-F25-02 and E-F25-03

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/github/`

**Done when:** The files exist under backend/services/devops/tests/models/github/. `uv run ruff check backend/services/devops/tests/models/github` and `uv run ruff format --check backend/services/devops/tests/models/github` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.github modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of two models of the closed devops service:
- UserFeature (E-F25-02, docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md).
- UserTicket (E-F25-03, docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md).

The validation rules are BR-F25-02 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and BR-F25-03 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md). The labels come from D433 (docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md). Each model carries only the fields its page lists.

The contract the tests import (K12 implements it):
- `from erp_devops.models.github.user_feature import UserFeature` has issue (int, the issue number), label (UserFeatureLabel) and ticket (int, the issue number of its one ticket). All are required. A number must be 1 or more, and bool and non-int values are refused.
- `from erp_devops.models.github.user_ticket import UserTicket` has issue (int, 1 or more), component_label (UserTicketLabel) and reporters (int, the count of reporters, 1 or more, with bool refused). All are required.
- `from erp_devops.models.github.enums import UserFeatureLabel, UserTicketLabel`. UserFeatureLabel has USER='USER'. UserTicketLabel has USER_FEATURE_REQUEST='USER-FEATURE-REQUEST' and USER_REPORTED_BUG='USER-REPORTED-BUG'. Both are StrEnum with @unique.
- `from erp_devops.models.github.exceptions import ...`:
  - SEInvalidUserFeatureException is the base of SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel and SEUserFeatureInvalidTicket.
  - SEInvalidUserTicketException is the base of SEUserTicketInvalidIssue, SEUserTicketInvalidComponentLabel and SEUserTicketInvalidReporters.
- None is refused with the field's exception, since no field has a default.
- An unknown key raises pydantic's ValidationError.

What to test:
- Each model gets the six model tests of AGENT.md, 'Tests'. Since no field has a default, test_defaults shows that the model is built from its required fields alone, and test_none_becomes_the_default shows that None is refused.
- Each enum gets a test of its members and values.
- Layout: one Test&lt;Subject> class per file, no __init__.py, at most five Python files per folder (put the enum tests in tests/models/github/enums/), no `|`, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package (no erp_* of this repository).
- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.
- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k03"></a>K03: Tests of the vulnerability case model E-F25-12

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/vulnerabilities/`

**Done when:** The files exist under backend/services/devops/tests/models/vulnerabilities/. `uv run ruff check backend/services/devops/tests/models/vulnerabilities` and `uv run ruff format --check backend/services/devops/tests/models/vulnerabilities` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.vulnerabilities modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of VulnerabilityCase (E-F25-12, docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md), a model of the closed devops service. It carries only the fields the page lists. Computing the deadlines is T1.28, so it is not tested here.

The contract the tests import (K13 implements it):
- `from erp_devops.models.vulnerabilities.vulnerability_case import VulnerabilityCase` has these fields:
  - advisory (str): required, the private advisory's link or identifier, stripped, empty refused.
  - severity (VulnerabilitySeverity): required.
  - exploited (bool): default False, only a real bool accepted, None becomes False.
  - early_warning, notification and final_report (Optional[datetime.date]): default None. A date or an ISO 'YYYY-MM-DD' text is accepted, anything else refused.
  - fix (Optional[str]): default None. A release MAJOR.MINOR.PATCH in digits, like 3.4.1, once stripped.
  - disclosed (Optional[datetime.date]): default None.
- Rules across fields (model_validator, mode 'after'):
  - Any of early_warning, notification or final_report set while exploited is False raises SEVulnerabilityCaseDeadlinesWithoutExploitation. The page says these dates exist 'if exploited'.
  - disclosed set without fix raises SEVulnerabilityCaseDisclosedWithoutFix. The page says 'when public, after the fix'.
- `from erp_devops.models.vulnerabilities.enums import VulnerabilitySeverity` has CRITICAL='critical', HIGH='high', MEDIUM='medium' and LOW='low' (StrEnum, @unique).
- `from erp_devops.models.vulnerabilities.exceptions import ...`: SEInvalidVulnerabilityCaseException is the base of these:
  - SEVulnerabilityCaseInvalidAdvisory
  - SEVulnerabilityCaseInvalidSeverity
  - SEVulnerabilityCaseInvalidExploited
  - SEVulnerabilityCaseInvalidEarlyWarning
  - SEVulnerabilityCaseInvalidNotification
  - SEVulnerabilityCaseInvalidFinalReport
  - SEVulnerabilityCaseInvalidFix
  - SEVulnerabilityCaseInvalidDisclosed
  - SEVulnerabilityCaseDeadlinesWithoutExploitation
  - SEVulnerabilityCaseDisclosedWithoutFix
- An unknown key raises pydantic's ValidationError.

What to test:
- The six model tests of AGENT.md, 'Tests', the two cross-field rules, and the enum.
- If one file would hold several classes, use a folder named after the subject (AGENT.md, 'Tests'), with helpers.py or conftest.py as needed.
- At most five Python files per folder, no __init__.py, no `|`, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.
- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k04"></a>K04: Tests of the configuration and health models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/config/`
- `backend/services/devops/tests/models/health/`

**Done when:** The files exist under backend/services/devops/tests/models/config/ and backend/services/devops/tests/models/health/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.config and erp_devops.models.health modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of the closed devops service's configuration model and health model. The service is laid out per D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

The contract the tests import (K10 implements it):
- `from erp_devops.models.config.devops_config import DevopsConfig` is the configuration read from conf/app.yaml.
  - It has no setting yet: the specifications name none for the skeleton, and T1.08 and T1.11 add theirs.
  - Its model_config is extra='forbid', validate_default=True and frozen=True.
  - It has no host and no port, which are uvicorn's options.
  - Test that DevopsConfig() builds, that DevopsConfig.model_validate({}) equals it, that an unknown key raises pydantic's ValidationError, the round trip, and that assigning an attribute is refused (frozen).
- `from erp_devops.models.health.service_health import ServiceHealth` has status (ServiceHealthState), default ServiceHealthState.OK, and None becomes the default. A value that is not a member or its text raises SEServiceHealthInvalidStatus.
- `from erp_devops.models.health.enums import ServiceHealthState` has OK='ok' (StrEnum, @unique).
- `from erp_devops.models.health.exceptions import SEInvalidServiceHealthException, SEServiceHealthInvalidStatus`. The second subclasses the first.
- ServiceHealth().model_dump(mode='json') == {'status': 'ok'}.

What to test:
- ServiceHealth gets the six model tests of AGENT.md, 'Tests'. DevopsConfig gets those that apply to a model without fields.
- The enum gets a test of its members and values.
- At most five Python files per folder, no __init__.py, no `|`, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Copy no file of backend/services/platform/tests/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k05"></a>K05: Tests of the storage and service layers (configuration, logging, health)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/storage/`
- `backend/services/devops/tests/service/`

**Done when:** The files exist under backend/services/devops/tests/storage/ and backend/services/devops/tests/service/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops storage and service modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of the storage and service layers of the closed devops service. Together they give the service its configuration and its logs without any SimpleERP library: D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) forbids linking AGPL code, so the service may not use erp_config or erp_logging. The layers follow D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout'.

The contract the tests import (K14 and K15 implement it):
- Storage: `from erp_devops.storage.config.config_file_repository import ConfigFileRepository`.
  - ConfigFileRepository(path: Path, logger: Optional[Logger] = None).read() -> Dict[str, JsonValue] reads a YAML mapping in UTF-8, and an empty file gives {}.
  - A missing file, YAML that does not parse, or a top level that is not a mapping raises SEConfigFileUnreadableError, a subclass of SEConfigStorageError, from `erp_devops.storage.config.exceptions`. The cause is kept, and the error is logged at ERROR without the file's content.
- Service, configuration: `from erp_devops.service.config.config_service import ConfigService`.
  - ConfigService(path: Path, logger: Optional[Logger] = None).load() -> DevopsConfig.
  - An unreadable file or a key DevopsConfig refuses raises SEDevopsConfigInvalidError, a subclass of SEDevopsConfigError, from `erp_devops.service.config.exceptions`. It is logged at ERROR by the error's type only: a canary value written in the file never appears in caplog.
- Service, logs: `from erp_devops.service.logs.logging_service import LoggingService`.
  - LoggingService(path: Path, logger: Optional[Logger] = None).configure() -> None reads the logger YAML through the repository, creates the folder of every file handler's filename, and applies logging.config.dictConfig.
  - An unreadable or invalid logger file raises SELoggingConfigInvalidError, a subclass of SELoggingError, from `erp_devops.service.logs.exceptions`.
  - Use tmp_path and monkeypatch.chdir, and restore the root logger's handlers after each test.
- Service, health: `from erp_devops.service.health.health_service import HealthService`. HealthService(logger: Optional[Logger] = None).check() returns ServiceHealth (from erp_devops.models.health.service_health) with status ServiceHealthState.OK.

Rules:
- Prefer real files to mocks (no unittest.mock).
- Tests mirror src: tests/storage/config/ and tests/service/{config,logs,health}/.
- One Test&lt;Subject> class per file, no __init__.py, at most five Python files per folder, no `|`, no Any.

Closed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package (no erp_testing, erp_config, erp_logging).
- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k06"></a>K06: Tests of the api layer and the service lifecycle

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/api/`

**Done when:** The files exist under backend/services/devops/tests/api/. `uv run ruff check backend/services/devops/tests/api` and `uv run ruff format --check backend/services/devops/tests/api` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.api modules do not exist yet.

**Brief:**

Write the pytest tests, before the code, of the closed devops service's FastAPI application and its lifecycle, per AGENT.md 'Layout' (the service is a regular FastAPI application with no command line) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).

The contract the tests import (K16 implements it):
- `from erp_devops.api.app_factory import AppFactory`. AppFactory.create() is a classmethod with no argument. From the working folder it configures logging from conf/logger.yaml, reads conf/app.yaml into DevopsConfig, and returns a FastAPI application.
- `from erp_devops.api.http.app_builder import AppBuilder`. AppBuilder(config: DevopsConfig, logger: Optional[Logger] = None).build() returns FastAPI with the health router under /v1 and the lifespan.
- `from erp_devops.api.http.health_router import HealthRouter`. HealthRouter(service: HealthService, logger: Optional[Logger] = None).router is an APIRouter with GET /health. Through the app, GET /v1/health answers 200 {'status': 'ok'}.
- `from erp_devops.api.http.app_lifespan import AppLifespan`. AppLifespan(logger: Optional[Logger] = None) is the app's lifespan. Entering and leaving app.router.lifespan_context(app) logs, at INFO, that the service starts and that it stops (caplog).

What to test:
- Run from the service folder with monkeypatch.chdir. The factory returns FastAPI, and /v1/health answers through httpx.ASGITransport.
- `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 127.0.0.1 --port <free port>`, run with cwd set to the service folder, serves /v1/health and ends cleanly on SIGTERM.
- Run the same command with cwd set to a tmp folder that holds a copy of the service's conf/ whose app.yaml has an unknown key plus a canary value. It exits non-zero, its output never shows 'Uvicorn running on', and the canary never appears in it.
- Every child process is killed and waited for in a finally block.

Rules:
- At most five Python files per folder: put the http tests in tests/api/http/.
- One Test&lt;Subject> class per file, no __init__.py, no `|`, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Do not copy backend/services/platform/tests/api/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k07"></a>K07: Tests of the configuration files and the Dockerfile

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K10](#k10), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/conf/`
- `backend/services/devops/tests/image/`

**Done when:** The files exist under backend/services/devops/tests/conf/ and backend/services/devops/tests/image/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the files and modules they read do not exist yet.

**Brief:**

Write the pytest tests, before the code, of the closed devops service's configuration files and its image. The rules come from AGENT.md 'Layout' (conf/app.yaml with every default written out; conf/logger.yaml with a coloured console and a coloured rotating file written to logs/) and 'Docker images' (one multi-stage Dockerfile, built from the repository root, running uvicorn on the factory on 0.0.0.0), and from D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to test:
- tests/conf/test_app_yaml.py:
  - backend/services/devops/conf/app.yaml exists.
  - yaml.safe_load(...) or {} validates through DevopsConfig.model_validate (from erp_devops.models.config.devops_config, built by K10) and equals DevopsConfig().
  - Its keys are exactly DevopsConfig.model_fields.
  - It holds no host and no port.
- tests/conf/test_logger_yaml.py: conf/logger.yaml loads as a mapping with version 1 and has:
  - a logging.StreamHandler console handler with a colorlog.ColoredFormatter;
  - a logging.handlers.RotatingFileHandler writing logs/devops.log in utf-8, with a colorlog.ColoredFormatter that forces colour;
  - a root level of DEBUG;
  - no reference to erp_logging or any other SimpleERP module.
- tests/image/test_dockerfile.py, a static read of backend/services/devops/Dockerfile:
  - at least two FROM stages;
  - a build stage that syncs with `uv sync --locked --no-dev --package devops`;
  - a runtime stage that runs apt-get update before apt-get upgrade, removes /var/lib/apt/lists/* and uninstalls pip, all before a USER line for a non-root user;
  - a HEALTHCHECK on /v1/health;
  - a CMD that runs uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 0.0.0.0;
  - a runtime stage that copies no backend/shared or backend/models folder.

Rules: one Test&lt;Subject> class per file, no __init__.py, no `|`, no Any.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Do not copy backend/services/platform/tests/conf/ or tests/image/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k08"></a>K08: AGPL boundary check of the closed service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/boundary/`

**Done when:** The files exist under backend/services/devops/tests/boundary/. `uv run ruff check backend/services/devops/tests/boundary` and `uv run ruff format --check backend/services/devops/tests/boundary` report nothing. `uv run pytest tests/conventions -n 2` passes. `uv run pytest backend/services/devops/tests/boundary/test_agpl_boundary_scanner.py -p no:cacheprovider --rootdir backend/services/devops -n 2` passes. test_agpl_boundary.py passes once the service exists (K16 runs it).

**Brief:**

Write the check that no AGPL source of SimpleERP is copied into, or linked from, the closed devops service. This applies D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: closed services never link or copy AGPL code), D415 (docs/specs/06-decisions/technical/d415-supply-chain-controls.md: separate repositories, checked in CI) and docs/technical/security/supply-chain-and-licences.md ('CI checks that no AGPL source is copied into them'). Per AGENT.md, a check is a test in the service's tests/ that CI runs with the others (python.yml runs every service's pytest).

Files, all under backend/services/devops/tests/boundary/ (at most five Python files):
- agpl_boundary_scanner.py: one helper class, AgplBoundaryScanner. It is not a Pydantic model, it has no start, stop or run method, and its constants are ClassVar in UPPER_CASE.
- test_agpl_boundary.py: runs the scanner on the real service.
- test_agpl_boundary_scanner.py: proves the scanner on tmp_path fixtures.
- helpers.py or conftest.py if needed.

The scanner, AgplBoundaryScanner(closed_root: Path, agpl_root: Path), with a method offenders() -> List[str] that returns one line per offence, naming the closed file and the AGPL file:
- AGPL tree:
  - The scanner reads every code and configuration file of agpl_root: .py, .pyi, .ts, .tsx, .js, .mjs, .vue, .css, .scss, .html, .sh, .yaml, .yml, .toml, .cfg, .ini and .json files, and Dockerfile*.
  - It leaves out the closed service's own folder (when it sits inside agpl_root), docs/, Markdown, images and .svg, lock files (uv.lock, pnpm-lock.yaml, package-lock.json), and .git, .venv, node_modules, __pycache__, .mypy_cache, .ruff_cache, .pytest_cache, .graphify, graphify-out, dist, build and worktrees.
- Closed files: the same kinds of files under closed_root, with the same folders left out.
- Normalisation: each line is stripped and blank lines are dropped.
- Offences:
  - (a) a closed file whose normalised content has at least MIN_FILE_LINES = 5 lines and equals an AGPL file's;
  - (b) a run of WINDOW_LINES = 20 consecutive normalised lines of a closed file found consecutively in an AGPL file;
  - (c) a Python import, read with ast, of a top-level package of the AGPL tree (the folders &lt;x>/src/&lt;pkg>/ that hold an __init__.py, such as erp_models, erp_config, erp_logging, erp_lifecycle, erp_context, erp_testing), other than the closed service's own package erp_devops;
  - (d) a dependency in a closed pyproject.toml that names a project of the AGPL tree (the [project].name of its pyproject.toml files, such as erp-config, erp-models or simpleerp), read with tomllib.
- AGPL root used by test_agpl_boundary.py: the environment variable ERP_AGPL_SOURCES when it is set (in the private repository, CI checks SimpleERP out there). Otherwise the first parent of the service folder whose pyproject.toml has [project].name 'simpleerp'. When neither is found, the test fails with a clear message and never skips.

Tests:
- test_agpl_boundary.py: the real service backend/services/devops has no offender.
- test_agpl_boundary_scanner.py, on a fake closed service in tmp_path, against a fake AGPL tree and also against the real repository root:
  - a .py file copied byte for byte from a real SimpleERP source, read at test time (for example backend/services/platform/src/erp_platform/api/app_factory.py), is an offender (acceptance criterion 2);
  - the same file reindented with blank lines added is still an offender;
  - a file that holds 20 copied consecutive lines among its own lines is an offender;
  - `from erp_config.loading.app_config_loader import AppConfigLoader` is an offender;
  - a pyproject.toml that depends on erp-config is an offender;
  - code written for the closed service, and an empty or one-line __init__.py, are not offenders (acceptance criterion 3);
  - a missing AGPL root fails.
- Commit no copied text: every fixture is built in tmp_path at run time.

Rules:
- AGENT.md 'Tests': one Test&lt;Subject> class per file, sentence names, no __init__.py, no `|`, no Any, no nested function.
- Import no SimpleERP package.

### <a id="k09"></a>K09: Package scaffold of the devops service and its Dockerfile

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K07](#k07) | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/pyproject.toml`
- `uv.lock`
- `backend/services/devops/src/erp_devops/__init__.py`
- `backend/services/devops/src/erp_devops/models/__init__.py`
- `backend/services/devops/Dockerfile`

**Done when:** `uv sync --locked --all-packages` exits 0, and `uv run --package devops pytest backend/services/devops/tests/image -n 2` passes. `grep -n 'erp-' backend/services/devops/pyproject.toml` finds nothing, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create the uv package of the closed devops service in backend/services/devops, laid out per D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md, as the ticket graph names it (area backend/services/devops). The root workspace already includes backend/services/*.

pyproject.toml:
- name 'devops', version '0.1.0', a one-line description of the closed DevOps service of the hosted edition.
- license 'LicenseRef-Proprietary', never AGPL: it is closed code, and the owner and the lawyer settle the terms (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).
- requires-python '>=3.13,&lt;3.14'.
- Third-party dependencies only: fastapi, uvicorn, pydantic, pyyaml and colorlog, with lower bounds in line with uv.lock.
- **No erp-* or other SimpleERP workspace dependency at all.** D388 says the closed code never links AGPL code, and the boundary check of K08 refuses one.
- dev group: httpx.
- uv_build with module-name 'erp_devops'.
- pytest options: pythonpath ['.'], asyncio_mode 'auto', --strict-markers --timeout=300.
- No [project.scripts] and no console script (AGENT.md).

Other files:
- Run `uv lock` to add the member to uv.lock, and change nothing else in it.
- src/erp_devops/__init__.py and src/erp_devops/models/__init__.py.
- Dockerfile: multi-stage, with the repository root as build context.
  - The build stage copies what `uv sync --locked --no-dev --package devops --no-editable` needs: the root pyproject.toml, uv.lock and .python-version, plus the pyproject files or folders of the workspace members that uv needs to check the lock, and backend/services/devops/.
  - The runtime stage, on python:3.13-slim, runs apt-get update, then upgrade, removes /var/lib/apt/lists/*, uninstalls pip, and adds a non-root user. It copies the venv and backend/services/devops/conf/ only (no backend/shared, no backend/models), makes a writable logs/, switches USER, exposes 8000, has a HEALTHCHECK on /v1/health and a CMD of uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 0.0.0.0 --port 8000.

Closed-code rule (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md): you may read backend/services/platform/pyproject.toml and its Dockerfile for the shape, but write every line yourself. The boundary check of K08 fails on a file identical to a SimpleERP file or on 20 identical consecutive lines once stripped, comments included. Use your own comments and ordering.

### <a id="k10"></a>K10: Configuration and health models of the devops service, and conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K07](#k07), [K09](#k09) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/config/`
- `backend/services/devops/src/erp_devops/models/health/`
- `backend/services/devops/conf/app.yaml`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/config backend/services/devops/tests/models/health backend/services/devops/tests/conf/test_app_yaml.py -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the models layer for the configuration and the health of the closed devops service, to make the tests of K04 (tests/models/config/, tests/models/health/) and tests/conf/test_app_yaml.py of K07 pass. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout', 'Pydantic models' and 'Exceptions'.

What to build:
- models/config/devops_config.py: DevopsConfig(BaseModel), with model_config ConfigDict(extra='forbid', validate_default=True, frozen=True).
  - It has no setting yet: the specifications name none for the skeleton, and T1.08 and T1.11 add theirs.
  - Its docstring says so, and says that host and port are uvicorn's options.
  - It is a plain pydantic BaseModel, since erp_config's ConfigSection is AGPL and may not be linked (D388).
- models/health/service_health.py: ServiceHealth, with status: ServiceHealthState = Field(default=OK, description=...) and validate_status in before mode. None becomes the default, and anything else that is not a member or its value raises SEServiceHealthInvalidStatus.
- models/health/enums/service_health_state.py: ServiceHealthState(StrEnum, @unique) with OK='ok'. enums/__init__.py re-exports it.
- models/health/exceptions/: SEInvalidServiceHealthException and SEServiceHealthInvalidStatus (the second subclasses the first), one file each, re-exported by a sorted __all__.
- conf/app.yaml: an empty mapping ({}) with a short comment that the service has no setting yet and that host and port are uvicorn's.

Rules:
- Each package has its __init__.py.
- Models never log.
- Google docstrings, with Attributes listed.
- No `|`.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- You may read backend/services/platform/src/erp_platform/models/ for the shape, but write every line yourself. The names differ from the platform's on purpose, so that no file matches: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k11"></a>K11: Request models E-F25-01 and E-F25-09

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/requests/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/requests -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/requests`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement erp_devops.models.requests, to make the tests of K01 (backend/services/devops/tests/models/requests/) pass. It holds:
- BugOrFeatureRequest (E-F25-01, docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md, validation BR-F25-02 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md);
- RequestStatus (E-F25-09, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md, validation BR-F25-09 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).

The contract (exact names, from K01's brief):
- bug_or_feature_request.py: company, reporter and text are required stripped non-empty texts, and kind is a required RequestKind.
- request_status.py:
  - request: int, 1 or more, with bool refused.
  - status: required RequestState.
  - release: Optional[str], default None, matching digits.digits.digits once stripped, with None becoming the default.
  - A model_validator in after mode raises SERequestStatusShippedWithoutRelease when the status is shipped and there is no release.
- enums/request_kind.py: BUG='bug', FEATURE='feature'.
- enums/request_state.py: RECEIVED, STUDIED, PLANNED, SHIPPED and DECLINED, with lower-case values.
- enums/__init__.py re-exports both enums.
- exceptions/ in two sub-folders, bug_or_feature_request/ and request_status/, so that no folder goes past five Python files. Each exception has its own file named after the class.
  - SEInvalidBugOrFeatureRequestException is the base of SEBugOrFeatureRequestInvalidCompany, InvalidReporter, InvalidKind and InvalidText.
  - SEInvalidRequestStatusException is the base of SERequestStatusInvalidRequest, InvalidStatus, InvalidRelease and ShippedWithoutRelease.
  - exceptions/__init__.py re-exports every one of them through a sorted __all__.

Rules:
- Every field has Field(description=...) and a validate_&lt;field> validator in before mode that raises its own exception.
- extra='forbid'.
- Messages read 'Invalid &lt;field>: {value!r}.' then 'Must be ...', one sentence per line, with `# noqa: E501` on the first line.
- Models never log, and these hold personal data (E-F25-01), so no value is ever logged.
- Follow AGENT.md: D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md), docstrings, typing without `|`.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k12"></a>K12: GitHub models E-F25-02 and E-F25-03

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/github/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/github`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement erp_devops.models.github, to make the tests of K02 (backend/services/devops/tests/models/github/) pass. It holds:
- UserFeature (E-F25-02, docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md);
- UserTicket (E-F25-03, docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md).

The validation rules are BR-F25-02 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and BR-F25-03 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md). The labels come from D433 (docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md).

The contract (exact names, from K02's brief):
- user_feature.py: issue and ticket are required ints of 1 or more (bool refused), and label is a required UserFeatureLabel.
- user_ticket.py: issue is a required int of 1 or more, component_label is a required UserTicketLabel, and reporters is a required int count of 1 or more (bool refused).
- enums/user_feature_label.py: USER='USER'.
- enums/user_ticket_label.py: USER_FEATURE_REQUEST='USER-FEATURE-REQUEST', USER_REPORTED_BUG='USER-REPORTED-BUG'.
- enums/__init__.py re-exports both enums.
- exceptions/ in two sub-folders, user_feature/ and user_ticket/, so that no folder goes past five Python files.
  - SEInvalidUserFeatureException is the base of SEUserFeatureInvalidIssue, InvalidLabel and InvalidTicket.
  - SEInvalidUserTicketException is the base of SEUserTicketInvalidIssue, InvalidComponentLabel and InvalidReporters.
  - exceptions/__init__.py re-exports all of them through a sorted __all__.

Rules:
- Every field has Field(description=...) and a validate_&lt;field> validator in before mode that raises its own exception. Fields with the same rule may share a validator.
- extra='forbid'.
- Messages per AGENT.md 'Messages'.
- No logging in models.
- Follow the D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k13"></a>K13: Vulnerability case model E-F25-12

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/vulnerabilities/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/vulnerabilities -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/vulnerabilities`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement erp_devops.models.vulnerabilities, to make the tests of K03 (backend/services/devops/tests/models/vulnerabilities/) pass. It holds VulnerabilityCase (E-F25-12, docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md), with only the fields of its page. The deadline clock belongs to T1.28.

The contract (exact names, from K03's brief):
- vulnerability_case.py has these fields:
  - advisory: a required stripped non-empty text.
  - severity: a required VulnerabilitySeverity.
  - exploited: bool, default False, only a real bool accepted, None becoming the default.
  - early_warning, notification and final_report: Optional[date], default None, accepting a date or an ISO 'YYYY-MM-DD' text.
  - fix: Optional[str], default None, a release digits.digits.digits.
  - disclosed: Optional[date], default None.
- A model_validator in after mode raises:
  - SEVulnerabilityCaseDeadlinesWithoutExploitation when any deadline date is set while exploited is False;
  - SEVulnerabilityCaseDisclosedWithoutFix when disclosed is set without fix.
- enums/vulnerability_severity.py: CRITICAL, HIGH, MEDIUM and LOW, with lower-case values, re-exported by enums/__init__.py.
- exceptions/: SEInvalidVulnerabilityCaseException is the base of these:
  - SEVulnerabilityCaseInvalidAdvisory
  - InvalidSeverity
  - InvalidExploited
  - InvalidEarlyWarning
  - InvalidNotification
  - InvalidFinalReport
  - InvalidFix
  - InvalidDisclosed
  - DeadlinesWithoutExploitation
  - DisclosedWithoutFix
  - Spread them over sub-folders (for example fields/ and rules/) so that no folder goes past five Python files. exceptions/__init__.py re-exports every one of them through a sorted __all__.

Rules:
- Every field has Field(description=...) and a validate_&lt;field> validator in before mode that raises its own exception. The date fields may share one validator, as long as each raises its own field's exception.
- extra='forbid'.
- Messages per AGENT.md 'Messages'.
- No logging in models.
- Follow the D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k14"></a>K14: Storage layer: the configuration file repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K09](#k09) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/storage/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/storage -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/storage`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the storage layer of the closed devops service, to make backend/services/devops/tests/storage/ of K05 pass. D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) forbids linking erp_config, so the service reads its YAML files itself. The layer follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout': storage reads data and does nothing else.

What to build:
- storage/__init__.py and storage/config/__init__.py.
- storage/config/config_file_repository.py: ConfigFileRepository(path: Path, logger: Optional[Logger] = None).read() -> Dict[str, JsonValue].
  - It opens the file with encoding='utf-8' and reads it with yaml.safe_load. An empty document gives {}.
  - A missing file, a YAML error, or a top level that is not a mapping raises SEConfigFileUnreadableError, keeping the cause (`from error`). It logs at ERROR just before raising, naming the path and type(error).__name__, never the content.
  - It logs at DEBUG what it reads and at INFO what it read.
- storage/config/exceptions/: SEConfigStorageError (layer base, 'Base class for every error raised while reading a configuration file.') and SEConfigFileUnreadableError, one file each, re-exported by a sorted __all__.

Rules (AGENT.md): the logger as last constructor argument, lazy log arguments, banners, Google docstrings, no `|`, the three import-group comments.

Closed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- You may read backend/services/platform/src/erp_platform/storage/ for the shape, but write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.

### <a id="k15"></a>K15: Service layer: configuration, logging and health, and conf/logger.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K07](#k07), [K10](#k10), [K14](#k14) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/`
- `backend/services/devops/conf/logger.yaml`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service backend/services/devops/tests/conf -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/service`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the service layer of the closed devops service, to make backend/services/devops/tests/service/ of K05 and tests/conf/test_logger_yaml.py of K07 pass. It gives the service its configuration and its logs with no SimpleERP library (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: never linking AGPL code). The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout': service imports storage and models, never api.

What to build:
- service/config/config_service.py: ConfigService(path: Path, logger: Optional[Logger] = None).load() -> DevopsConfig. It reads the file through ConfigFileRepository and validates it with DevopsConfig.model_validate. A SEConfigStorageError or a pydantic ValidationError becomes SEDevopsConfigInvalidError, `from error`, logged at ERROR by type(error).__name__ only.
- service/config/exceptions/: SEDevopsConfigError (base) and SEDevopsConfigInvalidError.
- service/logs/logging_service.py: LoggingService(path: Path, logger: Optional[Logger] = None).configure() -> None. It reads the logger YAML through ConfigFileRepository, creates the parent folder of every handler's 'filename', and applies logging.config.dictConfig. A storage error, or a ValueError, TypeError, AttributeError or ImportError from dictConfig, becomes SELoggingConfigInvalidError, `from error`.
- service/logs/exceptions/: SELoggingError (base) and SELoggingConfigInvalidError.
- service/health/health_service.py: HealthService(logger: Optional[Logger] = None).check() -> ServiceHealth, with status OK.
- Each package gets its __init__.py, and each exceptions package re-exports through a sorted __all__.
- conf/logger.yaml: version 1, disable_existing_loggers false.
  - A console logging.StreamHandler to stdout, with a colorlog.ColoredFormatter.
  - A logging.handlers.RotatingFileHandler to logs/devops.log (encoding utf-8, a size limit and backups), with a colorlog.ColoredFormatter and force_color true.
  - asyncio at WARNING, root at DEBUG with both handlers.
  - No erp_logging filter or formatter.

Rules (AGENT.md 'Logging'): every method logs at the levels that apply, with lazy arguments; never log a value from the configuration. Banners, Google docstrings, no `|`.

Closed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package.
- You may read backend/services/platform/ and backend/shared/logging/ for the shape only, and write every line yourself, conf/logger.yaml included: choose your own format string and layout. The boundary check of K08 fails on an identical file or on 20 identical consecutive lines once stripped.

### <a id="k16"></a>K16: Api layer: application factory, builder, health router and lifespan

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K06](#k06), [K08](#k08), [K15](#k15) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/api/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests -n 2` passes, including tests/boundary/test_agpl_boundary.py. `uv run ruff check backend/services/devops`, `uv run ruff format --check backend/services/devops` and `uv run mypy backend/services/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the api layer of the closed devops service: its FastAPI application and its lifecycle. This makes backend/services/devops/tests/api/ of K06 pass, then the whole service's tests, the boundary check of K08 included (acceptance criteria 2 to 4 of docs/tickets/T1.06/TICKET.md). The rules come from AGENT.md 'Layout' (every service is a regular FastAPI application, with no command line), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

What to build:
- api/__init__.py and api/http/__init__.py.
- api/app_factory.py: AppFactory, with ClassVars SERVICE='devops', CONFIG_PATH='conf/app.yaml' and LOGGER_PATH='conf/logger.yaml', and a create() classmethod with no argument. It runs LoggingService(Path(LOGGER_PATH)).configure() first, then ConfigService(Path(CONFIG_PATH), logger).load(), then returns AppBuilder(config, logger).build(). An invalid configuration raises before the application exists, so uvicorn exits non-zero without serving.
- api/http/app_builder.py: AppBuilder(config, logger).build() -> FastAPI. It sets lifespan=AppLifespan(logger) and includes HealthRouter(HealthService(logger), logger).router under API_PREFIX='/v1'.
- api/http/health_router.py: HealthRouter. It owns an APIRouter with GET /health that returns HealthService.check() as JSON ({'status': 'ok'}).
- api/http/app_lifespan.py: AppLifespan, an async context manager over the app (for example an @asynccontextmanager async __call__). It logs at INFO that the service starts and that it stops.
- No runnable and no job: the skeleton runs none.
- The api layer imports service and models, never storage.

Rules: AGENT.md banners (sync before async), docstrings, logging, no `|`, no module-level application.

Closed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):
- Import no SimpleERP package (no erp_context middleware, no erp_config, no erp_logging).
- Write every line yourself, without copying backend/services/platform/src/erp_platform/api/.
- If the boundary test reports another task's file, report it as blocked_by with the lines to change (TKT-19).

### <a id="k17"></a>K17: READMEs and graphs of backend/services/devops, backend/services and backend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K08](#k08), [K11](#k11), [K12](#k12), [K13](#k13), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `backend/services/devops/README.md`
- `backend/services/devops/.graphify/`
- `backend/services/README.md`
- `backend/services/.graphify/`
- `backend/README.md`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops --folder backend/services --folder backend` prints nothing, and `uv run pytest tests/layout/test_folder_readmes.py tests/harness/docs/test_readmes.py -n 2` passes.

**Brief:**

Write the README of the new package backend/services/devops, and update the READMEs of the folders above it, backend/services and backend, with their graphify graphs (TKT-29). Use the readme skill (.claude/skills/readme/) and its template, with the root README as the model.

backend/services/devops/README.md:
- Header, badges for what the service really uses (Python 3.13, FastAPI, pydantic, Docker, pytest), and a licence badge that is proprietary or 'closed, hosted edition', never AGPL.
- A pitch, and a status callout: skeleton and request models by T1.06; the intake API by T1.08, triage targets by T1.11 and the agent run record by T1.12 (docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md).
- Then the sections 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram of AppFactory, LoggingService, ConfigService, ConfigFileRepository, AppBuilder, HealthRouter and AppLifespan, each step linked to its file), 🕸️ Code graph and 📁 Structure (the tree, one comment per entry), then Usage, Configuration, Testing and Related documentation.
- Business logic covers:
  - the models E-F25-01, E-F25-02, E-F25-03, E-F25-09 and E-F25-12 (docs/specs/02-functional/f25-devops-agents/data/), with their rules BR-F25-02, BR-F25-03 and BR-F25-09;
  - the open-core boundary: D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D415 (docs/specs/06-decisions/technical/d415-supply-chain-controls.md); the service links and copies no AGPL code, and tests/boundary/ checks it in CI, as docs/technical/security/supply-chain-and-licences.md asks;
  - that the closed service belongs in a separate private repository (docs/technical/architecture/repository-layout.md) and is staged here under backend/services/devops, as the ticket graph names it.
- Link D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).
- No footer claiming AGPL-3.0.

backend/services/README.md: add devops to the services table and the status callout, and note that it is the closed service that imports neither erp_models nor backend/shared.

backend/README.md: update what it says of the services.

Run `python3 .claude/scripts/docs/readmes.py graph --folder backend/services/devops --folder backend/services --folder backend` to redraw the graphs. Invent nothing (TKT-8): what the code does not do yet is said to come, with its ticket.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the request models E-F25-01 and E-F25-09",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/requests/"
    ],
    "brief": "Write the pytest tests, before the code, of two models of the closed devops service: BugOrFeatureRequest (E-F25-01, docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md, validation BR-F25-02 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and RequestStatus (E-F25-09, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md, validation BR-F25-09 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md). Each model carries only the fields its page lists.\n\nThe contract the tests import (K11 implements it):\n- `from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest` has the fields company (str), reporter (str), kind (RequestKind) and text (str). All are required, with no default. Each text is stripped, and an empty, non-text or None value is refused.\n- `from erp_devops.models.requests.request_status import RequestStatus` has request (int: the issue number, 1 or more, with bool refused), status (RequestState, required) and release (Optional[str], default None). A release must match MAJOR.MINOR.PATCH in digits, like 3.4.0, once stripped. A status of shipped without a release is refused.\n- `from erp_devops.models.requests.enums import RequestKind, RequestState`. RequestKind has BUG='bug' and FEATURE='feature'. RequestState has RECEIVED='received', STUDIED='studied', PLANNED='planned', SHIPPED='shipped' and DECLINED='declined'. Both are StrEnum with @unique.\n- `from erp_devops.models.requests.exceptions import ...`:\n  - SEInvalidBugOrFeatureRequestException is the base of SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidKind and SEBugOrFeatureRequestInvalidText.\n  - SEInvalidRequestStatusException is the base of SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidRelease and SERequestStatusShippedWithoutRelease.\n- An unknown key raises pydantic's ValidationError (extra='forbid').\n\nWhat to test:\n- Each model gets the six model tests of AGENT.md, 'Tests': test_defaults (built with its required fields only, the optional fields hold their defaults), test_full_valid_construction, test_none_becomes_the_default (release), test_rejects_bad_values (parametrised: field, value, exception), test_rejects_unknown_keys and test_round_trip (model_dump(mode='json') then model_validate gives an equal model).\n- Each enum gets a test of its members and values.\n- Layout: one Test<Subject> class per file, no __init__.py, sentence names, specific exceptions, at most five Python files per folder (put the enum tests in tests/models/requests/enums/), no `|` in types, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md, docs/technical/security/supply-chain-and-licences.md):\n- Import no SimpleERP package (no erp_models, erp_testing or other erp_* of this repository).\n- Copy no SimpleERP test. You may read backend/services/platform/tests/ for the shape, but write every line yourself: the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.\n- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "The files exist under backend/services/devops/tests/models/requests/. `uv run ruff check backend/services/devops/tests/models/requests` and `uv run ruff format --check backend/services/devops/tests/models/requests` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.requests modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the GitHub models E-F25-02 and E-F25-03",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/github/"
    ],
    "brief": "Write the pytest tests, before the code, of two models of the closed devops service:\n- UserFeature (E-F25-02, docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md).\n- UserTicket (E-F25-03, docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md).\n\nThe validation rules are BR-F25-02 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and BR-F25-03 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md). The labels come from D433 (docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md). Each model carries only the fields its page lists.\n\nThe contract the tests import (K12 implements it):\n- `from erp_devops.models.github.user_feature import UserFeature` has issue (int, the issue number), label (UserFeatureLabel) and ticket (int, the issue number of its one ticket). All are required. A number must be 1 or more, and bool and non-int values are refused.\n- `from erp_devops.models.github.user_ticket import UserTicket` has issue (int, 1 or more), component_label (UserTicketLabel) and reporters (int, the count of reporters, 1 or more, with bool refused). All are required.\n- `from erp_devops.models.github.enums import UserFeatureLabel, UserTicketLabel`. UserFeatureLabel has USER='USER'. UserTicketLabel has USER_FEATURE_REQUEST='USER-FEATURE-REQUEST' and USER_REPORTED_BUG='USER-REPORTED-BUG'. Both are StrEnum with @unique.\n- `from erp_devops.models.github.exceptions import ...`:\n  - SEInvalidUserFeatureException is the base of SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel and SEUserFeatureInvalidTicket.\n  - SEInvalidUserTicketException is the base of SEUserTicketInvalidIssue, SEUserTicketInvalidComponentLabel and SEUserTicketInvalidReporters.\n- None is refused with the field's exception, since no field has a default.\n- An unknown key raises pydantic's ValidationError.\n\nWhat to test:\n- Each model gets the six model tests of AGENT.md, 'Tests'. Since no field has a default, test_defaults shows that the model is built from its required fields alone, and test_none_becomes_the_default shows that None is refused.\n- Each enum gets a test of its members and values.\n- Layout: one Test<Subject> class per file, no __init__.py, at most five Python files per folder (put the enum tests in tests/models/github/enums/), no `|`, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package (no erp_* of this repository).\n- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.\n- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "The files exist under backend/services/devops/tests/models/github/. `uv run ruff check backend/services/devops/tests/models/github` and `uv run ruff format --check backend/services/devops/tests/models/github` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.github modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the vulnerability case model E-F25-12",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/vulnerabilities/"
    ],
    "brief": "Write the pytest tests, before the code, of VulnerabilityCase (E-F25-12, docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md), a model of the closed devops service. It carries only the fields the page lists. Computing the deadlines is T1.28, so it is not tested here.\n\nThe contract the tests import (K13 implements it):\n- `from erp_devops.models.vulnerabilities.vulnerability_case import VulnerabilityCase` has these fields:\n  - advisory (str): required, the private advisory's link or identifier, stripped, empty refused.\n  - severity (VulnerabilitySeverity): required.\n  - exploited (bool): default False, only a real bool accepted, None becomes False.\n  - early_warning, notification and final_report (Optional[datetime.date]): default None. A date or an ISO 'YYYY-MM-DD' text is accepted, anything else refused.\n  - fix (Optional[str]): default None. A release MAJOR.MINOR.PATCH in digits, like 3.4.1, once stripped.\n  - disclosed (Optional[datetime.date]): default None.\n- Rules across fields (model_validator, mode 'after'):\n  - Any of early_warning, notification or final_report set while exploited is False raises SEVulnerabilityCaseDeadlinesWithoutExploitation. The page says these dates exist 'if exploited'.\n  - disclosed set without fix raises SEVulnerabilityCaseDisclosedWithoutFix. The page says 'when public, after the fix'.\n- `from erp_devops.models.vulnerabilities.enums import VulnerabilitySeverity` has CRITICAL='critical', HIGH='high', MEDIUM='medium' and LOW='low' (StrEnum, @unique).\n- `from erp_devops.models.vulnerabilities.exceptions import ...`: SEInvalidVulnerabilityCaseException is the base of these:\n  - SEVulnerabilityCaseInvalidAdvisory\n  - SEVulnerabilityCaseInvalidSeverity\n  - SEVulnerabilityCaseInvalidExploited\n  - SEVulnerabilityCaseInvalidEarlyWarning\n  - SEVulnerabilityCaseInvalidNotification\n  - SEVulnerabilityCaseInvalidFinalReport\n  - SEVulnerabilityCaseInvalidFix\n  - SEVulnerabilityCaseInvalidDisclosed\n  - SEVulnerabilityCaseDeadlinesWithoutExploitation\n  - SEVulnerabilityCaseDisclosedWithoutFix\n- An unknown key raises pydantic's ValidationError.\n\nWhat to test:\n- The six model tests of AGENT.md, 'Tests', the two cross-field rules, and the enum.\n- If one file would hold several classes, use a folder named after the subject (AGENT.md, 'Tests'), with helpers.py or conftest.py as needed.\n- At most five Python files per folder, no __init__.py, no `|`, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.\n- The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "The files exist under backend/services/devops/tests/models/vulnerabilities/. `uv run ruff check backend/services/devops/tests/models/vulnerabilities` and `uv run ruff format --check backend/services/devops/tests/models/vulnerabilities` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.vulnerabilities modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the configuration and health models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/config/",
      "backend/services/devops/tests/models/health/"
    ],
    "brief": "Write the pytest tests, before the code, of the closed devops service's configuration model and health model. The service is laid out per D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nThe contract the tests import (K10 implements it):\n- `from erp_devops.models.config.devops_config import DevopsConfig` is the configuration read from conf/app.yaml.\n  - It has no setting yet: the specifications name none for the skeleton, and T1.08 and T1.11 add theirs.\n  - Its model_config is extra='forbid', validate_default=True and frozen=True.\n  - It has no host and no port, which are uvicorn's options.\n  - Test that DevopsConfig() builds, that DevopsConfig.model_validate({}) equals it, that an unknown key raises pydantic's ValidationError, the round trip, and that assigning an attribute is refused (frozen).\n- `from erp_devops.models.health.service_health import ServiceHealth` has status (ServiceHealthState), default ServiceHealthState.OK, and None becomes the default. A value that is not a member or its text raises SEServiceHealthInvalidStatus.\n- `from erp_devops.models.health.enums import ServiceHealthState` has OK='ok' (StrEnum, @unique).\n- `from erp_devops.models.health.exceptions import SEInvalidServiceHealthException, SEServiceHealthInvalidStatus`. The second subclasses the first.\n- ServiceHealth().model_dump(mode='json') == {'status': 'ok'}.\n\nWhat to test:\n- ServiceHealth gets the six model tests of AGENT.md, 'Tests'. DevopsConfig gets those that apply to a model without fields.\n- The enum gets a test of its members and values.\n- At most five Python files per folder, no __init__.py, no `|`, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Copy no file of backend/services/platform/tests/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "The files exist under backend/services/devops/tests/models/config/ and backend/services/devops/tests/models/health/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.models.config and erp_devops.models.health modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the storage and service layers (configuration, logging, health)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/storage/",
      "backend/services/devops/tests/service/"
    ],
    "brief": "Write the pytest tests, before the code, of the storage and service layers of the closed devops service. Together they give the service its configuration and its logs without any SimpleERP library: D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) forbids linking AGPL code, so the service may not use erp_config or erp_logging. The layers follow D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout'.\n\nThe contract the tests import (K14 and K15 implement it):\n- Storage: `from erp_devops.storage.config.config_file_repository import ConfigFileRepository`.\n  - ConfigFileRepository(path: Path, logger: Optional[Logger] = None).read() -> Dict[str, JsonValue] reads a YAML mapping in UTF-8, and an empty file gives {}.\n  - A missing file, YAML that does not parse, or a top level that is not a mapping raises SEConfigFileUnreadableError, a subclass of SEConfigStorageError, from `erp_devops.storage.config.exceptions`. The cause is kept, and the error is logged at ERROR without the file's content.\n- Service, configuration: `from erp_devops.service.config.config_service import ConfigService`.\n  - ConfigService(path: Path, logger: Optional[Logger] = None).load() -> DevopsConfig.\n  - An unreadable file or a key DevopsConfig refuses raises SEDevopsConfigInvalidError, a subclass of SEDevopsConfigError, from `erp_devops.service.config.exceptions`. It is logged at ERROR by the error's type only: a canary value written in the file never appears in caplog.\n- Service, logs: `from erp_devops.service.logs.logging_service import LoggingService`.\n  - LoggingService(path: Path, logger: Optional[Logger] = None).configure() -> None reads the logger YAML through the repository, creates the folder of every file handler's filename, and applies logging.config.dictConfig.\n  - An unreadable or invalid logger file raises SELoggingConfigInvalidError, a subclass of SELoggingError, from `erp_devops.service.logs.exceptions`.\n  - Use tmp_path and monkeypatch.chdir, and restore the root logger's handlers after each test.\n- Service, health: `from erp_devops.service.health.health_service import HealthService`. HealthService(logger: Optional[Logger] = None).check() returns ServiceHealth (from erp_devops.models.health.service_health) with status ServiceHealthState.OK.\n\nRules:\n- Prefer real files to mocks (no unittest.mock).\n- Tests mirror src: tests/storage/config/ and tests/service/{config,logs,health}/.\n- One Test<Subject> class per file, no __init__.py, at most five Python files per folder, no `|`, no Any.\n\nClosed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package (no erp_testing, erp_config, erp_logging).\n- Copy no SimpleERP file: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "The files exist under backend/services/devops/tests/storage/ and backend/services/devops/tests/service/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops storage and service modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the api layer and the service lifecycle",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/api/"
    ],
    "brief": "Write the pytest tests, before the code, of the closed devops service's FastAPI application and its lifecycle, per AGENT.md 'Layout' (the service is a regular FastAPI application with no command line) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).\n\nThe contract the tests import (K16 implements it):\n- `from erp_devops.api.app_factory import AppFactory`. AppFactory.create() is a classmethod with no argument. From the working folder it configures logging from conf/logger.yaml, reads conf/app.yaml into DevopsConfig, and returns a FastAPI application.\n- `from erp_devops.api.http.app_builder import AppBuilder`. AppBuilder(config: DevopsConfig, logger: Optional[Logger] = None).build() returns FastAPI with the health router under /v1 and the lifespan.\n- `from erp_devops.api.http.health_router import HealthRouter`. HealthRouter(service: HealthService, logger: Optional[Logger] = None).router is an APIRouter with GET /health. Through the app, GET /v1/health answers 200 {'status': 'ok'}.\n- `from erp_devops.api.http.app_lifespan import AppLifespan`. AppLifespan(logger: Optional[Logger] = None) is the app's lifespan. Entering and leaving app.router.lifespan_context(app) logs, at INFO, that the service starts and that it stops (caplog).\n\nWhat to test:\n- Run from the service folder with monkeypatch.chdir. The factory returns FastAPI, and /v1/health answers through httpx.ASGITransport.\n- `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 127.0.0.1 --port <free port>`, run with cwd set to the service folder, serves /v1/health and ends cleanly on SIGTERM.\n- Run the same command with cwd set to a tmp folder that holds a copy of the service's conf/ whose app.yaml has an unknown key plus a canary value. It exits non-zero, its output never shows 'Uvicorn running on', and the canary never appears in it.\n- Every child process is killed and waited for in a finally block.\n\nRules:\n- At most five Python files per folder: put the http tests in tests/api/http/.\n- One Test<Subject> class per file, no __init__.py, no `|`, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Do not copy backend/services/platform/tests/api/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "The files exist under backend/services/devops/tests/api/. `uv run ruff check backend/services/devops/tests/api` and `uv run ruff format --check backend/services/devops/tests/api` report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the erp_devops.api modules do not exist yet.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of the configuration files and the Dockerfile",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/conf/",
      "backend/services/devops/tests/image/"
    ],
    "brief": "Write the pytest tests, before the code, of the closed devops service's configuration files and its image. The rules come from AGENT.md 'Layout' (conf/app.yaml with every default written out; conf/logger.yaml with a coloured console and a coloured rotating file written to logs/) and 'Docker images' (one multi-stage Dockerfile, built from the repository root, running uvicorn on the factory on 0.0.0.0), and from D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to test:\n- tests/conf/test_app_yaml.py:\n  - backend/services/devops/conf/app.yaml exists.\n  - yaml.safe_load(...) or {} validates through DevopsConfig.model_validate (from erp_devops.models.config.devops_config, built by K10) and equals DevopsConfig().\n  - Its keys are exactly DevopsConfig.model_fields.\n  - It holds no host and no port.\n- tests/conf/test_logger_yaml.py: conf/logger.yaml loads as a mapping with version 1 and has:\n  - a logging.StreamHandler console handler with a colorlog.ColoredFormatter;\n  - a logging.handlers.RotatingFileHandler writing logs/devops.log in utf-8, with a colorlog.ColoredFormatter that forces colour;\n  - a root level of DEBUG;\n  - no reference to erp_logging or any other SimpleERP module.\n- tests/image/test_dockerfile.py, a static read of backend/services/devops/Dockerfile:\n  - at least two FROM stages;\n  - a build stage that syncs with `uv sync --locked --no-dev --package devops`;\n  - a runtime stage that runs apt-get update before apt-get upgrade, removes /var/lib/apt/lists/* and uninstalls pip, all before a USER line for a non-root user;\n  - a HEALTHCHECK on /v1/health;\n  - a CMD that runs uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 0.0.0.0;\n  - a runtime stage that copies no backend/shared or backend/models folder.\n\nRules: one Test<Subject> class per file, no __init__.py, no `|`, no Any.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Do not copy backend/services/platform/tests/conf/ or tests/image/: write every line yourself, since the boundary test of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "The files exist under backend/services/devops/tests/conf/ and backend/services/devops/tests/image/. `uv run ruff check` and `uv run ruff format --check` on both folders report nothing. `uv run pytest tests/conventions -n 2` passes. The tests fail only because the files and modules they read do not exist yet.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "AGPL boundary check of the closed service",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/boundary/"
    ],
    "brief": "Write the check that no AGPL source of SimpleERP is copied into, or linked from, the closed devops service. This applies D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: closed services never link or copy AGPL code), D415 (docs/specs/06-decisions/technical/d415-supply-chain-controls.md: separate repositories, checked in CI) and docs/technical/security/supply-chain-and-licences.md ('CI checks that no AGPL source is copied into them'). Per AGENT.md, a check is a test in the service's tests/ that CI runs with the others (python.yml runs every service's pytest).\n\nFiles, all under backend/services/devops/tests/boundary/ (at most five Python files):\n- agpl_boundary_scanner.py: one helper class, AgplBoundaryScanner. It is not a Pydantic model, it has no start, stop or run method, and its constants are ClassVar in UPPER_CASE.\n- test_agpl_boundary.py: runs the scanner on the real service.\n- test_agpl_boundary_scanner.py: proves the scanner on tmp_path fixtures.\n- helpers.py or conftest.py if needed.\n\nThe scanner, AgplBoundaryScanner(closed_root: Path, agpl_root: Path), with a method offenders() -> List[str] that returns one line per offence, naming the closed file and the AGPL file:\n- AGPL tree:\n  - The scanner reads every code and configuration file of agpl_root: .py, .pyi, .ts, .tsx, .js, .mjs, .vue, .css, .scss, .html, .sh, .yaml, .yml, .toml, .cfg, .ini and .json files, and Dockerfile*.\n  - It leaves out the closed service's own folder (when it sits inside agpl_root), docs/, Markdown, images and .svg, lock files (uv.lock, pnpm-lock.yaml, package-lock.json), and .git, .venv, node_modules, __pycache__, .mypy_cache, .ruff_cache, .pytest_cache, .graphify, graphify-out, dist, build and worktrees.\n- Closed files: the same kinds of files under closed_root, with the same folders left out.\n- Normalisation: each line is stripped and blank lines are dropped.\n- Offences:\n  - (a) a closed file whose normalised content has at least MIN_FILE_LINES = 5 lines and equals an AGPL file's;\n  - (b) a run of WINDOW_LINES = 20 consecutive normalised lines of a closed file found consecutively in an AGPL file;\n  - (c) a Python import, read with ast, of a top-level package of the AGPL tree (the folders <x>/src/<pkg>/ that hold an __init__.py, such as erp_models, erp_config, erp_logging, erp_lifecycle, erp_context, erp_testing), other than the closed service's own package erp_devops;\n  - (d) a dependency in a closed pyproject.toml that names a project of the AGPL tree (the [project].name of its pyproject.toml files, such as erp-config, erp-models or simpleerp), read with tomllib.\n- AGPL root used by test_agpl_boundary.py: the environment variable ERP_AGPL_SOURCES when it is set (in the private repository, CI checks SimpleERP out there). Otherwise the first parent of the service folder whose pyproject.toml has [project].name 'simpleerp'. When neither is found, the test fails with a clear message and never skips.\n\nTests:\n- test_agpl_boundary.py: the real service backend/services/devops has no offender.\n- test_agpl_boundary_scanner.py, on a fake closed service in tmp_path, against a fake AGPL tree and also against the real repository root:\n  - a .py file copied byte for byte from a real SimpleERP source, read at test time (for example backend/services/platform/src/erp_platform/api/app_factory.py), is an offender (acceptance criterion 2);\n  - the same file reindented with blank lines added is still an offender;\n  - a file that holds 20 copied consecutive lines among its own lines is an offender;\n  - `from erp_config.loading.app_config_loader import AppConfigLoader` is an offender;\n  - a pyproject.toml that depends on erp-config is an offender;\n  - code written for the closed service, and an empty or one-line __init__.py, are not offenders (acceptance criterion 3);\n  - a missing AGPL root fails.\n- Commit no copied text: every fixture is built in tmp_path at run time.\n\nRules:\n- AGENT.md 'Tests': one Test<Subject> class per file, sentence names, no __init__.py, no `|`, no Any, no nested function.\n- Import no SimpleERP package.",
    "done_when": "The files exist under backend/services/devops/tests/boundary/. `uv run ruff check backend/services/devops/tests/boundary` and `uv run ruff format --check backend/services/devops/tests/boundary` report nothing. `uv run pytest tests/conventions -n 2` passes. `uv run pytest backend/services/devops/tests/boundary/test_agpl_boundary_scanner.py -p no:cacheprovider --rootdir backend/services/devops -n 2` passes. test_agpl_boundary.py passes once the service exists (K16 runs it).",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Package scaffold of the devops service and its Dockerfile",
    "agent": "implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "backend/services/devops/pyproject.toml",
      "uv.lock",
      "backend/services/devops/src/erp_devops/__init__.py",
      "backend/services/devops/src/erp_devops/models/__init__.py",
      "backend/services/devops/Dockerfile"
    ],
    "brief": "Create the uv package of the closed devops service in backend/services/devops, laid out per D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md, as the ticket graph names it (area backend/services/devops). The root workspace already includes backend/services/*.\n\npyproject.toml:\n- name 'devops', version '0.1.0', a one-line description of the closed DevOps service of the hosted edition.\n- license 'LicenseRef-Proprietary', never AGPL: it is closed code, and the owner and the lawyer settle the terms (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).\n- requires-python '>=3.13,<3.14'.\n- Third-party dependencies only: fastapi, uvicorn, pydantic, pyyaml and colorlog, with lower bounds in line with uv.lock.\n- **No erp-* or other SimpleERP workspace dependency at all.** D388 says the closed code never links AGPL code, and the boundary check of K08 refuses one.\n- dev group: httpx.\n- uv_build with module-name 'erp_devops'.\n- pytest options: pythonpath ['.'], asyncio_mode 'auto', --strict-markers --timeout=300.\n- No [project.scripts] and no console script (AGENT.md).\n\nOther files:\n- Run `uv lock` to add the member to uv.lock, and change nothing else in it.\n- src/erp_devops/__init__.py and src/erp_devops/models/__init__.py.\n- Dockerfile: multi-stage, with the repository root as build context.\n  - The build stage copies what `uv sync --locked --no-dev --package devops --no-editable` needs: the root pyproject.toml, uv.lock and .python-version, plus the pyproject files or folders of the workspace members that uv needs to check the lock, and backend/services/devops/.\n  - The runtime stage, on python:3.13-slim, runs apt-get update, then upgrade, removes /var/lib/apt/lists/*, uninstalls pip, and adds a non-root user. It copies the venv and backend/services/devops/conf/ only (no backend/shared, no backend/models), makes a writable logs/, switches USER, exposes 8000, has a HEALTHCHECK on /v1/health and a CMD of uvicorn --factory erp_devops.api.app_factory:AppFactory.create --host 0.0.0.0 --port 8000.\n\nClosed-code rule (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md): you may read backend/services/platform/pyproject.toml and its Dockerfile for the shape, but write every line yourself. The boundary check of K08 fails on a file identical to a SimpleERP file or on 20 identical consecutive lines once stripped, comments included. Use your own comments and ordering.",
    "done_when": "`uv sync --locked --all-packages` exits 0, and `uv run --package devops pytest backend/services/devops/tests/image -n 2` passes. `grep -n 'erp-' backend/services/devops/pyproject.toml` finds nothing, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Configuration and health models of the devops service, and conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K07",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/config/",
      "backend/services/devops/src/erp_devops/models/health/",
      "backend/services/devops/conf/app.yaml"
    ],
    "brief": "Implement the models layer for the configuration and the health of the closed devops service, to make the tests of K04 (tests/models/config/, tests/models/health/) and tests/conf/test_app_yaml.py of K07 pass. The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout', 'Pydantic models' and 'Exceptions'.\n\nWhat to build:\n- models/config/devops_config.py: DevopsConfig(BaseModel), with model_config ConfigDict(extra='forbid', validate_default=True, frozen=True).\n  - It has no setting yet: the specifications name none for the skeleton, and T1.08 and T1.11 add theirs.\n  - Its docstring says so, and says that host and port are uvicorn's options.\n  - It is a plain pydantic BaseModel, since erp_config's ConfigSection is AGPL and may not be linked (D388).\n- models/health/service_health.py: ServiceHealth, with status: ServiceHealthState = Field(default=OK, description=...) and validate_status in before mode. None becomes the default, and anything else that is not a member or its value raises SEServiceHealthInvalidStatus.\n- models/health/enums/service_health_state.py: ServiceHealthState(StrEnum, @unique) with OK='ok'. enums/__init__.py re-exports it.\n- models/health/exceptions/: SEInvalidServiceHealthException and SEServiceHealthInvalidStatus (the second subclasses the first), one file each, re-exported by a sorted __all__.\n- conf/app.yaml: an empty mapping ({}) with a short comment that the service has no setting yet and that host and port are uvicorn's.\n\nRules:\n- Each package has its __init__.py.\n- Models never log.\n- Google docstrings, with Attributes listed.\n- No `|`.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- You may read backend/services/platform/src/erp_platform/models/ for the shape, but write every line yourself. The names differ from the platform's on purpose, so that no file matches: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/config backend/services/devops/tests/models/health backend/services/devops/tests/conf/test_app_yaml.py -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "Request models E-F25-01 and E-F25-09",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/requests/"
    ],
    "brief": "Implement erp_devops.models.requests, to make the tests of K01 (backend/services/devops/tests/models/requests/) pass. It holds:\n- BugOrFeatureRequest (E-F25-01, docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md, validation BR-F25-02 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md);\n- RequestStatus (E-F25-09, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md, validation BR-F25-09 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).\n\nThe contract (exact names, from K01's brief):\n- bug_or_feature_request.py: company, reporter and text are required stripped non-empty texts, and kind is a required RequestKind.\n- request_status.py:\n  - request: int, 1 or more, with bool refused.\n  - status: required RequestState.\n  - release: Optional[str], default None, matching digits.digits.digits once stripped, with None becoming the default.\n  - A model_validator in after mode raises SERequestStatusShippedWithoutRelease when the status is shipped and there is no release.\n- enums/request_kind.py: BUG='bug', FEATURE='feature'.\n- enums/request_state.py: RECEIVED, STUDIED, PLANNED, SHIPPED and DECLINED, with lower-case values.\n- enums/__init__.py re-exports both enums.\n- exceptions/ in two sub-folders, bug_or_feature_request/ and request_status/, so that no folder goes past five Python files. Each exception has its own file named after the class.\n  - SEInvalidBugOrFeatureRequestException is the base of SEBugOrFeatureRequestInvalidCompany, InvalidReporter, InvalidKind and InvalidText.\n  - SEInvalidRequestStatusException is the base of SERequestStatusInvalidRequest, InvalidStatus, InvalidRelease and ShippedWithoutRelease.\n  - exceptions/__init__.py re-exports every one of them through a sorted __all__.\n\nRules:\n- Every field has Field(description=...) and a validate_<field> validator in before mode that raises its own exception.\n- extra='forbid'.\n- Messages read 'Invalid <field>: {value!r}.' then 'Must be ...', one sentence per line, with `# noqa: E501` on the first line.\n- Models never log, and these hold personal data (E-F25-01), so no value is ever logged.\n- Follow AGENT.md: D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md), docstrings, typing without `|`.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/requests -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/requests`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "GitHub models E-F25-02 and E-F25-03",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/github/"
    ],
    "brief": "Implement erp_devops.models.github, to make the tests of K02 (backend/services/devops/tests/models/github/) pass. It holds:\n- UserFeature (E-F25-02, docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md);\n- UserTicket (E-F25-03, docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md).\n\nThe validation rules are BR-F25-02 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) and BR-F25-03 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md). The labels come from D433 (docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md).\n\nThe contract (exact names, from K02's brief):\n- user_feature.py: issue and ticket are required ints of 1 or more (bool refused), and label is a required UserFeatureLabel.\n- user_ticket.py: issue is a required int of 1 or more, component_label is a required UserTicketLabel, and reporters is a required int count of 1 or more (bool refused).\n- enums/user_feature_label.py: USER='USER'.\n- enums/user_ticket_label.py: USER_FEATURE_REQUEST='USER-FEATURE-REQUEST', USER_REPORTED_BUG='USER-REPORTED-BUG'.\n- enums/__init__.py re-exports both enums.\n- exceptions/ in two sub-folders, user_feature/ and user_ticket/, so that no folder goes past five Python files.\n  - SEInvalidUserFeatureException is the base of SEUserFeatureInvalidIssue, InvalidLabel and InvalidTicket.\n  - SEInvalidUserTicketException is the base of SEUserTicketInvalidIssue, InvalidComponentLabel and InvalidReporters.\n  - exceptions/__init__.py re-exports all of them through a sorted __all__.\n\nRules:\n- Every field has Field(description=...) and a validate_<field> validator in before mode that raises its own exception. Fields with the same rule may share a validator.\n- extra='forbid'.\n- Messages per AGENT.md 'Messages'.\n- No logging in models.\n- Follow the D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/github`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Vulnerability case model E-F25-12",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/vulnerabilities/"
    ],
    "brief": "Implement erp_devops.models.vulnerabilities, to make the tests of K03 (backend/services/devops/tests/models/vulnerabilities/) pass. It holds VulnerabilityCase (E-F25-12, docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md), with only the fields of its page. The deadline clock belongs to T1.28.\n\nThe contract (exact names, from K03's brief):\n- vulnerability_case.py has these fields:\n  - advisory: a required stripped non-empty text.\n  - severity: a required VulnerabilitySeverity.\n  - exploited: bool, default False, only a real bool accepted, None becoming the default.\n  - early_warning, notification and final_report: Optional[date], default None, accepting a date or an ISO 'YYYY-MM-DD' text.\n  - fix: Optional[str], default None, a release digits.digits.digits.\n  - disclosed: Optional[date], default None.\n- A model_validator in after mode raises:\n  - SEVulnerabilityCaseDeadlinesWithoutExploitation when any deadline date is set while exploited is False;\n  - SEVulnerabilityCaseDisclosedWithoutFix when disclosed is set without fix.\n- enums/vulnerability_severity.py: CRITICAL, HIGH, MEDIUM and LOW, with lower-case values, re-exported by enums/__init__.py.\n- exceptions/: SEInvalidVulnerabilityCaseException is the base of these:\n  - SEVulnerabilityCaseInvalidAdvisory\n  - InvalidSeverity\n  - InvalidExploited\n  - InvalidEarlyWarning\n  - InvalidNotification\n  - InvalidFinalReport\n  - InvalidFix\n  - InvalidDisclosed\n  - DeadlinesWithoutExploitation\n  - DisclosedWithoutFix\n  - Spread them over sub-folders (for example fields/ and rules/) so that no folder goes past five Python files. exceptions/__init__.py re-exports every one of them through a sorted __all__.\n\nRules:\n- Every field has Field(description=...) and a validate_<field> validator in before mode that raises its own exception. The date fields may share one validator, as long as each raises its own field's exception.\n- extra='forbid'.\n- Messages per AGENT.md 'Messages'.\n- No logging in models.\n- Follow the D438 layout (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- Write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/vulnerabilities -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/models/vulnerabilities`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Storage layer: the configuration file repository",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/storage/"
    ],
    "brief": "Implement the storage layer of the closed devops service, to make backend/services/devops/tests/storage/ of K05 pass. D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) forbids linking erp_config, so the service reads its YAML files itself. The layer follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout': storage reads data and does nothing else.\n\nWhat to build:\n- storage/__init__.py and storage/config/__init__.py.\n- storage/config/config_file_repository.py: ConfigFileRepository(path: Path, logger: Optional[Logger] = None).read() -> Dict[str, JsonValue].\n  - It opens the file with encoding='utf-8' and reads it with yaml.safe_load. An empty document gives {}.\n  - A missing file, a YAML error, or a top level that is not a mapping raises SEConfigFileUnreadableError, keeping the cause (`from error`). It logs at ERROR just before raising, naming the path and type(error).__name__, never the content.\n  - It logs at DEBUG what it reads and at INFO what it read.\n- storage/config/exceptions/: SEConfigStorageError (layer base, 'Base class for every error raised while reading a configuration file.') and SEConfigFileUnreadableError, one file each, re-exported by a sorted __all__.\n\nRules (AGENT.md): the logger as last constructor argument, lazy log arguments, banners, Google docstrings, no `|`, the three import-group comments.\n\nClosed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- You may read backend/services/platform/src/erp_platform/storage/ for the shape, but write every line yourself: the boundary check of K08 fails on an identical file or on 20 identical consecutive lines.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/storage -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/storage`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Service layer: configuration, logging and health, and conf/logger.yaml",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K07",
      "K10",
      "K14"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/",
      "backend/services/devops/conf/logger.yaml"
    ],
    "brief": "Implement the service layer of the closed devops service, to make backend/services/devops/tests/service/ of K05 and tests/conf/test_logger_yaml.py of K07 pass. It gives the service its configuration and its logs with no SimpleERP library (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: never linking AGPL code). The layout follows D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and AGENT.md 'Layout': service imports storage and models, never api.\n\nWhat to build:\n- service/config/config_service.py: ConfigService(path: Path, logger: Optional[Logger] = None).load() -> DevopsConfig. It reads the file through ConfigFileRepository and validates it with DevopsConfig.model_validate. A SEConfigStorageError or a pydantic ValidationError becomes SEDevopsConfigInvalidError, `from error`, logged at ERROR by type(error).__name__ only.\n- service/config/exceptions/: SEDevopsConfigError (base) and SEDevopsConfigInvalidError.\n- service/logs/logging_service.py: LoggingService(path: Path, logger: Optional[Logger] = None).configure() -> None. It reads the logger YAML through ConfigFileRepository, creates the parent folder of every handler's 'filename', and applies logging.config.dictConfig. A storage error, or a ValueError, TypeError, AttributeError or ImportError from dictConfig, becomes SELoggingConfigInvalidError, `from error`.\n- service/logs/exceptions/: SELoggingError (base) and SELoggingConfigInvalidError.\n- service/health/health_service.py: HealthService(logger: Optional[Logger] = None).check() -> ServiceHealth, with status OK.\n- Each package gets its __init__.py, and each exceptions package re-exports through a sorted __all__.\n- conf/logger.yaml: version 1, disable_existing_loggers false.\n  - A console logging.StreamHandler to stdout, with a colorlog.ColoredFormatter.\n  - A logging.handlers.RotatingFileHandler to logs/devops.log (encoding utf-8, a size limit and backups), with a colorlog.ColoredFormatter and force_color true.\n  - asyncio at WARNING, root at DEBUG with both handlers.\n  - No erp_logging filter or formatter.\n\nRules (AGENT.md 'Logging'): every method logs at the levels that apply, with lazy arguments; never log a value from the configuration. Banners, Google docstrings, no `|`.\n\nClosed-code rules (D388, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package.\n- You may read backend/services/platform/ and backend/shared/logging/ for the shape only, and write every line yourself, conf/logger.yaml included: choose your own format string and layout. The boundary check of K08 fails on an identical file or on 20 identical consecutive lines once stripped.",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service backend/services/devops/tests/conf -n 2` passes. `uv run ruff check backend/services/devops/src/erp_devops/service`, `uv run ruff format --check` on the edited files and `uv run mypy backend/services/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Api layer: application factory, builder, health router and lifespan",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K08",
      "K15"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/api/"
    ],
    "brief": "Implement the api layer of the closed devops service: its FastAPI application and its lifecycle. This makes backend/services/devops/tests/api/ of K06 pass, then the whole service's tests, the boundary check of K08 included (acceptance criteria 2 to 4 of docs/tickets/T1.06/TICKET.md). The rules come from AGENT.md 'Layout' (every service is a regular FastAPI application, with no command line), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nWhat to build:\n- api/__init__.py and api/http/__init__.py.\n- api/app_factory.py: AppFactory, with ClassVars SERVICE='devops', CONFIG_PATH='conf/app.yaml' and LOGGER_PATH='conf/logger.yaml', and a create() classmethod with no argument. It runs LoggingService(Path(LOGGER_PATH)).configure() first, then ConfigService(Path(CONFIG_PATH), logger).load(), then returns AppBuilder(config, logger).build(). An invalid configuration raises before the application exists, so uvicorn exits non-zero without serving.\n- api/http/app_builder.py: AppBuilder(config, logger).build() -> FastAPI. It sets lifespan=AppLifespan(logger) and includes HealthRouter(HealthService(logger), logger).router under API_PREFIX='/v1'.\n- api/http/health_router.py: HealthRouter. It owns an APIRouter with GET /health that returns HealthService.check() as JSON ({'status': 'ok'}).\n- api/http/app_lifespan.py: AppLifespan, an async context manager over the app (for example an @asynccontextmanager async __call__). It logs at INFO that the service starts and that it stops.\n- No runnable and no job: the skeleton runs none.\n- The api layer imports service and models, never storage.\n\nRules: AGENT.md banners (sync before async), docstrings, logging, no `|`, no module-level application.\n\nClosed-code rules (D388 docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, D415 docs/specs/06-decisions/technical/d415-supply-chain-controls.md):\n- Import no SimpleERP package (no erp_context middleware, no erp_config, no erp_logging).\n- Write every line yourself, without copying backend/services/platform/src/erp_platform/api/.\n- If the boundary test reports another task's file, report it as blocked_by with the lines to change (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests -n 2` passes, including tests/boundary/test_agpl_boundary.py. `uv run ruff check backend/services/devops`, `uv run ruff format --check backend/services/devops` and `uv run mypy backend/services/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 5
  },
  {
    "id": "K17",
    "title": "READMEs and graphs of backend/services/devops, backend/services and backend",
    "agent": "doc-writer",
    "depends_on": [
      "K08",
      "K11",
      "K12",
      "K13",
      "K16"
    ],
    "files": [
      "backend/services/devops/README.md",
      "backend/services/devops/.graphify/",
      "backend/services/README.md",
      "backend/services/.graphify/",
      "backend/README.md",
      "backend/.graphify/"
    ],
    "brief": "Write the README of the new package backend/services/devops, and update the READMEs of the folders above it, backend/services and backend, with their graphify graphs (TKT-29). Use the readme skill (.claude/skills/readme/) and its template, with the root README as the model.\n\nbackend/services/devops/README.md:\n- Header, badges for what the service really uses (Python 3.13, FastAPI, pydantic, Docker, pytest), and a licence badge that is proprietary or 'closed, hosted edition', never AGPL.\n- A pitch, and a status callout: skeleton and request models by T1.06; the intake API by T1.08, triage targets by T1.11 and the agent run record by T1.12 (docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md).\n- Then the sections 📑 Table of contents, 🔭 Overview, 💼 Business logic, ⚙️ How it works (with a Mermaid diagram of AppFactory, LoggingService, ConfigService, ConfigFileRepository, AppBuilder, HealthRouter and AppLifespan, each step linked to its file), 🕸️ Code graph and 📁 Structure (the tree, one comment per entry), then Usage, Configuration, Testing and Related documentation.\n- Business logic covers:\n  - the models E-F25-01, E-F25-02, E-F25-03, E-F25-09 and E-F25-12 (docs/specs/02-functional/f25-devops-agents/data/), with their rules BR-F25-02, BR-F25-03 and BR-F25-09;\n  - the open-core boundary: D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D415 (docs/specs/06-decisions/technical/d415-supply-chain-controls.md); the service links and copies no AGPL code, and tests/boundary/ checks it in CI, as docs/technical/security/supply-chain-and-licences.md asks;\n  - that the closed service belongs in a separate private repository (docs/technical/architecture/repository-layout.md) and is staged here under backend/services/devops, as the ticket graph names it.\n- Link D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n- No footer claiming AGPL-3.0.\n\nbackend/services/README.md: add devops to the services table and the status callout, and note that it is the closed service that imports neither erp_models nor backend/shared.\n\nbackend/README.md: update what it says of the services.\n\nRun `python3 .claude/scripts/docs/readmes.py graph --folder backend/services/devops --folder backend/services --folder backend` to redraw the graphs. Invent nothing (TKT-8): what the code does not do yet is said to come, with its ticket.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops --folder backend/services --folder backend` prints nothing, and `uv run pytest tests/layout/test_folder_readmes.py tests/harness/docs/test_readmes.py -n 2` passes.",
    "wave": 6
  }
]
```

</details>
