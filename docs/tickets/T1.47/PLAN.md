# T1.47 plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)
- [D583](../../specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md)
- [D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [the repository layout](../../technical/architecture/repository-layout.md)
- [📜 D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)
- [📜 D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)
- [📜 D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
<!-- /ticket:specs -->

## Summary

T1.47 applies D582 (folders grouped by domain), D583 (kebab case in values and in the names of non-Python files) and D584 (no kind suffix in file names) to backend/devops, backend/models, backend/platform, backend/shared and frontend/devops. The plan has 20 tasks over 8 waves.

- **Wave 1 (8 test-writers):** tests for the revised D582 entity-folder and twin-folder scanners, the new kebab-case scanner, the kind-suffix and router scanner, the devops domain tree with the ticket draft builder, the uvicorn commands of the devops and platform images, and the kebab-case expectations of the front end.
- **Wave 2:** the three scanner implementations. Only K09 changes tests/conventions/helpers.py in this wave: it adds DOMAIN_AREAS.
- **Waves 3 to 7: the moves and renames, one after another.** Each of them rewrites imports in backend/devops, so no two can run in the same wave. The order is: the erp_models domain tree (K12), the devops service and storage domain tree with HealthDataGuard in utils/guard.py (K13), the devops D584 renames (K14), the platform and shared-library D584 renames (K15), then the back-end kebab-case conversion (K16).
- **The front-end kebab-case conversion (K17)** runs in wave 3 beside K12, because they share no file.
- **Wave 8 (3 doc-writers):** AGENT.md and the pages of docs/technical (but for the two pages T1.36 holds), the READMEs of devops, models and platform, and the READMEs of the shared libraries, frontend/devops and frontend/packages/i18n, each with its graph redrawn.
- **Left to `ticket_tree.py integrate`:** the container READMEs and backend/models/importers.yaml.

The plan fixes in full the old-to-new path of every module and the list of exceptions to D583 and D584, for the owner to approve.

## Assumptions

- Ticket starts after T1.46 is merged, as the roadmap row states.
- D582 covers only service/ and storage/ of devops and the listed erp_models kinds; api/, backend/shared, plugins/, sdk/ and front ends keep D580 folders, so revised tests accept both shapes.
- Class names do not change: a move renames files and folders only.
- There is no service/github/user/ticket/draft.py: D581 merged TicketDraftService into UserTicketService, and the owner chose on 2026-12-04, with the plan, that the draft stays in UserTicketService (one class per entity), so criterion 4 does not name draft.py (TKT-3).
- Whether a domain prefix is dropped from structural file names (enums.py, exceptions files) is set by the plan.
- The kebab-case exceptions (GitHub App permissions, webhook events, OpenAPI keywords, Helm _helpers.tpl) and the file-name pairs that would collapse (app_factory/app_lifespan, test stand-ins) are listed by the plan and approved with it.
- CSS class names keep their shape and JSON field names stay snake case (D583).
- The roadmap row names no use case, business rule, entity, flow or budget; no screen is built (frontend/devops changes only by D583), so Screens touched says no screen and Budgets touched says none.
- The domain mapping of every folder (service/ and storage/ of devops; records, schema/requests, schema/responses, configuration and catalogs of erp_models) is the one the interfaces of K12 and K13 give. The owner approves it with the plan (D582, TKT-3). A folder of those kinds that the mapping does not name stays where it is and is reported by K12.
- UserTicketService keeps draft() and _kind_label as they are, and no draft helper class is written: every operation on one entity stays in one class (owner, 2026-12-04; D581, AGENT.md). D582's example file draft.py is therefore not created.
- The structural file names keep the full name of their model or domain (exceptions/<model>_exceptions.py, exceptions/<domain>_errors.py, enums.py, conftest.py, helpers.py): the domain prefix is not dropped from them, and the prefix rule skips everything below exceptions/ (D582).
- The prefix rule ('a name starting with one of its folders' name followed by _ loses that prefix, repeatedly') applies to the src/ and tests/ trees of the domain areas alike, test files and test-class folders included, since each test folder follows its source (D582).
- storage/json_lines/ (JsonLinesRepository) moves to storage/bases/json_lines.py, because it is a base repository. company_source moves to storage/copy/. The GitHub repositories go to storage/github/ (user/ticket/ticket.py, vulnerability.py), and storage/exceptions/ (github_errors.py, secret_errors.py) stays as a folder about no entity.
- In erp_models, the devops models of the platform domain sit in platform/ beside the platform service's platform_config/, which stays at the top of configuration/ with config_section/, context_config/ and country_rules_config/: D582 covers only the devops domains. mcp_config/ and mcp_server_entry/ go to agent/ (the MCP servers given to the agents). schema/requests/read/ (ReadIssue, ReadView) goes to github/read/.
- DOMAIN_AREAS lists, for each area, the only top folders allowed. A new top folder there means changing tests/conventions/helpers.py. This holds only for devops and the five kinds of erp_models: other services keep D580 and need no change to tests/conventions/.
- Exceptions to D583, each with the system that fixes its spelling: 'pull_requests' (a GitHub App permission); the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse' (Claude Code's allowed tools and the CI workflows address them as mcp__<server>__<tool>); GRAPH_REPORT.md (graphify); Helm's _helpers.tpl; the operation ids that FastAPI generates in openapi.json. Also kept: Python names, enum member names, configuration keys and JSON field names, and CSS classes (D583). The owner approves the list with the plan.
- 'pull_request' (DevOpsAgentRun) and every other enum value with an underscore are SimpleERP's own values, so they become kebab case ('pull-request').
- The pairs that would drop to one name, and the folders renamed with their file (D584): api/app_factory.py becomes api/app.py and api/app_lifespan.py becomes api/lifespan.py (devops and platform); stand_in_handler.py becomes stand_in.py (devops tests and erp_testing); stand_in_runnable_factory.py becomes stand_in_runnable.py; stand_in_metering_handler.py becomes stand_in_metering.py; erp_context's refusal_handler/ becomes refusal/ and operation_not_supported_handler/ becomes operation_not_supported/; the routers api/v1/health.py of devops and platform become api/v1/health/health.py; api/v1/resource_router.py becomes api/v1/resource.py and is not judged a router (ResourceRouter is a base). If a target name is already taken, K15 stops and reports it.
- frontend/packages/i18n is not among the folders D583 names, but it is converted as the reader of the back-end message keys it mirrors (tests/ci/detect_changes/catalogs/test_catalog_mirrors.py).
- docs/technical/delivery/ci-cd-and-stages.md and docs/technical/operations/devops.md are held by T1.36 and are not touched. Any path in them that this ticket renames is left for T1.36 or a follow-up (TKT-16).
- The harness readers of renamed product files are updated, but only their paths: .github/scripts/erp_ci/changes/change_selector.py, .github/scripts/erp_ci/api/, the docstring of .claude/scripts/erp_harness/layout/ci_selection.py, the texts of .claude/rules/enforcement.json and docs/harness/rules/tkt-6.md. The harness otherwise keeps its own naming (D584).
- TICKET.md lists no screen, so no Playwright test is added. K08 only changes the values that the existing e2e specs compare (TKT-21).
- The moves, renames and conversion run one after another (K12 to K16), because each rewrites imports in backend/devops; only K17 (front end) runs beside them. backend/models/importers.yaml and the container READMEs (backend, backend/shared, frontend, frontend/packages) belong to no task: `ticket_tree.py integrate` redraws them (TKT-16, TKT-29).
- No relayed user request was given to this planner. Nothing outside the brief was acted on (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11) | 3 of 3 |
| 3 | [K12](#k12), [K17](#k17) | 2 of 2 |
| 4 | [K13](#k13) | 1 of 1 |
| 5 | [K14](#k14) | 1 of 1 |
| 6 | [K15](#k15) | 1 of 1 |
| 7 | [K16](#k16) | 1 of 1 |
| 8 | [K18](#k18), [K19](#k19), [K20](#k20) | 3 of 3 |
| 9 | [K21](#k21), [K22](#k22), [K23](#k23) | 3 of 3 |
| 10 | [K24](#k24) | 1 of 1 |
| 11 | [K25](#k25) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: the D582 entity-folder scanner (repeated prefixes, flat domain rows, areas) | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: the D582 twin-folder and class-count rules of the service scanner | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K03](#k03) Tests: the D583 kebab-case scanner | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K04](#k04) Tests: the D584 kind-suffix rule and the router file rule | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K05](#k05) Tests: the devops domain tree and HealthDataGuard in utils/guard.py | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K06](#k06) Tests: the devops image serves erp_devops.api.app:AppFactory.create | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K07](#k07) Tests: the platform image serves erp_platform.api.app:AppFactory.create | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K08](#k08) Tests: kebab-case values and message keys in the devops front end and the i18n package | 🧪 test-writer | none | [K17](#k17), [K22](#k22), [K24](#k24) |
| 2 | [K09](#k09) Implement the D582 rules of the entity-folder and service-entity scanners | 🐍 implementer | [K01](#k01), [K02](#k02) | [K12](#k12), [K18](#k18), [K21](#k21) |
| 2 | [K10](#k10) Implement the D583 kebab-case scanner | 🐍 implementer | [K03](#k03) | [K17](#k17), [K16](#k16), [K18](#k18) |
| 2 | [K11](#k11) Implement the D584 kind-suffix and router rules of the file-name scanner | 🐍 implementer | [K04](#k04) | [K14](#k14), [K18](#k18) |
| 3 | [K12](#k12) Move the erp_models kinds records, schema, configuration and catalogs into the D582 domain tree | 🐍 implementer | [K09](#k09) | [K13](#k13), [K21](#k21), [K23](#k23) |
| 3 | [K17](#k17) Kebab case in frontend/devops and the i18n package | 🖥️ frontend-implementer | [K08](#k08), [K10](#k10) | [K18](#k18), [K20](#k20), [K22](#k22), [K24](#k24) |
| 4 | [K13](#k13) Group the devops service and storage layers by domain, with HealthDataGuard in utils/guard.py | 🐍 implementer | [K12](#k12), [K05](#k05) | [K14](#k14), [K21](#k21) |
| 5 | [K14](#k14) Drop the kind suffixes of devops: api/app.py, api/lifespan.py, routers named after their entity, handlers and factories | 🐍 implementer | [K13](#k13), [K11](#k11), [K06](#k06) | [K15](#k15) |
| 6 | [K15](#k15) Drop the kind suffixes of backend/platform and the shared libraries | 🐍 implementer | [K14](#k14), [K07](#k07) | [K16](#k16), [K21](#k21), [K23](#k23), [K25](#k25) |
| 7 | [K16](#k16) Kebab case in the back end: enum values, codes and keys, catalogue and fixture file names, and their readers | 🐍 implementer | [K15](#k15), [K10](#k10) | [K18](#k18), [K19](#k19), [K20](#k20) |
| 8 | [K18](#k18) AGENT.md and the technical pages: domain folders, kebab case, no kind suffix | 📝 doc-writer | [K09](#k09), [K10](#k10), [K11](#k11), [K16](#k16), [K17](#k17) | none |
| 8 | [K19](#k19) READMEs and graphs of backend/devops, backend/models and backend/platform | 📝 doc-writer | [K16](#k16) | [K25](#k25) |
| 8 | [K20](#k20) READMEs and graphs of the changed shared libraries, frontend/devops and frontend/packages/i18n | 📝 doc-writer | [K16](#k16), [K17](#k17) | none |
| 9 | [K21](#k21) Verify fixes: the entity scanners for D582, the moved records, import groups, five files, the platform health helper | 🐍 implementer | [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | none |
| 9 | [K22](#k22) Verify fixes: kebab-case locale keys in the intake views and the intake e2e fixture | 🖥️ frontend-implementer | [K08](#k08), [K17](#k17) | none |
| 9 | [K23](#k23) Verify fixes: dead links in the country-rules, entities and packs/countries READMEs | 📝 doc-writer | [K12](#k12), [K15](#k15) | none |
| 10 | [K24](#k24) Verify fixes: the i18n error-catalogue test reads the kebab-case catalogue files | 🖥️ frontend-implementer | [K08](#k08), [K17](#k17) | none |
| 11 | [K25](#k25) Review fix: backend/README.md names api/app.py and the working uvicorn commands | 📝 doc-writer | [K15](#k15), [K19](#k19) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: the D582 entity-folder scanner (repeated prefixes, flat domain rows, areas)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the D582 twin-folder and class-count rules of the service scanner"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the D583 kebab-case scanner"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: the D584 kind-suffix rule and the router file rule"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: the devops domain tree and HealthDataGuard in utils/guard.py"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: the devops image serves erp_devops.api.app:AppFactory.create"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: the platform image serves erp_platform.api.app:AppFactory.create"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: kebab-case values and message keys in the devops front end and the i18n package"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Implement the D582 rules of the entity-folder and service-entity scanners"]:::implementer
    K10["K10 · 🐍 implementer<br/>Implement the D583 kebab-case scanner"]:::implementer
    K11["K11 · 🐍 implementer<br/>Implement the D584 kind-suffix and router rules of the file-name scanner"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Move the erp_models kinds records, schema, configuration and catalogs into the D582 domain tree"]:::implementer
    K17["K17 · 🖥️ frontend-implementer<br/>Kebab case in frontend/devops and the i18n package"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Group the devops service and storage layers by domain, with HealthDataGuard in utils/guard.py"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Drop the kind suffixes of devops: api/app.py, api/lifespan.py, routers named after their entity, handlers and factories"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Drop the kind suffixes of backend/platform and the shared libraries"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Kebab case in the back end: enum values, codes and keys, catalogue and fixture file names, and their readers"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K18["K18 · 📝 doc-writer<br/>AGENT.md and the technical pages: domain folders, kebab case, no kind suffix"]:::doc_writer
    K19["K19 · 📝 doc-writer<br/>READMEs and graphs of backend/devops, backend/models and backend/platform"]:::doc_writer
    K20["K20 · 📝 doc-writer<br/>READMEs and graphs of the changed shared libraries, frontend/devops and frontend/packages/i18n"]:::doc_writer
  end
  subgraph W9["Wave 9"]
    direction TB
    K21["K21 · 🐍 implementer<br/>Verify fixes: the entity scanners for D582, the moved records, import groups, five files, the platform health helper"]:::implementer
    K22["K22 · 🖥️ frontend-implementer<br/>Verify fixes: kebab-case locale keys in the intake views and the intake e2e fixture"]:::frontend_implementer
    K23["K23 · 📝 doc-writer<br/>Verify fixes: dead links in the country-rules, entities and packs/countries READMEs"]:::doc_writer
  end
  subgraph W10["Wave 10"]
    direction TB
    K24["K24 · 🖥️ frontend-implementer<br/>Verify fixes: the i18n error-catalogue test reads the kebab-case catalogue files"]:::frontend_implementer
  end
  subgraph W11["Wave 11"]
    direction TB
    K25["K25 · 📝 doc-writer<br/>Review fix: backend/README.md names api/app.py and the working uvicorn commands"]:::doc_writer
  end
  K01 --> K09
  K02 --> K09
  K03 --> K10
  K04 --> K11
  K09 --> K12
  K08 --> K17
  K10 --> K17
  K12 --> K13
  K05 --> K13
  K13 --> K14
  K11 --> K14
  K06 --> K14
  K14 --> K15
  K07 --> K15
  K15 --> K16
  K10 --> K16
  K09 --> K18
  K10 --> K18
  K11 --> K18
  K16 --> K18
  K17 --> K18
  K16 --> K19
  K16 --> K20
  K17 --> K20
  K09 --> K21
  K12 --> K21
  K13 --> K21
  K15 --> K21
  K08 --> K22
  K17 --> K22
  K12 --> K23
  K15 --> K23
  K08 --> K24
  K17 --> K24
  K15 --> K25
  K19 --> K25
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: the D582 entity-folder scanner (repeated prefixes, flat domain rows, areas)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/test_entity_folder_scanner.py`
- `tests/conventions/entity_folders/test_entity_folders.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/entity_folders/test_entity_folders.py` collects every test, any error being only the import of `DOMAIN_AREAS` not written yet; the fixture cases cover each breach listed in the brief.

**Brief:**

Revise the tests of the one-folder-per-entity rule to D582. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (it revises D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md); the conventions page docs/technical/architecture/conventions.md; the repository layout docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests' (one Test&lt;Subject> class per file, sentence names, pytest.mark.parametrize, no unittest.mock, real temporary trees under tmp_path).

1. In test_entity_folder_scanner.py, keep the D580 cases of the packages that keep D580 (api/, backend/shared, plugins, sdk, backend/platform) and prove that files below a domain area are no longer judged by mixed_entity_folders and plural_entity_folders. Build each fixture tree with a custom `areas` mapping, or with the real DOMAIN_AREAS paths created under tmp_path. Then add these cases. (a) repeated_prefixes fails on `service/request/request_triage.py`, on the test mirror `tests/service/request/test_request_triage.py`, on a folder `records/github/github_issue/` and on `records/github/issue/issue_draft.py`. It passes on `request/request.py`, `github/user/ticket/ticket.py`, `github/user/feature.py`, `request/exceptions/request_triage_errors.py` (below exceptions/), `enums.py` and `conftest.py`. (b) flat_domain_rows fails on a flat row of entity folders (`service/user_ticket/`, `service/budget/` beside the domain folders) and passes on the decided tops. (c) stale_domain_areas reports an area that names no folder. Replace the CLEAN entry `api/app_factory.py` with `api/app.py` (D584).
2. In test_entity_folders.py, keep the repository tests and add one asserting each of repeated_prefixes(), flat_domain_rows() and stale_domain_areas() returns [] on the repository (ROOT from tests.conventions.helpers). These fail until K12 and K13 move the trees. That is expected.

Pin the scanner to the interface below exactly: the method names, the constructor and the report texts. Write only the two files above. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted error is a missing name of the pinned interface (DOMAIN_AREAS), which you report.

Interface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:
- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:
  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}
  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}
  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}
  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}

Module tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):
- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)
- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '&lt;file path>: not of &lt;folder name>' as today, every file below a key of self.areas left out
- def plural_entity_folders(self) -> List[str]: the rule and report '&lt;folder path>: plural of &lt;singular>' as today, files below an area left out
- def stale_no_entity_folders(self) -> List[str]: unchanged
- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '&lt;name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '&lt;path relative to the root>: repeats &lt;folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails
- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '&lt;folder path>: not a domain of &lt;area>', sorted
- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '&lt;area> names no folder', sorted
No method raises.

Module tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):
- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)
- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '&lt;folder path>: &lt;a> and &lt;b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails
- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '&lt;folder path>: &lt;n> &lt;Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '&lt;file path>: &lt;n> &lt;Suffix> classes'. Sorted
- def init_only_packages(self) -> List[str]: unchanged
- def services_outside_service_layer(self) -> List[str]: unchanged
No method raises.

### <a id="k02"></a>K02: Tests: the D582 twin-folder and class-count rules of the service scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/conventions/service_entities/test_service_entity_scanner.py`
- `tests/conventions/service_entities/test_service_entities.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/service_entities/test_service_entity_scanner.py tests/conventions/service_entities/test_service_entities.py` collects every test, any error being only an import of the pinned interface not written yet (DOMAIN_AREAS).

**Brief:**

Revise the tests of the 'two folders of one entity' rule (twin_entity_folders) and of the class count (entity_class_counts) to D582. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (it revises D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md and D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md); docs/technical/architecture/service-and-repository-layers.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'Tests'.

1. In test_service_entity_scanner.py, build fixture services under tmp_path (`backend/<svc>/Dockerfile`, `src/erp_<svc>/__init__.py`). Pass a custom `areas` mapping, or create the real DOMAIN_AREAS paths. Cases inside an area: (a) twin_entity_folders fails on `service/request/` beside `service/request_triage/`, and on `service/github/user/ticket/` beside `service/github/user/ticket.py`. It passes on the decided tree: `github/user/ticket/ticket.py`, `github/user/feature.py`, `spend/budget.py` and `cost.py`, `agent/devops_agent.py` and `quality.py`, `health_data_guard/utils/guard.py`, `storage/copy/copy.py` and `company_source.py`. (b) entity_class_counts accepts a domain folder holding several service files, plus helper files without a Service class (`agent/kpi_calculator.py`, `copy/masker.py`). It fails on one file defining two Service classes. Keep the cases outside the areas (a D580 service: exactly one Service class per entity folder, `<a>/ and <b>/` twins). Check the report texts exactly.
2. In test_service_entities.py, keep the repository tests (each method returns [] on ROOT). They fail until K13 moves the devops tree. That is expected.

Pin the scanner to the interface below exactly. Write only these two files. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`.

Interface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:
- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:
  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}
  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}
  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}
  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}

Module tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):
- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)
- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '&lt;file path>: not of &lt;folder name>' as today, every file below a key of self.areas left out
- def plural_entity_folders(self) -> List[str]: the rule and report '&lt;folder path>: plural of &lt;singular>' as today, files below an area left out
- def stale_no_entity_folders(self) -> List[str]: unchanged
- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '&lt;name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '&lt;path relative to the root>: repeats &lt;folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails
- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '&lt;folder path>: not a domain of &lt;area>', sorted
- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '&lt;area> names no folder', sorted
No method raises.

Module tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):
- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)
- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '&lt;folder path>: &lt;a> and &lt;b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails
- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '&lt;folder path>: &lt;n> &lt;Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '&lt;file path>: &lt;n> &lt;Suffix> classes'. Sorted
- def init_only_packages(self) -> List[str]: unchanged
- def services_outside_service_layer(self) -> List[str]: unchanged
No method raises.

### <a id="k03"></a>K03: Tests: the D583 kebab-case scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/conventions/kebab_case/test_kebab_case_scanner.py`
- `tests/conventions/kebab_case/test_kebab_case.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/kebab_case/` collects every test, any error being only the import of `tests.conventions.kebab_case.kebab_case_scanner` not written yet.

**Brief:**

Write the tests of the new kebab-case rule. Specs: D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md; docs/technical/architecture/conventions.md. tests/conventions/ already holds 5 Python files, so the new tests go in the new sub-folder tests/conventions/kebab_case/ (no __init__.py, as in every tests folder). Rules: AGENT.md 'Tests'.

1. test_kebab_case_scanner.py, class TestKebabCaseScanner, with fixture trees under tmp_path, one test per breach and per pass. Breaches: a StrEnum member `RIGHT_CHANGED = 'right_changed'` under backend/; a catalogue `backend/x/conf/catalogs/error-codes.yaml` holding the value `errors.devops_intake_01.title` and a data key `credit_card`; a key `devops_intake_01` in `frontend/devops/src/locales/intake/intake.en.json` and in `frontend/packages/i18n/src/catalogues/en/errors.json`; files named `error_codes.yaml`, `openapi_before.json` and `health_practice.json` under backend/ or frontend/devops/. Passes: `RIGHT_CHANGED = 'right-changed'`; the exception values (`pull_requests`, `copy_status`); a catalogue key `title_key` that a class of `backend/models/src/` annotates (a field name stays snake case); a free-text or regex value with spaces; `GRAPH_REPORT.md` and `_helpers.tpl`; any `.py` file name; a file below node_modules/. Check the exact report texts and the constructor overrides (value_exceptions, file_exceptions).
2. test_kebab_case.py, class TestKebabCase: each of the four methods returns [] on the repository (ROOT of tests.conventions.helpers). These fail until K16 and K17 convert the values. That is expected.

Pin the scanner to the interface below exactly. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted error is the import of the module K10 writes.

Interface (the tests and the code meet on it): Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:
- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')
- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')
- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'
- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'
- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+')
- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__&lt;server>__&lt;tool>)
- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)
- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)
- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: "&lt;path>:&lt;line> &lt;Class>.&lt;MEMBER> = '&lt;value>'"
- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): "&lt;path>: key '&lt;key>'". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: "&lt;path>: value '&lt;value>'"
- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': "&lt;path>: key '&lt;dotted path of the keys>'"
- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '&lt;path>: file name holds an underscore'
- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.

### <a id="k04"></a>K04: Tests: the D584 kind-suffix rule and the router file rule

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `tests/conventions/file_names/test_layer_name_scanner.py`
- `tests/conventions/file_names/test_layer_names.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/file_names/` collects every test with no error.

**Brief:**

Extend the tests of the D579 file-name rule to the ten kind words and to the routers. Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md, which extends D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'Tests'.

1. test_layer_name_scanner.py: keep the five D579 suffix cases, and add one breach per new word, with pytest.mark.parametrize: `api/v1/audit/audit_router.py`, `api/exception_handlers/run_problem_handler.py`, `api/company_context/company_context_middleware.py`, `api/app_lifespan.py`, `api/app_factory.py`, `service/factories/sqlite/sqlite_relay_factory.py`, and test files `tests/api/test_app_factory.py` and `tests/factories/stand_in_runnable_factory.py`. A file listed in `listed` passes. Add misnamed_routers cases on a fixture service. Breaches: `api/v1/budget/budgets_router.py` holding a class `BudgetsRouter(ResourceRouter)`, `api/v1/request/requests.py` holding `router = APIRouter()`, `api/v1/health.py` holding `router = APIRouter()`, `api/v1/budgets/budgets.py` (plural folder). Passes: `api/v1/budget/budget.py`, `api/v1/resource.py` holding only `class ResourceRouter`, `api/v1/__init__.py`, and a non-router file below api/v1/.
2. test_layer_names.py: the repository has no layer_named_files offenders, no listed_paths_missing and no misnamed_routers. These fail until K14 and K15 rename the files. That is expected.

Pin the scanner to the interface below exactly. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`.

Interface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:
- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')
- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')
- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')
- ROUTER_NAME: ClassVar[str] = 'router'
- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'
- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})
- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)
- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '&lt;path> ends in &lt;suffix>', sorted
- def listed_paths_missing(self) -> List[str]: unchanged, '&lt;path> (&lt;entity>) names no file'
- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '&lt;entity>/&lt;entity>.py' with &lt;entity> in the singular: '&lt;path>: not api/v1/&lt;entity>/&lt;entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass
No method raises.

### <a id="k05"></a>K05: Tests: the devops domain tree and HealthDataGuard in utils/guard.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/conventions/layouts/test_domain_layout.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_domain_layout.py` collects every test, any error being only an import of a module the pinned interface names and K12 or K13 writes.

**Brief:**

Write the acceptance tests of TICKET.md criteria 3 and 4. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (owner's example: service/github/user/ticket/ticket.py, github/user/feature.py; HealthDataGuard in service/health_data_guard/utils/guard.py); D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; docs/technical/architecture/service-and-repository-layers.md. Rules: AGENT.md 'Tests' (real objects, no unittest.mock).

1. tests/conventions/layouts/test_domain_layout.py, class TestDomainLayout. This folder holds 4 Python files, so this new one makes 5, the limit. Assert from ROOT: `backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py` exists and defines `class HealthDataGuard`, and `service/health_data_guard/health_data_guard.py` is gone; `service/github/user/ticket/ticket.py` (UserTicketService, which keeps its draft() method), `service/github/user/feature.py` (UserFeatureService) and `backend/models/src/erp_models/records/github/user/ticket/ticket.py` exist; the old folders `service/user_ticket/`, `service/user_feature/` and `records/user_ticket/` are gone, and no `service/github/user/ticket/draft.py` exists (owner, 2026-12-04: one class per entity). Read the files with ast. Do not import the service.

Use the post-move import paths of the interface below. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted errors are the imports of the moved or new modules the interface names.

Interface (the tests and the code meet on it): devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '&lt;one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.
Service, erp_devops.service.&lt;old> -> erp_devops.service.&lt;new>:
- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)
- user_feature.user_feature -> github.user.feature (UserFeatureService)
- request.request and request.exceptions stay
- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions
- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)
- copy.copy and copy.exceptions stay; masker.masker -> copy.masker
- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)
- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions
- bases, factories, jobs, runnables and exceptions stay
Storage, erp_devops.storage.&lt;old> -> erp_devops.storage.&lt;new>:
- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)
- request.request and request.exceptions stay
- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions
- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions
- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors
- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions
- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors
- bases.base and exceptions (github_errors.py, secret_errors.py) stay
- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).

### <a id="k06"></a>K06: Tests: the devops image serves erp_devops.api.app:AppFactory.create

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/image/test_dockerfile.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/image/test_dockerfile.py` collects with no error, and the test expects `erp_devops.api.app:AppFactory.create`.

**Brief:**

Update the image test of devops to the uvicorn command of D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (TICKET.md criterion 6). See the repository layout docs/technical/architecture/repository-layout.md and AGENT.md 'Layout'. In backend/devops/tests/image/test_dockerfile.py, the command test expects `erp_devops.api.app:AppFactory.create`, where it expects `erp_devops.api.app_factory:AppFactory.create` today. Add an assertion that `app_factory` appears nowhere in the Dockerfile's CMD. Change nothing else. Prove the test loads with `uv run --all-packages pytest --collect-only -q backend/devops/tests/image/test_dockerfile.py`.

Interface (the tests and the code meet on it): devops D584 renames. The class names do not change; the test files follow their source.
- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)
- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)
- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)
- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health
- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)
- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable
- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/&lt;entity>/test_&lt;x>_router.py -> test_&lt;entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_&lt;x>_handler.py -> test_&lt;x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py
- backend/devops/Dockerfile: CMD ["uvicorn", "--factory", "erp_devops.api.app:AppFactory.create", "--host", "0.0.0.0", "--port", "8000"]

### <a id="k07"></a>K07: Tests: the platform image serves erp_platform.api.app:AppFactory.create

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/image/test_dockerfile.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/image/test_dockerfile.py` collects with no error, and a test expects `erp_platform.api.app:AppFactory.create`.

**Brief:**

Add to the platform image test the uvicorn command of D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (TICKET.md criterion 6). See docs/technical/architecture/repository-layout.md and AGENT.md 'Layout'. In backend/platform/tests/image/test_dockerfile.py, add a test (sentence name) that reads the Dockerfile's CMD and asserts it runs uvicorn with `--factory erp_platform.api.app:AppFactory.create`, and that `app_factory` is not in it. Follow the style of the file's other tests. Change nothing else. Prove the test loads with `uv run --all-packages pytest --collect-only -q backend/platform/tests/image/test_dockerfile.py`.

Interface (the tests and the code meet on it): platform and shared libraries D584 renames. The class names do not change; each test file follows its source.
- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD ["uvicorn", "--factory", "erp_platform.api.app:AppFactory.create", "--host", "0.0.0.0", "--port", "8000"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py
- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable_factory.py -> stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py
- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow
- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/&lt;old folder>/ -> tests/api/&lt;new folder>/ with test_&lt;new>.py
- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow
- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py

### <a id="k08"></a>K08: Tests: kebab-case values and message keys in the devops front end and the i18n package

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K22](#k22), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/`
- `frontend/devops/tests/`
- `frontend/packages/i18n/tests/`

**Done when:** `pnpm --filter ./frontend/devops run typecheck` passes, `pnpm --filter ./frontend/devops exec playwright test --list` lists the specs, and `grep -rnE "'(run|right|time|hosting)_[a-z_]+'|errors\.[a-z]+_[a-z0-9_]+\." frontend/devops/e2e frontend/devops/tests frontend/packages/i18n/tests` prints nothing.

**Brief:**

Change the expectations of the front-end tests to D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, before the code (K17) changes. TICKET.md lists no screen: no Playwright test is added, and the e2e specs only change the values they compare. In frontend/devops/e2e/**, frontend/devops/tests/** and frontend/packages/i18n/tests/**, write in kebab case every expected string value, code and key that holds an underscore and mirrors a back-end enum value, an error or problem code, a message key of a translation catalogue, a route name or a navigation key. Examples: `'run_recorded'` becomes `'run-recorded'`, `'right_changed'` becomes `'right-changed'`, `'time_to_triage'` becomes `'time-to-triage'`, `'hosting_engineer'` becomes `'hosting-engineer'`, `errors.devops_intake_01.title` becomes `errors.devops-intake-01.title`, `errors.unexpected_error_01.title` becomes `errors.unexpected-error-01.title`. Keep: the JSON field names of the API (`company_id`, `run_id`, `title_key`), the GitHub App permission `pull_requests`, the copy MCP tool names `copy_status`, `copy_logs`, `copy_events`, `copy_metrics` and `copy_browse`, CSS class names, TypeScript identifiers and file names. Do not change src/. Prove the tests load: `pnpm --filter ./frontend/devops run typecheck`, `pnpm --filter ./frontend/packages/i18n run typecheck` (when it has the script), and `pnpm --filter ./frontend/devops exec playwright test --list`.

Interface (the tests and the code meet on it): No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).

### <a id="k09"></a>K09: Implement the D582 rules of the entity-folder and service-entity scanners

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02) | [K12](#k12), [K18](#k18), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/entity_folders/entity_folder_scanner.py`
- `tests/conventions/service_entities/service_entity_scanner.py`

**Done when:** `uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/service_entities/test_service_entity_scanner.py -n 2` passes; `uv run ruff check tests/conventions` passes; the other tests of tests/conventions still pass but for the repository checks of the two rules, which wait for K12 and K13.

**Brief:**

Implement the interface below so that the fixture tests of K01 and K02 pass. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, revising D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md and D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape' (one class per file, banners, sync before async, ClassVars), 'Typing' (no `|`, no Any or object), 'Docstrings' (Google style, Args/Returns on every public method). Add DOMAIN_AREAS to tests/conventions/helpers.py beside NO_ENTITY_FOLDERS, with a comment that says what it is (D582), as the other constants have. Do not change NO_ENTITY_FOLDERS or ENTITY_NAMED_FILES: K12 and K13 update them after the moves. The repository tests (test_entity_folders.py, test_service_entities.py) fail until K12 and K13 move the trees. Only the scanner tests must pass here. Run ruff check and ruff format on the files you edited.

Interface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:
- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:
  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}
  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}
  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}
  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}
  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}
  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}

Module tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):
- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)
- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '&lt;file path>: not of &lt;folder name>' as today, every file below a key of self.areas left out
- def plural_entity_folders(self) -> List[str]: the rule and report '&lt;folder path>: plural of &lt;singular>' as today, files below an area left out
- def stale_no_entity_folders(self) -> List[str]: unchanged
- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '&lt;name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '&lt;path relative to the root>: repeats &lt;folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails
- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '&lt;folder path>: not a domain of &lt;area>', sorted
- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '&lt;area> names no folder', sorted
No method raises.

Module tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):
- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})
- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)
- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '&lt;folder path>: &lt;a> and &lt;b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails
- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '&lt;folder path>: &lt;n> &lt;Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '&lt;file path>: &lt;n> &lt;Suffix> classes'. Sorted
- def init_only_packages(self) -> List[str]: unchanged
- def services_outside_service_layer(self) -> List[str]: unchanged
No method raises.

### <a id="k10"></a>K10: Implement the D583 kebab-case scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K17](#k17), [K16](#k16), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `tests/conventions/kebab_case/kebab_case_scanner.py`

**Done when:** `uv run pytest tests/conventions/kebab_case/test_kebab_case_scanner.py -n 2` passes and `uv run ruff check tests/conventions/kebab_case` passes.

**Brief:**

Write tests/conventions/kebab_case/kebab_case_scanner.py to the interface below, so that the fixture tests of K03 (tests/conventions/kebab_case/test_kebab_case_scanner.py) pass. Specs: D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md (its exceptions are the spellings another system fixes; CSS class names and JSON field names keep their shape); docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape', 'Typing', 'Docstrings'. Name each exception's system in a comment or in the docstring's Notes. Read YAML with yaml.safe_load and JSON with json, every file with encoding='utf-8'. Reuse SKIPPED_FOLDERS of tests.conventions.helpers, and do not change helpers.py, which K09 owns in this wave. The repository test test_kebab_case.py fails until K16 and K17. Only the scanner tests must pass here.

Interface (the tests and the code meet on it): Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:
- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')
- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')
- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'
- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'
- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+')
- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__&lt;server>__&lt;tool>)
- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)
- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)
- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: "&lt;path>:&lt;line> &lt;Class>.&lt;MEMBER> = '&lt;value>'"
- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): "&lt;path>: key '&lt;key>'". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: "&lt;path>: value '&lt;value>'"
- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': "&lt;path>: key '&lt;dotted path of the keys>'"
- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '&lt;path>: file name holds an underscore'
- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.

### <a id="k11"></a>K11: Implement the D584 kind-suffix and router rules of the file-name scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K14](#k14), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `tests/conventions/file_names/layer_name_scanner.py`

**Done when:** `uv run pytest tests/conventions/file_names/test_layer_name_scanner.py -n 2` passes and `uv run ruff check tests/conventions/file_names` passes.

**Brief:**

Extend LayerNameScanner to the ten kind words and add misnamed_routers, to the interface below, so that the fixture tests of K04 (tests/conventions/file_names/test_layer_name_scanner.py) pass. Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md, extending D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape', 'Typing', 'Docstrings' (update the class docstring to the ten words and the router rule). Parse the router files with ast. Do not change tests/conventions/helpers.py (K09 owns it in this wave). The repository test test_layer_names.py fails until K14 and K15 rename the files.

Interface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:
- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')
- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')
- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')
- ROUTER_NAME: ClassVar[str] = 'router'
- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'
- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})
- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)
- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '&lt;path> ends in &lt;suffix>', sorted
- def listed_paths_missing(self) -> List[str]: unchanged, '&lt;path> (&lt;entity>) names no file'
- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '&lt;entity>/&lt;entity>.py' with &lt;entity> in the singular: '&lt;path>: not api/v1/&lt;entity>/&lt;entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass
No method raises.

### <a id="k12"></a>K12: Move the erp_models kinds records, schema, configuration and catalogs into the D582 domain tree

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K09](#k09) | [K13](#k13), [K21](#k21), [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/`
- `backend/models/tests/`
- `backend/devops/src/`
- `backend/devops/tests/`
- `backend/devops/conf/`
- `backend/platform/src/`
- `backend/platform/tests/`
- `backend/shared/`
- `plugins/`
- `sdk/`
- `tests/conventions/helpers.py`
- `tests/ci/`
- `tests/harness/`
- `.github/scripts/`

**Done when:** `uv run ruff check backend plugins sdk tests` and `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` pass; the pytest suites of backend/models, backend/devops, backend/platform and each backend/shared library pass (`uv run --package <name> pytest <folder>/tests -n 2`); EntityFolderScanner(ROOT).repeated_prefixes() and flat_domain_rows() list no path under backend/models/; `grep -rnE "erp_models\.(records|configuration|catalogs)\.(user_ticket|github_issue|triage|request_budget|masking|devops_config)\b" backend plugins sdk tests .github` prints nothing.

**Brief:**

Move the devops models of erp_models into the domain tree of D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, exactly as the interface below maps them. The owner approves the mapping with the plan. Keep the code: a move changes paths and imports only, and never a class name. Use `git mv` so that history follows. See docs/technical/architecture/repository-layout.md and AGENT.md 'Models library' and 'File shape' (at most 5 Python files a folder, __init__.py and conftest.py left out; an exceptions/ __init__.py re-exports through a sorted __all__).

Steps:
1. Move each source folder and its mirror in backend/models/tests/. Create the domain folders with an __init__.py (src only; tests have none). Rename each file and test-class folder by the prefix rule.
2. Rewrite every import of a moved module in the repository: backend/models, backend/devops, backend/platform, backend/shared/*, plugins, sdk, tests/ci, tests/harness and .github/scripts. Use the full new path, in every Python file and in any string that names a module path (conf/ files, test fixtures).
3. In tests/conventions/helpers.py, update ENTITY_NAMED_FILES to the new paths of bug_or_feature_request, src and tests. Change nothing else there.
4. Do not edit backend/models/importers.yaml, any README.md or any .graphify/ folder: the integration redraws them. Do not rename devops service or storage folders: that is K13.
5. If a folder would hold more than 5 Python files, dispatch it into sub-folders by entity type, and report it. A folder of these kinds that the mapping does not name stays where it is, and you report it in your result.

Run ruff check, ruff format on the edited files, mypy, and pytest of every touched package.

Interface (the tests and the code meet on it): erp_models domain tree (D582). Each entity folder moves whole, with its enums.py and its exceptions/. The class names do not change; the files and the tests follow; the exception files keep their names (&lt;model>_exceptions.py). Prefix rule: a file or folder name that starts with '&lt;one of its folders below the kind>_' loses that prefix, repeatedly ('records/github/issue/github_issue_draft.py' -> 'records/github/issue/draft.py'); a name equal to its folder's stays.
erp_models.records (tests: backend/models/tests/records/):
- github_issue/ -> github/issue/ (draft.py, query.py, enums.py with UserLabel and UserTicketLabel); github_sub_issue_link/ -> github/sub_issue_link/ (sub_issue_link.py); github_installation_token/ -> github/installation_token/ (installation_token.py); github_advisory/ -> github/advisory/ (advisory.py, draft.py); vulnerability_case/ -> github/vulnerability_case/; user_ticket/ -> github/user/ticket/ (ticket.py, UserTicket); user_feature/ -> github/user/feature/ (feature.py)
- request/ stays (enums.py with RequestKind; request_status.py -> status.py); triage/ -> request/triage/ (triage.py, triage_time_left.py -> time_left.py); intake_record/ -> request/intake_record/ (intake_record.py with IntakeRecord, intake_record_query.py -> query.py with IntakeRecordQuery); bug_or_feature_request/, reach/, masked_screenshot/, mask_region/ -> request/&lt;same>/
- devops_agent_read/, devops_agent_right/, devops_agent_run/, devops_agent_write/, evaluation_case/ -> agent/&lt;same>/
- budget_notice/, request_budget/, run_cost/ -> spend/&lt;same>/
- masked_copy/, company_profile/, company_snapshot/ -> copy/&lt;same>/; copy_read/ -> copy/read/ (copy_read.py -> read.py)
- audit_entry/ -> platform/audit_entry/
erp_models.schema.requests (tests mirror):
- audit_query/ -> platform/audit_query/; intake_submission/ and triage_creation/ -> request/&lt;same>/; request_filter/ -> request/filter/ (filter.py); issue_filter/ -> github/issue_filter/; read/ -> github/read/ (read_issue.py -> issue.py, enums.py); right_change/ -> agent/right_change/; refresh/ -> copy/refresh/
erp_models.schema.responses (tests mirror):
- audit_page/, service_health/ -> platform/&lt;same>/
- budget_status/, kind_cost/, request_costs/, request_costs_page/, run_admission/ -> spend/&lt;same>/
- copy_summary/ -> copy/summary/ (summary.py)
- intake_receipt/, triage_summary/ -> request/&lt;same>/; request_item/ -> request/item/ (item.py)
- kind_quality/, kpi_figure/, quality_report/ -> agent/&lt;same>/
- ticket_draft/ -> github/user/ticket/draft/ (draft.py, TicketDraft); user_ticket_detail/ -> github/user/ticket/detail/ (detail.py); user_ticket_item/ -> github/user/ticket/item/ (item.py); user_feature_item/ -> github/user/feature/item/ (item.py)
erp_models.configuration (tests mirror):
- github_app_config/ -> github/app_config/ (app_config.py, GithubAppConfig)
- intake_config/, triage_target/, triage_targets_config/ -> request/&lt;same>/
- quality_config/, mcp_config/, mcp_server_entry/ -> agent/&lt;same>/
- budgets_config/ -> spend/budgets_config/; copies_config/ -> copy/copies_config/
- devops_config/, store_config/ -> platform/&lt;same>/
- config_section/, context_config/, country_rules_config/, platform_config/ stay
erp_models.catalogs (tests mirror):
- masking/ -> copy/masking/; sanitiser_catalog/, security_term_catalog/ -> request/&lt;same>/
- country/, refusal/, rule_version/, yaml_catalog/ stay
tests/conventions/helpers.py: ENTITY_NAMED_FILES keys become 'backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py' and 'backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py'.

### <a id="k17"></a>K17: Kebab case in frontend/devops and the i18n package

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K10](#k10) | [K18](#k18), [K20](#k20), [K22](#k22), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/`
- `frontend/packages/i18n/src/`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and its unit tests pass; `pnpm --filter ./frontend/packages/i18n run typecheck` and its tests pass; KebabCaseScanner(ROOT).snake_message_keys() and snake_file_names() list no path under frontend/.

**Brief:**

Apply D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md to frontend/devops/src and to frontend/packages/i18n/src, the package that mirrors the back-end message keys (D122 docs/specs/06-decisions/ux/d122-error-message-standard.md). The interface below gives the rule. Change the values the views, API types, stores, router, navigation and translation catalogues compare or look up, and the keys of the catalogues, with every reader of them (the `t('...')` calls, the titleKey/whyKey/actionKey of errorCatalog.ts). Keep JSON field names, the listed exceptions, CSS classes, identifiers and file names. No screen is built (TICKET.md, Screens touched): only values change. K08 has already changed the unit and e2e tests to the new values. Make them pass, and do not edit them. Rules: AGENT.md 'Front ends'.

Interface (the tests and the code meet on it): No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).

### <a id="k13"></a>K13: Group the devops service and storage layers by domain, with HealthDataGuard in utils/guard.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K12](#k12), [K05](#k05) | [K14](#k14), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/`
- `backend/devops/src/erp_devops/storage/`
- `backend/devops/src/erp_devops/api/`
- `backend/devops/src/erp_devops/utils/`
- `backend/devops/tests/`
- `tests/conventions/helpers.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` (or the package's name in backend/devops/pyproject.toml) passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops tests/conventions` pass; `uv run pytest tests/conventions/entity_folders tests/conventions/service_entities tests/conventions/layouts -n 2` passes.

**Brief:**

Move the service/ and storage/ layers of devops into the domain tree of D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, exactly as the interface below maps them. See D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md (revised for utils/), docs/technical/architecture/service-and-repository-layers.md and AGENT.md ('Layout', 'File shape', 'Logging', 'Docstrings').

Steps:
1. `git mv` each module and its test folder as mapped. Merge the exceptions/ packages of a domain into one exceptions/ whose __init__.py re-exports every grouped file through a sorted __all__. Rename the test files and test-class folders by the prefix rule.
2. UserTicketService keeps draft() and _kind_label as they are: write no service/github/user/ticket/draft.py and no draft helper class (owner, 2026-12-04: every operation on one entity in one class, D581).
3. Move HealthDataGuard to service/health_data_guard/utils/guard.py, its test to tests/service/health_data_guard/utils/test_guard.py, and delete service/health_data_guard/health_data_guard.py.
4. Rewrite every import in backend/devops (src, tests, conf strings naming a module). api/ only changes imports: its file renames are K14's.
5. In tests/conventions/helpers.py NO_ENTITY_FOLDERS, remove the entries of the folders that no longer exist (service/evaluation_set_builder, service/kpi_calculator, service/masker) and keep the others that still name a folder. Change nothing else there.
6. No README.md and no .graphify/: K19 redraws them.

If a folder would pass 5 Python files, dispatch it into sub-folders and report it. Run ruff, mypy and the devops tests.

Interface (the tests and the code meet on it): devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '&lt;one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.
Service, erp_devops.service.&lt;old> -> erp_devops.service.&lt;new>:
- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)
- user_feature.user_feature -> github.user.feature (UserFeatureService)
- request.request and request.exceptions stay
- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions
- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)
- copy.copy and copy.exceptions stay; masker.masker -> copy.masker
- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)
- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions
- bases, factories, jobs, runnables and exceptions stay
Storage, erp_devops.storage.&lt;old> -> erp_devops.storage.&lt;new>:
- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)
- request.request and request.exceptions stay
- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions
- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions
- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors
- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions
- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors
- bases.base and exceptions (github_errors.py, secret_errors.py) stay
- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).

### <a id="k14"></a>K14: Drop the kind suffixes of devops: api/app.py, api/lifespan.py, routers named after their entity, handlers and factories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K13](#k13), [K11](#k11), [K06](#k06) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/`
- `backend/devops/tests/`
- `backend/devops/Dockerfile`
- `.github/scripts/erp_ci/api/`
- `tests/ci/export_openapi/`
- `tests/harness/plan_paths/`
- `tests/harness/checks/failures/test_checks_offender_lists.py`

**Done when:** `uv run pytest tests/conventions/file_names -n 2` reports no path under backend/devops/ (remaining offenders only under backend/platform/ and backend/shared/); the devops pytest suite, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops .github/scripts tests` and `uv run pytest tests/ci/export_openapi -n 2` pass; `grep -rn app_factory backend/devops .github/scripts tests/ci` prints nothing.

**Brief:**

Apply D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md to backend/devops, exactly as the interface below maps it. See D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md and AGENT.md 'Layout' (uvicorn command). The class names keep their suffix, and each router module keeps its `router = APIRouter(...)` or its router class.

Steps:
1. `git mv` each file and its test as mapped. Turn api/v1/health.py into the package api/v1/health/ (an __init__.py plus health.py). Rename tests/api/v1/devops_agent/devops_agent_router/ to tests/api/v1/devops_agent/devops_agent/.
2. Rewrite every import and every string that names a renamed module in backend/devops (src, tests, conftest helpers), in .github/scripts/erp_ci/api/ (the OpenAPI exporter imports erp_devops.api.app_factory) and in tests/ci/export_openapi/.
3. Set the Dockerfile's CMD to `erp_devops.api.app:AppFactory.create`. K06's test backend/devops/tests/image/test_dockerfile.py expects it. Keep that test as written.
4. In tests/harness/plan_paths/ and tests/harness/checks/failures/test_checks_offender_lists.py, change a path only when the test reads the real file of the repository. Leave example strings in fixtures alone.
5. The OpenAPI paths must not change (TICKET.md criterion 7): backend/devops/tests/api/test_openapi.py keeps passing.
6. No README.md, no .graphify/, no file of backend/shared or backend/platform (K15).

Interface (the tests and the code meet on it): devops D584 renames. The class names do not change; the test files follow their source.
- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)
- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)
- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)
- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health
- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)
- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable
- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/&lt;entity>/test_&lt;x>_router.py -> test_&lt;entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_&lt;x>_handler.py -> test_&lt;x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py
- backend/devops/Dockerfile: CMD ["uvicorn", "--factory", "erp_devops.api.app:AppFactory.create", "--host", "0.0.0.0", "--port", "8000"]

### <a id="k15"></a>K15: Drop the kind suffixes of backend/platform and the shared libraries

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K14](#k14), [K07](#k07) | [K16](#k16), [K21](#k21), [K23](#k23), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/`
- `backend/platform/tests/`
- `backend/platform/Dockerfile`
- `backend/shared/lifecycle/src/`
- `backend/shared/lifecycle/tests/`
- `backend/shared/testing/src/`
- `backend/shared/testing/tests/`
- `backend/shared/context/src/`
- `backend/shared/context/tests/`
- `backend/shared/outbox/src/`
- `backend/shared/outbox/tests/`
- `backend/shared/metering/tests/`
- `backend/devops/src/`
- `backend/devops/tests/`
- `tests/ci/`
- `tests/harness/`
- `.github/scripts/`
- `pyproject.toml`
- `backend/shared/testing/pyproject.toml`

**Done when:** `uv run pytest tests/conventions/file_names -n 2` passes on the repository; pytest collects every suite with `--import-mode=importlib` in the root addopts; the pytest suites of backend/platform, backend/devops and each changed backend/shared library pass; `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` and `uv run ruff check backend plugins sdk tests .github/scripts` pass; `grep -rnE "_(factory|handler|middleware|lifespan|router)\b" backend --include=*.py -l` lists no module path import.

**Brief:**

Apply D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md to backend/platform and backend/shared, exactly as the interface below maps it. The class names keep their suffix. See D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md (an entity folder's files start with its name, hence the renamed folders refusal/ and operation_not_supported/) and AGENT.md 'Layout'.

Steps:
1. `git mv` each file, folder and test as mapped. Turn platform's api/v1/health.py into the package api/v1/health/.
2. Rewrite every import and every module string in the renamed packages and in their importers: backend/devops (src and tests), backend/platform, every backend/shared library, tests/ci, tests/harness (only where a test reads the real file) and .github/scripts.
3. Set backend/platform/Dockerfile's CMD to `erp_platform.api.app:AppFactory.create`. K07's test backend/platform/tests/image/test_dockerfile.py expects it, and backend/platform/tests/api/test_app.py (moved from test_app_factory.py) must serve it.
4. **Before each rename, check that the target name is free in its folder.** If a file of that name already exists (for example erp_testing/stand_in/stand_in.py), stop and report the pair in blocked_by, rather than choosing another name.
5. No README.md and no .graphify/: K19 and K20 redraw them.
6. Root pyproject.toml: add `--import-mode=importlib` to `addopts` of `[tool.pytest.ini_options]` (owner, 2026-12-04): the renames give same-named test files in different folders (lifecycle tests/factories/test_runnable.py and tests/runnables/test_runnable.py; testing tests/factories/postgres/test_postgres_test_server.py and tests/postgres/test_postgres_test_server.py; tests/factories/stand_in/test_stand_in_server.py and tests/stand_in/test_stand_in_server.py), which the default prepend mode refuses. backend/shared/testing/pyproject.toml has its own addopts, which take precedence over the root ones: add `--import-mode=importlib` there too, as the other packages already have it (owner, 2026-12-04). Change nothing else in either pyproject.toml, and check that `uv run pytest tests -n 2 --collect-only -q` and each backend suite still collect.

Interface (the tests and the code meet on it): platform and shared libraries D584 renames. The class names do not change; each test file follows its source.
- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD ["uvicorn", "--factory", "erp_platform.api.app:AppFactory.create", "--host", "0.0.0.0", "--port", "8000"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py
- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable.py (StandInRunnable) -> tests/runnables/stand_in_runnable.py, then tests/factories/stand_in_runnable_factory.py (StandInRunnableFactory) -> tests/factories/stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py
- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow
- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/&lt;old folder>/ -> tests/api/&lt;new folder>/ with test_&lt;new>.py
- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow
- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py

### <a id="k16"></a>K16: Kebab case in the back end: enum values, codes and keys, catalogue and fixture file names, and their readers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K15](#k15), [K10](#k10) | [K18](#k18), [K19](#k19), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/models/src/`
- `backend/models/tests/`
- `backend/models/conf/`
- `backend/devops/src/`
- `backend/devops/tests/`
- `backend/devops/conf/`
- `backend/devops/openapi.json`
- `backend/platform/src/`
- `backend/platform/tests/`
- `backend/platform/conf/`
- `backend/shared/context/`
- `backend/shared/outbox/`
- `backend/shared/metering/`
- `tests/ci/`
- `tests/harness/checks/runs/test_checks_front_end.py`
- `.github/scripts/erp_ci/changes/change_selector.py`
- `.claude/scripts/erp_harness/layout/ci_selection.py`
- `.claude/rules/enforcement.json`

**Done when:** KebabCaseScanner(ROOT).snake_enum_values(), snake_catalog_entries() and snake_file_names() list no path under backend/ (`uv run pytest tests/conventions/kebab_case -n 2` then fails only on frontend message keys until K17 is integrated); the pytest suites of backend/models, backend/devops, backend/platform and the changed shared libraries, `uv run pytest tests/ci -n 2`, mypy and ruff pass; the devops OpenAPI document's paths are unchanged (`backend/devops/tests/api/test_openapi.py` passes).

**Brief:**

Apply D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md to the back end, as the interface below says. Error code catalogues follow D122 docs/specs/06-decisions/ux/d122-error-message-standard.md. No stored value is migrated: no release exists. Keep snake case for Python modules, packages and identifiers, enum member names, the configuration keys a Pydantic model reads (`title_key`, `records_dir`), and JSON field names. Keep the listed exceptions.

Steps:
1. Rewrite every StrEnum value holding an underscore (found today in erp_models: audit_entry, copy_read (only exceptions), devops_agent_run, triage, intake_submission, read, right_change, copy_summary, quality_report, outputs/contract), and every string code, event type, problem or error code, message key and data key of conf/catalogs/*.yaml in backend/, to kebab case. Then update each reader: Python comparisons, tests, fixtures, conf/app.yaml paths.
2. `git mv` the files: error_codes.yaml becomes error-codes.yaml (devops, models, platform), sanitiser_patterns.yaml becomes sanitiser-patterns.yaml, security_terms.yaml becomes security-terms.yaml, refusal_codes.yaml becomes refusal-codes.yaml, openapi_before.json becomes openapi-before.json, and the company fixtures become health-practice.json, seeded-company.json and unknown-sectors.json. Update every path that names them: AppFactory.ERROR_CODES_FILE, conf/app.yaml, tests, .github/scripts/erp_ci/changes/change_selector.py (its mirror map), tests/ci/detect_changes/catalogs/test_catalog_mirrors.py, tests/harness/checks/runs/test_checks_front_end.py, the docstring of .claude/scripts/erp_harness/layout/ci_selection.py, and the 'what' texts of .claude/rules/enforcement.json that name the files.
3. Regenerate the committed devops OpenAPI document with the export script of .github/scripts/erp_ci/api/. Its paths must be unchanged (TICKET.md criterion 7): only enum values change.
4. frontend/ is K17's. The i18n catalogue mirrors the back-end message keys by the same mechanical rule, so tests/ci/detect_changes/catalogs/test_catalog_mirrors.py passes once both tasks are integrated.
5. No README.md, no .graphify/ (K19, K20). No page of docs/ (K18).

Interface (the tests and the code meet on it): No Python module is created or renamed (D583). Files renamed: backend/devops/conf/catalogs/error_codes.yaml -> error-codes.yaml, sanitiser_patterns.yaml -> sanitiser-patterns.yaml, security_terms.yaml -> security-terms.yaml; backend/models/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/platform/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/shared/context/conf/catalogs/refusal_codes.yaml -> refusal-codes.yaml; backend/devops/tests/api/openapi_before.json -> openapi-before.json; backend/devops/tests/fixtures/companies/health_practice.json -> health-practice.json, seeded_company.json -> seeded-company.json, unknown_sectors.json -> unknown-sectors.json. Values: every StrEnum value 'a_b' -> 'a-b', member names unchanged ('right_changed' -> 'right-changed', 'time_to_triage' -> 'time-to-triage', 'pull_request' -> 'pull-request'), except 'pull_requests' (GitHub App permission) and 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (copy MCP tool names). Message keys: 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title', 'errors.context.no_company.title' -> 'errors.context.no-company.title'. Catalogue data keys holding '_' that are not model field names -> kebab case.

### <a id="k18"></a>K18: AGENT.md and the technical pages: domain folders, kebab case, no kind suffix

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K09](#k09), [K10](#k10), [K11](#k11), [K16](#k16), [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/backend.md`
- `docs/technical/architecture/configuration.md`
- `docs/technical/architecture/frontend.md`
- `docs/technical/interfaces/api.md`
- `docs/harness/rules/tkt-6.md`

**Done when:** `grep -nE "app_factory|app_lifespan|_router\.py|error_codes\.yaml|refusal_codes\.yaml|openapi_before" AGENT.md docs/technical/architecture/*.md docs/technical/interfaces/api.md docs/harness/rules/tkt-6.md` prints nothing; AGENT.md states the D582, D583 and D584 rules and the new uvicorn command; conventions.md lists the kebab_case test and the revised tests; `python3 .claude/scripts/tickets/planning/ticket_refs.py check` (or the repository's link check) prints nothing for the edited pages.

**Brief:**

Write the decisions into the documents. D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md; they revise D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md and D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md. The specifications of docs/specs/ are read-only.

- AGENT.md: 'Layout' (an entity folder may hold its own utils/ for a helper; the uvicorn command becomes `uvicorn --factory <service_pkg>.api.app:AppFactory.create`; `api/app.py`); 'File shape' (one folder per entity outside the domain areas; folders grouped by domain in service/, storage/ and the kinds records, schema/requests, schema/responses, configuration and catalogs of erp_models; a file named after its entity without its folders' prefix; no file name ending in one of the ten kind words; a router is api/v1/&lt;entity>/&lt;entity>.py); 'Data and enums' and 'Naming' (kebab-case values, codes, keys and non-Python file names, with the exceptions of the plan); 'Rules a test enforces' (the revised entity_folders and service_entities tests, the new kebab_case test, the extended file_names test).
- docs/technical/architecture/conventions.md: one entry per revised or new test, with its links.
- repository-layout.md and service-and-repository-layers.md: the domain tree of devops and erp_models, and the new file names.
- backend.md, configuration.md, frontend.md, interfaces/api.md and docs/harness/rules/tkt-6.md: only the moved or renamed paths they name (app_factory.py, *_router.py, error_codes.yaml, openapi_before.json...).
- **Do not touch docs/technical/delivery/ci-cd-and-stages.md or docs/technical/operations/devops.md: T1.36 holds them.** Report any stale path you find there.

Plain British English, no em dashes, the shape of each page.

### <a id="k19"></a>K19: READMEs and graphs of backend/devops, backend/models and backend/platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K16](#k16) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/models/README.md`
- `backend/models/.graphify/`
- `backend/platform/README.md`
- `backend/platform/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/models` and `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` print nothing; none of the three READMEs names app_factory, a *_router.py file or error_codes.yaml.

**Brief:**

Update the READMEs of the three packages whose code the ticket changed, and redraw their graphs (TKT-29, the readme skill in .claude/skills/readme/). Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md; docs/technical/architecture/repository-layout.md.

- backend/devops/README.md: the domain tree of service/ and storage/ (github, request, agent, spend, copy, health_data_guard with utils/guard.py, platform, and the folders about no entity), the renamed api files (app.py, lifespan.py, routers api/v1/&lt;entity>/&lt;entity>.py), the uvicorn command `erp_devops.api.app:AppFactory.create`, the kebab-case catalogue names (error-codes.yaml...). Update the Mermaid diagram.
- backend/models/README.md: the domain groups of records, schema/requests, schema/responses, configuration and catalogs, and error-codes.yaml.
- backend/platform/README.md: api/app.py, the uvicorn command, error-codes.yaml.

Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. **Leave alone the container READMEs (backend/README.md, backend/shared/README.md) and backend/models/importers.yaml: `ticket_tree.py integrate` redraws them.**

### <a id="k20"></a>K20: READMEs and graphs of the changed shared libraries, frontend/devops and frontend/packages/i18n

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K16](#k16), [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/`
- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/`
- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/packages/i18n/README.md`
- `frontend/packages/i18n/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for each of backend/shared/context, backend/shared/lifecycle, backend/shared/testing, backend/shared/outbox, backend/shared/metering, frontend/devops and frontend/packages/i18n.

**Brief:**

Update the READMEs of the shared libraries and front-end packages whose code the ticket changed, and redraw their graphs (TKT-29, the readme skill in .claude/skills/readme/). Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (renamed files: erp_context company_context.py, refusal/refusal.py, operation_not_supported/operation_not_supported.py; erp_lifecycle factories/runnable.py; erp_testing factories/helper.py, stand_in_server.py, postgres_test_server.py, stand_in/stand_in.py; erp_outbox factories/relay.py, sqlite/sqlite_relay.py; metering's test stand-in stand_in_metering.py) and D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md (refusal-codes.yaml, kebab-case values and message keys in frontend/devops and frontend/packages/i18n). Update each file name, path and value the READMEs and their Mermaid diagrams name. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. If `git diff --stat` shows code changed in another folder with its own README (not a container), report it. **Leave alone the container READMEs (backend/shared/README.md, frontend/README.md, frontend/packages/README.md): `ticket_tree.py integrate` redraws them.**

### <a id="k21"></a>K21: Verify fixes: the entity scanners for D582, the moved records, import groups, five files, the platform health helper

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K09](#k09), [K12](#k12), [K13](#k13), [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`
- `tests/conventions/entities/wiring/entity_wiring_scanner.py`
- `tests/conventions/entities/wiring/test_entity_wiring_scanner.py`
- `tests/conventions/layouts/test_transition_removed.py`
- `backend/devops/src/erp_devops/service/agent/devops_agent.py`
- `backend/devops/src/erp_devops/service/agent/quality.py`
- `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`
- `backend/devops/src/erp_devops/storage/agent/devops_agent.py`
- `backend/devops/src/erp_devops/storage/platform/audit.py`
- `backend/shared/lifecycle/tests/runnables/`
- `backend/shared/lifecycle/tests/factories/`
- `backend/platform/tests/api/v1/health/recording_health.py`
- `backend/platform/tests/api/v1/health/health_recording.py`
- `backend/platform/tests/api/v1/health/test_health.py`

**Done when:** `uv run pytest tests/conventions -n 2` passes, in particular stray_layer_files, missing_unsupported_tests, mixed_entity_folders, test_the_entity_named_files_are_the_four_of_d579, test_every_import_of_the_repository_is_under_its_own_group and test_no_folder_holds_more_than_five_python_files; `uv run --package erp-lifecycle pytest backend/shared/lifecycle/tests -n 2` and the backend/platform tests pass; ruff and mypy pass on the changed files.

**Brief:**

Fix the Verify failures of round 1 that no task owned (TKT-11, plan change of 2026-12-05). 1) D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, Consequences, revises the tests that enforce D580: tests/conventions/entities/entity_layer_scanner.py (stray_layer_files lists 20 devops files such as service/platform/audit.py and storage/github/user/ticket/ticket.py) and tests/conventions/entities/wiring/entity_wiring_scanner.py (missing_unsupported_tests: 'storage/github/user/ticket/ticket.py:27 UserTicketRepository has no test_unsupported_operations.py', while the tests are in backend/devops/tests/storage/github/user/ticket/ticket/) must accept the domain tree as the interface says; add a fixture case for each in test_entity_layer_scanner.py and test_entity_wiring_scanner.py, keep every D580 case. 2) tests/conventions/layouts/test_transition_removed.py: ENTITY_FILES still names records/bug_or_feature_request/; K12 moved it to backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py and its test to backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py: update the two paths only. 3) ImportGroupScanner(ROOT).misplaced_imports() lists these first-party imports under the wrong comment: service/agent/devops_agent.py:9, service/agent/quality.py:9-11, service/factories/copy_refresh_job.py:7, storage/agent/devops_agent.py:12, storage/platform/audit.py:12-13 (all in backend/devops/src/erp_devops/): put each under '# First-party imports' (AGENT.md 'Imports'). 4) backend/shared/lifecycle/tests/runnables holds 6 Python files (limit 5, AGENT.md 'File shape'): move recording_runnable.py and recording_async_runnable.py into backend/shared/lifecycle/tests/runnables/recording/ and update their importers in runnables/ and factories/; the classes keep their names. 5) backend/platform/tests/api/v1/health/recording_health.py breaks mixed_entity_folders (its name does not start with 'health'): rename it health_recording.py and update the import of test_health.py line 12. Change nothing else.

Interface (the tests and the code meet on it): No module, class, signature or exception is created or renamed, but the two test helpers moved by path. Modules and classes: tests/conventions/entities/entity_layer_scanner.py EntityLayerScanner.stray_layer_files(self) -> List[str] and tests/conventions/entities/wiring/entity_wiring_scanner.py EntityWiringScanner.missing_unsupported_tests(self) -> List[str] keep their signatures and judge the D582 domain tree of service/ and storage/ of devops: a domain folder may hold sub-domain folders and entity files named after their entity without the folders' prefix (service/platform/audit.py holds AuditService, storage/github/user/ticket/ticket.py holds UserTicketRepository, its tests in tests/storage/github/user/ticket/ticket/), while every other package keeps D580's one folder per entity, so both shapes are accepted (D582, Assumptions). backend/devops/src/erp_devops/service/agent/devops_agent.py (DevOpsAgentService), service/agent/quality.py (QualityService), service/factories/copy_refresh_job.py (CopyRefreshJobFactory), storage/agent/devops_agent.py (DevOpsAgentRepository) and storage/platform/audit.py (AuditRepository) change only the comment group of their imports. backend/shared/lifecycle/tests/runnables/recording_runnable.py and recording_async_runnable.py move to backend/shared/lifecycle/tests/runnables/recording/ with their classes unchanged. backend/platform/tests/api/v1/health/recording_health.py moves to health_recording.py, class RecordingHealthService unchanged, imported by test_health.py as from tests.api.v1.health.health_recording import RecordingHealthService. No exception is added (D579).

### <a id="k22"></a>K22: Verify fixes: kebab-case locale keys in the intake views and the intake e2e fixture

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 9 | [K08](#k08), [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/reportBug/ReportBugView.vue`
- `frontend/devops/src/views/requestFeature/RequestFeatureView.vue`
- `frontend/devops/src/views/duplicates/DuplicatesView.vue`
- `frontend/devops/e2e/fixtures/intakeApi.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `run typecheck` and its unit tests pass; the Playwright tests report-a-bug.e2e.ts and request-a-feature.e2e.ts pass in light and dark themes; no `replace(/-/g, '_')` is left in frontend/devops.

**Brief:**

Fix the Playwright failures of Verify round 1 (S-F25-01 report-a-bug.e2e.ts:142 and S-F25-02 request-a-feature.e2e.ts:110, error D122, light and dark themes). Since D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md the locale files frontend/devops/src/locales/intake/intake.en.json and intake.fr.json hold kebab-case keys ('devops-intake-01', 'devops-intake-02', 'devops-request-01'), but four places still turn hyphens into underscores, so the lookup misses and the view falls back to 'intake.errors.generic' ('Correct it' in place of 'Try again'): ReportBugView.vue line 78 and RequestFeatureView.vue line 57 (failureOf), DuplicatesView.vue line 40, and the stand-in's problem() in e2e/fixtures/intakeApi.ts line 73. Drop the `.replace(/-/g, '_')` in each, so the key is `intake.errors.${code.toLowerCase()}`. Do not edit the e2e tests: they follow the specification. Rules: AGENT.md 'Front ends'.

Interface (the tests and the code meet on it): No component, function or type is created or renamed. frontend/devops/src/views/reportBug/ReportBugView.vue and frontend/devops/src/views/requestFeature/RequestFeatureView.vue keep function failureOf(error: unknown): Failure, which builds its key as `intake.errors.${code.toLowerCase()}`; frontend/devops/src/views/duplicates/DuplicatesView.vue builds `intake.errors.${(code.value ?? '').toLowerCase()}.title`; frontend/devops/e2e/fixtures/intakeApi.ts keeps export function problem(code: string, status: number): ProblemBody, its key `code.toLowerCase()`. The hyphens of the code are kept, matching the kebab-case keys of frontend/devops/src/locales/intake/intake.en.json and intake.fr.json (D583). No exception is thrown.

### <a id="k23"></a>K23: Verify fixes: dead links in the country-rules, entities and packs/countries READMEs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 9 | [K12](#k12), [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/README.md`
- `backend/shared/entities/README.md`
- `packs/countries/README.md`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py` reports no dead link in these three READMEs; `python3 .claude/scripts/docs/readmes.py check` prints nothing for them.

**Brief:**

Fix the dead links tests/layout/test_repository_paths.py reports after the D584 moves (TKT-29): backend/shared/country-rules/README.md and packs/countries/README.md link backend/models/src/erp_models/catalogs/country/country_pack.py and country_rule.py, which are now catalogs/country/pack.py and catalogs/country/rule.py; backend/shared/entities/README.md links backend/shared/context/src/erp_context/api/operation_not_supported_handler/operation_not_supported_handler.py, which is now backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py. Change the link targets and the file names shown with them, and nothing else.

### <a id="k24"></a>K24: Verify fixes: the i18n error-catalogue test reads the kebab-case catalogue files

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 10 | [K08](#k08), [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `frontend/packages/i18n/tests/errors/errorCatalog.test.ts`

**Done when:** `pnpm --filter ./frontend/packages/i18n run lint`, `run typecheck` and its unit tests pass; no `error_codes.yaml` or `refusal_codes.yaml` is left in frontend/.

**Brief:**

Fix the Verify failure of run wf_f9893064-8d8: frontend/packages/i18n/tests/errors/errorCatalog.test.ts lines 26-27 read backend/models/conf/catalogs/error_codes.yaml and backend/platform/conf/catalogs/error_codes.yaml, and line 29 reads backend/shared/context/conf/catalogs/refusal_codes.yaml. Since D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md these files are error-codes.yaml and refusal-codes.yaml. Change those three path strings, and nothing else in the test. Rules: AGENT.md 'Front ends', 'Data and enums'.

Interface (the tests and the code meet on it): No component, function, type or export is created or renamed. frontend/packages/i18n/tests/errors/errorCatalog.test.ts keeps const ROOT, const CODES_PATHS: string[] and const REFUSALS_PATH: string; CODES_PATHS becomes ['backend/models/conf/catalogs/error-codes.yaml', 'backend/platform/conf/catalogs/error-codes.yaml'] and REFUSALS_PATH becomes 'backend/shared/context/conf/catalogs/refusal-codes.yaml', the file names of D583. No exception is thrown.

### <a id="k25"></a>K25: Review fix: backend/README.md names api/app.py and the working uvicorn commands

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K15](#k15), [K19](#k19) | none |

**Files** (only this task may change them in its wave):

- `backend/README.md`

**Done when:** No `app_factory` is left in backend/README.md; `uv run pytest tests/layout/test_repository_paths.py` reports no dead link in it; `python3 .claude/scripts/docs/readmes.py check` prints nothing for it.

**Brief:**

Fix the blocking finding of review round 1 of run wf_783cb543-93e (TKT-29): backend/README.md line 148 names `api/app_factory.py`, and lines 202 and 210 give `uvicorn --factory erp_platform.api.app_factory:AppFactory.create` and `erp_devops.api.app_factory:AppFactory.create`. Since D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md the module is `api/app.py`, so both commands fail with an import error. Change those three references to `api/app.py`, `erp_platform.api.app:AppFactory.create` and `erp_devops.api.app:AppFactory.create`, and nothing else. Rules: AGENT.md 'Layout', 'READMEs'.

Interface (the tests and the code meet on it): backend/README.md names the application module api/app.py and gives the laptop commands `uv run --package platform uvicorn --factory erp_platform.api.app:AppFactory.create --port 8000` and `uv run --package devops uvicorn --factory erp_devops.api.app:AppFactory.create --port 8001`, matching AppFactory in backend/&lt;service>/src/&lt;pkg>/api/app.py (D584). No code changes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: the D582 entity-folder scanner (repeated prefixes, flat domain rows, areas)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entity_folders/test_entity_folder_scanner.py",
      "tests/conventions/entity_folders/test_entity_folders.py"
    ],
    "brief": "Revise the tests of the one-folder-per-entity rule to D582. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (it revises D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md); the conventions page docs/technical/architecture/conventions.md; the repository layout docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests' (one Test<Subject> class per file, sentence names, pytest.mark.parametrize, no unittest.mock, real temporary trees under tmp_path).\n\n1. In test_entity_folder_scanner.py, keep the D580 cases of the packages that keep D580 (api/, backend/shared, plugins, sdk, backend/platform) and prove that files below a domain area are no longer judged by mixed_entity_folders and plural_entity_folders. Build each fixture tree with a custom `areas` mapping, or with the real DOMAIN_AREAS paths created under tmp_path. Then add these cases. (a) repeated_prefixes fails on `service/request/request_triage.py`, on the test mirror `tests/service/request/test_request_triage.py`, on a folder `records/github/github_issue/` and on `records/github/issue/issue_draft.py`. It passes on `request/request.py`, `github/user/ticket/ticket.py`, `github/user/feature.py`, `request/exceptions/request_triage_errors.py` (below exceptions/), `enums.py` and `conftest.py`. (b) flat_domain_rows fails on a flat row of entity folders (`service/user_ticket/`, `service/budget/` beside the domain folders) and passes on the decided tops. (c) stale_domain_areas reports an area that names no folder. Replace the CLEAN entry `api/app_factory.py` with `api/app.py` (D584).\n2. In test_entity_folders.py, keep the repository tests and add one asserting each of repeated_prefixes(), flat_domain_rows() and stale_domain_areas() returns [] on the repository (ROOT from tests.conventions.helpers). These fail until K12 and K13 move the trees. That is expected.\n\nPin the scanner to the interface below exactly: the method names, the constructor and the report texts. Write only the two files above. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted error is a missing name of the pinned interface (DOMAIN_AREAS), which you report.\n\nInterface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/entity_folders/test_entity_folders.py` collects every test, any error being only the import of `DOMAIN_AREAS` not written yet; the fixture cases cover each breach listed in the brief.",
    "interface": "Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the D582 twin-folder and class-count rules of the service scanner",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/service_entities/test_service_entity_scanner.py",
      "tests/conventions/service_entities/test_service_entities.py"
    ],
    "brief": "Revise the tests of the 'two folders of one entity' rule (twin_entity_folders) and of the class count (entity_class_counts) to D582. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (it revises D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md and D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md); docs/technical/architecture/service-and-repository-layers.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'Tests'.\n\n1. In test_service_entity_scanner.py, build fixture services under tmp_path (`backend/<svc>/Dockerfile`, `src/erp_<svc>/__init__.py`). Pass a custom `areas` mapping, or create the real DOMAIN_AREAS paths. Cases inside an area: (a) twin_entity_folders fails on `service/request/` beside `service/request_triage/`, and on `service/github/user/ticket/` beside `service/github/user/ticket.py`. It passes on the decided tree: `github/user/ticket/ticket.py`, `github/user/feature.py`, `spend/budget.py` and `cost.py`, `agent/devops_agent.py` and `quality.py`, `health_data_guard/utils/guard.py`, `storage/copy/copy.py` and `company_source.py`. (b) entity_class_counts accepts a domain folder holding several service files, plus helper files without a Service class (`agent/kpi_calculator.py`, `copy/masker.py`). It fails on one file defining two Service classes. Keep the cases outside the areas (a D580 service: exactly one Service class per entity folder, `<a>/ and <b>/` twins). Check the report texts exactly.\n2. In test_service_entities.py, keep the repository tests (each method returns [] on ROOT). They fail until K13 moves the devops tree. That is expected.\n\nPin the scanner to the interface below exactly. Write only these two files. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`.\n\nInterface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/service_entities/test_service_entity_scanner.py tests/conventions/service_entities/test_service_entities.py` collects every test, any error being only an import of the pinned interface not written yet (DOMAIN_AREAS).",
    "interface": "Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the D583 kebab-case scanner",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/kebab_case/test_kebab_case_scanner.py",
      "tests/conventions/kebab_case/test_kebab_case.py"
    ],
    "brief": "Write the tests of the new kebab-case rule. Specs: D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md; docs/technical/architecture/conventions.md. tests/conventions/ already holds 5 Python files, so the new tests go in the new sub-folder tests/conventions/kebab_case/ (no __init__.py, as in every tests folder). Rules: AGENT.md 'Tests'.\n\n1. test_kebab_case_scanner.py, class TestKebabCaseScanner, with fixture trees under tmp_path, one test per breach and per pass. Breaches: a StrEnum member `RIGHT_CHANGED = 'right_changed'` under backend/; a catalogue `backend/x/conf/catalogs/error-codes.yaml` holding the value `errors.devops_intake_01.title` and a data key `credit_card`; a key `devops_intake_01` in `frontend/devops/src/locales/intake/intake.en.json` and in `frontend/packages/i18n/src/catalogues/en/errors.json`; files named `error_codes.yaml`, `openapi_before.json` and `health_practice.json` under backend/ or frontend/devops/. Passes: `RIGHT_CHANGED = 'right-changed'`; the exception values (`pull_requests`, `copy_status`); a catalogue key `title_key` that a class of `backend/models/src/` annotates (a field name stays snake case); a free-text or regex value with spaces; `GRAPH_REPORT.md` and `_helpers.tpl`; any `.py` file name; a file below node_modules/. Check the exact report texts and the constructor overrides (value_exceptions, file_exceptions).\n2. test_kebab_case.py, class TestKebabCase: each of the four methods returns [] on the repository (ROOT of tests.conventions.helpers). These fail until K16 and K17 convert the values. That is expected.\n\nPin the scanner to the interface below exactly. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted error is the import of the module K10 writes.\n\nInterface (the tests and the code meet on it): Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:\n- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')\n- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')\n- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'\n- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'\n- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\\.[A-Za-z0-9_-]+)+')\n- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__<server>__<tool>)\n- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)\n- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)\n- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: \"<path>:<line> <Class>.<MEMBER> = '<value>'\"\n- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): \"<path>: key '<key>'\". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: \"<path>: value '<value>'\"\n- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': \"<path>: key '<dotted path of the keys>'\"\n- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '<path>: file name holds an underscore'\n- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/kebab_case/` collects every test, any error being only the import of `tests.conventions.kebab_case.kebab_case_scanner` not written yet.",
    "interface": "Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:\n- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')\n- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')\n- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'\n- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'\n- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\\.[A-Za-z0-9_-]+)+')\n- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__<server>__<tool>)\n- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)\n- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)\n- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: \"<path>:<line> <Class>.<MEMBER> = '<value>'\"\n- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): \"<path>: key '<key>'\". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: \"<path>: value '<value>'\"\n- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': \"<path>: key '<dotted path of the keys>'\"\n- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '<path>: file name holds an underscore'\n- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: the D584 kind-suffix rule and the router file rule",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/file_names/test_layer_name_scanner.py",
      "tests/conventions/file_names/test_layer_names.py"
    ],
    "brief": "Extend the tests of the D579 file-name rule to the ten kind words and to the routers. Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md, which extends D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'Tests'.\n\n1. test_layer_name_scanner.py: keep the five D579 suffix cases, and add one breach per new word, with pytest.mark.parametrize: `api/v1/audit/audit_router.py`, `api/exception_handlers/run_problem_handler.py`, `api/company_context/company_context_middleware.py`, `api/app_lifespan.py`, `api/app_factory.py`, `service/factories/sqlite/sqlite_relay_factory.py`, and test files `tests/api/test_app_factory.py` and `tests/factories/stand_in_runnable_factory.py`. A file listed in `listed` passes. Add misnamed_routers cases on a fixture service. Breaches: `api/v1/budget/budgets_router.py` holding a class `BudgetsRouter(ResourceRouter)`, `api/v1/request/requests.py` holding `router = APIRouter()`, `api/v1/health.py` holding `router = APIRouter()`, `api/v1/budgets/budgets.py` (plural folder). Passes: `api/v1/budget/budget.py`, `api/v1/resource.py` holding only `class ResourceRouter`, `api/v1/__init__.py`, and a non-router file below api/v1/.\n2. test_layer_names.py: the repository has no layer_named_files offenders, no listed_paths_missing and no misnamed_routers. These fail until K14 and K15 rename the files. That is expected.\n\nPin the scanner to the interface below exactly. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`.\n\nInterface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:\n- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')\n- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')\n- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')\n- ROUTER_NAME: ClassVar[str] = 'router'\n- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'\n- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})\n- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)\n- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '<path> ends in <suffix>', sorted\n- def listed_paths_missing(self) -> List[str]: unchanged, '<path> (<entity>) names no file'\n- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '<entity>/<entity>.py' with <entity> in the singular: '<path>: not api/v1/<entity>/<entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass\nNo method raises.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/file_names/` collects every test with no error.",
    "interface": "Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:\n- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')\n- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')\n- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')\n- ROUTER_NAME: ClassVar[str] = 'router'\n- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'\n- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})\n- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)\n- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '<path> ends in <suffix>', sorted\n- def listed_paths_missing(self) -> List[str]: unchanged, '<path> (<entity>) names no file'\n- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '<entity>/<entity>.py' with <entity> in the singular: '<path>: not api/v1/<entity>/<entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass\nNo method raises.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: the devops domain tree and HealthDataGuard in utils/guard.py",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/layouts/test_domain_layout.py"
    ],
    "brief": "Write the acceptance tests of TICKET.md criteria 3 and 4. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md (owner's example: service/github/user/ticket/ticket.py, github/user/feature.py; HealthDataGuard in service/health_data_guard/utils/guard.py); D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; docs/technical/architecture/service-and-repository-layers.md. Rules: AGENT.md 'Tests' (real objects, no unittest.mock).\n\n1. tests/conventions/layouts/test_domain_layout.py, class TestDomainLayout. This folder holds 4 Python files, so this new one makes 5, the limit. Assert from ROOT: `backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py` exists and defines `class HealthDataGuard`, and `service/health_data_guard/health_data_guard.py` is gone; `service/github/user/ticket/ticket.py` (UserTicketService, which keeps its draft() method), `service/github/user/feature.py` (UserFeatureService) and `backend/models/src/erp_models/records/github/user/ticket/ticket.py` exist; the old folders `service/user_ticket/`, `service/user_feature/` and `records/user_ticket/` are gone, and no `service/github/user/ticket/draft.py` exists (owner, 2026-12-04: one class per entity). Read the files with ast. Do not import the service.\n\nUse the post-move import paths of the interface below. Prove the tests load with `uv run --all-packages pytest --collect-only -q <files>`. The only accepted errors are the imports of the moved or new modules the interface names.\n\nInterface (the tests and the code meet on it): devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '<one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.\nService, erp_devops.service.<old> -> erp_devops.service.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)\n- user_feature.user_feature -> github.user.feature (UserFeatureService)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions\n- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)\n- copy.copy and copy.exceptions stay; masker.masker -> copy.masker\n- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)\n- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions\n- bases, factories, jobs, runnables and exceptions stay\nStorage, erp_devops.storage.<old> -> erp_devops.storage.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions\n- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions\n- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors\n- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions\n- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors\n- bases.base and exceptions (github_errors.py, secret_errors.py) stay\n- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_domain_layout.py` collects every test, any error being only an import of a module the pinned interface names and K12 or K13 writes.",
    "interface": "devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '<one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.\nService, erp_devops.service.<old> -> erp_devops.service.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)\n- user_feature.user_feature -> github.user.feature (UserFeatureService)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions\n- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)\n- copy.copy and copy.exceptions stay; masker.masker -> copy.masker\n- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)\n- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions\n- bases, factories, jobs, runnables and exceptions stay\nStorage, erp_devops.storage.<old> -> erp_devops.storage.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions\n- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions\n- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors\n- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions\n- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors\n- bases.base and exceptions (github_errors.py, secret_errors.py) stay\n- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: the devops image serves erp_devops.api.app:AppFactory.create",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/image/test_dockerfile.py"
    ],
    "brief": "Update the image test of devops to the uvicorn command of D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (TICKET.md criterion 6). See the repository layout docs/technical/architecture/repository-layout.md and AGENT.md 'Layout'. In backend/devops/tests/image/test_dockerfile.py, the command test expects `erp_devops.api.app:AppFactory.create`, where it expects `erp_devops.api.app_factory:AppFactory.create` today. Add an assertion that `app_factory` appears nowhere in the Dockerfile's CMD. Change nothing else. Prove the test loads with `uv run --all-packages pytest --collect-only -q backend/devops/tests/image/test_dockerfile.py`.\n\nInterface (the tests and the code meet on it): devops D584 renames. The class names do not change; the test files follow their source.\n- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)\n- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)\n- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)\n- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health\n- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)\n- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable\n- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/<entity>/test_<x>_router.py -> test_<entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_<x>_handler.py -> test_<x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py\n- backend/devops/Dockerfile: CMD [\"uvicorn\", \"--factory\", \"erp_devops.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/image/test_dockerfile.py` collects with no error, and the test expects `erp_devops.api.app:AppFactory.create`.",
    "interface": "devops D584 renames. The class names do not change; the test files follow their source.\n- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)\n- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)\n- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)\n- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health\n- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)\n- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable\n- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/<entity>/test_<x>_router.py -> test_<entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_<x>_handler.py -> test_<x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py\n- backend/devops/Dockerfile: CMD [\"uvicorn\", \"--factory\", \"erp_devops.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: the platform image serves erp_platform.api.app:AppFactory.create",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/image/test_dockerfile.py"
    ],
    "brief": "Add to the platform image test the uvicorn command of D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (TICKET.md criterion 6). See docs/technical/architecture/repository-layout.md and AGENT.md 'Layout'. In backend/platform/tests/image/test_dockerfile.py, add a test (sentence name) that reads the Dockerfile's CMD and asserts it runs uvicorn with `--factory erp_platform.api.app:AppFactory.create`, and that `app_factory` is not in it. Follow the style of the file's other tests. Change nothing else. Prove the test loads with `uv run --all-packages pytest --collect-only -q backend/platform/tests/image/test_dockerfile.py`.\n\nInterface (the tests and the code meet on it): platform and shared libraries D584 renames. The class names do not change; each test file follows its source.\n- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD [\"uvicorn\", \"--factory\", \"erp_platform.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py\n- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable_factory.py -> stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py\n- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow\n- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/<old folder>/ -> tests/api/<new folder>/ with test_<new>.py\n- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow\n- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/image/test_dockerfile.py` collects with no error, and a test expects `erp_platform.api.app:AppFactory.create`.",
    "interface": "platform and shared libraries D584 renames. The class names do not change; each test file follows its source.\n- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD [\"uvicorn\", \"--factory\", \"erp_platform.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py\n- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable_factory.py -> stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py\n- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow\n- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/<old folder>/ -> tests/api/<new folder>/ with test_<new>.py\n- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow\n- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: kebab-case values and message keys in the devops front end and the i18n package",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/",
      "frontend/devops/tests/",
      "frontend/packages/i18n/tests/"
    ],
    "brief": "Change the expectations of the front-end tests to D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, before the code (K17) changes. TICKET.md lists no screen: no Playwright test is added, and the e2e specs only change the values they compare. In frontend/devops/e2e/**, frontend/devops/tests/** and frontend/packages/i18n/tests/**, write in kebab case every expected string value, code and key that holds an underscore and mirrors a back-end enum value, an error or problem code, a message key of a translation catalogue, a route name or a navigation key. Examples: `'run_recorded'` becomes `'run-recorded'`, `'right_changed'` becomes `'right-changed'`, `'time_to_triage'` becomes `'time-to-triage'`, `'hosting_engineer'` becomes `'hosting-engineer'`, `errors.devops_intake_01.title` becomes `errors.devops-intake-01.title`, `errors.unexpected_error_01.title` becomes `errors.unexpected-error-01.title`. Keep: the JSON field names of the API (`company_id`, `run_id`, `title_key`), the GitHub App permission `pull_requests`, the copy MCP tool names `copy_status`, `copy_logs`, `copy_events`, `copy_metrics` and `copy_browse`, CSS class names, TypeScript identifiers and file names. Do not change src/. Prove the tests load: `pnpm --filter ./frontend/devops run typecheck`, `pnpm --filter ./frontend/packages/i18n run typecheck` (when it has the script), and `pnpm --filter ./frontend/devops exec playwright test --list`.\n\nInterface (the tests and the code meet on it): No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).",
    "done_when": "`pnpm --filter ./frontend/devops run typecheck` passes, `pnpm --filter ./frontend/devops exec playwright test --list` lists the specs, and `grep -rnE \"'(run|right|time|hosting)_[a-z_]+'|errors\\.[a-z]+_[a-z0-9_]+\\.\" frontend/devops/e2e frontend/devops/tests frontend/packages/i18n/tests` prints nothing.",
    "interface": "No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Implement the D582 rules of the entity-folder and service-entity scanners",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02"
    ],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/entity_folders/entity_folder_scanner.py",
      "tests/conventions/service_entities/service_entity_scanner.py"
    ],
    "brief": "Implement the interface below so that the fixture tests of K01 and K02 pass. Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, revising D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md and D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape' (one class per file, banners, sync before async, ClassVars), 'Typing' (no `|`, no Any or object), 'Docstrings' (Google style, Args/Returns on every public method). Add DOMAIN_AREAS to tests/conventions/helpers.py beside NO_ENTITY_FOLDERS, with a comment that says what it is (D582), as the other constants have. Do not change NO_ENTITY_FOLDERS or ENTITY_NAMED_FILES: K12 and K13 update them after the moves. The repository tests (test_entity_folders.py, test_service_entities.py) fail until K12 and K13 move the trees. Only the scanner tests must pass here. Run ruff check and ruff format on the files you edited.\n\nInterface (the tests and the code meet on it): Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "done_when": "`uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/service_entities/test_service_entity_scanner.py -n 2` passes; `uv run ruff check tests/conventions` passes; the other tests of tests/conventions still pass but for the repository checks of the two rules, which wait for K12 and K13.",
    "interface": "Module tests/conventions/helpers.py (a test helper module of constants and functions, as now), new constant beside NO_ENTITY_FOLDERS:\n- DOMAIN_AREAS: Dict[str, FrozenSet[str]]: the folders grouped by domain (D582), each relative to the root in posix form, with the names its direct sub-folders may have:\n  - 'backend/devops/src/erp_devops/service' and 'backend/devops/tests/service': {'github', 'request', 'agent', 'spend', 'copy', 'health_data_guard', 'platform', 'bases', 'factories', 'jobs', 'runnables', 'exceptions'}\n  - 'backend/devops/src/erp_devops/storage' and 'backend/devops/tests/storage': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'bases', 'exceptions'}\n  - 'backend/models/src/erp_models/records' and 'backend/models/tests/records': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/requests' and 'backend/models/tests/schema/requests': {'github', 'request', 'agent', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/schema/responses' and 'backend/models/tests/schema/responses': {'github', 'request', 'agent', 'spend', 'copy', 'platform'}\n  - 'backend/models/src/erp_models/configuration' and 'backend/models/tests/configuration': {'github', 'request', 'agent', 'spend', 'copy', 'platform', 'config_section', 'context_config', 'country_rules_config', 'platform_config'}\n  - 'backend/models/src/erp_models/catalogs' and 'backend/models/tests/catalogs': {'request', 'copy', 'country', 'refusal', 'rule_version', 'yaml_catalog'}\n\nModule tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner (no base; every ClassVar it has today is kept):\n- STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({'exceptions'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: sets self.root and self.areas (dict(DOMAIN_AREAS) when None)\n- def mixed_entity_folders(self) -> List[str]: the D580 rule and report '<file path>: not of <folder name>' as today, every file below a key of self.areas left out\n- def plural_entity_folders(self) -> List[str]: the rule and report '<folder path>: plural of <singular>' as today, files below an area left out\n- def stale_no_entity_folders(self) -> List[str]: unchanged\n- def repeated_prefixes(self) -> List[str]: below each area that exists, every folder and every .py file whose name (a file's stem, TEST_PREFIX removed) starts with '<name of one of its folders between the area and it>_'. SKIPPED_FOLDERS, hidden folders, EXEMPT_FILES and anything below a STRUCTURAL_FOLDERS folder are left out. One report per entry, '<path relative to the root>: repeats <folder name>_', naming the nearest such folder, the list sorted. 'request/request.py' and 'github/user/ticket/ticket.py' pass (equal, not prefixed); 'request/request_triage.py' fails\n- def flat_domain_rows(self) -> List[str]: each direct sub-folder of an existing area (__pycache__ and hidden folders left out) whose name is not in that area's set, '<folder path>: not a domain of <area>', sorted\n- def stale_domain_areas(self) -> List[str]: each key of self.areas that names no folder, '<area> names no folder', sorted\nNo method raises.\n\nModule tests/conventions/service_entities/service_entity_scanner.py, class ServiceEntityScanner (no base; its ClassVars are kept, SHARED_FOLDERS becoming frozenset({'exceptions', 'utils', '__pycache__'})):\n- ENTRY_EXEMPT: ClassVar[FrozenSet[str]] = frozenset({'__init__', 'enums', 'conftest', 'helpers'})\n- def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None: self.root, self.areas (dict(DOMAIN_AREAS) when None)\n- def twin_entity_folders(self) -> List[str]: outside the areas, as today, the entity folders directly below a service's service/ or storage/ layer. Inside an area, the entries of every folder from the layer down: sub-folders rendered 'name/', and .py files whose stem is not in ENTRY_EXEMPT rendered 'name.py'; SHARED_FOLDERS and NO_ENTITY_FOLDERS are left out. Each pair of entries of one folder that hold one entity (same singular; one is the other followed by '_'; or both of at least PREFIX_WORDS words sharing the first PREFIX_WORDS) is reported '<folder path>: <a> and <b>', the pair in sorted order, the list sorted. 'service/request/' beside 'service/request_triage/' fails; 'service/github/user/ticket/' beside 'service/github/user/ticket.py' fails\n- def entity_class_counts(self) -> List[str]: outside the areas, as today, each entity folder not defining exactly one class of its layer's suffix, '<folder path>: <n> <Suffix> classes'. Inside an area, each .py file (outside exceptions/ and utils/) defining more than one module-level class of the suffix, '<file path>: <n> <Suffix> classes'. Sorted\n- def init_only_packages(self) -> List[str]: unchanged\n- def services_outside_service_layer(self) -> List[str]: unchanged\nNo method raises.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Implement the D583 kebab-case scanner",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "tests/conventions/kebab_case/kebab_case_scanner.py"
    ],
    "brief": "Write tests/conventions/kebab_case/kebab_case_scanner.py to the interface below, so that the fixture tests of K03 (tests/conventions/kebab_case/test_kebab_case_scanner.py) pass. Specs: D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md (its exceptions are the spellings another system fixes; CSS class names and JSON field names keep their shape); docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape', 'Typing', 'Docstrings'. Name each exception's system in a comment or in the docstring's Notes. Read YAML with yaml.safe_load and JSON with json, every file with encoding='utf-8'. Reuse SKIPPED_FOLDERS of tests.conventions.helpers, and do not change helpers.py, which K09 owns in this wave. The repository test test_kebab_case.py fails until K16 and K17. Only the scanner tests must pass here.\n\nInterface (the tests and the code meet on it): Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:\n- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')\n- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')\n- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'\n- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'\n- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\\.[A-Za-z0-9_-]+)+')\n- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__<server>__<tool>)\n- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)\n- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)\n- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: \"<path>:<line> <Class>.<MEMBER> = '<value>'\"\n- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): \"<path>: key '<key>'\". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: \"<path>: value '<value>'\"\n- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': \"<path>: key '<dotted path of the keys>'\"\n- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '<path>: file name holds an underscore'\n- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.",
    "done_when": "`uv run pytest tests/conventions/kebab_case/test_kebab_case_scanner.py -n 2` passes and `uv run ruff check tests/conventions/kebab_case` passes.",
    "interface": "Module tests/conventions/kebab_case/kebab_case_scanner.py (new folder tests/conventions/kebab_case/, no __init__.py), class KebabCaseScanner (no base), D583:\n- AREAS: ClassVar[Tuple[str, ...]] = ('backend', 'frontend/devops')\n- MESSAGE_CATALOGS: ClassVar[Tuple[str, ...]] = ('frontend/devops/src/locales', 'frontend/packages/i18n/src/catalogues', 'frontend/packages/i18n/src/catalogs')\n- CATALOG_FOLDER: ClassVar[str] = 'conf/catalogs'\n- MODELS_SOURCE: ClassVar[str] = 'backend/models/src'\n- MESSAGE_KEY: ClassVar[re.Pattern[str]] = re.compile(r'[A-Za-z0-9_-]+(?:\\.[A-Za-z0-9_-]+)+')\n- VALUE_EXCEPTIONS: ClassVar[Dict[str, str]]: each value whose spelling another system fixes, with that system: 'pull_requests' (a GitHub App permission, in GitHub's spelling); 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (the tools of the copy MCP server, which Claude Code's allowed tools and the CI workflows address as mcp__<server>__<tool>)\n- FILE_EXCEPTIONS: ClassVar[Dict[str, str]]: 'GRAPH_REPORT.md' (graphify writes its report under this name); '_helpers.tpl' (Helm does not render a template whose name starts with an underscore)\n- def __init__(self, root: Path, value_exceptions: Optional[Dict[str, str]] = None, file_exceptions: Optional[Dict[str, str]] = None) -> None: self.root, self.value_exceptions, self.file_exceptions (copies of the ClassVars when None)\n- def snake_enum_values(self) -> List[str]: every member of a class with a base named StrEnum, in a .py file below AREAS, whose string value holds '_' and is not a key of self.value_exceptions: \"<path>:<line> <Class>.<MEMBER> = '<value>'\"\n- def snake_catalog_entries(self) -> List[str]: in every *.yaml of a CATALOG_FOLDER below AREAS. Each mapping key, at any depth, that holds '_' and is no field name (a name annotated in a class body of a .py file below MODELS_SOURCE): \"<path>: key '<key>'\". Each string value that fully matches MESSAGE_KEY, holds '_' and is not a key of self.value_exceptions: \"<path>: value '<value>'\"\n- def snake_message_keys(self) -> List[str]: every key, at any depth, of the *.json files below MESSAGE_CATALOGS that holds '_': \"<path>: key '<dotted path of the keys>'\"\n- def snake_file_names(self) -> List[str]: every file below AREAS that is not a .py file, whose name holds '_' and is not a key of self.file_exceptions: '<path>: file name holds an underscore'\n- Every list is sorted. Paths are relative to the root, in posix form. SKIPPED_FOLDERS of tests.conventions.helpers are never read. No method raises: a file that cannot be read or parsed is left out.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Implement the D584 kind-suffix and router rules of the file-name scanner",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/file_names/layer_name_scanner.py"
    ],
    "brief": "Extend LayerNameScanner to the ten kind words and add misnamed_routers, to the interface below, so that the fixture tests of K04 (tests/conventions/file_names/test_layer_name_scanner.py) pass. Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md, extending D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/technical/architecture/conventions.md. Rules: AGENT.md 'File shape', 'Typing', 'Docstrings' (update the class docstring to the ten words and the router rule). Parse the router files with ast. Do not change tests/conventions/helpers.py (K09 owns it in this wave). The repository test test_layer_names.py fails until K14 and K15 rename the files.\n\nInterface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:\n- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')\n- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')\n- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')\n- ROUTER_NAME: ClassVar[str] = 'router'\n- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'\n- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})\n- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)\n- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '<path> ends in <suffix>', sorted\n- def listed_paths_missing(self) -> List[str]: unchanged, '<path> (<entity>) names no file'\n- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '<entity>/<entity>.py' with <entity> in the singular: '<path>: not api/v1/<entity>/<entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass\nNo method raises.",
    "done_when": "`uv run pytest tests/conventions/file_names/test_layer_name_scanner.py -n 2` passes and `uv run ruff check tests/conventions/file_names` passes.",
    "interface": "Module tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner (no base), D579 extended by D584:\n- SUFFIXES: ClassVar[Tuple[str, ...]] = ('_service', '_repository', '_store', '_response', '_request', '_router', '_handler', '_middleware', '_lifespan', '_factory')\n- SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ('src', 'tests')\n- ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ('api', 'v1')\n- ROUTER_NAME: ClassVar[str] = 'router'\n- ROUTER_CLASS_SUFFIX: ClassVar[str] = 'Router'\n- ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({'ResourceRouter'})\n- def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None: self.root, self.listed (dict(ENTITY_NAMED_FILES) when None)\n- def layer_named_files(self) -> List[str]: each .py file of the src/ and tests/ folders of package_folders(root) whose stem ends in one of SUFFIXES and whose path is not a key of self.listed: '<path> ends in <suffix>', sorted\n- def listed_paths_missing(self) -> List[str]: unchanged, '<path> (<entity>) names no file'\n- def misnamed_routers(self) -> List[str]: each .py file (but __init__.py) below an 'api/v1/' folder of a package's src/ that holds a router, and whose path below 'api/v1/' is not '<entity>/<entity>.py' with <entity> in the singular: '<path>: not api/v1/<entity>/<entity>.py', sorted. A file holds a router when it has a module-level assignment to the name ROUTER_NAME, or a module-level class whose name ends in ROUTER_CLASS_SUFFIX and is not in ROUTER_BASES. 'api/v1/budget/budgets_router.py', 'api/v1/request/requests.py', 'api/v1/health.py' and 'api/v1/budgets/budgets.py' fail; 'api/v1/budget/budget.py' and 'api/v1/resource.py' (only ResourceRouter) pass\nNo method raises.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Move the erp_models kinds records, schema, configuration and catalogs into the D582 domain tree",
    "agent": "implementer",
    "depends_on": [
      "K09"
    ],
    "files": [
      "backend/models/src/erp_models/",
      "backend/models/tests/",
      "backend/devops/src/",
      "backend/devops/tests/",
      "backend/devops/conf/",
      "backend/platform/src/",
      "backend/platform/tests/",
      "backend/shared/",
      "plugins/",
      "sdk/",
      "tests/conventions/helpers.py",
      "tests/ci/",
      "tests/harness/",
      ".github/scripts/"
    ],
    "brief": "Move the devops models of erp_models into the domain tree of D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, exactly as the interface below maps them. The owner approves the mapping with the plan. Keep the code: a move changes paths and imports only, and never a class name. Use `git mv` so that history follows. See docs/technical/architecture/repository-layout.md and AGENT.md 'Models library' and 'File shape' (at most 5 Python files a folder, __init__.py and conftest.py left out; an exceptions/ __init__.py re-exports through a sorted __all__).\n\nSteps:\n1. Move each source folder and its mirror in backend/models/tests/. Create the domain folders with an __init__.py (src only; tests have none). Rename each file and test-class folder by the prefix rule.\n2. Rewrite every import of a moved module in the repository: backend/models, backend/devops, backend/platform, backend/shared/*, plugins, sdk, tests/ci, tests/harness and .github/scripts. Use the full new path, in every Python file and in any string that names a module path (conf/ files, test fixtures).\n3. In tests/conventions/helpers.py, update ENTITY_NAMED_FILES to the new paths of bug_or_feature_request, src and tests. Change nothing else there.\n4. Do not edit backend/models/importers.yaml, any README.md or any .graphify/ folder: the integration redraws them. Do not rename devops service or storage folders: that is K13.\n5. If a folder would hold more than 5 Python files, dispatch it into sub-folders by entity type, and report it. A folder of these kinds that the mapping does not name stays where it is, and you report it in your result.\n\nRun ruff check, ruff format on the edited files, mypy, and pytest of every touched package.\n\nInterface (the tests and the code meet on it): erp_models domain tree (D582). Each entity folder moves whole, with its enums.py and its exceptions/. The class names do not change; the files and the tests follow; the exception files keep their names (<model>_exceptions.py). Prefix rule: a file or folder name that starts with '<one of its folders below the kind>_' loses that prefix, repeatedly ('records/github/issue/github_issue_draft.py' -> 'records/github/issue/draft.py'); a name equal to its folder's stays.\nerp_models.records (tests: backend/models/tests/records/):\n- github_issue/ -> github/issue/ (draft.py, query.py, enums.py with UserLabel and UserTicketLabel); github_sub_issue_link/ -> github/sub_issue_link/ (sub_issue_link.py); github_installation_token/ -> github/installation_token/ (installation_token.py); github_advisory/ -> github/advisory/ (advisory.py, draft.py); vulnerability_case/ -> github/vulnerability_case/; user_ticket/ -> github/user/ticket/ (ticket.py, UserTicket); user_feature/ -> github/user/feature/ (feature.py)\n- request/ stays (enums.py with RequestKind; request_status.py -> status.py); triage/ -> request/triage/ (triage.py, triage_time_left.py -> time_left.py); intake_record/ -> request/intake_record/ (intake_record.py with IntakeRecord, intake_record_query.py -> query.py with IntakeRecordQuery); bug_or_feature_request/, reach/, masked_screenshot/, mask_region/ -> request/<same>/\n- devops_agent_read/, devops_agent_right/, devops_agent_run/, devops_agent_write/, evaluation_case/ -> agent/<same>/\n- budget_notice/, request_budget/, run_cost/ -> spend/<same>/\n- masked_copy/, company_profile/, company_snapshot/ -> copy/<same>/; copy_read/ -> copy/read/ (copy_read.py -> read.py)\n- audit_entry/ -> platform/audit_entry/\nerp_models.schema.requests (tests mirror):\n- audit_query/ -> platform/audit_query/; intake_submission/ and triage_creation/ -> request/<same>/; request_filter/ -> request/filter/ (filter.py); issue_filter/ -> github/issue_filter/; read/ -> github/read/ (read_issue.py -> issue.py, enums.py); right_change/ -> agent/right_change/; refresh/ -> copy/refresh/\nerp_models.schema.responses (tests mirror):\n- audit_page/, service_health/ -> platform/<same>/\n- budget_status/, kind_cost/, request_costs/, request_costs_page/, run_admission/ -> spend/<same>/\n- copy_summary/ -> copy/summary/ (summary.py)\n- intake_receipt/, triage_summary/ -> request/<same>/; request_item/ -> request/item/ (item.py)\n- kind_quality/, kpi_figure/, quality_report/ -> agent/<same>/\n- ticket_draft/ -> github/user/ticket/draft/ (draft.py, TicketDraft); user_ticket_detail/ -> github/user/ticket/detail/ (detail.py); user_ticket_item/ -> github/user/ticket/item/ (item.py); user_feature_item/ -> github/user/feature/item/ (item.py)\nerp_models.configuration (tests mirror):\n- github_app_config/ -> github/app_config/ (app_config.py, GithubAppConfig)\n- intake_config/, triage_target/, triage_targets_config/ -> request/<same>/\n- quality_config/, mcp_config/, mcp_server_entry/ -> agent/<same>/\n- budgets_config/ -> spend/budgets_config/; copies_config/ -> copy/copies_config/\n- devops_config/, store_config/ -> platform/<same>/\n- config_section/, context_config/, country_rules_config/, platform_config/ stay\nerp_models.catalogs (tests mirror):\n- masking/ -> copy/masking/; sanitiser_catalog/, security_term_catalog/ -> request/<same>/\n- country/, refusal/, rule_version/, yaml_catalog/ stay\ntests/conventions/helpers.py: ENTITY_NAMED_FILES keys become 'backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py' and 'backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py'.",
    "done_when": "`uv run ruff check backend plugins sdk tests` and `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` pass; the pytest suites of backend/models, backend/devops, backend/platform and each backend/shared library pass (`uv run --package <name> pytest <folder>/tests -n 2`); EntityFolderScanner(ROOT).repeated_prefixes() and flat_domain_rows() list no path under backend/models/; `grep -rnE \"erp_models\\.(records|configuration|catalogs)\\.(user_ticket|github_issue|triage|request_budget|masking|devops_config)\\b\" backend plugins sdk tests .github` prints nothing.",
    "interface": "erp_models domain tree (D582). Each entity folder moves whole, with its enums.py and its exceptions/. The class names do not change; the files and the tests follow; the exception files keep their names (<model>_exceptions.py). Prefix rule: a file or folder name that starts with '<one of its folders below the kind>_' loses that prefix, repeatedly ('records/github/issue/github_issue_draft.py' -> 'records/github/issue/draft.py'); a name equal to its folder's stays.\nerp_models.records (tests: backend/models/tests/records/):\n- github_issue/ -> github/issue/ (draft.py, query.py, enums.py with UserLabel and UserTicketLabel); github_sub_issue_link/ -> github/sub_issue_link/ (sub_issue_link.py); github_installation_token/ -> github/installation_token/ (installation_token.py); github_advisory/ -> github/advisory/ (advisory.py, draft.py); vulnerability_case/ -> github/vulnerability_case/; user_ticket/ -> github/user/ticket/ (ticket.py, UserTicket); user_feature/ -> github/user/feature/ (feature.py)\n- request/ stays (enums.py with RequestKind; request_status.py -> status.py); triage/ -> request/triage/ (triage.py, triage_time_left.py -> time_left.py); intake_record/ -> request/intake_record/ (intake_record.py with IntakeRecord, intake_record_query.py -> query.py with IntakeRecordQuery); bug_or_feature_request/, reach/, masked_screenshot/, mask_region/ -> request/<same>/\n- devops_agent_read/, devops_agent_right/, devops_agent_run/, devops_agent_write/, evaluation_case/ -> agent/<same>/\n- budget_notice/, request_budget/, run_cost/ -> spend/<same>/\n- masked_copy/, company_profile/, company_snapshot/ -> copy/<same>/; copy_read/ -> copy/read/ (copy_read.py -> read.py)\n- audit_entry/ -> platform/audit_entry/\nerp_models.schema.requests (tests mirror):\n- audit_query/ -> platform/audit_query/; intake_submission/ and triage_creation/ -> request/<same>/; request_filter/ -> request/filter/ (filter.py); issue_filter/ -> github/issue_filter/; read/ -> github/read/ (read_issue.py -> issue.py, enums.py); right_change/ -> agent/right_change/; refresh/ -> copy/refresh/\nerp_models.schema.responses (tests mirror):\n- audit_page/, service_health/ -> platform/<same>/\n- budget_status/, kind_cost/, request_costs/, request_costs_page/, run_admission/ -> spend/<same>/\n- copy_summary/ -> copy/summary/ (summary.py)\n- intake_receipt/, triage_summary/ -> request/<same>/; request_item/ -> request/item/ (item.py)\n- kind_quality/, kpi_figure/, quality_report/ -> agent/<same>/\n- ticket_draft/ -> github/user/ticket/draft/ (draft.py, TicketDraft); user_ticket_detail/ -> github/user/ticket/detail/ (detail.py); user_ticket_item/ -> github/user/ticket/item/ (item.py); user_feature_item/ -> github/user/feature/item/ (item.py)\nerp_models.configuration (tests mirror):\n- github_app_config/ -> github/app_config/ (app_config.py, GithubAppConfig)\n- intake_config/, triage_target/, triage_targets_config/ -> request/<same>/\n- quality_config/, mcp_config/, mcp_server_entry/ -> agent/<same>/\n- budgets_config/ -> spend/budgets_config/; copies_config/ -> copy/copies_config/\n- devops_config/, store_config/ -> platform/<same>/\n- config_section/, context_config/, country_rules_config/, platform_config/ stay\nerp_models.catalogs (tests mirror):\n- masking/ -> copy/masking/; sanitiser_catalog/, security_term_catalog/ -> request/<same>/\n- country/, refusal/, rule_version/, yaml_catalog/ stay\ntests/conventions/helpers.py: ENTITY_NAMED_FILES keys become 'backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py' and 'backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py'.",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "Kebab case in frontend/devops and the i18n package",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K10"
    ],
    "files": [
      "frontend/devops/src/",
      "frontend/packages/i18n/src/"
    ],
    "brief": "Apply D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md to frontend/devops/src and to frontend/packages/i18n/src, the package that mirrors the back-end message keys (D122 docs/specs/06-decisions/ux/d122-error-message-standard.md). The interface below gives the rule. Change the values the views, API types, stores, router, navigation and translation catalogues compare or look up, and the keys of the catalogues, with every reader of them (the `t('...')` calls, the titleKey/whyKey/actionKey of errorCatalog.ts). Keep JSON field names, the listed exceptions, CSS classes, identifiers and file names. No screen is built (TICKET.md, Screens touched): only values change. K08 has already changed the unit and e2e tests to the new values. Make them pass, and do not edit them. Rules: AGENT.md 'Front ends'.\n\nInterface (the tests and the code meet on it): No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and its unit tests pass; `pnpm --filter ./frontend/packages/i18n run typecheck` and its tests pass; KebabCaseScanner(ROOT).snake_message_keys() and snake_file_names() list no path under frontend/.",
    "interface": "No module is created or renamed (D583). Every string value, string code and key of frontend/devops/src/ and frontend/packages/i18n/src/ that holds an underscore is written in kebab case when it mirrors a back-end enum value, an error or problem code, a message key, a route name or a navigation key: 'right_changed' -> 'right-changed', 'agent_rights' -> 'agent-rights', 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title'. So are the keys of the translation catalogues frontend/devops/src/locales/**/*.json, frontend/packages/i18n/src/catalogues/**/*.json and frontend/packages/i18n/src/catalogs/*.json. Kept as they are: the JSON field names of the API ('company_id', 'run_id', 'title_key'), the GitHub App permission 'pull_requests', the copy MCP tool names 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics' and 'copy_browse', CSS class names, TypeScript identifiers and front-end file names (D580).",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Group the devops service and storage layers by domain, with HealthDataGuard in utils/guard.py",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/",
      "backend/devops/src/erp_devops/storage/",
      "backend/devops/src/erp_devops/api/",
      "backend/devops/src/erp_devops/utils/",
      "backend/devops/tests/",
      "tests/conventions/helpers.py"
    ],
    "brief": "Move the service/ and storage/ layers of devops into the domain tree of D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, exactly as the interface below maps them. See D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md (revised for utils/), docs/technical/architecture/service-and-repository-layers.md and AGENT.md ('Layout', 'File shape', 'Logging', 'Docstrings').\n\nSteps:\n1. `git mv` each module and its test folder as mapped. Merge the exceptions/ packages of a domain into one exceptions/ whose __init__.py re-exports every grouped file through a sorted __all__. Rename the test files and test-class folders by the prefix rule.\n2. UserTicketService keeps draft() and _kind_label as they are: write no service/github/user/ticket/draft.py and no draft helper class (owner, 2026-12-04: every operation on one entity in one class, D581).\n3. Move HealthDataGuard to service/health_data_guard/utils/guard.py, its test to tests/service/health_data_guard/utils/test_guard.py, and delete service/health_data_guard/health_data_guard.py.\n4. Rewrite every import in backend/devops (src, tests, conf strings naming a module). api/ only changes imports: its file renames are K14's.\n5. In tests/conventions/helpers.py NO_ENTITY_FOLDERS, remove the entries of the folders that no longer exist (service/evaluation_set_builder, service/kpi_calculator, service/masker) and keep the others that still name a folder. Change nothing else there.\n6. No README.md and no .graphify/: K19 redraws them.\n\nIf a folder would pass 5 Python files, dispatch it into sub-folders and report it. Run ruff, mypy and the devops tests.\n\nInterface (the tests and the code meet on it): devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '<one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.\nService, erp_devops.service.<old> -> erp_devops.service.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)\n- user_feature.user_feature -> github.user.feature (UserFeatureService)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions\n- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)\n- copy.copy and copy.exceptions stay; masker.masker -> copy.masker\n- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)\n- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions\n- bases, factories, jobs, runnables and exceptions stay\nStorage, erp_devops.storage.<old> -> erp_devops.storage.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions\n- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions\n- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors\n- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions\n- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors\n- bases.base and exceptions (github_errors.py, secret_errors.py) stay\n- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` (or the package's name in backend/devops/pyproject.toml) passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops tests/conventions` pass; `uv run pytest tests/conventions/entity_folders tests/conventions/service_entities tests/conventions/layouts -n 2` passes.",
    "interface": "devops service and storage domain tree (D582). The class names do not change, and each test folder mirrors its source. Files and test-class folders are renamed by the prefix rule: a name that starts with '<one of its folders>_' loses that prefix ('test_user_ticket_list.py' below tests/service/github/user/ticket/ticket/ becomes 'test_list.py'). Exception files keep their names. An exceptions/ package's __init__.py re-exports every grouped file through a sorted __all__.\nService, erp_devops.service.<old> -> erp_devops.service.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketService)\n- user_feature.user_feature -> github.user.feature (UserFeatureService)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentService); quality.quality -> agent.quality (QualityService); evaluation_set_builder.evaluation_set_builder -> agent.evaluation_set_builder; kpi_calculator.kpi_calculator -> agent.kpi_calculator; devops_agent.exceptions (devops_agent_rights_errors.py, devops_agent_run_errors.py) and quality.exceptions (quality_errors.py) -> agent.exceptions\n- budget.budget -> spend.budget (BudgetService); cost.cost -> spend.cost (CostService); budget.exceptions and cost.exceptions -> spend.exceptions (budget_errors.py, cost_errors.py)\n- copy.copy and copy.exceptions stay; masker.masker -> copy.masker\n- health_data_guard.health_data_guard -> health_data_guard.utils.guard (HealthDataGuard)\n- audit.audit -> platform.audit (AuditService); log.log -> platform.log; health.health -> platform.health (HealthService); configuration.configuration -> platform.configuration (ConfigurationService); log.exceptions (logging_errors.py) and configuration.exceptions (configuration_errors.py) -> platform.exceptions\n- bases, factories, jobs, runnables and exceptions stay\nStorage, erp_devops.storage.<old> -> erp_devops.storage.<new>:\n- user_ticket.user_ticket -> github.user.ticket.ticket (UserTicketRepository); vulnerability.vulnerability -> github.vulnerability (VulnerabilityRepository)\n- request.request and request.exceptions stay\n- devops_agent.devops_agent -> agent.devops_agent (DevOpsAgentRepository), its exceptions -> agent.exceptions\n- budget.budget -> spend.budget (BudgetRepository), its exceptions -> spend.exceptions\n- copy.copy stays; company_source.company_source -> copy.company_source (CompanySourceRepository); company_source.exceptions.company_source_storage_errors -> copy.exceptions.company_source_storage_errors\n- audit.audit -> platform.audit (AuditRepository); configuration.configuration -> platform.configuration (ConfigurationRepository); their exceptions -> platform.exceptions\n- json_lines.json_lines -> bases.json_lines (JsonLinesRepository); json_lines.exceptions.json_lines_file_errors -> bases.exceptions.json_lines_file_errors\n- bases.base and exceptions (github_errors.py, secret_errors.py) stay\n- UserTicketService keeps draft() and _kind_label unchanged; no service/github/user/ticket/draft.py (owner, 2026-12-04: one class per entity, D581).",
    "wave": 4
  },
  {
    "id": "K14",
    "title": "Drop the kind suffixes of devops: api/app.py, api/lifespan.py, routers named after their entity, handlers and factories",
    "agent": "implementer",
    "depends_on": [
      "K13",
      "K11",
      "K06"
    ],
    "files": [
      "backend/devops/src/erp_devops/",
      "backend/devops/tests/",
      "backend/devops/Dockerfile",
      ".github/scripts/erp_ci/api/",
      "tests/ci/export_openapi/",
      "tests/harness/plan_paths/",
      "tests/harness/checks/failures/test_checks_offender_lists.py"
    ],
    "brief": "Apply D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md to backend/devops, exactly as the interface below maps it. See D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md and AGENT.md 'Layout' (uvicorn command). The class names keep their suffix, and each router module keeps its `router = APIRouter(...)` or its router class.\n\nSteps:\n1. `git mv` each file and its test as mapped. Turn api/v1/health.py into the package api/v1/health/ (an __init__.py plus health.py). Rename tests/api/v1/devops_agent/devops_agent_router/ to tests/api/v1/devops_agent/devops_agent/.\n2. Rewrite every import and every string that names a renamed module in backend/devops (src, tests, conftest helpers), in .github/scripts/erp_ci/api/ (the OpenAPI exporter imports erp_devops.api.app_factory) and in tests/ci/export_openapi/.\n3. Set the Dockerfile's CMD to `erp_devops.api.app:AppFactory.create`. K06's test backend/devops/tests/image/test_dockerfile.py expects it. Keep that test as written.\n4. In tests/harness/plan_paths/ and tests/harness/checks/failures/test_checks_offender_lists.py, change a path only when the test reads the real file of the repository. Leave example strings in fixtures alone.\n5. The OpenAPI paths must not change (TICKET.md criterion 7): backend/devops/tests/api/test_openapi.py keeps passing.\n6. No README.md, no .graphify/, no file of backend/shared or backend/platform (K15).\n\nInterface (the tests and the code meet on it): devops D584 renames. The class names do not change; the test files follow their source.\n- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)\n- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)\n- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)\n- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health\n- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)\n- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable\n- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/<entity>/test_<x>_router.py -> test_<entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_<x>_handler.py -> test_<x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py\n- backend/devops/Dockerfile: CMD [\"uvicorn\", \"--factory\", \"erp_devops.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
    "done_when": "`uv run pytest tests/conventions/file_names -n 2` reports no path under backend/devops/ (remaining offenders only under backend/platform/ and backend/shared/); the devops pytest suite, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops .github/scripts tests` and `uv run pytest tests/ci/export_openapi -n 2` pass; `grep -rn app_factory backend/devops .github/scripts tests/ci` prints nothing.",
    "interface": "devops D584 renames. The class names do not change; the test files follow their source.\n- erp_devops.api.app_factory -> erp_devops.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged)\n- erp_devops.api.app_lifespan -> erp_devops.api.lifespan (AppLifespan)\n- erp_devops.api.v1.resource_router -> erp_devops.api.v1.resource (ResourceRouter)\n- api.v1.audit.audit_router -> api.v1.audit.audit; api.v1.budget.budgets_router -> api.v1.budget.budget (BudgetsRouter); api.v1.copy.copy_router -> api.v1.copy.copy (CopiesRouter); api.v1.cost.costs_router -> api.v1.cost.cost (CostsRouter); api.v1.devops_agent.devops_agent_router -> api.v1.devops_agent.devops_agent; api.v1.quality.quality_router -> api.v1.quality.quality; api.v1.request.requests -> api.v1.request.request; api.v1.user_feature.user_features -> api.v1.user_feature.user_feature; api.v1.user_ticket.user_tickets -> api.v1.user_ticket.user_ticket; api.v1.health -> api.v1.health.health\n- api.exception_handlers.problem_handler -> problem (ProblemHandler); read_problem_handler -> read_problem (ReadProblemHandler); operation_problem_handler -> operation_problem (OperationProblemHandler); run_problem_handler -> run_problem (RunProblemHandler)\n- service.factories.copy_refresh_job_factory -> service.factories.copy_refresh_job (CopyRefreshJobFactory); service.factories.runnable_factory -> service.factories.runnable\n- tests: tests/api/test_app_factory.py -> test_app.py; test_app_lifespan.py -> test_lifespan.py; tests/api/v1/<entity>/test_<x>_router.py -> test_<entity>.py; tests/api/v1/devops_agent/devops_agent_router/ -> tests/api/v1/devops_agent/devops_agent/ (test_devops_agent_rights.py, test_devops_agent_run.py); tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py; tests/api/exception_handlers/test_<x>_handler.py -> test_<x>.py; tests/service/factories/test_copy_refresh_job_factory.py -> test_copy_refresh_job.py; tests/support/stand_in/stand_in_handler.py -> stand_in.py\n- backend/devops/Dockerfile: CMD [\"uvicorn\", \"--factory\", \"erp_devops.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
    "wave": 5
  },
  {
    "id": "K15",
    "title": "Drop the kind suffixes of backend/platform and the shared libraries",
    "agent": "implementer",
    "depends_on": [
      "K14",
      "K07"
    ],
    "files": [
      "backend/platform/src/",
      "backend/platform/tests/",
      "backend/platform/Dockerfile",
      "backend/shared/lifecycle/src/",
      "backend/shared/lifecycle/tests/",
      "backend/shared/testing/src/",
      "backend/shared/testing/tests/",
      "backend/shared/context/src/",
      "backend/shared/context/tests/",
      "backend/shared/outbox/src/",
      "backend/shared/outbox/tests/",
      "backend/shared/metering/tests/",
      "backend/devops/src/",
      "backend/devops/tests/",
      "tests/ci/",
      "tests/harness/",
      ".github/scripts/",
      "pyproject.toml",
      "backend/shared/testing/pyproject.toml"
    ],
    "brief": "Apply D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md to backend/platform and backend/shared, exactly as the interface below maps it. The class names keep their suffix. See D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md (an entity folder's files start with its name, hence the renamed folders refusal/ and operation_not_supported/) and AGENT.md 'Layout'.\n\nSteps:\n1. `git mv` each file, folder and test as mapped. Turn platform's api/v1/health.py into the package api/v1/health/.\n2. Rewrite every import and every module string in the renamed packages and in their importers: backend/devops (src and tests), backend/platform, every backend/shared library, tests/ci, tests/harness (only where a test reads the real file) and .github/scripts.\n3. Set backend/platform/Dockerfile's CMD to `erp_platform.api.app:AppFactory.create`. K07's test backend/platform/tests/image/test_dockerfile.py expects it, and backend/platform/tests/api/test_app.py (moved from test_app_factory.py) must serve it.\n4. **Before each rename, check that the target name is free in its folder.** If a file of that name already exists (for example erp_testing/stand_in/stand_in.py), stop and report the pair in blocked_by, rather than choosing another name.\n5. No README.md and no .graphify/: K19 and K20 redraw them.\n6. Root pyproject.toml: add `--import-mode=importlib` to `addopts` of `[tool.pytest.ini_options]` (owner, 2026-12-04): the renames give same-named test files in different folders (lifecycle tests/factories/test_runnable.py and tests/runnables/test_runnable.py; testing tests/factories/postgres/test_postgres_test_server.py and tests/postgres/test_postgres_test_server.py; tests/factories/stand_in/test_stand_in_server.py and tests/stand_in/test_stand_in_server.py), which the default prepend mode refuses. backend/shared/testing/pyproject.toml has its own addopts, which take precedence over the root ones: add `--import-mode=importlib` there too, as the other packages already have it (owner, 2026-12-04). Change nothing else in either pyproject.toml, and check that `uv run pytest tests -n 2 --collect-only -q` and each backend suite still collect.\n\nInterface (the tests and the code meet on it): platform and shared libraries D584 renames. The class names do not change; each test file follows its source.\n- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD [\"uvicorn\", \"--factory\", \"erp_platform.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py\n- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable.py (StandInRunnable) -> tests/runnables/stand_in_runnable.py, then tests/factories/stand_in_runnable_factory.py (StandInRunnableFactory) -> tests/factories/stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py\n- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow\n- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/<old folder>/ -> tests/api/<new folder>/ with test_<new>.py\n- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow\n- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py",
    "done_when": "`uv run pytest tests/conventions/file_names -n 2` passes on the repository; pytest collects every suite with `--import-mode=importlib` in the root addopts; the pytest suites of backend/platform, backend/devops and each changed backend/shared library pass; `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` and `uv run ruff check backend plugins sdk tests .github/scripts` pass; `grep -rnE \"_(factory|handler|middleware|lifespan|router)\\b\" backend --include=*.py -l` lists no module path import.",
    "interface": "platform and shared libraries D584 renames. The class names do not change; each test file follows its source.\n- erp_platform.api.app_factory -> erp_platform.api.app (AppFactory; @classmethod create(cls) -> FastAPI unchanged); erp_platform.api.exception_handlers.problem_handler -> problem; erp_platform.api.v1.health -> erp_platform.api.v1.health.health; backend/platform/Dockerfile CMD [\"uvicorn\", \"--factory\", \"erp_platform.api.app:AppFactory.create\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]; tests/api/test_app_factory.py -> test_app.py; tests/api/exception_handlers/test_problem_handler.py -> test_problem.py; tests/api/v1/test_health.py -> tests/api/v1/health/test_health.py\n- erp_lifecycle.factories.runnable_factory -> erp_lifecycle.factories.runnable (RunnableFactory); tests/factories/stand_in_runnable.py (StandInRunnable) -> tests/runnables/stand_in_runnable.py, then tests/factories/stand_in_runnable_factory.py (StandInRunnableFactory) -> tests/factories/stand_in_runnable.py; tests/factories/test_runnable_factory.py -> test_runnable.py\n- erp_testing.factories.helper_factory -> erp_testing.factories.helper; erp_testing.factories.stand_in.stand_in_server_factory -> erp_testing.factories.stand_in.stand_in_server; erp_testing.factories.postgres.postgres_test_server_factory -> erp_testing.factories.postgres.postgres_test_server; erp_testing.stand_in.stand_in_handler -> erp_testing.stand_in.stand_in; their tests follow\n- erp_context.api.company_context.company_context_middleware -> erp_context.api.company_context.company_context (CompanyContextMiddleware); erp_context.api.refusal_handler.refusal_handler -> erp_context.api.refusal.refusal; erp_context.api.operation_not_supported_handler.operation_not_supported_handler -> erp_context.api.operation_not_supported.operation_not_supported; tests/api/<old folder>/ -> tests/api/<new folder>/ with test_<new>.py\n- erp_outbox.service.factories.relay_factory -> erp_outbox.service.factories.relay (RelayFactory); erp_outbox.service.factories.sqlite.sqlite_relay_factory -> erp_outbox.service.factories.sqlite.sqlite_relay (SqliteRelayFactory); tests follow\n- backend/shared/metering/tests/stand_in/stand_in_metering_handler.py -> stand_in_metering.py",
    "wave": 6
  },
  {
    "id": "K16",
    "title": "Kebab case in the back end: enum values, codes and keys, catalogue and fixture file names, and their readers",
    "agent": "implementer",
    "depends_on": [
      "K15",
      "K10"
    ],
    "files": [
      "backend/models/src/",
      "backend/models/tests/",
      "backend/models/conf/",
      "backend/devops/src/",
      "backend/devops/tests/",
      "backend/devops/conf/",
      "backend/devops/openapi.json",
      "backend/platform/src/",
      "backend/platform/tests/",
      "backend/platform/conf/",
      "backend/shared/context/",
      "backend/shared/outbox/",
      "backend/shared/metering/",
      "tests/ci/",
      "tests/harness/checks/runs/test_checks_front_end.py",
      ".github/scripts/erp_ci/changes/change_selector.py",
      ".claude/scripts/erp_harness/layout/ci_selection.py",
      ".claude/rules/enforcement.json"
    ],
    "brief": "Apply D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md to the back end, as the interface below says. Error code catalogues follow D122 docs/specs/06-decisions/ux/d122-error-message-standard.md. No stored value is migrated: no release exists. Keep snake case for Python modules, packages and identifiers, enum member names, the configuration keys a Pydantic model reads (`title_key`, `records_dir`), and JSON field names. Keep the listed exceptions.\n\nSteps:\n1. Rewrite every StrEnum value holding an underscore (found today in erp_models: audit_entry, copy_read (only exceptions), devops_agent_run, triage, intake_submission, read, right_change, copy_summary, quality_report, outputs/contract), and every string code, event type, problem or error code, message key and data key of conf/catalogs/*.yaml in backend/, to kebab case. Then update each reader: Python comparisons, tests, fixtures, conf/app.yaml paths.\n2. `git mv` the files: error_codes.yaml becomes error-codes.yaml (devops, models, platform), sanitiser_patterns.yaml becomes sanitiser-patterns.yaml, security_terms.yaml becomes security-terms.yaml, refusal_codes.yaml becomes refusal-codes.yaml, openapi_before.json becomes openapi-before.json, and the company fixtures become health-practice.json, seeded-company.json and unknown-sectors.json. Update every path that names them: AppFactory.ERROR_CODES_FILE, conf/app.yaml, tests, .github/scripts/erp_ci/changes/change_selector.py (its mirror map), tests/ci/detect_changes/catalogs/test_catalog_mirrors.py, tests/harness/checks/runs/test_checks_front_end.py, the docstring of .claude/scripts/erp_harness/layout/ci_selection.py, and the 'what' texts of .claude/rules/enforcement.json that name the files.\n3. Regenerate the committed devops OpenAPI document with the export script of .github/scripts/erp_ci/api/. Its paths must be unchanged (TICKET.md criterion 7): only enum values change.\n4. frontend/ is K17's. The i18n catalogue mirrors the back-end message keys by the same mechanical rule, so tests/ci/detect_changes/catalogs/test_catalog_mirrors.py passes once both tasks are integrated.\n5. No README.md, no .graphify/ (K19, K20). No page of docs/ (K18).\n\nInterface (the tests and the code meet on it): No Python module is created or renamed (D583). Files renamed: backend/devops/conf/catalogs/error_codes.yaml -> error-codes.yaml, sanitiser_patterns.yaml -> sanitiser-patterns.yaml, security_terms.yaml -> security-terms.yaml; backend/models/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/platform/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/shared/context/conf/catalogs/refusal_codes.yaml -> refusal-codes.yaml; backend/devops/tests/api/openapi_before.json -> openapi-before.json; backend/devops/tests/fixtures/companies/health_practice.json -> health-practice.json, seeded_company.json -> seeded-company.json, unknown_sectors.json -> unknown-sectors.json. Values: every StrEnum value 'a_b' -> 'a-b', member names unchanged ('right_changed' -> 'right-changed', 'time_to_triage' -> 'time-to-triage', 'pull_request' -> 'pull-request'), except 'pull_requests' (GitHub App permission) and 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (copy MCP tool names). Message keys: 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title', 'errors.context.no_company.title' -> 'errors.context.no-company.title'. Catalogue data keys holding '_' that are not model field names -> kebab case.",
    "done_when": "KebabCaseScanner(ROOT).snake_enum_values(), snake_catalog_entries() and snake_file_names() list no path under backend/ (`uv run pytest tests/conventions/kebab_case -n 2` then fails only on frontend message keys until K17 is integrated); the pytest suites of backend/models, backend/devops, backend/platform and the changed shared libraries, `uv run pytest tests/ci -n 2`, mypy and ruff pass; the devops OpenAPI document's paths are unchanged (`backend/devops/tests/api/test_openapi.py` passes).",
    "interface": "No Python module is created or renamed (D583). Files renamed: backend/devops/conf/catalogs/error_codes.yaml -> error-codes.yaml, sanitiser_patterns.yaml -> sanitiser-patterns.yaml, security_terms.yaml -> security-terms.yaml; backend/models/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/platform/conf/catalogs/error_codes.yaml -> error-codes.yaml; backend/shared/context/conf/catalogs/refusal_codes.yaml -> refusal-codes.yaml; backend/devops/tests/api/openapi_before.json -> openapi-before.json; backend/devops/tests/fixtures/companies/health_practice.json -> health-practice.json, seeded_company.json -> seeded-company.json, unknown_sectors.json -> unknown-sectors.json. Values: every StrEnum value 'a_b' -> 'a-b', member names unchanged ('right_changed' -> 'right-changed', 'time_to_triage' -> 'time-to-triage', 'pull_request' -> 'pull-request'), except 'pull_requests' (GitHub App permission) and 'copy_status', 'copy_logs', 'copy_events', 'copy_metrics', 'copy_browse' (copy MCP tool names). Message keys: 'errors.devops_intake_01.title' -> 'errors.devops-intake-01.title', 'errors.context.no_company.title' -> 'errors.context.no-company.title'. Catalogue data keys holding '_' that are not model field names -> kebab case.",
    "wave": 7
  },
  {
    "id": "K18",
    "title": "AGENT.md and the technical pages: domain folders, kebab case, no kind suffix",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K10",
      "K11",
      "K16",
      "K17"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/backend.md",
      "docs/technical/architecture/configuration.md",
      "docs/technical/architecture/frontend.md",
      "docs/technical/interfaces/api.md",
      "docs/harness/rules/tkt-6.md"
    ],
    "brief": "Write the decisions into the documents. D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md; they revise D580 docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, D581 docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md and D579 docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md. The specifications of docs/specs/ are read-only.\n\n- AGENT.md: 'Layout' (an entity folder may hold its own utils/ for a helper; the uvicorn command becomes `uvicorn --factory <service_pkg>.api.app:AppFactory.create`; `api/app.py`); 'File shape' (one folder per entity outside the domain areas; folders grouped by domain in service/, storage/ and the kinds records, schema/requests, schema/responses, configuration and catalogs of erp_models; a file named after its entity without its folders' prefix; no file name ending in one of the ten kind words; a router is api/v1/<entity>/<entity>.py); 'Data and enums' and 'Naming' (kebab-case values, codes, keys and non-Python file names, with the exceptions of the plan); 'Rules a test enforces' (the revised entity_folders and service_entities tests, the new kebab_case test, the extended file_names test).\n- docs/technical/architecture/conventions.md: one entry per revised or new test, with its links.\n- repository-layout.md and service-and-repository-layers.md: the domain tree of devops and erp_models, and the new file names.\n- backend.md, configuration.md, frontend.md, interfaces/api.md and docs/harness/rules/tkt-6.md: only the moved or renamed paths they name (app_factory.py, *_router.py, error_codes.yaml, openapi_before.json...).\n- **Do not touch docs/technical/delivery/ci-cd-and-stages.md or docs/technical/operations/devops.md: T1.36 holds them.** Report any stale path you find there.\n\nPlain British English, no em dashes, the shape of each page.",
    "done_when": "`grep -nE \"app_factory|app_lifespan|_router\\.py|error_codes\\.yaml|refusal_codes\\.yaml|openapi_before\" AGENT.md docs/technical/architecture/*.md docs/technical/interfaces/api.md docs/harness/rules/tkt-6.md` prints nothing; AGENT.md states the D582, D583 and D584 rules and the new uvicorn command; conventions.md lists the kebab_case test and the revised tests; `python3 .claude/scripts/tickets/planning/ticket_refs.py check` (or the repository's link check) prints nothing for the edited pages.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K19",
    "title": "READMEs and graphs of backend/devops, backend/models and backend/platform",
    "agent": "doc-writer",
    "depends_on": [
      "K16"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/models/README.md",
      "backend/models/.graphify/",
      "backend/platform/README.md",
      "backend/platform/.graphify/"
    ],
    "brief": "Update the READMEs of the three packages whose code the ticket changed, and redraw their graphs (TKT-29, the readme skill in .claude/skills/readme/). Specs: D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md, D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md; docs/technical/architecture/repository-layout.md.\n\n- backend/devops/README.md: the domain tree of service/ and storage/ (github, request, agent, spend, copy, health_data_guard with utils/guard.py, platform, and the folders about no entity), the renamed api files (app.py, lifespan.py, routers api/v1/<entity>/<entity>.py), the uvicorn command `erp_devops.api.app:AppFactory.create`, the kebab-case catalogue names (error-codes.yaml...). Update the Mermaid diagram.\n- backend/models/README.md: the domain groups of records, schema/requests, schema/responses, configuration and catalogs, and error-codes.yaml.\n- backend/platform/README.md: api/app.py, the uvicorn command, error-codes.yaml.\n\nRedraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. **Leave alone the container READMEs (backend/README.md, backend/shared/README.md) and backend/models/importers.yaml: `ticket_tree.py integrate` redraws them.**",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/models` and `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` print nothing; none of the three READMEs names app_factory, a *_router.py file or error_codes.yaml.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K20",
    "title": "READMEs and graphs of the changed shared libraries, frontend/devops and frontend/packages/i18n",
    "agent": "doc-writer",
    "depends_on": [
      "K16",
      "K17"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/",
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/",
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/packages/i18n/README.md",
      "frontend/packages/i18n/.graphify/"
    ],
    "brief": "Update the READMEs of the shared libraries and front-end packages whose code the ticket changed, and redraw their graphs (TKT-29, the readme skill in .claude/skills/readme/). Specs: D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md (renamed files: erp_context company_context.py, refusal/refusal.py, operation_not_supported/operation_not_supported.py; erp_lifecycle factories/runnable.py; erp_testing factories/helper.py, stand_in_server.py, postgres_test_server.py, stand_in/stand_in.py; erp_outbox factories/relay.py, sqlite/sqlite_relay.py; metering's test stand-in stand_in_metering.py) and D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md (refusal-codes.yaml, kebab-case values and message keys in frontend/devops and frontend/packages/i18n). Update each file name, path and value the READMEs and their Mermaid diagrams name. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. If `git diff --stat` shows code changed in another folder with its own README (not a container), report it. **Leave alone the container READMEs (backend/shared/README.md, frontend/README.md, frontend/packages/README.md): `ticket_tree.py integrate` redraws them.**",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for each of backend/shared/context, backend/shared/lifecycle, backend/shared/testing, backend/shared/outbox, backend/shared/metering, frontend/devops and frontend/packages/i18n.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K21",
    "title": "Verify fixes: the entity scanners for D582, the moved records, import groups, five files, the platform health helper",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K12",
      "K13",
      "K15"
    ],
    "files": [
      "tests/conventions/entities/entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "tests/conventions/entities/wiring/entity_wiring_scanner.py",
      "tests/conventions/entities/wiring/test_entity_wiring_scanner.py",
      "tests/conventions/layouts/test_transition_removed.py",
      "backend/devops/src/erp_devops/service/agent/devops_agent.py",
      "backend/devops/src/erp_devops/service/agent/quality.py",
      "backend/devops/src/erp_devops/service/factories/copy_refresh_job.py",
      "backend/devops/src/erp_devops/storage/agent/devops_agent.py",
      "backend/devops/src/erp_devops/storage/platform/audit.py",
      "backend/shared/lifecycle/tests/runnables/",
      "backend/shared/lifecycle/tests/factories/",
      "backend/platform/tests/api/v1/health/recording_health.py",
      "backend/platform/tests/api/v1/health/health_recording.py",
      "backend/platform/tests/api/v1/health/test_health.py"
    ],
    "brief": "Fix the Verify failures of round 1 that no task owned (TKT-11, plan change of 2026-12-05). 1) D582 docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md, Consequences, revises the tests that enforce D580: tests/conventions/entities/entity_layer_scanner.py (stray_layer_files lists 20 devops files such as service/platform/audit.py and storage/github/user/ticket/ticket.py) and tests/conventions/entities/wiring/entity_wiring_scanner.py (missing_unsupported_tests: 'storage/github/user/ticket/ticket.py:27 UserTicketRepository has no test_unsupported_operations.py', while the tests are in backend/devops/tests/storage/github/user/ticket/ticket/) must accept the domain tree as the interface says; add a fixture case for each in test_entity_layer_scanner.py and test_entity_wiring_scanner.py, keep every D580 case. 2) tests/conventions/layouts/test_transition_removed.py: ENTITY_FILES still names records/bug_or_feature_request/; K12 moved it to backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py and its test to backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py: update the two paths only. 3) ImportGroupScanner(ROOT).misplaced_imports() lists these first-party imports under the wrong comment: service/agent/devops_agent.py:9, service/agent/quality.py:9-11, service/factories/copy_refresh_job.py:7, storage/agent/devops_agent.py:12, storage/platform/audit.py:12-13 (all in backend/devops/src/erp_devops/): put each under '# First-party imports' (AGENT.md 'Imports'). 4) backend/shared/lifecycle/tests/runnables holds 6 Python files (limit 5, AGENT.md 'File shape'): move recording_runnable.py and recording_async_runnable.py into backend/shared/lifecycle/tests/runnables/recording/ and update their importers in runnables/ and factories/; the classes keep their names. 5) backend/platform/tests/api/v1/health/recording_health.py breaks mixed_entity_folders (its name does not start with 'health'): rename it health_recording.py and update the import of test_health.py line 12. Change nothing else.\n\nInterface (the tests and the code meet on it): No module, class, signature or exception is created or renamed, but the two test helpers moved by path. Modules and classes: tests/conventions/entities/entity_layer_scanner.py EntityLayerScanner.stray_layer_files(self) -> List[str] and tests/conventions/entities/wiring/entity_wiring_scanner.py EntityWiringScanner.missing_unsupported_tests(self) -> List[str] keep their signatures and judge the D582 domain tree of service/ and storage/ of devops: a domain folder may hold sub-domain folders and entity files named after their entity without the folders' prefix (service/platform/audit.py holds AuditService, storage/github/user/ticket/ticket.py holds UserTicketRepository, its tests in tests/storage/github/user/ticket/ticket/), while every other package keeps D580's one folder per entity, so both shapes are accepted (D582, Assumptions). backend/devops/src/erp_devops/service/agent/devops_agent.py (DevOpsAgentService), service/agent/quality.py (QualityService), service/factories/copy_refresh_job.py (CopyRefreshJobFactory), storage/agent/devops_agent.py (DevOpsAgentRepository) and storage/platform/audit.py (AuditRepository) change only the comment group of their imports. backend/shared/lifecycle/tests/runnables/recording_runnable.py and recording_async_runnable.py move to backend/shared/lifecycle/tests/runnables/recording/ with their classes unchanged. backend/platform/tests/api/v1/health/recording_health.py moves to health_recording.py, class RecordingHealthService unchanged, imported by test_health.py as from tests.api.v1.health.health_recording import RecordingHealthService. No exception is added (D579).",
    "done_when": "`uv run pytest tests/conventions -n 2` passes, in particular stray_layer_files, missing_unsupported_tests, mixed_entity_folders, test_the_entity_named_files_are_the_four_of_d579, test_every_import_of_the_repository_is_under_its_own_group and test_no_folder_holds_more_than_five_python_files; `uv run --package erp-lifecycle pytest backend/shared/lifecycle/tests -n 2` and the backend/platform tests pass; ruff and mypy pass on the changed files.",
    "interface": "No module, class, signature or exception is created or renamed, but the two test helpers moved by path. Modules and classes: tests/conventions/entities/entity_layer_scanner.py EntityLayerScanner.stray_layer_files(self) -> List[str] and tests/conventions/entities/wiring/entity_wiring_scanner.py EntityWiringScanner.missing_unsupported_tests(self) -> List[str] keep their signatures and judge the D582 domain tree of service/ and storage/ of devops: a domain folder may hold sub-domain folders and entity files named after their entity without the folders' prefix (service/platform/audit.py holds AuditService, storage/github/user/ticket/ticket.py holds UserTicketRepository, its tests in tests/storage/github/user/ticket/ticket/), while every other package keeps D580's one folder per entity, so both shapes are accepted (D582, Assumptions). backend/devops/src/erp_devops/service/agent/devops_agent.py (DevOpsAgentService), service/agent/quality.py (QualityService), service/factories/copy_refresh_job.py (CopyRefreshJobFactory), storage/agent/devops_agent.py (DevOpsAgentRepository) and storage/platform/audit.py (AuditRepository) change only the comment group of their imports. backend/shared/lifecycle/tests/runnables/recording_runnable.py and recording_async_runnable.py move to backend/shared/lifecycle/tests/runnables/recording/ with their classes unchanged. backend/platform/tests/api/v1/health/recording_health.py moves to health_recording.py, class RecordingHealthService unchanged, imported by test_health.py as from tests.api.v1.health.health_recording import RecordingHealthService. No exception is added (D579).",
    "wave": 9
  },
  {
    "id": "K22",
    "title": "Verify fixes: kebab-case locale keys in the intake views and the intake e2e fixture",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K17"
    ],
    "files": [
      "frontend/devops/src/views/reportBug/ReportBugView.vue",
      "frontend/devops/src/views/requestFeature/RequestFeatureView.vue",
      "frontend/devops/src/views/duplicates/DuplicatesView.vue",
      "frontend/devops/e2e/fixtures/intakeApi.ts"
    ],
    "brief": "Fix the Playwright failures of Verify round 1 (S-F25-01 report-a-bug.e2e.ts:142 and S-F25-02 request-a-feature.e2e.ts:110, error D122, light and dark themes). Since D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md the locale files frontend/devops/src/locales/intake/intake.en.json and intake.fr.json hold kebab-case keys ('devops-intake-01', 'devops-intake-02', 'devops-request-01'), but four places still turn hyphens into underscores, so the lookup misses and the view falls back to 'intake.errors.generic' ('Correct it' in place of 'Try again'): ReportBugView.vue line 78 and RequestFeatureView.vue line 57 (failureOf), DuplicatesView.vue line 40, and the stand-in's problem() in e2e/fixtures/intakeApi.ts line 73. Drop the `.replace(/-/g, '_')` in each, so the key is `intake.errors.${code.toLowerCase()}`. Do not edit the e2e tests: they follow the specification. Rules: AGENT.md 'Front ends'.\n\nInterface (the tests and the code meet on it): No component, function or type is created or renamed. frontend/devops/src/views/reportBug/ReportBugView.vue and frontend/devops/src/views/requestFeature/RequestFeatureView.vue keep function failureOf(error: unknown): Failure, which builds its key as `intake.errors.${code.toLowerCase()}`; frontend/devops/src/views/duplicates/DuplicatesView.vue builds `intake.errors.${(code.value ?? '').toLowerCase()}.title`; frontend/devops/e2e/fixtures/intakeApi.ts keeps export function problem(code: string, status: number): ProblemBody, its key `code.toLowerCase()`. The hyphens of the code are kept, matching the kebab-case keys of frontend/devops/src/locales/intake/intake.en.json and intake.fr.json (D583). No exception is thrown.",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `run typecheck` and its unit tests pass; the Playwright tests report-a-bug.e2e.ts and request-a-feature.e2e.ts pass in light and dark themes; no `replace(/-/g, '_')` is left in frontend/devops.",
    "interface": "No component, function or type is created or renamed. frontend/devops/src/views/reportBug/ReportBugView.vue and frontend/devops/src/views/requestFeature/RequestFeatureView.vue keep function failureOf(error: unknown): Failure, which builds its key as `intake.errors.${code.toLowerCase()}`; frontend/devops/src/views/duplicates/DuplicatesView.vue builds `intake.errors.${(code.value ?? '').toLowerCase()}.title`; frontend/devops/e2e/fixtures/intakeApi.ts keeps export function problem(code: string, status: number): ProblemBody, its key `code.toLowerCase()`. The hyphens of the code are kept, matching the kebab-case keys of frontend/devops/src/locales/intake/intake.en.json and intake.fr.json (D583). No exception is thrown.",
    "wave": 9
  },
  {
    "id": "K23",
    "title": "Verify fixes: dead links in the country-rules, entities and packs/countries READMEs",
    "agent": "doc-writer",
    "depends_on": [
      "K12",
      "K15"
    ],
    "files": [
      "backend/shared/country-rules/README.md",
      "backend/shared/entities/README.md",
      "packs/countries/README.md"
    ],
    "brief": "Fix the dead links tests/layout/test_repository_paths.py reports after the D584 moves (TKT-29): backend/shared/country-rules/README.md and packs/countries/README.md link backend/models/src/erp_models/catalogs/country/country_pack.py and country_rule.py, which are now catalogs/country/pack.py and catalogs/country/rule.py; backend/shared/entities/README.md links backend/shared/context/src/erp_context/api/operation_not_supported_handler/operation_not_supported_handler.py, which is now backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py. Change the link targets and the file names shown with them, and nothing else.",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py` reports no dead link in these three READMEs; `python3 .claude/scripts/docs/readmes.py check` prints nothing for them.",
    "interface": "The three READMEs link the files where they are after D584: catalogs/country/pack.py, catalogs/country/rule.py and api/operation_not_supported/operation_not_supported.py.",
    "wave": 9
  },
  {
    "id": "K24",
    "title": "Verify fixes: the i18n error-catalogue test reads the kebab-case catalogue files",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K17"
    ],
    "files": [
      "frontend/packages/i18n/tests/errors/errorCatalog.test.ts"
    ],
    "brief": "Fix the Verify failure of run wf_f9893064-8d8: frontend/packages/i18n/tests/errors/errorCatalog.test.ts lines 26-27 read backend/models/conf/catalogs/error_codes.yaml and backend/platform/conf/catalogs/error_codes.yaml, and line 29 reads backend/shared/context/conf/catalogs/refusal_codes.yaml. Since D583 docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md these files are error-codes.yaml and refusal-codes.yaml. Change those three path strings, and nothing else in the test. Rules: AGENT.md 'Front ends', 'Data and enums'.\n\nInterface (the tests and the code meet on it): No component, function, type or export is created or renamed. frontend/packages/i18n/tests/errors/errorCatalog.test.ts keeps const ROOT, const CODES_PATHS: string[] and const REFUSALS_PATH: string; CODES_PATHS becomes ['backend/models/conf/catalogs/error-codes.yaml', 'backend/platform/conf/catalogs/error-codes.yaml'] and REFUSALS_PATH becomes 'backend/shared/context/conf/catalogs/refusal-codes.yaml', the file names of D583. No exception is thrown.",
    "done_when": "`pnpm --filter ./frontend/packages/i18n run lint`, `run typecheck` and its unit tests pass; no `error_codes.yaml` or `refusal_codes.yaml` is left in frontend/.",
    "interface": "No component, function, type or export is created or renamed. frontend/packages/i18n/tests/errors/errorCatalog.test.ts keeps const ROOT, const CODES_PATHS: string[] and const REFUSALS_PATH: string; CODES_PATHS becomes ['backend/models/conf/catalogs/error-codes.yaml', 'backend/platform/conf/catalogs/error-codes.yaml'] and REFUSALS_PATH becomes 'backend/shared/context/conf/catalogs/refusal-codes.yaml', the file names of D583. No exception is thrown.",
    "wave": 10
  },
  {
    "id": "K25",
    "title": "Review fix: backend/README.md names api/app.py and the working uvicorn commands",
    "agent": "doc-writer",
    "depends_on": [
      "K15",
      "K19"
    ],
    "files": [
      "backend/README.md"
    ],
    "brief": "Fix the blocking finding of review round 1 of run wf_783cb543-93e (TKT-29): backend/README.md line 148 names `api/app_factory.py`, and lines 202 and 210 give `uvicorn --factory erp_platform.api.app_factory:AppFactory.create` and `erp_devops.api.app_factory:AppFactory.create`. Since D584 docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md the module is `api/app.py`, so both commands fail with an import error. Change those three references to `api/app.py`, `erp_platform.api.app:AppFactory.create` and `erp_devops.api.app:AppFactory.create`, and nothing else. Rules: AGENT.md 'Layout', 'READMEs'.\n\nInterface (the tests and the code meet on it): backend/README.md names the application module api/app.py and gives the laptop commands `uv run --package platform uvicorn --factory erp_platform.api.app:AppFactory.create --port 8000` and `uv run --package devops uvicorn --factory erp_devops.api.app:AppFactory.create --port 8001`, matching AppFactory in backend/<service>/src/<pkg>/api/app.py (D584). No code changes.",
    "done_when": "No `app_factory` is left in backend/README.md; `uv run pytest tests/layout/test_repository_paths.py` reports no dead link in it; `python3 .claude/scripts/docs/readmes.py check` prints nothing for it.",
    "interface": "backend/README.md names the application module api/app.py and gives the laptop commands `uv run --package platform uvicorn --factory erp_platform.api.app:AppFactory.create --port 8000` and `uv run --package devops uvicorn --factory erp_devops.api.app:AppFactory.create --port 8001`, matching AppFactory in backend/<service>/src/<pkg>/api/app.py (D584). No code changes.",
    "wave": 11
  }
]
```

</details>
