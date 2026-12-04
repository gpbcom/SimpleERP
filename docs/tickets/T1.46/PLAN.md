# T1.46 plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)
- [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [the service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
- [D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [the repository layout](../../technical/architecture/repository-layout.md)
- [📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
<!-- /ticket:specs -->

## Summary

T1.46 applies D581 and the D580 revision. Every model of the closed devops service moves into erp_models, by kind. The devops package ends with only api/, service/, storage/ and utils/. Each entity gets one service, one repository and one router. The DevOps spelling is applied, every entity folder of backend/ is renamed to the singular, and two new tests of tests/conventions plus a plural-folder rule guard the result.

The graph has 27 tasks. Wave 1 has 7 test-writer tasks that run in parallel:
- the service-package scanner tests;
- the service-entity scanner tests;
- the plural entity-folder tests;
- the models-library tests, which remove the closed-service exception and add a utils/ layer;
- the AGPL boundary tests, which let devops import erp_models;
- the merged devops services;
- the merged devops repositories.

Wave 2 builds the three scanners and the boundary change (devops pyproject, Dockerfile, uv.lock), and renames erp_models' plural folders to the singular.

The devops work is a chain that must run one task at a time, because each step rewrites imports across the whole package:
1. Move the configuration, catalogs and paging models, and drop the devops copies of the three models erp_models already has (NoPayload, YamlCatalog, SEOperationNotSupportedError).
2. Move the records.
3. Move the schema models and delete erp_devops/models.
4. Split entities/ and lifecycle/ into service/bases, storage/bases, utils/entities and service/runnables.
5. Merge the repositories: DevOpsAgentRepository, BudgetRepository, CopyRepository.
6. Merge DevOpsAgentService, BudgetService (with admit), CopyService and Cost/QualityService, and remove the assemblies/ folder (the old wiring/).
7. Merge Request+Triage, UserTicket+TicketDraft and the error families.
8. Merge the two agent routers with their URLs unchanged, rename the api folders to the singular, regenerate openapi_before.json and finish the DevOps spelling.

The shared libraries' and platform's plural folders are renamed alongside the chain. The last wave updates the conventions helpers and scanner, AGENT.md, the three design pages and the READMEs of devops, models, platform and the shared libraries. The container READMEs and importers.yaml are left to `ticket_tree.py integrate`.

One choice needs the person's approval with the plan (D581, TKT-3): for those three twin models, erp_models' version is kept and the devops copy is deleted.

## Assumptions

- Used by several layers is read literally: a folder two layers import goes to utils/, one layer's goes inside that layer (D581).
- No service outside the service layer covers service packages only; erp_entities bases stay (D581).
- Twins of devops models in erp_models (NoPayload, SEOperationNotSupportedError): the plan names each and the person approves which is kept (D581, TKT-3).
- Exact sub-folders inside each layer and erp_models are set by the plan, following D580 and D576.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked and criteria cite decisions.
- The ticket starts after T1.44 is merged, as the roadmap row and D581 state.
- The check_ticket.py script and the ls of an existing T1.46 folder could not be run (no shell); the folder did not exist, so all files were created fresh.
- Three devops models already exist in erp_models (the 'twins'): NoPayload, YamlCatalog and SEOperationNotSupportedError. The plan keeps erp_models's version of each (erp_models.base.no_payload, erp_models.catalogs.yaml_catalog.yaml_catalog, erp_models.exceptions.errors) and deletes the devops copy. devops keeps its own 405 handler. The person approves this choice with the plan (D581, TKT-3).
- The devops models are mapped to erp_models kinds as the pinned MODELS text says: configuration, catalogs, paging, records, schema/requests and schema/responses, one singular folder per entity. Each enum goes to the folder named there, and an enum may be imported across folders. D581 leaves the sub-folders to this plan.
- The entity folders of erp_models and of the shared libraries are renamed to the singular by K10 and K14, per the D580 revision. The platform's storage/error_codes/, which holds only an exceptions package, moves to the repository that raises it, or to storage/exceptions/.
- In a merged repository, the second record type becomes named public methods: create_right/read_right/list_rights, create_notice/read_notice/list_notices and create_copy_read/read_copy_read/list_copy_reads. Operations the old repositories refused are dropped. D581 gives the rule but not the names.
- TriageService's sync methods keep their names on RequestService (rank, check, flag_late, acknowledge, resolve), its create becomes create_triage, and its refused operations are dropped. TicketDraftService.get(None) becomes UserTicketService.draft(). DevopsAgentRightsService's get, create and list become right(), change_right() and rights().
- The devops copies of the bases go to service/bases/ (BaseService, AuditingService), storage/bases/ (BaseRepository) and utils/entities/ (EntityOperations). The Runnable bases go to service/runnables/ and the runnable factory to service/factories/. bases/ and runnables/ are listed in NO_ENTITY_FOLDERS. The masker, health_data_guard, evaluation_set_builder and kpi_calculator folders stay in service/ as listed no-entity folders.
- utils/ may be imported by api, service and storage, and imports only utils and erp_models. utils/ is not judged by the entity-folder scanner, so utils/entities/ (the name D581 gives) passes.
- The service-entity scanner counts the classes whose names end in Service or Repository rather than matching them to the folder name, because DevOpsAgentService does not match the CamelCase of devops_agent. It skips exceptions/ and the NO_ENTITY_FOLDERS paths, so health/ beside health_data_guard/ is no twin.
- A folder is plural when its name differs from its singular and its files start with the singular but not with the folder's own name. So health_status/, json_lines/, rights/ and masking_rules/ pass.
- service-and-repository-layers.md says a service 'never builds' a repository. D581 has it build one when none is given, as an optional constructor argument. The design page is updated to D581.
- The comment in frontend/devops/src/api/intake/intakeTypes.ts that names an erp_devops.models path is left alone, because the ticket changes no front end (Screens touched: none). It is a follow-up, unless tests/layout/test_repository_paths.py flags it.
- backend/models/importers.yaml and the container READMEs (backend/, backend/shared/) belong to no task: ticket_tree.py integrate redraws them (TKT-16, TKT-29). uv.lock is changed by K08 only. No moved model needs a new third-party dependency, so backend/models/pyproject.toml is unchanged.
- The devops chain runs one task at a time (part 1 of the models, part 2, part 3, structure, storage, services in two steps, api), because every step rewrites imports across backend/devops. Until K27, the repository-level convention tests are expected to fail between these steps.
- planner-facts.md was cut off after T1.44's first interfaces, with 1524 lines left out. So the constructors and methods of the devops services and repositories were read from the source files they name.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | 7 of 7 |
| 2 | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12) | 5 of 5 |
| 3 | [K13](#k13), [K14](#k14) | 2 of 2 |
| 4 | [K15](#k15), [K16](#k16) | 2 of 2 |
| 5 | [K17](#k17) | 1 of 1 |
| 6 | [K18](#k18), [K19](#k19) | 2 of 2 |
| 7 | [K20](#k20) | 1 of 1 |
| 8 | [K21](#k21) | 1 of 1 |
| 9 | [K22](#k22) | 1 of 1 |
| 10 | [K23](#k23) | 1 of 1 |
| 11 | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27) | 4 of 4 |
| 12 | [K28](#k28) | 1 of 1 |
| 13 | [K29](#k29) | 1 of 1 |
| 14 | [K30](#k30) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: the AGPL boundary lets devops import erp_models only | 🧪 test-writer | none | [K08](#k08), [K13](#k13) |
| 1 | [K02](#k02) Tests: the merged devops repositories | 🧪 test-writer | none | [K20](#k20), [K28](#k28) |
| 1 | [K03](#k03) Tests: the merged devops services | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K04](#k04) Tests: an entity folder is named in the singular, its entity is its name | 🧪 test-writer | none | [K09](#k09), [K10](#k10) |
| 1 | [K05](#k05) Tests: no service keeps models/, utils is a layer, the transition lists follow | 🧪 test-writer | none | [K17](#k17), [K27](#k27) |
| 1 | [K06](#k06) Tests: one entity, one folder, one service or repository, no service outside service/ | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K07](#k07) Tests: a service package holds only api, service, storage and utils | 🧪 test-writer | none | [K12](#k12) |
| 2 | [K08](#k08) devops depends on erp-models, and the AGPL boundary allows it | 🐍 implementer | [K01](#k01) | [K13](#k13) |
| 2 | [K09](#k09) Scanner: a folder's entity is its name, and a plural folder fails | 🐍 implementer | [K04](#k04) | [K14](#k14), [K24](#k24), [K26](#k26), [K27](#k27) |
| 2 | [K10](#k10) erp_models: every entity folder in the singular | 🐍 implementer | [K04](#k04) | [K13](#k13), [K14](#k14), [K18](#k18) |
| 2 | [K11](#k11) Scanner: one folder and one class per entity, no service outside service/ | 🐍 implementer | [K06](#k06) | [K20](#k20), [K24](#k24), [K26](#k26), [K27](#k27) |
| 2 | [K12](#k12) Scanner: only the layers and utils in a service package | 🐍 implementer | [K07](#k07) | [K19](#k19), [K24](#k24), [K26](#k26), [K27](#k27) |
| 3 | [K13](#k13) devops models, part 1: configuration, catalogs, paging, and the twins dropped | 🐍 implementer | [K08](#k08), [K10](#k10), [K01](#k01) | [K16](#k16) |
| 3 | [K14](#k14) Shared libraries and platform: every entity folder in the singular | 🐍 implementer | [K10](#k10), [K09](#k09) | [K15](#k15), [K26](#k26), [K27](#k27) |
| 4 | [K15](#k15) READMEs and graphs of backend/platform and the shared libraries | 📝 doc-writer | [K14](#k14) | none |
| 4 | [K16](#k16) devops models, part 2: the records | 🐍 implementer | [K13](#k13) | [K17](#k17) |
| 5 | [K17](#k17) devops models, part 3: requests and responses, and erp_devops/models removed | 🐍 implementer | [K16](#k16), [K05](#k05) | [K18](#k18), [K19](#k19) |
| 6 | [K18](#k18) README and graph of backend/models | 📝 doc-writer | [K17](#k17), [K10](#k10) | none |
| 6 | [K19](#k19) devops: entities and lifecycle split into service, storage and utils | 🐍 implementer | [K17](#k17), [K12](#k12) | [K20](#k20) |
| 7 | [K20](#k20) devops storage: one repository per entity, error families with their entity | 🐍 implementer | [K19](#k19), [K02](#k02), [K11](#k11) | [K21](#k21), [K28](#k28) |
| 8 | [K21](#k21) devops services: DevOpsAgentService, BudgetService, CopyService, and assemblies dissolved | 🐍 implementer | [K20](#k20), [K03](#k03) | [K22](#k22) |
| 9 | [K22](#k22) devops services: RequestService with triage, UserTicketService with the draft, error families placed | 🐍 implementer | [K21](#k21) | [K23](#k23) |
| 10 | [K23](#k23) devops api: one router per entity, singular folders, OpenAPI paths unchanged, DevOps everywhere | 🐍 implementer | [K22](#k22) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27) |
| 11 | [K24](#k24) AGENT.md: utils row, no devops exception, singular entity folders, the new tests | 📝 doc-writer | [K23](#k23), [K12](#k12), [K11](#k11), [K09](#k09) | none |
| 11 | [K25](#k25) README and graph of backend/devops | 📝 doc-writer | [K23](#k23) | none |
| 11 | [K26](#k26) Design pages: conventions, service and repository layers, repository layout | 📝 doc-writer | [K23](#k23), [K12](#k12), [K11](#k11), [K09](#k09), [K14](#k14) | none |
| 11 | [K27](#k27) Conventions: no closed-service exception, utils a layer, every new test green on the repository | 🐍 implementer | [K23](#k23), [K14](#k14), [K05](#k05), [K12](#k12), [K11](#k11), [K09](#k09) | none |
| 12 | [K28](#k28) Restore the budget and copy merges the fixers undid | 🐍 implementer | [K20](#k20), [K02](#k02) | [K29](#k29) |
| 13 | [K29](#k29) The repository rule of the convention scanner follows D581 | 🐍 implementer | [K28](#k28) | [K30](#k30) |
| 14 | [K30](#k30) The convention scanners spell DevOps as one word | 🐍 implementer | [K29](#k29) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: the AGPL boundary lets devops import erp_models only"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the merged devops repositories"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the merged devops services"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: an entity folder is named in the singular, its entity is its name"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: no service keeps models/, utils is a layer, the transition lists follow"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: one entity, one folder, one service or repository, no service outside service/"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: a service package holds only api, service, storage and utils"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K08["K08 · 🐍 implementer<br/>devops depends on erp-models, and the AGPL boundary allows it"]:::implementer
    K09["K09 · 🐍 implementer<br/>Scanner: a folder's entity is its name, and a plural folder fails"]:::implementer
    K10["K10 · 🐍 implementer<br/>erp_models: every entity folder in the singular"]:::implementer
    K11["K11 · 🐍 implementer<br/>Scanner: one folder and one class per entity, no service outside service/"]:::implementer
    K12["K12 · 🐍 implementer<br/>Scanner: only the layers and utils in a service package"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K13["K13 · 🐍 implementer<br/>devops models, part 1: configuration, catalogs, paging, and the twins dropped"]:::implementer
    K14["K14 · 🐍 implementer<br/>Shared libraries and platform: every entity folder in the singular"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 📝 doc-writer<br/>READMEs and graphs of backend/platform and the shared libraries"]:::doc_writer
    K16["K16 · 🐍 implementer<br/>devops models, part 2: the records"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K17["K17 · 🐍 implementer<br/>devops models, part 3: requests and responses, and erp_devops/models removed"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K18["K18 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
    K19["K19 · 🐍 implementer<br/>devops: entities and lifecycle split into service, storage and utils"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K20["K20 · 🐍 implementer<br/>devops storage: one repository per entity, error families with their entity"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K21["K21 · 🐍 implementer<br/>devops services: DevOpsAgentService, BudgetService, CopyService, and assemblies dissolved"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K22["K22 · 🐍 implementer<br/>devops services: RequestService with triage, UserTicketService with the draft, error families placed"]:::implementer
  end
  subgraph W10["Wave 10"]
    direction TB
    K23["K23 · 🐍 implementer<br/>devops api: one router per entity, singular folders, OpenAPI paths unchanged, DevOps everywhere"]:::implementer
  end
  subgraph W11["Wave 11"]
    direction TB
    K24["K24 · 📝 doc-writer<br/>AGENT.md: utils row, no devops exception, singular entity folders, the new tests"]:::doc_writer
    K25["K25 · 📝 doc-writer<br/>README and graph of backend/devops"]:::doc_writer
    K26["K26 · 📝 doc-writer<br/>Design pages: conventions, service and repository layers, repository layout"]:::doc_writer
    K27["K27 · 🐍 implementer<br/>Conventions: no closed-service exception, utils a layer, every new test green on the repository"]:::implementer
  end
  subgraph W12["Wave 12"]
    direction TB
    K28["K28 · 🐍 implementer<br/>Restore the budget and copy merges the fixers undid"]:::implementer
  end
  subgraph W13["Wave 13"]
    direction TB
    K29["K29 · 🐍 implementer<br/>The repository rule of the convention scanner follows D581"]:::implementer
  end
  subgraph W14["Wave 14"]
    direction TB
    K30["K30 · 🐍 implementer<br/>The convention scanners spell DevOps as one word"]:::implementer
  end
  K01 --> K08
  K04 --> K09
  K04 --> K10
  K06 --> K11
  K07 --> K12
  K08 --> K13
  K10 --> K13
  K01 --> K13
  K10 --> K14
  K09 --> K14
  K14 --> K15
  K13 --> K16
  K16 --> K17
  K05 --> K17
  K17 --> K18
  K10 --> K18
  K17 --> K19
  K12 --> K19
  K19 --> K20
  K02 --> K20
  K11 --> K20
  K20 --> K21
  K03 --> K21
  K21 --> K22
  K22 --> K23
  K23 --> K24
  K12 --> K24
  K11 --> K24
  K09 --> K24
  K23 --> K25
  K23 --> K26
  K12 --> K26
  K11 --> K26
  K09 --> K26
  K14 --> K26
  K23 --> K27
  K14 --> K27
  K05 --> K27
  K12 --> K27
  K11 --> K27
  K09 --> K27
  K20 --> K28
  K02 --> K28
  K28 --> K29
  K29 --> K30
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: the AGPL boundary lets devops import erp_models only

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/boundary/test_agpl_boundary_scanner.py`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/boundary/test_agpl_boundary_scanner.py` loads. The new cases fail until the scanner changes.

**Brief:**

D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models: 'The AGPL boundary test of backend/devops/tests/boundary/ lets devops import erp_models and still refuses every other AGPL package and every copied source. devops's pyproject.toml depends on erp-models.'

Update backend/devops/tests/boundary/test_agpl_boundary_scanner.py. Read it and agpl_boundary_scanner.py first. Fixture trees put an AGPL root holding backend/models/src/erp_models/__init__.py with backend/models/pyproject.toml (name 'erp-models'), and another AGPL package (e.g. erp_outbox / 'erp-outbox'). Cases:
- a closed file importing erp_models (import and from-import) is not reported;
- a closed pyproject.toml depending on 'erp-models', 'erp_models' or 'Erp.Models' (canonical names), and naming it under [tool.uv.sources], is not reported;
- importing erp_outbox and depending on erp-outbox are still reported, with the exact texts;
- a whole-file copy and a 20-line copy of an erp_models file are still reported;
- ALLOWED_PACKAGES == frozenset({'erp_devops', 'erp_models'}) and ALLOWED_PROJECTS == frozenset({'erp-models'}).
Keep the class TestAgplBoundaryScanner. No mocks.

Interface (the tests and the code meet on it): backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.
- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({"erp_devops", "erp_models"})
- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({"erp-models"}). A dependency name is compared after canonical().
- offenders() -> List[str] no longer reports '&lt;file>: imports the AGPL package erp_models.' nor '&lt;file>: depends on the AGPL project erp-models (&lt;agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.
backend/devops/pyproject.toml depends on "erp-models", with [tool.uv.sources] erp-models = { workspace = true }.

### <a id="k02"></a>K02: Tests: the merged devops repositories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20), [K28](#k28) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/devops_agent/devops_agent/test_devops_agent_repository_rights.py`
- `backend/devops/tests/storage/budget/budget/test_budget_notices.py`
- `backend/devops/tests/storage/copy/copy/test_copy_reads.py`

**Done when:** `uv run --package devops pytest --collect-only -q <the three files>` loads, the only expected errors being imports of the modules of the interface not written yet.

**Brief:**

D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, the storage rows of 'In devops, applied by T1.46') merges the repositories of one entity:
- DevopsAgentRunRepository and DevopsAgentRightRepository become DevOpsAgentRepository;
- RequestBudgetRepository and BudgetNoticeRepository become BudgetRepository;
- CopyRepository absorbs CopyReadRepository.
The main record keeps the CRUD methods, and the other records become named public methods. See docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

Write the tests of the named methods only, porting the behaviour of the existing tests of DevopsAgentRightRepository, BudgetNoticeRepository and CopyReadRepository under backend/devops/tests/storage/. Read them for the fixtures and the records. Import the models from their erp_models paths in the interface. Use real files under tmp_path, with one Test&lt;Subject> class per file:
- test_devops_agent_repository_rights.py:
  - create_right appends to rights_path;
  - read_right gives the right in force for (repository, permission), the last one winning;
  - list_rights(repository) lists the rights in force;
  - runs on runs_path are untouched by rights.
- test_budget_notices.py:
  - create_notice stores once per request, kind and threshold, as before;
  - read_notice and list_notices((offset, limit)) answer as BudgetNoticeRepository did;
  - budgets on budgets_path stay apart.
- test_copy_reads.py:
  - create_copy_read appends to audit_path;
  - read_copy_read and list_copy_reads(run or None) answer as CopyReadRepository did.
No mocks.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

The repositories are pinned there:
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository:
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Models used:
  - erp_models.records.devops_agent_run.devops_agent_run.DevOpsAgentRun
  - erp_models.records.devops_agent_right.devops_agent_right.DevOpsAgentRight
  - erp_models.schema.requests.right_change.enums.AgentPermission
  - erp_models.records.request_budget.request_budget.RequestBudget
  - erp_models.records.budget_notice.budget_notice.BudgetNotice, with BudgetNoticeKind in erp_models.records.budget_notice.enums
  - erp_models.records.masked_copy.masked_copy.MaskedCopy
  - erp_models.records.copy_read.copy_read.CopyRead, with CopyTool and ReadOutcome in erp_models.records.copy_read.enums
  - erp_models.base.no_payload.NoPayload
  - SEOperationNotSupportedError from erp_models.exceptions.errors

### <a id="k03"></a>K03: Tests: the merged devops services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/devops_agent/devops_agent/test_devops_agent_rights.py`
- `backend/devops/tests/service/budget/budget/test_budget_admission.py`
- `backend/devops/tests/service/copy/copy/test_copy_construction.py`
- `backend/devops/tests/service/cost/cost/test_cost_construction.py`
- `backend/devops/tests/service/quality/quality/test_quality_construction.py`
- `backend/devops/tests/service/request/request/triage/test_request_triage.py`
- `backend/devops/tests/service/user_ticket/user_ticket/test_user_ticket_draft.py`

**Done when:** `uv run --package devops pytest --collect-only -q <the seven files>` loads, the only expected errors being imports of the modules of the interface not written yet.

**Brief:**

D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, the table 'In devops, applied by T1.46') merges every operation on one entity into one class and one file per layer. It also rules that no service lives outside the service layer: a service builds its own repositories and the services it needs from its configuration, and takes them as optional constructor arguments. See docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

Write the tests of the new behaviour only. The implementers move the existing tests with their source. Read the existing tests of DevopsAgentRightsService, DevopsAgentRunService, RunAdmissionService, CopyReadService, CopyServices/BudgetServices (service/assemblies), TriageService and TicketDraftService under backend/devops/tests/ for the fixtures and the behaviour to port: configurations written under tmp_path, StoreConfig paths. Import every model from its erp_models path in the interface. One Test&lt;Subject> class per file:
- test_devops_agent_rights.py:
  - DevOpsAgentService(store) builds its repositories on the store's files;
  - change_right(RightChange) grants, then rights(repository) lists it, and right((repository, permission)) reads it;
  - granting MERGE/DEPLOY/SET_READY/REMOVE_APPROVAL_LABEL raises SEDevOpsAgentRightForbiddenError and audits RIGHT_REFUSED;
  - a revoke is saved.
- test_budget_admission.py:
  - BudgetService(config, store) builds its BudgetRepository beside the runs file and its CostService;
  - admit(request, kind) answers a RunAdmission as RunAdmissionService.admit did.
- test_copy_construction.py:
  - CopyService(config) builds its repositories, masker and guard;
  - refresh_factory(run_id, company_id) returns a CopyRefreshJobFactory;
  - get() refuses a run without a copy, as CopyReadService did;
  - create/update/delete/list raise SEOperationNotSupportedError.
- test_cost_construction.py and test_quality_construction.py: CostService(store) and QualityService(config, store) build their DevOpsAgentRepository on the store's files.
- test_request_triage.py: RequestService(intake=..., github=..., targets=...) does rank, check, flag_late, acknowledge and resolve as TriageService did, and create_triage(TriageCreation) answers a Triage.
- test_user_ticket_draft.py: UserTicketService.draft() answers the TicketDraft TicketDraftService.get(None) did.
No mocks. Use real files under tmp_path. Async tests need no marker.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

### <a id="k04"></a>K04: Tests: an entity folder is named in the singular, its entity is its name

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/test_entity_folder_scanner.py`
- `tests/conventions/entity_folders/test_entity_folders.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/entity_folders/test_entity_folders.py` loads. plural_entity_folders is expected to fail when the tests run, until the implementer adds it.

**Brief:**

D580, as revised on 3 December 2026 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by'), names an entity folder in the singular, after the entity's own name. Its test of tests/conventions/ fails on a folder named in the plural of the entity its files start with. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) changes AGENT.md to 'A folder's entity is its name, so request_budget/ holds the request_budget files'. See docs/technical/architecture/conventions.md.

Update the two existing test files of tests/conventions/entity_folders/:
1. test_entity_folder_scanner.py:
   - BREACHES now expects the folder's own name as the entity: (.../service/budgets/run_admission.py, 'budgets'), (models/request_budgets/budget_notice.py, 'request_budgets'), ids/company_ids/order_id.py -> 'company_ids', and so on.
   - CLEAN cases still pass. Change the clean fixtures that relied on the singular rule (service/customers/customer.py, service/copies/copy_read.py, models/request_budgets/request_budget.py ...) to singular folders (service/customer/customer.py, service/copy/copy_read.py, models/request_budget/request_budget.py).
   - Add a test class section for plural_entity_folders():
     - service/customers/customer.py, storage/copies/copy.py, erp_models ids/company_ids/company_id.py, schema/requests/paid_calls/paid_call_body.py, tests/service/customers/test_customer.py, api/v1/orders/order_router.py and a plugin and sdk case are each reported once as '&lt;folder>: plural of &lt;singular>';
     - these are not reported: health_status/health_status.py, masking_rules/masking_rules.py, json_lines/json_lines.py, rights/rights_router.py, a folder listed in NO_ENTITY_FOLDERS (monkeypatched), files directly in a layer, and a folder holding only exempt files.
2. test_entity_folders.py: assert, on the repository, that plural_entity_folders() is [] beside the existing assertions.

Tests only. No mocks but monkeypatch, and no docstrings.

Interface (the tests and the code meet on it): tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.
- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '&lt;file path>: not of &lt;folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.
- NEW def plural_entity_folders(self) -> List[str]: reports '&lt;folder path>: plural of &lt;singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v&lt;n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.
Repository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].

### <a id="k05"></a>K05: Tests: no service keeps models/, utils is a layer, the transition lists follow

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `tests/conventions/layouts/test_models_library.py`
- `tests/conventions/layouts/test_transition_removed.py`
- `tests/conventions/layouts/test_utils_layer.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_models_library.py tests/conventions/layouts/test_transition_removed.py tests/conventions/layouts/test_utils_layer.py` loads. An import error of SERVICE_LAYERS is expected, since it is not written yet.

**Brief:**

D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) removes the closed-service exception of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models. Under it, no service holds a models/ package, every Pydantic model of every service is in erp_models, and a service package holds api, service, storage and utils, utils being shared by several layers. See docs/technical/architecture/conventions.md and docs/technical/architecture/repository-layout.md.

Update and add the tests of tests/conventions/layouts/:
1. test_models_library.py:
   - a model in backend/devops/src/erp_devops/models/quote.py is now reported by models_outside_the_library(). Only the models library passes, so drop the 'closed-service' id of the not-reported case.
   - a models/ folder under the closed service is reported by models_packages_outside_the_library().
   - a closed service with api, service and storage and no models passes services_missing_layers(), and a closed service missing storage is reported like an open one.
2. test_transition_removed.py:
   - add 'CLOSED_SERVICES', 'closed_service' and 'OPEN_SERVICE_LAYERS' to REMOVED;
   - ENTITY_FILES becomes the four files of the interface, BugOrFeatureRequest now in erp_models records;
   - assert SERVICE_LAYERS == ('api', 'service', 'storage').
3. New test_utils_layer.py, with one TestUtilsLayer class, on fixture trees like test_models_library.py, through ConventionScanner.layer_imports():
   - api, service and storage importing &lt;pkg>.utils.entities... is not reported;
   - utils importing &lt;pkg>.service... or &lt;pkg>.storage... is reported, and utils importing erp_models is not;
   - ALLOWED_IMPORTS['utils'] == frozenset({'utils', 'models'}).
   Read convention_scanner.py layer_imports() for the exact report text, and keep it.

Interface (the tests and the code meet on it): tests/conventions/helpers.py:
- CLOSED_SERVICES and closed_service() are removed.
- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage").
- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {"api": frozenset({"api", "service", "models", "utils"}), "service": frozenset({"service", "storage", "models", "utils"}), "storage": frozenset({"storage", "models", "utils"}), "models": frozenset({"models"}), "utils": frozenset({"utils", "models"})}.
- ENTITY_NAMED_FILES = {"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.
tests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):
- services_missing_layers() -> List[str] reports '&lt;package> has no &lt;layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.
- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.
- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.
- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.

### <a id="k06"></a>K06: Tests: one entity, one folder, one service or repository, no service outside service/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `tests/conventions/service_entities/test_service_entity_scanner.py`
- `tests/conventions/service_entities/test_service_entities.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/service_entities/test_service_entity_scanner.py tests/conventions/service_entities/test_service_entities.py` loads, the only expected error being the import of service_entity_scanner, which is not written yet.

**Brief:**

Write the tests of the second new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A second test of tests/conventions/ ...'). It runs on the same services, found by their Dockerfile, and fails when, under service/ or storage/:
- two folders name the same entity once made singular (cost/ and costs/);
- two folders share an entity prefix of two words or more, or one is another's name and a suffix (devops_agent_rights/ and devops_agent_run/, copy/ and copy_read/);
- an entity folder holds no &lt;Entity>Service (or &lt;Entity>Repository), or more than one;
- a package holds only an __init__.py.
It also fails on a class outside service/ whose name ends in Service or Services, or that subclasses a base of the services. Rules: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

Create the new sub-folder tests/conventions/service_entities/. Follow tests/conventions/entity_folders/test_entity_folder_scanner.py: write fixture trees under tmp_path, with backend/sales/Dockerfile and pyproject.toml and a package backend/sales/src/erp_sales/__init__.py. Use monkeypatch.setattr(service_entity_scanner, 'NO_ENTITY_FOLDERS', {...}) for the no-entity case (import the module as the entity-folder test does).

1. test_service_entity_scanner.py, with one TestServiceEntityScanner class. Cover:
   - every breach above, and its clean twin;
   - user_feature/ beside user_ticket/ passes (one shared word only);
   - exceptions/ and listed no-entity folders are skipped (factories/ with no service passes once listed);
   - classes under an entity's exceptions/ are not counted;
   - storage/ is judged on Repository and service/ on Service;
   - a class XServices in api/, a class in storage/ subclassing BaseService and a class in utils/ subclassing AuditingService are each reported as '&lt;path>:&lt;line> &lt;Name>';
   - a HealthService in service/health/health.py is not reported;
   - folders of backend/shared and backend/models are not judged;
   - every list is sorted.
2. test_service_entities.py, with one TestServiceEntities class, asserts the four lists are empty on the repository root. It passes only once the devops merges are done.

Interface (the tests and the code meet on it): Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).
- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {"service": "Service", "storage": "Repository"}
- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "__pycache__"})
- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = ("Service", "Services")
- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({"BaseService", "AuditingService"})
- PREFIX_WORDS: ClassVar[int] = 2
- def __init__(self, root: Path) -> None   (stores self.root)
A service package is each folder of backend/&lt;service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of &lt;package>/service/ and &lt;package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.
- def twin_entity_folders(self) -> List[str]: reports '&lt;layer path>: &lt;a>/ and &lt;b>/' (a &lt; b by name) for each pair of entity folders of one layer folder where:
  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;
  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;
  (3) or one name is the other's name followed by '_' and more.
  Sorted.
- def entity_class_counts(self) -> List[str]: reports '&lt;folder path>: &lt;n> &lt;Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.
- def init_only_packages(self) -> List[str]: reports '&lt;folder path>' for each folder at any depth under &lt;package>/service/ or &lt;package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.
- def services_outside_service_layer(self) -> List[str]: reports '&lt;file path>:&lt;line> &lt;ClassName>' for each class defined in a .py file of a service package outside &lt;package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.
All paths are posix and relative to root. No method raises.
Repository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].

### <a id="k07"></a>K07: Tests: a service package holds only api, service, storage and utils

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/conventions/service_packages/test_service_package_scanner.py`
- `tests/conventions/service_packages/test_service_packages.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/service_packages/test_service_package_scanner.py tests/conventions/service_packages/test_service_packages.py` loads, the only expected error being the import of service_package_scanner, which is not written yet.

**Brief:**

Write the tests of the first new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A test of tests/conventions/ fails on any folder of a service package other than api, service, storage and utils (__pycache__ left out) ... It finds the services by their Dockerfile'). Also: 'a file directly in utils/' is ruled out, since every file of utils/ but __init__.py sits in a folder named after one entity or one purpose. See docs/technical/architecture/conventions.md and docs/technical/architecture/repository-layout.md.

Create a new sub-folder, because tests/conventions/ already holds 5 Python files (AGENT.md, File shape). Follow the pattern of tests/conventions/entity_folders/test_entity_folder_scanner.py and test_entity_folders.py: write fixture trees under tmp_path with a backend/&lt;svc>/Dockerfile and pyproject.toml.

1. test_service_package_scanner.py, with one TestServicePackageScanner class:
   - a service package holding models/, wiring/, entities/ or lifecycle/ is reported by extra_folders() at its exact path;
   - api/, service/, storage/, utils/, __pycache__/ and hidden folders are not reported;
   - a folder of backend/ without a Dockerfile, backend/models and backend/shared/&lt;lib> are never judged;
   - utils/entities/entity_operations.py passes, and utils/helpers.py is reported by loose_utils_files() while utils/__init__.py is not;
   - both lists are sorted, and a tree without backend/ gives [].
2. test_service_packages.py, with one TestServicePackages class, asserts both lists are empty on the repository root. This test passes only once the devops moves are done.

No docstrings, no mocks. Name tests as sentences. Use pytest.mark.parametrize for cases of one behaviour.

Interface (the tests and the code meet on it): Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).
- LAYERS: ClassVar[FrozenSet[str]] = frozenset({"api", "service", "storage", "utils"})
- IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"})
- UTILS: ClassVar[str] = "utils"
- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)
- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in &lt;service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.
- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.
- Neither method raises. A tree without backend/ gives [].
Repository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(&lt;repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].

### <a id="k08"></a>K08: devops depends on erp-models, and the AGPL boundary allows it

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/boundary/agpl_boundary_scanner.py`
- `backend/devops/tests/boundary/helpers.py`
- `backend/devops/pyproject.toml`
- `backend/devops/Dockerfile`
- `uv.lock`

**Done when:** `uv run --package devops pytest backend/devops/tests/boundary -n 2` passes (the repository boundary test included), `uv lock --check` passes, and `docker build -f backend/devops/Dockerfile .` succeeds when Docker is available. Report it as skipped otherwise.

**Brief:**

D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models. devops's pyproject.toml depends on erp-models, and the AGPL boundary test lets devops import erp_models and nothing else of the AGPL sources. It still refuses every copied source.
1. AgplBoundaryScanner: add 'erp_models' to ALLOWED_PACKAGES. Add ALLOWED_PROJECTS and subtract it, by canonical name, from the dependencies reported. Fix the class docstring's Attributes.
2. backend/devops/pyproject.toml:
   - add "erp-models" to dependencies, with [tool.uv.sources] erp-models = { workspace = true };
   - rewrite the comment 'Third-party packages only: closed code never links the AGPL libraries of the workspace (D388).' to say devops links only erp_models (D581).
   The licence stays LicenseRef-Proprietary.
3. backend/devops/Dockerfile: install erp-models in the image the way backend/platform/Dockerfile does. The build context is the repository root.
4. Run `uv lock` and keep only the resulting uv.lock change. This task is the only one of the ticket to own uv.lock.
Touch helpers.py of the boundary only if the new tests need it. Do not touch any erp_devops source: the models move in later tasks.

Interface (the tests and the code meet on it): backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.
- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({"erp_devops", "erp_models"})
- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({"erp-models"}). A dependency name is compared after canonical().
- offenders() -> List[str] no longer reports '&lt;file>: imports the AGPL package erp_models.' nor '&lt;file>: depends on the AGPL project erp-models (&lt;agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.
backend/devops/pyproject.toml depends on "erp-models", with [tool.uv.sources] erp-models = { workspace = true }.

### <a id="k09"></a>K09: Scanner: a folder's entity is its name, and a plural folder fails

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K14](#k14), [K24](#k24), [K26](#k26), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/entity_folder_scanner.py`

**Done when:** `uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py -n 2` passes, and ruff check and ruff format --check print no error on the scanner.

**Brief:**

Apply the D580 revision of 3 December 2026 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by') to EntityFolderScanner. AGENT.md's wording changes with D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences): 'A folder's entity is its name, so request_budget/ holds the request_budget files'.
- mixed_entity_folders() now compares each file with the folder's own name;
- the new plural_entity_folders() reports a folder named in the plural of the entity its files start with.
Keep _singular as the private helper that recognises a plural. Update the class docstring's Notes (no more 'made singular'). Rules page: docs/technical/architecture/conventions.md. The repository-level test passes only once every plural folder is renamed. It is checked by K27.

Interface (the tests and the code meet on it): tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.
- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '&lt;file path>: not of &lt;folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.
- NEW def plural_entity_folders(self) -> List[str]: reports '&lt;folder path>: plural of &lt;singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v&lt;n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.
Repository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].

### <a id="k10"></a>K10: erp_models: every entity folder in the singular

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K13](#k13), [K14](#k14), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/**`
- `backend/models/tests/**`
- `backend/platform/src/**`
- `backend/platform/tests/**`
- `backend/shared/*/src/**`
- `backend/shared/*/tests/**`
- `tests/ci/models/helpers.py`
- `tests/ci/models/test_model_importers.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2` passes; `uv run --package platform pytest backend/platform/tests -n 2` passes; `uv run --package <lib> pytest backend/shared/<lib>/tests -n 2` passes for each library one at a time; `uv run mypy backend/models/src backend/platform/src backend/shared/*/src` passes; `uv run pytest tests/ci/models -n 2` passes; and no folder of the rename list is left under backend/models.

**Brief:**

Apply the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by': 'an entity folder is named in the singular ... erp_models and the shared libraries included'), as D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) has T1.46 do. Rename every plural entity folder of backend/models, in src/ and its mirror in tests/, and rewrite every import of the moved modules. Moves keep the code: only paths and imports change. Layout page: docs/technical/architecture/repository-layout.md.

Renames, src and tests alike:
- catalogs: countries -> country, refusals -> refusal, rule_versions -> rule_version, yaml_catalogs -> yaml_catalog
- configuration: config_sections -> config_section, context_configs -> context_config, country_rules_configs -> country_rules_config, platform_configs -> platform_config
- context: record_refs -> record_ref, request_contexts -> request_context, rights_decisions -> rights_decision, user_contexts -> user_context
- errors: error_catalogs -> error_catalog, error_code_entries -> error_code_entry
- events: event_envelopes -> event_envelope, usage_events -> usage_event
- idempotency: idempotency_keys -> idempotency_key
- ids: company_ids -> company_id, record_ids -> record_id
- paging: cursor_pages -> cursor_page
- schema: budget_checks -> budget_check, paid_calls -> paid_call, problems -> problem, reservations -> reservation, settlements -> settlement
- times: utc_timestamps -> utc_timestamp
- outputs: contracts -> contract
If a folder you meet is plural and missing from this list, rename it too and say so in your hand-off.

The importers are backend/platform, every library of backend/shared and tests/ci/models. devops imports no erp_models yet. Rewrite the imports with a throwaway script in your own scratch folder, outside the repository, and delete it afterwards (TKT-27). Do not touch backend/models/importers.yaml (it is redrawn at integration), any README or .graphify, tests/conventions, or backend/devops.

Interface (the tests and the code meet on it): Every module of erp_models below a renamed folder keeps its file name and class, at its new path. Examples: erp_models.ids.company_id.company_id.CompanyId, erp_models.ids.record_id.record_id.RecordId, erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, erp_models.catalogs.country.country_pack.CountryPack, erp_models.catalogs.refusal.refusal_catalog.RefusalCatalog, erp_models.configuration.platform_config.platform_config.PlatformConfig, erp_models.context.request_context.request_context.RequestContext, erp_models.errors.error_catalog.error_catalog.ErrorCatalog, erp_models.events.event_envelope.event_envelope.EventEnvelope, erp_models.paging.cursor_page.cursor_page.CursorPage, erp_models.schema.problem.problem.Problem, erp_models.times.utc_timestamp.utc_timestamp.UtcTimestamp and erp_models.outputs.contract.contract_report.ContractReport. Each exceptions package moves with its folder. Unchanged: erp_models.base.*, erp_models.exceptions.errors, erp_models.money.money.*, erp_models.schema.health_status.*, erp_models.testing.*.

### <a id="k11"></a>K11: Scanner: one folder and one class per entity, no service outside service/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K20](#k20), [K24](#k24), [K26](#k26), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `tests/conventions/service_entities/service_entity_scanner.py`

**Done when:** `uv run pytest tests/conventions/service_entities/test_service_entity_scanner.py -n 2` passes, and ruff check and ruff format --check print no error on tests/conventions/service_entities/service_entity_scanner.py.

**Brief:**

Write ServiceEntityScanner, the second new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A second test of tests/conventions/ ...'), over the shape set by docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Services are found by their Dockerfile.

Write it like tests/conventions/entity_folders/entity_folder_scanner.py:
- one class, ClassVars with Attributes, Google docstrings and banners;
- the AST through the standard library;
- no '|' unions, no Any or object.
Import NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at the module top, so tests can monkeypatch the module attribute. Do not change helpers.py. The repository-level test (test_service_entities.py) passes only after the devops merges. It is checked by K27.

Interface (the tests and the code meet on it): Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).
- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {"service": "Service", "storage": "Repository"}
- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "__pycache__"})
- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = ("Service", "Services")
- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({"BaseService", "AuditingService"})
- PREFIX_WORDS: ClassVar[int] = 2
- def __init__(self, root: Path) -> None   (stores self.root)
A service package is each folder of backend/&lt;service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of &lt;package>/service/ and &lt;package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.
- def twin_entity_folders(self) -> List[str]: reports '&lt;layer path>: &lt;a>/ and &lt;b>/' (a &lt; b by name) for each pair of entity folders of one layer folder where:
  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;
  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;
  (3) or one name is the other's name followed by '_' and more.
  Sorted.
- def entity_class_counts(self) -> List[str]: reports '&lt;folder path>: &lt;n> &lt;Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.
- def init_only_packages(self) -> List[str]: reports '&lt;folder path>' for each folder at any depth under &lt;package>/service/ or &lt;package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.
- def services_outside_service_layer(self) -> List[str]: reports '&lt;file path>:&lt;line> &lt;ClassName>' for each class defined in a .py file of a service package outside &lt;package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.
All paths are posix and relative to root. No method raises.
Repository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].

### <a id="k12"></a>K12: Scanner: only the layers and utils in a service package

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K07](#k07) | [K19](#k19), [K24](#k24), [K26](#k26), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `tests/conventions/service_packages/service_package_scanner.py`

**Done when:** `uv run pytest tests/conventions/service_packages/test_service_package_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/service_packages` and `uv run ruff format --check tests/conventions/service_packages/service_package_scanner.py` print no error.

**Brief:**

Write ServicePackageScanner, the first new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences). It fails on any folder of a service package other than api, service, storage and utils (__pycache__ left out), and on a file directly in utils/. Services are found by their Dockerfile through service_folders of tests/conventions/helpers.py, so a new service needs no change (AGENT.md, Mono-repo). Rules: docs/technical/architecture/conventions.md.

Write it like tests/conventions/entity_folders/entity_folder_scanner.py:
- one class, ClassVars in UPPER_CASE with Attributes;
- Google docstrings, the two banners, typing from typing and no '|';
- no module-level code but imports.
Do not change tests/conventions/helpers.py: keep your constants as ClassVars. The repository-level test (test_service_packages.py) passes only after the devops moves. It is checked by K27, not here.

Interface (the tests and the code meet on it): Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).
- LAYERS: ClassVar[FrozenSet[str]] = frozenset({"api", "service", "storage", "utils"})
- IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"})
- UTILS: ClassVar[str] = "utils"
- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)
- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in &lt;service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.
- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.
- Neither method raises. A tree without backend/ gives [].
Repository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(&lt;repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].

### <a id="k13"></a>K13: devops models, part 1: configuration, catalogs, paging, and the twins dropped

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K08](#k08), [K10](#k10), [K01](#k01) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/configuration/**`
- `backend/models/src/erp_models/catalogs/**`
- `backend/models/src/erp_models/paging/**`
- `backend/models/tests/configuration/**`
- `backend/models/tests/catalogs/**`
- `backend/models/tests/paging/**`
- `backend/devops/src/erp_devops/**`
- `backend/devops/tests/**`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes but for the tests of the pinned modules not written yet (the files of K03 and K02). `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and `ls backend/devops/src/erp_devops/models` shows none of the moved folders.

**Brief:**

First of three steps that move devops's models into erp_models by kind. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): 'No models/ in any service ... the closed devops service included, is in erp_models, by kind'. This revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Kinds: AGENT.md, 'Models library', and docs/technical/architecture/repository-layout.md.

In this step:
1. Move the configuration models to erp_models.configuration, the catalogs to erp_models.catalogs, and ListPage and PageFilter to erp_models.paging, exactly at the paths of the interface (MODELS). Their exceptions, enums and tests move with them, the tests to backend/models/tests/&lt;kind>/&lt;entity>/.
2. Rename Devops to DevOps in the moved classes and exceptions (DevopsConfig -> DevOpsConfig, SEInvalidDevopsConfigException -> SEInvalidDevOpsConfigException ...).
3. Drop the three twins. Delete erp_devops/models/no_payloads/, yaml_catalogs/ and operations/ with their tests, and make devops import erp_models.base.no_payload.NoPayload, erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog and SEOperationNotSupportedError from erp_models.exceptions.errors. Keep devops's own 405 handler, which now catches erp_models's error. If a devops twin has a public member the erp_models one lacks, keep erp_models's unchanged, adapt the devops callers, and say so in your hand-off.
4. Rewrite every import in backend/devops (src and tests).
Moves keep the code: only paths, imports and the Devops spelling change. Use a throwaway rewrite script outside the repository and delete it (TKT-27). The remaining devops models stay in erp_devops/models/ until the next two steps. Do not touch the files of K03 or K02 (report in blocked_by if one blocks you), tests/conventions, importers.yaml, READMEs or .graphify. Mid-chain failures of tests/conventions repository tests are expected and are not yours to fix.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers the 'Twins', 'erp_models.configuration', 'erp_models.catalogs' and 'erp_models.paging' lines of MODELS:
- erp_models.base.no_payload.NoPayload
- erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog
- SEOperationNotSupportedError from erp_models.exceptions.errors
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig
- erp_models.catalogs: masking.masking_catalog.MaskingCatalog, masking.masking_rules.MaskingRules, sanitiser_catalog.sanitiser_catalog.SanitiserCatalog, security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter
Each model's exceptions are in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py.

### <a id="k14"></a>K14: Shared libraries and platform: every entity folder in the singular

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K10](#k10), [K09](#k09) | [K15](#k15), [K26](#k26), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/**`
- `backend/platform/tests/**`
- `backend/shared/*/src/**`
- `backend/shared/*/tests/**`
- `plugins/**`
- `sdk/**`

**Done when:** For every package outside backend/devops, `python3 -c "from pathlib import Path; from tests.conventions.entity_folders.entity_folder_scanner import EntityFolderScanner as S; s=S(Path('.')); print([x for x in s.plural_entity_folders()+s.mixed_entity_folders() if not x.startswith('backend/devops')])"` prints []. The tests of backend/platform and of each backend/shared library pass, one package at a time with -n 2, and `uv run mypy backend/platform/src backend/shared/*/src` passes.

**Brief:**

Finish the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) outside devops and erp_models.
1. Run EntityFolderScanner(Path('.')).plural_entity_folders() and mixed_entity_folders() of tests/conventions/entity_folders/entity_folder_scanner.py.
2. Rename every folder they list under backend/shared/*, backend/platform, plugins/ and sdk/ (src and tests alike), and rewrite every import. Examples: erp_context api/problems, service/policies, company_contexts, storage/request_contexts; erp_metering storage/usage_events, metering_servers; erp_outbox storage/publishers, recording_publishers, service/outbox_relays; erp_country_rules storage/country_packs.
3. A folder whose files start with its own name (rights/rights_*.py, country_rules/country_rules*.py) stays.
4. In backend/platform, storage/error_codes/ holds only an exceptions/ package and no repository, which D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md: 'A folder of service/ or storage/ names an entity that has a service or a repository') rules out. Move its error family to the one repository that raises it (storage/&lt;entity>/exceptions/&lt;entity>_..._errors.py). If several repositories raise it, move it to storage/exceptions/. Then remove error_codes/.
Moves keep the code. Use a throwaway script outside the repository and delete it (TKT-27). Do not touch tests/conventions, backend/models, backend/devops, any README or .graphify. A folder listed in NO_ENTITY_FOLDERS of tests/conventions/helpers.py (erp_outbox service/factories ...) stays.

Interface (the tests and the code meet on it): Renamed modules keep their file and class names at their singular paths. Examples: erp_context.service.policy.*, erp_context.api.problem.*, erp_metering.storage.usage_event.*, erp_outbox.storage.publisher.*, erp_outbox.service.outbox_relay.*, erp_country_rules.storage.country_pack.*. The platform's error_codes family moves to erp_platform.storage.&lt;entity>.exceptions (or erp_platform.storage.exceptions), with its class names unchanged.

### <a id="k15"></a>K15: READMEs and graphs of backend/platform and the shared libraries

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K14](#k14) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/**`
- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/**`
- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/**`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/**`
- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/**`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/**`
- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/**`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/**`
- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/**`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/platform, backend/shared/config, backend/shared/context, backend/shared/country-rules, backend/shared/entities, backend/shared/lifecycle, backend/shared/logging, backend/shared/metering, backend/shared/outbox and backend/shared/testing.

**Brief:**

K10 and K14 renamed the plural entity folders of erp_models and of these packages, and rewrote their imports (D580 revision, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, applied by D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md). The platform's storage/error_codes/ family moved to its repository or to storage/exceptions/.

For each folder whose code changed (check with `git diff --stat` against HEAD), update its README:
- the Structure tree and every link to a renamed file or folder;
- How it works wherever it names a moved module;
- then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.
Leave a README whose folder did not change alone, and say so in your hand-off. Follow TKT-29 and the readme skill (.claude/skills/readme/). Do not touch backend/README.md or backend/shared/README.md: they are container READMEs, redrawn at integration.

### <a id="k16"></a>K16: devops models, part 2: the records

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K13](#k13) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/records/**`
- `backend/models/tests/records/**`
- `backend/devops/src/erp_devops/**`
- `backend/devops/tests/**`
- `tests/conventions/helpers.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes but for the tests of the pinned modules not written yet, `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and no model of the records line but DevOpsAgentRight, MaskedCopy and IntakeRecord is left in backend/devops/src/erp_devops/models (tests/boundary/test_agpl_boundary.py may fail on devops_agent_right.py until K17).

**Brief:**

Second step of the move of devops's models into erp_models by kind (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; D580, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, for one singular folder per entity; kinds in docs/technical/architecture/repository-layout.md).
1. Move every model of the 'erp_models.records' line of the interface, with its enums (in the folder named there), exceptions and tests, to erp_models.records.&lt;entity>, and its tests to backend/models/tests/records/&lt;entity>/. The records kind is new in the tree but listed by AGENT.md's Models library.
2. Split the devops domain folders as the interface says. For example, audit/'s AuditEntry and its enums go to records/audit_entry/, while AuditPage and AuditQuery wait for step 3. The budgets/, copies/, github/ and intake/ folders split the same way.
3. Rename Devops to DevOps in class, enum and exception names (DevOpsAgentRun, SEInvalidDevOpsAgentRunException ...).
4. Rewrite every import in backend/devops.
5. In tests/conventions/helpers.py, change only ENTITY_NAMED_FILES: the two devops BugOrFeatureRequest paths become backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py and backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py.
Moves keep the code. Use a throwaway script outside the repository (TKT-27). Do not touch the files of K03 or K02, other parts of tests/conventions, importers.yaml, READMEs or .graphify.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers the 'erp_models.records' line of MODELS:
- audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
- budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
- bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
- company_profile.company_profile.CompanyProfile
- company_snapshot.company_snapshot.CompanySnapshot
- copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
- devops_agent_read.devops_agent_read.DevOpsAgentRead
- devops_agent_right.devops_agent_right.DevOpsAgentRight
- devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
- devops_agent_write.devops_agent_write.DevOpsAgentWrite
- evaluation_case.evaluation_case.EvaluationCase
- github_advisory.{github_advisory.GithubAdvisory, github_advisory_draft.GithubAdvisoryDraft}
- github_installation_token.github_installation_token.GithubInstallationToken
- github_issue.{github_issue_draft.GithubIssueDraft, github_issue_query.GithubIssueQuery} (enums UserFeatureLabel, UserLabel, UserTicketLabel)
- github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
- intake_record.{intake_record.IntakeRecord, intake_record_query.IntakeRecordQuery}
- mask_region.mask_region.MaskRegion
- masked_copy.masked_copy.MaskedCopy
- masked_screenshot.masked_screenshot.MaskedScreenshot
- reach.reach.Reach
- request.request_status.RequestStatus (enums RequestKind, RequestState)
- request_budget.request_budget.RequestBudget
- run_cost.run_cost.RunCost
- triage.{triage.Triage, triage_time_left.TriageTimeLeft} (enums Severity, TriageStage, TriageState)
- user_feature.user_feature.UserFeature
- user_ticket.user_ticket.UserTicket
- vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
All of them sit under erp_models.records. tests/conventions/helpers.py ENTITY_NAMED_FILES = {"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py": "BugOrFeatureRequest", plus the two stand_in entries, unchanged}.

Plan change of 2026-12-04 (approved by the person): DevOpsAgentRight, MaskedCopy and IntakeRecord are not moved here. They import AgentPermission, CopyState, IntakeRoute and IntakeSubmission, which K17 moves to erp_models.schema, and erp_models cannot import erp_devops: K17 moves them with those enums. Leave them in erp_devops/models.

### <a id="k17"></a>K17: devops models, part 3: requests and responses, and erp_devops/models removed

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K16](#k16), [K05](#k05) | [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/requests/**`
- `backend/models/src/erp_models/schema/responses/**`
- `backend/models/tests/schema/requests/**`
- `backend/models/tests/schema/responses/**`
- `backend/devops/src/erp_devops/**`
- `backend/devops/tests/**`
- `backend/models/src/erp_models/records/devops_agent_right/**`
- `backend/models/tests/records/devops_agent_right/**`
- `backend/models/src/erp_models/records/masked_copy/**`
- `backend/models/tests/records/masked_copy/**`
- `backend/models/src/erp_models/records/intake_record/**`
- `backend/models/tests/records/intake_record/**`

**Done when:** backend/devops/src/erp_devops/models does not exist. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the pinned modules not written yet and the OpenAPI schema-name comparison. `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and `uv run --package devops pytest backend/devops/tests/boundary -n 2` passes. DevOpsAgentRight, MaskedCopy and IntakeRecord are in erp_models.records.

**Brief:**

Last step of the move of devops's models (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md: 'No models/ in any service'; acceptance criterion 1 of TICKET.md; kinds of AGENT.md's Models library and docs/technical/architecture/repository-layout.md; one singular folder per entity, D580, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md).
1. Move every model of the 'erp_models.schema.requests' and 'erp_models.schema.responses' lines of the interface, with its enums, exceptions and tests, to erp_models.schema.requests.&lt;entity> and erp_models.schema.responses.&lt;entity>. Mirror the tests in backend/models/tests/schema/requests|responses/&lt;entity>/.
2. Rename Devops to DevOps where it remains in a model name.
3. Rewrite every import in backend/devops.
4. Delete backend/devops/src/erp_devops/models/ and backend/devops/tests/models/ once empty.
5. Check that grep -rn 'erp_devops.models' backend/devops prints nothing.
The OpenAPI schema names change with the renames, but its paths do not. backend/devops/tests/api/openapi_before.json is regenerated in K23, so a schema-name diff of test_openapi.py is expected until then: report it, do not regenerate it here. Moves keep the code. Use a throwaway script outside the repository (TKT-27). Do not touch the files of K03 or K02, tests/conventions, importers.yaml, READMEs or .graphify.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers the schema lines of MODELS.
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem

Plan change of 2026-12-04 (approved by the person): also move DevOpsAgentRight, MaskedCopy and IntakeRecord, the three records K16 left in erp_devops/models because they import enums of this step, to erp_models.records.devops_agent_right, erp_models.records.masked_copy and erp_models.records.intake_record as the interface pins them, with their exceptions and their tests in backend/models/tests/records/&lt;entity>/, once AgentPermission, CopyState, IntakeRoute and IntakeSubmission are in erp_models.schema.

### <a id="k18"></a>K18: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K17](#k17), [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update backend/models/README.md (TKT-29, the readme skill in .claude/skills/readme/):
- erp_models now holds the models of every service, the closed devops one included, by kind (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, revising D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md and D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md);
- name the new kinds' folders in the tree: records/, schema/requests/, schema/responses/, and the configuration, catalogs and paging additions;
- every entity folder is singular (D580 revision, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md);
- importers.yaml now maps devops among the importers.
Update How it works with its Mermaid diagram, Structure with its tree, and the links. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not touch backend/models/importers.yaml (redrawn at integration) or backend/README.md.

### <a id="k19"></a>K19: devops: entities and lifecycle split into service, storage and utils

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K17](#k17), [K12](#k12) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/**`
- `backend/devops/tests/**`
- `tests/conventions/helpers.py`

**Done when:** `python3 -c "from pathlib import Path; from tests.conventions.service_packages.service_package_scanner import ServicePackageScanner as S; s=S(Path('.')); print(s.extra_folders(), s.loose_utils_files())"` prints [] []. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the pinned modules not written yet and the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and `uv run pytest tests/conventions/entity_folders -n 2` reports no stale NO_ENTITY_FOLDERS path.

**Brief:**

Apply D581's table 'What moves in devops' (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) for entities/ and lifecycle/. Keep the D578 copies of the bases (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), as split by D581's Consequences.
- entities/services/base.py -> service/bases/base.py (BaseService)
- entities/services/auditing.py -> service/bases/auditing.py (AuditingService)
- entities/repositories/base.py -> storage/bases/base.py (BaseRepository)
- entities/entity_operations.py -> utils/entities/entity_operations.py (EntityOperations). storage/ may not import service/, so the common base goes to utils/.
- lifecycle/runnables/*.py -> service/runnables/
- lifecycle/factories/runnable_factory.py -> service/factories/runnable_factory.py
Then remove entities/ and lifecycle/. The test folders follow their sources (tests/entities, tests/lifecycle -> tests/service/bases, tests/storage/bases, tests/utils/entities, tests/service/runnables, tests/service/factories). Rewrite every import. Keep within the folder limit of 5 (AGENT.md, File shape).

In tests/conventions/helpers.py, update NO_ENTITY_FOLDERS only:
- remove backend/devops/src/erp_devops/lifecycle/runnables and backend/devops/tests/lifecycle/runnables;
- add, each with its reason: backend/devops/src/erp_devops/service/bases ('The bases of the services are about no entity.'), backend/devops/tests/service/bases, backend/devops/src/erp_devops/storage/bases, backend/devops/tests/storage/bases, backend/devops/src/erp_devops/service/runnables and backend/devops/tests/service/runnables.
After this step, ServicePackageScanner(Path('.')).extra_folders() lists nothing under backend/devops. Moves keep the code (docs/technical/architecture/service-and-repository-layers.md). Do not touch the files of K03 or K02.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers PACKAGE:
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService
- erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.base_runnable.BaseRunnable, erp_devops.service.runnables.runnable.Runnable, erp_devops.service.runnables.async_runnable.AsyncRunnable
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
Every signature is unchanged. erp_devops holds only api/, service/, storage/ and utils/.

### <a id="k20"></a>K20: devops storage: one repository per entity, error families with their entity

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K19](#k19), [K02](#k02), [K11](#k11) | [K21](#k21), [K28](#k28) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/**`
- `backend/devops/src/erp_devops/service/**`
- `backend/devops/src/erp_devops/api/**`
- `backend/devops/tests/storage/**`
- `backend/devops/tests/service/**`
- `backend/devops/tests/api/**`
- `backend/devops/tests/support/**`
- `backend/devops/tests/conftest.py`

**Done when:** The K02 tests pass: `uv run --package devops pytest backend/devops/tests/storage -n 2`. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the not-yet-merged services' pinned tests and the OpenAPI schema names, and `uv run mypy backend/devops/src` passes. ServiceEntityScanner(Path('.')) reports no line containing 'erp_devops/storage' in twin_entity_folders(), entity_class_counts() and init_only_packages().

**Brief:**

Apply the storage rows of D581's 'In devops, applied by T1.46' (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md). The shape is that of docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
1. DevOpsAgentRepository merges DevopsAgentRunRepository (its CRUD, on runs_path) and DevopsAgentRightRepository (create_right, read_right and list_rights, on rights_path).
2. BudgetRepository merges RequestBudgetRepository (CRUD, budgets_path) and BudgetNoticeRepository (create_notice, read_notice and list_notices, notices_path).
3. CopyRepository absorbs CopyReadRepository (create_copy_read, read_copy_read and list_copy_reads, on audit_path).
4. Keep each behaviour; the refused operations stay refused. Helpers are private methods of the merged class, with no second public repository class. Each Notes lists the commands and the unsupported operations.
5. Move the error families as pinned: storage/exceptions/ gets github_errors.py and secret_errors.py; config/ goes to storage/configuration/exceptions/; intake_record/ goes to storage/request/exceptions/request_intake_record_errors.py. Every file's name starts with its folder's entity, the exceptions/__init__.py files re-export the families, and Devops becomes DevOps in every class name.
6. Remove storage/devops_agent_right, devops_agent_run, request_budget, budget_notice, copy_read, config, intake_record, github and secret.
7. Adapt the services and api/ that built or used the old repositories, and only that: the service merges come in the next tasks. The tests of the old repositories move into tests/storage/&lt;entity>/ beside the files of K02, which you do not edit. Each merged repository keeps a parametrised test_unsupported_operations.py.
After this step, ServiceEntityScanner reports nothing under erp_devops/storage.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers REPOSITORIES:
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository:
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Storage error families: erp_devops.storage.exceptions (github_errors.py, secret_errors.py), erp_devops.storage.configuration.exceptions, erp_devops.storage.request.exceptions, erp_devops.storage.devops_agent.exceptions, erp_devops.storage.budget.exceptions and erp_devops.storage.copy.exceptions. Class names are unchanged but for Devops -> DevOps.

Plan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.

### <a id="k21"></a>K21: devops services: DevOpsAgentService, BudgetService, CopyService, and assemblies dissolved

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K20](#k20), [K03](#k03) | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/**`
- `backend/devops/src/erp_devops/api/**`
- `backend/devops/tests/service/**`
- `backend/devops/tests/api/**`
- `backend/devops/tests/support/**`
- `tests/conventions/helpers.py`
- `backend/devops/tests/conftest.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/devops_agent backend/devops/tests/service/budget backend/devops/tests/service/copy backend/devops/tests/service/cost backend/devops/tests/service/quality -n 2` passes (the K03 files included), with each folder run on its own if memory is short. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the request/user_ticket pinned tests and the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and grep -rn 'erp_devops.storage' backend/devops/src/erp_devops/api prints nothing.

**Brief:**

Apply the service rows of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) for the agents, the budgets and the copies. Rule: 'No service outside the service layer ... A service builds its own repositories, and the other services it needs, from the configuration it is given ... api/ builds the services from the configuration and never a repository'. Shape: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
1. DevOpsAgentService in service/devops_agent/devops_agent.py merges DevopsAgentRunService and DevopsAgentRightsService. The rights become right(), rights() and change_right(), and the two error families go to service/devops_agent/exceptions/.
2. BudgetService merges RunAdmissionService, as admit(), and BudgetServices: it builds its BudgetRepository and its CostService from its configuration.
3. CostService(store) and QualityService(config, store) each build their DevOpsAgentRepository.
4. CopyService in service/copy/copy.py merges CopyReadService and CopyServices. It builds its repositories, masker and guard, and gives refresh_factory(). The copy-refresh job stays a runnable built by its factory.
5. Remove service/devops_agent_rights, devops_agent_run, run_admission, copy_read and assemblies.
6. Update api/: AppFactory builds the services from each configuration section and imports no storage module; api/dependencies.py gets get_devops_agent_service; adapt BudgetsRouter, CopiesRouter and CostsRouter, and CopyMcpServer takes copy_service.
7. Rename api/copy_mcp_servers/ to api/copy_mcp_server/ (D580 singular, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), with its tests. Keep the router files and URLs; K23 merges and renames the routers.
8. The old tests move into tests/service/&lt;entity>/ beside the K03 files, which you do not edit. Each merged service keeps a parametrised test_unsupported_operations.py, and the Notes list every command and unsupported operation.
9. In tests/conventions/helpers.py, remove the NO_ENTITY_FOLDERS entries of service/assemblies, src and tests.
Moves keep the code. Sync methods come before async ones in each banner section.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers these SERVICES:
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. It raises SEDevOpsAgentRightForbiddenError, from erp_devops.service.devops_agent.exceptions.
  - authorise, decide_read and decide_write unchanged
- erp_devops.service.budget.budget.BudgetService:
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None
  - async admit(self, request: int, kind: str) -> RunAdmission
- CostService.__init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None
- QualityService.__init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
And these API changes:
- get_devops_agent_service(request: Request) -> DevOpsAgentService
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)

Plan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.

### <a id="k22"></a>K22: devops services: RequestService with triage, UserTicketService with the draft, error families placed

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K21](#k21) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/**`
- `backend/devops/src/erp_devops/api/**`
- `backend/devops/tests/service/**`
- `backend/devops/tests/api/**`
- `backend/devops/tests/support/**`
- `backend/devops/tests/conftest.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service -n 2` passes (the K03 files included). `uv run --package devops pytest backend/devops/tests -n 2` passes but for the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and the four lists of ServiceEntityScanner(Path('.')) hold no 'backend/devops' line.

**Brief:**

Apply the remaining service rows of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, 'In devops, applied by T1.46'). Shape: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
1. RequestService merges TriageService. rank, check, flag_late, acknowledge and resolve keep their names as sync methods. TriageService.create becomes create_triage. The triage operations it refused are dropped. targets and clock join the constructor, and AppFactory passes the triage targets section.
2. RequestService takes the intake/, screenshot/ and triage/ error families into service/request/exceptions/, in files named request_intake_errors.py, request_screenshot_errors.py and request_triage_errors.py.
3. UserTicketService merges TicketDraftService: TicketDraftService.get(None) becomes draft(), and the router get_draft uses get_user_ticket_service. Remove get_ticket_draft_service.
4. ConfigurationService takes the devops_config/ family into service/configuration/exceptions/, renamed SEDevOpsConfig*.
5. The read/ family goes to service/exceptions/read_errors.py, re-exported by service/exceptions/__init__.py.
6. Remove service/triage, ticket_draft, intake, screenshot, read and devops_config, and any service folder that only re-exports another or holds only an __init__.py.
7. The old tests follow their sources, beside the K03 files, which you do not edit. Each merged service keeps its test_unsupported_operations.py.
After this step, ServiceEntityScanner reports nothing under backend/devops: no twin folders, exactly one class per entity folder, no init-only package and no service outside service/. Moves keep the code.

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers these SERVICES:
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]
  - def check(self, triage: Triage) -> Triage
  - def flag_late(self, triages: List[Triage]) -> List[Triage]
  - def acknowledge(self, triage: Triage) -> Triage
  - def resolve(self, triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - CRUD unchanged; errors in erp_devops.service.request.exceptions
- erp_devops.service.user_ticket.user_ticket.UserTicketService: async draft(self) -> TicketDraft
- erp_devops.service.configuration.exceptions: the SEDevOpsConfig* family
- erp_devops.service.exceptions: the read family, read_errors.py
- get_ticket_draft_service removed from erp_devops.api.dependencies

Plan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.

### <a id="k23"></a>K23: devops api: one router per entity, singular folders, OpenAPI paths unchanged, DevOps everywhere

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 10 | [K22](#k22) | [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/**`
- `backend/devops/tests/api/**`
- `backend/devops/src/erp_devops/**`
- `backend/devops/tests/**`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes, test_openapi.py included. `python3 -c "import json,subprocess; old=json.loads(subprocess.check_output(['git','show','HEAD:backend/devops/tests/api/openapi_before.json'])); new=json.load(open('backend/devops/tests/api/openapi_before.json')); print(sorted(old['paths'])==sorted(new['paths']) and all(sorted(old['paths'][p])==sorted(new['paths'][p]) for p in old['paths']))"` prints True. `grep -rnE '\bDevops[A-Z_]|\b[A-Za-z]+Devops' backend/devops backend/models --include=*.py` prints nothing, and `uv run mypy backend/devops/src backend/models/src` passes.

**Brief:**

Apply D581's api row (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): 'api/v1/devops_agents/devops_agent_router.py: One router — The routers of the agent runs and the agent rights. The URLs do not change'. Under the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), the folder is singular: api/v1/devops_agent/devops_agent_router.py.
1. Merge api/v1/devops_agent_runs/devops_agent_run_router.py and api/v1/devops_agent_rights/devops_agent_rights_router.py into it, on one router, every path, method, status, tag and parameter unchanged. Both use get_devops_agent_service.
2. Rename the plural api/v1 folders to the singular: budgets -> budget, copies -> copy, costs -> cost, requests -> request, user_features -> user_feature, user_tickets -> user_ticket. Keep the file names that already start with the new folder name, with tests/api/v1 mirrored and every import and router registration in AppFactory rewritten.
3. Finish 'DevOps, not Devops, in every Python name of devops' (D581): every class, function, attribute, enum and exception name of backend/devops (src and tests) and of the moved erp_models modules. File and folder names stay lowercase devops. The front ends keep their names.
4. Regenerate backend/devops/tests/api/openapi_before.json from app.openapi() with the script of .github/scripts/ that writes it, or as test_openapi.py documents. Its paths must be identical; only schema names change (D581, Consequences; TICKET.md criterion 5).

Interface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in &lt;folder>/exceptions/&lt;model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in &lt;folder>/enums.py.
- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.
- erp_models.configuration.&lt;f>.&lt;f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.
- erp_models.catalogs:
  - masking.masking_catalog.MaskingCatalog
  - masking.masking_rules.MaskingRules
  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog
  - security_term_catalog.security_term_catalog.SecurityTermCatalog
- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.
- erp_models.records:
  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)
  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)
  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest
  - company_profile.company_profile.CompanyProfile
  - company_snapshot.company_snapshot.CompanySnapshot
  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)
  - devops_agent_read.devops_agent_read.DevOpsAgentRead
  - devops_agent_right.devops_agent_right.DevOpsAgentRight
  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)
  - devops_agent_write.devops_agent_write.DevOpsAgentWrite
  - evaluation_case.evaluation_case.EvaluationCase
  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft
  - github_installation_token.github_installation_token.GithubInstallationToken
  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)
  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink
  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery
  - mask_region.mask_region.MaskRegion
  - masked_copy.masked_copy.MaskedCopy
  - masked_screenshot.masked_screenshot.MaskedScreenshot
  - reach.reach.Reach
  - request.request_status.RequestStatus (enums RequestKind, RequestState)
  - request_budget.request_budget.RequestBudget
  - run_cost.run_cost.RunCost
  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)
  - user_feature.user_feature.UserFeature
  - user_ticket.user_ticket.UserTicket
  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)
- erp_models.schema.requests:
  - audit_query.audit_query.AuditQuery
  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)
  - issue_filter.issue_filter.IssueFilter
  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)
  - refresh.refresh.RefreshRequest
  - request_filter.request_filter.RequestFilter
  - right_change.right_change.RightChange (enums AgentPermission, RightAction)
  - triage_creation.triage_creation.TriageCreation
- erp_models.schema.responses:
  - audit_page.audit_page.AuditPage
  - budget_status.budget_status.BudgetStatus (enum BudgetState)
  - copy_summary.copy_summary.CopySummary (enum CopyState)
  - intake_receipt.intake_receipt.IntakeReceipt
  - kind_cost.kind_cost.KindCost
  - kind_quality.kind_quality.KindQuality
  - kpi_figure.kpi_figure.KpiFigure
  - quality_report.quality_report.QualityReport (enum KpiName)
  - request_costs.request_costs.RequestCosts
  - request_costs_page.request_costs_page.RequestCostsPage
  - request_item.request_item.RequestItem
  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)
  - service_health.service_health.ServiceHealth (enum ServiceHealthState)
  - ticket_draft.ticket_draft.TicketDraft
  - triage_summary.triage_summary.TriageSummary
  - user_feature_item.user_feature_item.UserFeatureItem
  - user_ticket_detail.user_ticket_detail.UserTicketDetail
  - user_ticket_item.user_ticket_item.UserTicketItem
- The tests of each model go in backend/models/tests/&lt;same kind path>/test_&lt;model>.py.

PACKAGE: erp_devops holds only api/, service/, storage/ and utils/.
- erp_devops.utils.entities.entity_operations.EntityOperations
- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService
- erp_devops.storage.bases.base.BaseRepository
- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}
- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged
- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged
- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged

REPOSITORIES (storage/&lt;entity>/&lt;entity>.py, each on the base its predecessor had):
- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:
  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None
  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError
  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight
  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async list_rights(self, query: str) -> List[DevOpsAgentRight]
- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:
  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None
  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused
  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice
  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]
  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]
- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):
  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None
  - CRUD of MaskedCopy unchanged
  - async create_copy_read(self, payload: CopyRead) -> CopyRead
  - async read_copy_read(self, key: str) -> Optional[CopyRead]
  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]
- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.
- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.

SERVICES (service/&lt;entity>/&lt;entity>.py):
- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):
  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.
  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused
  - async rights(self, repository: str) -> List[DevOpsAgentRight]
  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]
  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.
  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.
- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / "budgets.jsonl", Path(store.runs_path).parent / "budget_notices.jsonl"), and the default cost service is CostService(store).
  - set_budget, notices, status and evaluate unchanged
  - async admit(self, request: int, kind: str) -> RunAdmission
  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)
- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.
- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):
  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).
  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory
  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]
  - async copy_of(self, run_id: str) -> MaskedCopy
  - create, update, delete and list raise SEOperationNotSupportedError
  - Errors in erp_devops.service.copy.exceptions, unchanged names
- erp_devops.service.request.request.RequestService:
  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
  - CRUD unchanged
  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage
  - async create_triage(self, payload: TriageCreation) -> Triage
  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged
- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft
- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.
- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.
- Unchanged: AuditService, HealthService, LogService, UserFeatureService.
- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.

API:
- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.
- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.
- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.

This step delivers API:
- erp_devops.api.v1.devops_agent.devops_agent_router: the module-level router and the endpoints record_run, list_runs, authorise_read, get_run, change_right and list_rights, each with Depends(get_devops_agent_service). Every URL is unchanged.
- erp_devops.api.v1.budget.budgets_router.BudgetsRouter
- erp_devops.api.v1.copy.copy_router.CopiesRouter
- erp_devops.api.v1.cost.costs_router.CostsRouter
- erp_devops.api.v1.request.requests
- erp_devops.api.v1.user_feature.user_features
- erp_devops.api.v1.user_ticket.user_tickets
- erp_devops.api.v1.quality.quality_router.QualityRouter
- erp_devops.api.v1.audit.audit_router, unchanged

### <a id="k24"></a>K24: AGENT.md: utils row, no devops exception, singular entity folders, the new tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K23](#k23), [K12](#k12), [K11](#k11), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`

**Done when:** `grep -n 'Only the closed devops service' AGENT.md` and `grep -n 'made singular' AGENT.md` print nothing, `grep -n 'utils/' AGENT.md` shows the Layout row, and `uv run pytest tests/layout/test_repository_paths.py -n 2` reports no stale path in AGENT.md.

**Brief:**

Update AGENT.md as D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) and the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) state. Keep the file's voice: plain British English, no em dash.
- Layout: add a row `src/<service_pkg>/utils/` = 'The code several layers share, every file in a folder named after one entity or one purpose (utils/entities/)'. Remove the models/ row of the devops exception. The prose says a service package holds only api, service, storage and utils, and each layer may import utils, which imports only utils and erp_models.
- 'One service and one repository per entity' gains:
  - 'every operation on one entity in one class and one file', with the merged class's shape: the main record keeps the CRUD methods, and the other records and operations are named public methods;
  - 'no service outside the service layer': a service builds its own repositories and the services it needs from its configuration, as optional constructor arguments, and api/ builds the services and never a repository.
- Models library: remove 'Only the closed devops service ... keeps its own models/ package' and the matching bullet. Every service's models, the closed devops one included, are in erp_models.
- Mono-repo: remove the same exception wherever it appears.
- File shape: 'A folder's entity is its name made singular, so request_budgets/ holds the request_budget files' becomes 'A folder's entity is its name, so request_budget/ holds the request_budget files', and entity folders are named in the singular.
- Rules a test enforces: name the new tests, tests/conventions/service_packages/ and tests/conventions/service_entities/, and the plural rule of tests/conventions/entity_folders/, linking docs/technical/architecture/conventions.md.
State nothing D581, D580 or the code do not state (TKT-8).

### <a id="k25"></a>K25: README and graph of backend/devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K23](#k23) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Rewrite backend/devops/README.md for the new package (TKT-29, the readme skill in .claude/skills/readme/, AGENT.md READMEs):
- erp_devops holds only api/, service/, storage/ and utils/, and its models are in erp_models, which devops now depends on (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, revising D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md);
- one service, repository and router per entity: DevOpsAgentService, BudgetService (with admit), CopyService, RequestService (with triage), UserTicketService (with the draft) and their repositories;
- the bases are split between service/bases, storage/bases and utils/entities (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md);
- the runnables are in service/runnables, service/factories and service/jobs;
- the AGPL boundary now allows erp_models only.
Update How it works with its Mermaid diagram, Structure with its tree, and every link to a moved file. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not touch backend/README.md, a container README redrawn at integration.

### <a id="k26"></a>K26: Design pages: conventions, service and repository layers, repository layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K23](#k23), [K12](#k12), [K11](#k11), [K09](#k09), [K14](#k14) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/**`
- `docs/functional/**`
- `packs/countries/README.md`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py -n 2` reports no path under docs/technical/ or docs/functional/, and the three pages name service_packages/, service_entities/ and utils/.

**Brief:**

Bring the design pages in line with D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md), the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and D388 as revised (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).
- conventions.md: add the two new tests (service_packages/, service_entities/), each with what it refuses and its link, and the plural rule of entity_folders/.
- service-and-repository-layers.md:
  - the closed devops service keeps its copies of the two bases, BaseService in service/bases/, BaseRepository in storage/bases/ and EntityOperations in utils/entities/;
  - NoPayload and SEOperationNotSupportedError now come from erp_models, and devops keeps its own 405 handler;
  - every operation on one entity sits in one class and one file, with the merged shape (main record CRUD, other records as named methods);
  - a service builds its repositories when none is given, the conservative reading of D581 over 'never builds one itself';
  - add the new tests to 'What the tests refuse'.
- repository-layout.md: a service package holds api, service, storage and utils, erp_models holds every service's models by kind, records and schema/requests|responses included, and entity folders are singular.
- Run tests/layout/test_repository_paths.py and fix every stale path it reports in docs/technical/ and docs/functional/. Paths it reports in READMEs and AGENT.md belong to other tasks: list them in your hand-off.
The specifications in docs/specs/ are read-only.

Plan change of 2026-12-04 (approved by the person): this task owns packs/countries/README.md, whose links to erp_models/catalogs/countries/country_pack.py and erp_country_rules/storage/country_packs/country_pack.py follow this ticket's singular folders (catalogs/country/, storage/country_pack/).

### <a id="k27"></a>K27: Conventions: no closed-service exception, utils a layer, every new test green on the repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 11 | [K23](#k23), [K14](#k14), [K05](#k05), [K12](#k12), [K11](#k11), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/convention_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`
- `tests/conventions/loggers/test_logger_argument_d578_bases.py`
- `tests/conventions/shared_names/test_shared_name_scanner.py`
- `tests/conventions/entity_folders/entity_folder_scanner.py`
- `tests/conventions/entities/wiring/entity_wiring_scanner.py`

**Done when:** `uv run pytest tests/conventions -n 2` passes in full: test_service_packages.py, test_service_entities.py, test_entity_folders.py, test_models_library.py, test_utils_layer.py and test_transition_removed.py included. `uv run pytest tests/layout/test_repository_paths.py -n 2` reports no stale path in Python files, and `uv run ruff check tests/conventions` prints no error.

**Brief:**

Close the conventions of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences): no models/ in any service (revising D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, and D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and utils/ shared by the layers. Rules page: docs/technical/architecture/conventions.md.
1. In tests/conventions/helpers.py:
   - remove CLOSED_SERVICES and closed_service();
   - rename OPEN_SERVICE_LAYERS to SERVICE_LAYERS;
   - give ALLOWED_IMPORTS the utils entries of the interface;
   - check that ENTITY_NAMED_FILES and NO_ENTITY_FOLDERS name only existing paths, and add any devops no-entity folder still missing with its reason (service/masker, health_data_guard, evaluation_set_builder, kpi_calculator, factories, jobs, bases, runnables, api/exception_handlers, src and tests).
2. In convention_scanner.py:
   - services_missing_layers() wants SERVICE_LAYERS of every service;
   - models_outside_the_library() and models_packages_outside_the_library() exempt only backend/models/src;
   - layer_imports() judges utils;
   - fix the docstrings that cite the closed exception.
3. Update the other convention tests that still name a removed devops path (erp_devops/entities, lifecycle, models) in their fixtures, keeping what they test.
4. Run the whole of tests/conventions, and fix any remaining finding by its owner's rule. A product-code finding outside tests/conventions goes back as blocked_by to the task that owns that code. Do not touch the tests of K05, K07, K06 or K04.

Interface (the tests and the code meet on it): tests/conventions/helpers.py:
- CLOSED_SERVICES and closed_service() are removed.
- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage").
- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {"api": frozenset({"api", "service", "models", "utils"}), "service": frozenset({"service", "storage", "models", "utils"}), "storage": frozenset({"storage", "models", "utils"}), "models": frozenset({"models"}), "utils": frozenset({"utils", "models"})}.
- ENTITY_NAMED_FILES = {"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.
tests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):
- services_missing_layers() -> List[str] reports '&lt;package> has no &lt;layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.
- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.
- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.
- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.

Plan change of 2026-12-04 (approved by the person): this task owns tests/conventions/entities/wiring/entity_wiring_scanner.py. Its _is_entity counts the bases BaseService and BaseRepository as entities, so constructors_without_logger asks them for a constructor that the BASE_NAMES rule then refuses: _is_entity returns False for a class named in BASE_NAMES.

### <a id="k28"></a>K28: Restore the budget and copy merges the fixers undid

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K20](#k20), [K02](#k02) | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/budget/**`
- `backend/devops/src/erp_devops/storage/budget_notice/**`
- `backend/devops/src/erp_devops/storage/copy/**`
- `backend/devops/src/erp_devops/storage/copy_read/**`
- `backend/devops/src/erp_devops/service/**`
- `backend/devops/src/erp_devops/api/**`
- `backend/devops/tests/storage/budget/**`
- `backend/devops/tests/storage/budget_notice/**`
- `backend/devops/tests/storage/copy/**`
- `backend/devops/tests/storage/copy_read/**`
- `backend/devops/tests/service/**`
- `backend/devops/tests/api/**`
- `backend/devops/tests/conftest.py`

**Done when:** uv run --package devops pytest backend/devops/tests -n 2 passes, test_budget_notices.py and test_copy_reads.py among them; uv run pytest tests/conventions/service_entities -n 2 passes (no twin entity folder); grep -rn 'storage.budget_notice\|storage.copy_read' backend/devops prints nothing.

**Brief:**

Plan change of 2026-12-04 (approved by the person, L-69): restore the merges K20 delivered as this plan pins them, which two later fixers undid. One fixer brought storage/budget_notice/ and storage/copy_read/ back, and another deleted the tests K02 wrote first, so tests/conventions/service_entities/ fails on twin_entity_folders (budget/ with budget_notice/, copy/ with copy_read/). 1. BudgetRepository (backend/devops/src/erp_devops/storage/budget/budget.py) carries the notices as named public methods create_notice, read_notice and list_notices, and CopyRepository (storage/copy/copy.py) carries the copy reads as create_copy_read, read_copy_read and list_copy_reads, with the signatures of K20's interface in this plan; the operations the old repositories refused are dropped. K20's hand-off, /home/guillaume/Documents/Projects/Others/simple-erp/.git/erp/T1.46/applied/021-K20.patch, shows the merge as it was delivered: read it, and redo what still holds. 2. Delete the folders storage/budget_notice/ and storage/copy_read/; their exceptions go to storage/budget/exceptions/ and storage/copy/exceptions/, class names unchanged, re-exported by each package's __init__.py. Delete the test folders tests/storage/budget_notice/ and tests/storage/copy_read/. 3. Bring back K02's tests backend/devops/tests/storage/budget/budget/test_budget_notices.py and backend/devops/tests/storage/copy/copy/test_copy_reads.py exactly as K02 wrote them: git apply --include on those two paths of /home/guillaume/Documents/Projects/Others/simple-erp/.git/erp/T1.46/applied/002-K02.patch. Never change their assertions: make the code pass them. 4. Point every importer under service/, api/ and the tests at the merged repositories, so that no import of erp_devops.storage.budget_notice or erp_devops.storage.copy_read is left (grep shows none). No other folder of storage/ changes.

### <a id="k29"></a>K29: The repository rule of the convention scanner follows D581

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 13 | [K28](#k28) | [K30](#k30) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`
- `docs/technical/architecture/service-and-repository-layers.md`

**Done when:** uv run pytest tests/conventions/entities -n 2 passes, tests/conventions/entities/test_entity_layers.py included, with BudgetRepository and CopyRepository unchanged; the new fixtures fail without the scanner change; ruff check and ruff format --check pass on the two Python files.

**Brief:**

Plan change of 2026-12-04 (approved by the person, L-71). Verifier round 1 failed tests/conventions/entities/test_entity_layers.py on the rule repositories_with_other_public_methods: EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py, written in T1.39) allows a repository only the five CRUD methods of REPOSITORY_METHODS, so it rejects BudgetRepository.create_notice, read_notice and list_notices and CopyRepository.create_copy_read, read_copy_read and list_copy_reads, which K20 and K28 deliver as this plan pins them. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) says the main record of an entity keeps the CRUD methods of BaseService and BaseRepository and its other records become named public methods of the same class. 1. Change the rule so that a repository's public method passes when it is one of the five, or one of the five on another record of the entity: an async method named &lt;operation>_&lt;record>, its operation one of create, read, update, delete and list, its record snake_case (create_notice, list_notices, read_copy_read). Any other public method (find_by_name, a sync create_notice) still fails, with the message naming both forms. Keep the rule's name and the four RULES of TestEntityLayers, and update the scanner's docstrings and its REPOSITORY_METHODS attribute description, adding a ClassVar for the record pattern. 2. In tests/conventions/entities/test_entity_layer_scanner.py, keep the failing fixture find_by_name, and add the passing fixtures async create_notice, read_notice and list_notices, and a failing fixture of a sync create_notice. 3. In docs/technical/architecture/service-and-repository-layers.md, under 'Every service and repository, as AGENT.md states it', write that a repository's other records are named async methods &lt;operation>_&lt;record>, and that the scanner checks it. Never change backend/ code: the merges of K20 and K28 are the plan's interface.

### <a id="k30"></a>K30: The convention scanners spell DevOps as one word

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 14 | [K29](#k29) | none |

**Files** (only this task may change them in its wave):

- `tests/conventions/exceptions/exception_scanner.py`
- `tests/conventions/exceptions/test_exception_scanner.py`
- `tests/conventions/shapes/shape_scanner.py`
- `tests/conventions/shapes/test_shape_scanner.py`
- `tests/conventions/entities/entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`

**Done when:** uv run pytest tests/conventions -n 2 passes, test_shape_conventions.py and test_entity_layers.py included, against the integrated backend/ with the DevOps spelling; the new fixtures fail without the scanner change; the special spelling is defined once; ruff check and ruff format --check pass on the six files.

**Brief:**

Plan change of 2026-12-04 (approved by the person, L-71). Review round 1 asked for the DevOps spelling of TICKET.md criterion 4 (no Python name holds Devops: DevOpsAgentService, DevOpsAgentRepository, SEDevOps*) and for the agent rights inside DevOpsAgentRepository (D581). The fixer did both, but two convention scanners no task owned contradict the spelling: (1) ExceptionScanner.WORD_BOUNDARY (tests/conventions/exceptions/exception_scanner.py, line 31), which ShapeScanner reuses (tests/conventions/shapes/shape_scanner.py, line 125), cuts DevOps into dev_ops, so test_shape_conventions.py::test_every_exception_is_in_the_file_of_its_model_or_family wants SEDevOpsAgentRun... in dev_ops_agent_run_*.py instead of devops_agent_run_*.py (49 exceptions reported misplaced); (2) EntityLayerScanner._pascal (tests/conventions/entities/entity_layer_scanner.py, line 104) capitalises each word, so the folder devops_agent expects DevopsAgentService and DevopsAgentRepository. Add ONE ClassVar of words with a special spelling, {'devops': 'DevOps'}, defined once in ExceptionScanner and reused by ShapeScanner and EntityLayerScanner (no second copy): a class name is cut to a file stem with that word kept whole (DevOps -> devops), and a snake-case folder name is turned into PascalCase with it (devops_agent -> DevOpsAgent). Add to each scanner's test a fixture that fails without the change (an SEDevOpsAgentRun... exception in devops_agent_run_*.py, a DevOpsAgentService in service/devops_agent/devops_agent.py) and one that still fails on the old spelling where the rule wants it. Keep RECORD_METHOD and everything K29 delivered. Never change backend/ or any other test: the code under backend/ is right and the scanners follow it.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: the AGPL boundary lets devops import erp_models only",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/boundary/test_agpl_boundary_scanner.py"
    ],
    "brief": "D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models: 'The AGPL boundary test of backend/devops/tests/boundary/ lets devops import erp_models and still refuses every other AGPL package and every copied source. devops's pyproject.toml depends on erp-models.'\n\nUpdate backend/devops/tests/boundary/test_agpl_boundary_scanner.py. Read it and agpl_boundary_scanner.py first. Fixture trees put an AGPL root holding backend/models/src/erp_models/__init__.py with backend/models/pyproject.toml (name 'erp-models'), and another AGPL package (e.g. erp_outbox / 'erp-outbox'). Cases:\n- a closed file importing erp_models (import and from-import) is not reported;\n- a closed pyproject.toml depending on 'erp-models', 'erp_models' or 'Erp.Models' (canonical names), and naming it under [tool.uv.sources], is not reported;\n- importing erp_outbox and depending on erp-outbox are still reported, with the exact texts;\n- a whole-file copy and a 20-line copy of an erp_models file are still reported;\n- ALLOWED_PACKAGES == frozenset({'erp_devops', 'erp_models'}) and ALLOWED_PROJECTS == frozenset({'erp-models'}).\nKeep the class TestAgplBoundaryScanner. No mocks.\n\nInterface (the tests and the code meet on it): backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.\n- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({\"erp_devops\", \"erp_models\"})\n- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({\"erp-models\"}). A dependency name is compared after canonical().\n- offenders() -> List[str] no longer reports '<file>: imports the AGPL package erp_models.' nor '<file>: depends on the AGPL project erp-models (<agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.\nbackend/devops/pyproject.toml depends on \"erp-models\", with [tool.uv.sources] erp-models = { workspace = true }.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/boundary/test_agpl_boundary_scanner.py` loads. The new cases fail until the scanner changes.",
    "interface": "backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.\n- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({\"erp_devops\", \"erp_models\"})\n- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({\"erp-models\"}). A dependency name is compared after canonical().\n- offenders() -> List[str] no longer reports '<file>: imports the AGPL package erp_models.' nor '<file>: depends on the AGPL project erp-models (<agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.\nbackend/devops/pyproject.toml depends on \"erp-models\", with [tool.uv.sources] erp-models = { workspace = true }.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the merged devops repositories",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/devops_agent/devops_agent/test_devops_agent_repository_rights.py",
      "backend/devops/tests/storage/budget/budget/test_budget_notices.py",
      "backend/devops/tests/storage/copy/copy/test_copy_reads.py"
    ],
    "brief": "D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, the storage rows of 'In devops, applied by T1.46') merges the repositories of one entity:\n- DevopsAgentRunRepository and DevopsAgentRightRepository become DevOpsAgentRepository;\n- RequestBudgetRepository and BudgetNoticeRepository become BudgetRepository;\n- CopyRepository absorbs CopyReadRepository.\nThe main record keeps the CRUD methods, and the other records become named public methods. See docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nWrite the tests of the named methods only, porting the behaviour of the existing tests of DevopsAgentRightRepository, BudgetNoticeRepository and CopyReadRepository under backend/devops/tests/storage/. Read them for the fixtures and the records. Import the models from their erp_models paths in the interface. Use real files under tmp_path, with one Test<Subject> class per file:\n- test_devops_agent_repository_rights.py:\n  - create_right appends to rights_path;\n  - read_right gives the right in force for (repository, permission), the last one winning;\n  - list_rights(repository) lists the rights in force;\n  - runs on runs_path are untouched by rights.\n- test_budget_notices.py:\n  - create_notice stores once per request, kind and threshold, as before;\n  - read_notice and list_notices((offset, limit)) answer as BudgetNoticeRepository did;\n  - budgets on budgets_path stay apart.\n- test_copy_reads.py:\n  - create_copy_read appends to audit_path;\n  - read_copy_read and list_copy_reads(run or None) answer as CopyReadRepository did.\nNo mocks.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThe repositories are pinned there:\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository:\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Models used:\n  - erp_models.records.devops_agent_run.devops_agent_run.DevOpsAgentRun\n  - erp_models.records.devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - erp_models.schema.requests.right_change.enums.AgentPermission\n  - erp_models.records.request_budget.request_budget.RequestBudget\n  - erp_models.records.budget_notice.budget_notice.BudgetNotice, with BudgetNoticeKind in erp_models.records.budget_notice.enums\n  - erp_models.records.masked_copy.masked_copy.MaskedCopy\n  - erp_models.records.copy_read.copy_read.CopyRead, with CopyTool and ReadOutcome in erp_models.records.copy_read.enums\n  - erp_models.base.no_payload.NoPayload\n  - SEOperationNotSupportedError from erp_models.exceptions.errors",
    "done_when": "`uv run --package devops pytest --collect-only -q <the three files>` loads, the only expected errors being imports of the modules of the interface not written yet.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThe repositories are pinned there:\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository:\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Models used:\n  - erp_models.records.devops_agent_run.devops_agent_run.DevOpsAgentRun\n  - erp_models.records.devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - erp_models.schema.requests.right_change.enums.AgentPermission\n  - erp_models.records.request_budget.request_budget.RequestBudget\n  - erp_models.records.budget_notice.budget_notice.BudgetNotice, with BudgetNoticeKind in erp_models.records.budget_notice.enums\n  - erp_models.records.masked_copy.masked_copy.MaskedCopy\n  - erp_models.records.copy_read.copy_read.CopyRead, with CopyTool and ReadOutcome in erp_models.records.copy_read.enums\n  - erp_models.base.no_payload.NoPayload\n  - SEOperationNotSupportedError from erp_models.exceptions.errors",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the merged devops services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/devops_agent/devops_agent/test_devops_agent_rights.py",
      "backend/devops/tests/service/budget/budget/test_budget_admission.py",
      "backend/devops/tests/service/copy/copy/test_copy_construction.py",
      "backend/devops/tests/service/cost/cost/test_cost_construction.py",
      "backend/devops/tests/service/quality/quality/test_quality_construction.py",
      "backend/devops/tests/service/request/request/triage/test_request_triage.py",
      "backend/devops/tests/service/user_ticket/user_ticket/test_user_ticket_draft.py"
    ],
    "brief": "D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, the table 'In devops, applied by T1.46') merges every operation on one entity into one class and one file per layer. It also rules that no service lives outside the service layer: a service builds its own repositories and the services it needs from its configuration, and takes them as optional constructor arguments. See docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nWrite the tests of the new behaviour only. The implementers move the existing tests with their source. Read the existing tests of DevopsAgentRightsService, DevopsAgentRunService, RunAdmissionService, CopyReadService, CopyServices/BudgetServices (service/assemblies), TriageService and TicketDraftService under backend/devops/tests/ for the fixtures and the behaviour to port: configurations written under tmp_path, StoreConfig paths. Import every model from its erp_models path in the interface. One Test<Subject> class per file:\n- test_devops_agent_rights.py:\n  - DevOpsAgentService(store) builds its repositories on the store's files;\n  - change_right(RightChange) grants, then rights(repository) lists it, and right((repository, permission)) reads it;\n  - granting MERGE/DEPLOY/SET_READY/REMOVE_APPROVAL_LABEL raises SEDevOpsAgentRightForbiddenError and audits RIGHT_REFUSED;\n  - a revoke is saved.\n- test_budget_admission.py:\n  - BudgetService(config, store) builds its BudgetRepository beside the runs file and its CostService;\n  - admit(request, kind) answers a RunAdmission as RunAdmissionService.admit did.\n- test_copy_construction.py:\n  - CopyService(config) builds its repositories, masker and guard;\n  - refresh_factory(run_id, company_id) returns a CopyRefreshJobFactory;\n  - get() refuses a run without a copy, as CopyReadService did;\n  - create/update/delete/list raise SEOperationNotSupportedError.\n- test_cost_construction.py and test_quality_construction.py: CostService(store) and QualityService(config, store) build their DevOpsAgentRepository on the store's files.\n- test_request_triage.py: RequestService(intake=..., github=..., targets=...) does rank, check, flag_late, acknowledge and resolve as TriageService did, and create_triage(TriageCreation) answers a Triage.\n- test_user_ticket_draft.py: UserTicketService.draft() answers the TicketDraft TicketDraftService.get(None) did.\nNo mocks. Use real files under tmp_path. Async tests need no marker.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.",
    "done_when": "`uv run --package devops pytest --collect-only -q <the seven files>` loads, the only expected errors being imports of the modules of the interface not written yet.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: an entity folder is named in the singular, its entity is its name",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entity_folders/test_entity_folder_scanner.py",
      "tests/conventions/entity_folders/test_entity_folders.py"
    ],
    "brief": "D580, as revised on 3 December 2026 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by'), names an entity folder in the singular, after the entity's own name. Its test of tests/conventions/ fails on a folder named in the plural of the entity its files start with. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) changes AGENT.md to 'A folder's entity is its name, so request_budget/ holds the request_budget files'. See docs/technical/architecture/conventions.md.\n\nUpdate the two existing test files of tests/conventions/entity_folders/:\n1. test_entity_folder_scanner.py:\n   - BREACHES now expects the folder's own name as the entity: (.../service/budgets/run_admission.py, 'budgets'), (models/request_budgets/budget_notice.py, 'request_budgets'), ids/company_ids/order_id.py -> 'company_ids', and so on.\n   - CLEAN cases still pass. Change the clean fixtures that relied on the singular rule (service/customers/customer.py, service/copies/copy_read.py, models/request_budgets/request_budget.py ...) to singular folders (service/customer/customer.py, service/copy/copy_read.py, models/request_budget/request_budget.py).\n   - Add a test class section for plural_entity_folders():\n     - service/customers/customer.py, storage/copies/copy.py, erp_models ids/company_ids/company_id.py, schema/requests/paid_calls/paid_call_body.py, tests/service/customers/test_customer.py, api/v1/orders/order_router.py and a plugin and sdk case are each reported once as '<folder>: plural of <singular>';\n     - these are not reported: health_status/health_status.py, masking_rules/masking_rules.py, json_lines/json_lines.py, rights/rights_router.py, a folder listed in NO_ENTITY_FOLDERS (monkeypatched), files directly in a layer, and a folder holding only exempt files.\n2. test_entity_folders.py: assert, on the repository, that plural_entity_folders() is [] beside the existing assertions.\n\nTests only. No mocks but monkeypatch, and no docstrings.\n\nInterface (the tests and the code meet on it): tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.\n- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '<file path>: not of <folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.\n- NEW def plural_entity_folders(self) -> List[str]: reports '<folder path>: plural of <singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v<n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.\nRepository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/entity_folders/test_entity_folders.py` loads. plural_entity_folders is expected to fail when the tests run, until the implementer adds it.",
    "interface": "tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.\n- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '<file path>: not of <folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.\n- NEW def plural_entity_folders(self) -> List[str]: reports '<folder path>: plural of <singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v<n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.\nRepository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: no service keeps models/, utils is a layer, the transition lists follow",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/layouts/test_models_library.py",
      "tests/conventions/layouts/test_transition_removed.py",
      "tests/conventions/layouts/test_utils_layer.py"
    ],
    "brief": "D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) removes the closed-service exception of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models. Under it, no service holds a models/ package, every Pydantic model of every service is in erp_models, and a service package holds api, service, storage and utils, utils being shared by several layers. See docs/technical/architecture/conventions.md and docs/technical/architecture/repository-layout.md.\n\nUpdate and add the tests of tests/conventions/layouts/:\n1. test_models_library.py:\n   - a model in backend/devops/src/erp_devops/models/quote.py is now reported by models_outside_the_library(). Only the models library passes, so drop the 'closed-service' id of the not-reported case.\n   - a models/ folder under the closed service is reported by models_packages_outside_the_library().\n   - a closed service with api, service and storage and no models passes services_missing_layers(), and a closed service missing storage is reported like an open one.\n2. test_transition_removed.py:\n   - add 'CLOSED_SERVICES', 'closed_service' and 'OPEN_SERVICE_LAYERS' to REMOVED;\n   - ENTITY_FILES becomes the four files of the interface, BugOrFeatureRequest now in erp_models records;\n   - assert SERVICE_LAYERS == ('api', 'service', 'storage').\n3. New test_utils_layer.py, with one TestUtilsLayer class, on fixture trees like test_models_library.py, through ConventionScanner.layer_imports():\n   - api, service and storage importing <pkg>.utils.entities... is not reported;\n   - utils importing <pkg>.service... or <pkg>.storage... is reported, and utils importing erp_models is not;\n   - ALLOWED_IMPORTS['utils'] == frozenset({'utils', 'models'}).\n   Read convention_scanner.py layer_imports() for the exact report text, and keep it.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py:\n- CLOSED_SERVICES and closed_service() are removed.\n- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\").\n- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {\"api\": frozenset({\"api\", \"service\", \"models\", \"utils\"}), \"service\": frozenset({\"service\", \"storage\", \"models\", \"utils\"}), \"storage\": frozenset({\"storage\", \"models\", \"utils\"}), \"models\": frozenset({\"models\"}), \"utils\": frozenset({\"utils\", \"models\"})}.\n- ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\ntests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):\n- services_missing_layers() -> List[str] reports '<package> has no <layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.\n- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.\n- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.\n- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_models_library.py tests/conventions/layouts/test_transition_removed.py tests/conventions/layouts/test_utils_layer.py` loads. An import error of SERVICE_LAYERS is expected, since it is not written yet.",
    "interface": "tests/conventions/helpers.py:\n- CLOSED_SERVICES and closed_service() are removed.\n- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\").\n- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {\"api\": frozenset({\"api\", \"service\", \"models\", \"utils\"}), \"service\": frozenset({\"service\", \"storage\", \"models\", \"utils\"}), \"storage\": frozenset({\"storage\", \"models\", \"utils\"}), \"models\": frozenset({\"models\"}), \"utils\": frozenset({\"utils\", \"models\"})}.\n- ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\ntests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):\n- services_missing_layers() -> List[str] reports '<package> has no <layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.\n- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.\n- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.\n- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: one entity, one folder, one service or repository, no service outside service/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/service_entities/test_service_entity_scanner.py",
      "tests/conventions/service_entities/test_service_entities.py"
    ],
    "brief": "Write the tests of the second new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A second test of tests/conventions/ ...'). It runs on the same services, found by their Dockerfile, and fails when, under service/ or storage/:\n- two folders name the same entity once made singular (cost/ and costs/);\n- two folders share an entity prefix of two words or more, or one is another's name and a suffix (devops_agent_rights/ and devops_agent_run/, copy/ and copy_read/);\n- an entity folder holds no <Entity>Service (or <Entity>Repository), or more than one;\n- a package holds only an __init__.py.\nIt also fails on a class outside service/ whose name ends in Service or Services, or that subclasses a base of the services. Rules: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nCreate the new sub-folder tests/conventions/service_entities/. Follow tests/conventions/entity_folders/test_entity_folder_scanner.py: write fixture trees under tmp_path, with backend/sales/Dockerfile and pyproject.toml and a package backend/sales/src/erp_sales/__init__.py. Use monkeypatch.setattr(service_entity_scanner, 'NO_ENTITY_FOLDERS', {...}) for the no-entity case (import the module as the entity-folder test does).\n\n1. test_service_entity_scanner.py, with one TestServiceEntityScanner class. Cover:\n   - every breach above, and its clean twin;\n   - user_feature/ beside user_ticket/ passes (one shared word only);\n   - exceptions/ and listed no-entity folders are skipped (factories/ with no service passes once listed);\n   - classes under an entity's exceptions/ are not counted;\n   - storage/ is judged on Repository and service/ on Service;\n   - a class XServices in api/, a class in storage/ subclassing BaseService and a class in utils/ subclassing AuditingService are each reported as '<path>:<line> <Name>';\n   - a HealthService in service/health/health.py is not reported;\n   - folders of backend/shared and backend/models are not judged;\n   - every list is sorted.\n2. test_service_entities.py, with one TestServiceEntities class, asserts the four lists are empty on the repository root. It passes only once the devops merges are done.\n\nInterface (the tests and the code meet on it): Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).\n- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {\"service\": \"Service\", \"storage\": \"Repository\"}\n- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"__pycache__\"})\n- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = (\"Service\", \"Services\")\n- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({\"BaseService\", \"AuditingService\"})\n- PREFIX_WORDS: ClassVar[int] = 2\n- def __init__(self, root: Path) -> None   (stores self.root)\nA service package is each folder of backend/<service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of <package>/service/ and <package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.\n- def twin_entity_folders(self) -> List[str]: reports '<layer path>: <a>/ and <b>/' (a < b by name) for each pair of entity folders of one layer folder where:\n  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;\n  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;\n  (3) or one name is the other's name followed by '_' and more.\n  Sorted.\n- def entity_class_counts(self) -> List[str]: reports '<folder path>: <n> <Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.\n- def init_only_packages(self) -> List[str]: reports '<folder path>' for each folder at any depth under <package>/service/ or <package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.\n- def services_outside_service_layer(self) -> List[str]: reports '<file path>:<line> <ClassName>' for each class defined in a .py file of a service package outside <package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.\nAll paths are posix and relative to root. No method raises.\nRepository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/service_entities/test_service_entity_scanner.py tests/conventions/service_entities/test_service_entities.py` loads, the only expected error being the import of service_entity_scanner, which is not written yet.",
    "interface": "Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).\n- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {\"service\": \"Service\", \"storage\": \"Repository\"}\n- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"__pycache__\"})\n- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = (\"Service\", \"Services\")\n- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({\"BaseService\", \"AuditingService\"})\n- PREFIX_WORDS: ClassVar[int] = 2\n- def __init__(self, root: Path) -> None   (stores self.root)\nA service package is each folder of backend/<service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of <package>/service/ and <package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.\n- def twin_entity_folders(self) -> List[str]: reports '<layer path>: <a>/ and <b>/' (a < b by name) for each pair of entity folders of one layer folder where:\n  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;\n  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;\n  (3) or one name is the other's name followed by '_' and more.\n  Sorted.\n- def entity_class_counts(self) -> List[str]: reports '<folder path>: <n> <Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.\n- def init_only_packages(self) -> List[str]: reports '<folder path>' for each folder at any depth under <package>/service/ or <package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.\n- def services_outside_service_layer(self) -> List[str]: reports '<file path>:<line> <ClassName>' for each class defined in a .py file of a service package outside <package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.\nAll paths are posix and relative to root. No method raises.\nRepository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: a service package holds only api, service, storage and utils",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/service_packages/test_service_package_scanner.py",
      "tests/conventions/service_packages/test_service_packages.py"
    ],
    "brief": "Write the tests of the first new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A test of tests/conventions/ fails on any folder of a service package other than api, service, storage and utils (__pycache__ left out) ... It finds the services by their Dockerfile'). Also: 'a file directly in utils/' is ruled out, since every file of utils/ but __init__.py sits in a folder named after one entity or one purpose. See docs/technical/architecture/conventions.md and docs/technical/architecture/repository-layout.md.\n\nCreate a new sub-folder, because tests/conventions/ already holds 5 Python files (AGENT.md, File shape). Follow the pattern of tests/conventions/entity_folders/test_entity_folder_scanner.py and test_entity_folders.py: write fixture trees under tmp_path with a backend/<svc>/Dockerfile and pyproject.toml.\n\n1. test_service_package_scanner.py, with one TestServicePackageScanner class:\n   - a service package holding models/, wiring/, entities/ or lifecycle/ is reported by extra_folders() at its exact path;\n   - api/, service/, storage/, utils/, __pycache__/ and hidden folders are not reported;\n   - a folder of backend/ without a Dockerfile, backend/models and backend/shared/<lib> are never judged;\n   - utils/entities/entity_operations.py passes, and utils/helpers.py is reported by loose_utils_files() while utils/__init__.py is not;\n   - both lists are sorted, and a tree without backend/ gives [].\n2. test_service_packages.py, with one TestServicePackages class, asserts both lists are empty on the repository root. This test passes only once the devops moves are done.\n\nNo docstrings, no mocks. Name tests as sentences. Use pytest.mark.parametrize for cases of one behaviour.\n\nInterface (the tests and the code meet on it): Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).\n- LAYERS: ClassVar[FrozenSet[str]] = frozenset({\"api\", \"service\", \"storage\", \"utils\"})\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"})\n- UTILS: ClassVar[str] = \"utils\"\n- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)\n- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in <service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.\n- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.\n- Neither method raises. A tree without backend/ gives [].\nRepository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(<repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/service_packages/test_service_package_scanner.py tests/conventions/service_packages/test_service_packages.py` loads, the only expected error being the import of service_package_scanner, which is not written yet.",
    "interface": "Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).\n- LAYERS: ClassVar[FrozenSet[str]] = frozenset({\"api\", \"service\", \"storage\", \"utils\"})\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"})\n- UTILS: ClassVar[str] = \"utils\"\n- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)\n- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in <service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.\n- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.\n- Neither method raises. A tree without backend/ gives [].\nRepository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(<repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "devops depends on erp-models, and the AGPL boundary allows it",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/tests/boundary/agpl_boundary_scanner.py",
      "backend/devops/tests/boundary/helpers.py",
      "backend/devops/pyproject.toml",
      "backend/devops/Dockerfile",
      "uv.lock"
    ],
    "brief": "D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the models. devops's pyproject.toml depends on erp-models, and the AGPL boundary test lets devops import erp_models and nothing else of the AGPL sources. It still refuses every copied source.\n1. AgplBoundaryScanner: add 'erp_models' to ALLOWED_PACKAGES. Add ALLOWED_PROJECTS and subtract it, by canonical name, from the dependencies reported. Fix the class docstring's Attributes.\n2. backend/devops/pyproject.toml:\n   - add \"erp-models\" to dependencies, with [tool.uv.sources] erp-models = { workspace = true };\n   - rewrite the comment 'Third-party packages only: closed code never links the AGPL libraries of the workspace (D388).' to say devops links only erp_models (D581).\n   The licence stays LicenseRef-Proprietary.\n3. backend/devops/Dockerfile: install erp-models in the image the way backend/platform/Dockerfile does. The build context is the repository root.\n4. Run `uv lock` and keep only the resulting uv.lock change. This task is the only one of the ticket to own uv.lock.\nTouch helpers.py of the boundary only if the new tests need it. Do not touch any erp_devops source: the models move in later tasks.\n\nInterface (the tests and the code meet on it): backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.\n- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({\"erp_devops\", \"erp_models\"})\n- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({\"erp-models\"}). A dependency name is compared after canonical().\n- offenders() -> List[str] no longer reports '<file>: imports the AGPL package erp_models.' nor '<file>: depends on the AGPL project erp-models (<agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.\nbackend/devops/pyproject.toml depends on \"erp-models\", with [tool.uv.sources] erp-models = { workspace = true }.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/boundary -n 2` passes (the repository boundary test included), `uv lock --check` passes, and `docker build -f backend/devops/Dockerfile .` succeeds when Docker is available. Report it as skipped otherwise.",
    "interface": "backend/devops/tests/boundary/agpl_boundary_scanner.py, class AgplBoundaryScanner. The constructor (closed_root: Path, agpl_root: Path) and every method signature are unchanged.\n- ALLOWED_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({\"erp_devops\", \"erp_models\"})\n- NEW ALLOWED_PROJECTS: ClassVar[FrozenSet[str]] = frozenset({\"erp-models\"}). A dependency name is compared after canonical().\n- offenders() -> List[str] no longer reports '<file>: imports the AGPL package erp_models.' nor '<file>: depends on the AGPL project erp-models (<agpl file>).'. It still reports every other AGPL package or project, and every whole-file or 20-line copy, with the same texts. It raises FileNotFoundError as before.\nbackend/devops/pyproject.toml depends on \"erp-models\", with [tool.uv.sources] erp-models = { workspace = true }.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Scanner: a folder's entity is its name, and a plural folder fails",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/entity_folders/entity_folder_scanner.py"
    ],
    "brief": "Apply the D580 revision of 3 December 2026 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by') to EntityFolderScanner. AGENT.md's wording changes with D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences): 'A folder's entity is its name, so request_budget/ holds the request_budget files'.\n- mixed_entity_folders() now compares each file with the folder's own name;\n- the new plural_entity_folders() reports a folder named in the plural of the entity its files start with.\nKeep _singular as the private helper that recognises a plural. Update the class docstring's Notes (no more 'made singular'). Rules page: docs/technical/architecture/conventions.md. The repository-level test passes only once every plural folder is renamed. It is checked by K27.\n\nInterface (the tests and the code meet on it): tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.\n- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '<file path>: not of <folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.\n- NEW def plural_entity_folders(self) -> List[str]: reports '<folder path>: plural of <singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v<n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.\nRepository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].",
    "done_when": "`uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py -n 2` passes, and ruff check and ruff format --check print no error on the scanner.",
    "interface": "tests/conventions/entity_folders/entity_folder_scanner.py, class EntityFolderScanner. Its constructor, ClassVars, stale_no_entity_folders() and the walk are unchanged.\n- def mixed_entity_folders(self) -> List[str]: same files judged as before, but a folder's entity is now its own name, not its name made singular. It reports '<file path>: not of <folder name>' for each judged file whose name, 'test_' removed, does not start with the folder's name. Sorted.\n- NEW def plural_entity_folders(self) -> List[str]: reports '<folder path>: plural of <singular>' for each entity folder that is named in the plural of its files' entity. The entity folder is the folder right below a layer: after 'v<n>' under api, and after 'requests'/'responses' under the schema kind of erp_models, exactly the folder mixed_entity_folders judges. A folder is reported when its name differs from its singular (the private _singular, unchanged) and it holds at least one judged file whose name, 'test_' removed, starts with the singular and not with the folder's name. Folders skipped by _skipped (SKIPPED_FOLDERS and NO_ENTITY_FOLDERS) are left out, and so are files of EXEMPT_FILES. Posix paths relative to root, each folder once, sorted.\nRepository test: test_entity_folders.py asserts mixed_entity_folders(), plural_entity_folders() and stale_no_entity_folders() are all [].",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "erp_models: every entity folder in the singular",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/models/src/erp_models/**",
      "backend/models/tests/**",
      "backend/platform/src/**",
      "backend/platform/tests/**",
      "backend/shared/*/src/**",
      "backend/shared/*/tests/**",
      "tests/ci/models/helpers.py",
      "tests/ci/models/test_model_importers.py"
    ],
    "brief": "Apply the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, 'Decided by': 'an entity folder is named in the singular ... erp_models and the shared libraries included'), as D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) has T1.46 do. Rename every plural entity folder of backend/models, in src/ and its mirror in tests/, and rewrite every import of the moved modules. Moves keep the code: only paths and imports change. Layout page: docs/technical/architecture/repository-layout.md.\n\nRenames, src and tests alike:\n- catalogs: countries -> country, refusals -> refusal, rule_versions -> rule_version, yaml_catalogs -> yaml_catalog\n- configuration: config_sections -> config_section, context_configs -> context_config, country_rules_configs -> country_rules_config, platform_configs -> platform_config\n- context: record_refs -> record_ref, request_contexts -> request_context, rights_decisions -> rights_decision, user_contexts -> user_context\n- errors: error_catalogs -> error_catalog, error_code_entries -> error_code_entry\n- events: event_envelopes -> event_envelope, usage_events -> usage_event\n- idempotency: idempotency_keys -> idempotency_key\n- ids: company_ids -> company_id, record_ids -> record_id\n- paging: cursor_pages -> cursor_page\n- schema: budget_checks -> budget_check, paid_calls -> paid_call, problems -> problem, reservations -> reservation, settlements -> settlement\n- times: utc_timestamps -> utc_timestamp\n- outputs: contracts -> contract\nIf a folder you meet is plural and missing from this list, rename it too and say so in your hand-off.\n\nThe importers are backend/platform, every library of backend/shared and tests/ci/models. devops imports no erp_models yet. Rewrite the imports with a throwaway script in your own scratch folder, outside the repository, and delete it afterwards (TKT-27). Do not touch backend/models/importers.yaml (it is redrawn at integration), any README or .graphify, tests/conventions, or backend/devops.\n\nInterface (the tests and the code meet on it): Every module of erp_models below a renamed folder keeps its file name and class, at its new path. Examples: erp_models.ids.company_id.company_id.CompanyId, erp_models.ids.record_id.record_id.RecordId, erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, erp_models.catalogs.country.country_pack.CountryPack, erp_models.catalogs.refusal.refusal_catalog.RefusalCatalog, erp_models.configuration.platform_config.platform_config.PlatformConfig, erp_models.context.request_context.request_context.RequestContext, erp_models.errors.error_catalog.error_catalog.ErrorCatalog, erp_models.events.event_envelope.event_envelope.EventEnvelope, erp_models.paging.cursor_page.cursor_page.CursorPage, erp_models.schema.problem.problem.Problem, erp_models.times.utc_timestamp.utc_timestamp.UtcTimestamp and erp_models.outputs.contract.contract_report.ContractReport. Each exceptions package moves with its folder. Unchanged: erp_models.base.*, erp_models.exceptions.errors, erp_models.money.money.*, erp_models.schema.health_status.*, erp_models.testing.*.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2` passes; `uv run --package platform pytest backend/platform/tests -n 2` passes; `uv run --package <lib> pytest backend/shared/<lib>/tests -n 2` passes for each library one at a time; `uv run mypy backend/models/src backend/platform/src backend/shared/*/src` passes; `uv run pytest tests/ci/models -n 2` passes; and no folder of the rename list is left under backend/models.",
    "interface": "Every module of erp_models below a renamed folder keeps its file name and class, at its new path. Examples: erp_models.ids.company_id.company_id.CompanyId, erp_models.ids.record_id.record_id.RecordId, erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, erp_models.catalogs.country.country_pack.CountryPack, erp_models.catalogs.refusal.refusal_catalog.RefusalCatalog, erp_models.configuration.platform_config.platform_config.PlatformConfig, erp_models.context.request_context.request_context.RequestContext, erp_models.errors.error_catalog.error_catalog.ErrorCatalog, erp_models.events.event_envelope.event_envelope.EventEnvelope, erp_models.paging.cursor_page.cursor_page.CursorPage, erp_models.schema.problem.problem.Problem, erp_models.times.utc_timestamp.utc_timestamp.UtcTimestamp and erp_models.outputs.contract.contract_report.ContractReport. Each exceptions package moves with its folder. Unchanged: erp_models.base.*, erp_models.exceptions.errors, erp_models.money.money.*, erp_models.schema.health_status.*, erp_models.testing.*.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Scanner: one folder and one class per entity, no service outside service/",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "tests/conventions/service_entities/service_entity_scanner.py"
    ],
    "brief": "Write ServiceEntityScanner, the second new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences: 'A second test of tests/conventions/ ...'), over the shape set by docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Services are found by their Dockerfile.\n\nWrite it like tests/conventions/entity_folders/entity_folder_scanner.py:\n- one class, ClassVars with Attributes, Google docstrings and banners;\n- the AST through the standard library;\n- no '|' unions, no Any or object.\nImport NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at the module top, so tests can monkeypatch the module attribute. Do not change helpers.py. The repository-level test (test_service_entities.py) passes only after the devops merges. It is checked by K27.\n\nInterface (the tests and the code meet on it): Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).\n- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {\"service\": \"Service\", \"storage\": \"Repository\"}\n- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"__pycache__\"})\n- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = (\"Service\", \"Services\")\n- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({\"BaseService\", \"AuditingService\"})\n- PREFIX_WORDS: ClassVar[int] = 2\n- def __init__(self, root: Path) -> None   (stores self.root)\nA service package is each folder of backend/<service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of <package>/service/ and <package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.\n- def twin_entity_folders(self) -> List[str]: reports '<layer path>: <a>/ and <b>/' (a < b by name) for each pair of entity folders of one layer folder where:\n  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;\n  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;\n  (3) or one name is the other's name followed by '_' and more.\n  Sorted.\n- def entity_class_counts(self) -> List[str]: reports '<folder path>: <n> <Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.\n- def init_only_packages(self) -> List[str]: reports '<folder path>' for each folder at any depth under <package>/service/ or <package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.\n- def services_outside_service_layer(self) -> List[str]: reports '<file path>:<line> <ClassName>' for each class defined in a .py file of a service package outside <package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.\nAll paths are posix and relative to root. No method raises.\nRepository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].",
    "done_when": "`uv run pytest tests/conventions/service_entities/test_service_entity_scanner.py -n 2` passes, and ruff check and ruff format --check print no error on tests/conventions/service_entities/service_entity_scanner.py.",
    "interface": "Module tests/conventions/service_entities/service_entity_scanner.py imports NO_ENTITY_FOLDERS and service_folders from tests.conventions.helpers at its top, so a test may monkeypatch service_entity_scanner.NO_ENTITY_FOLDERS. It defines class ServiceEntityScanner (no base).\n- LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {\"service\": \"Service\", \"storage\": \"Repository\"}\n- SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"__pycache__\"})\n- SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = (\"Service\", \"Services\")\n- SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({\"BaseService\", \"AuditingService\"})\n- PREFIX_WORDS: ClassVar[int] = 2\n- def __init__(self, root: Path) -> None   (stores self.root)\nA service package is each folder of backend/<service>/src/ that holds an __init__.py, the services being those of service_folders(root). An entity folder is each direct sub-folder of <package>/service/ and <package>/storage/ that is not in SHARED_FOLDERS, does not start with '.', and whose posix path relative to root is not a key of NO_ENTITY_FOLDERS.\n- def twin_entity_folders(self) -> List[str]: reports '<layer path>: <a>/ and <b>/' (a < b by name) for each pair of entity folders of one layer folder where:\n  (1) their names made singular are equal. To make a name singular, 'ies' becomes 'y', an ending 'sses' or 'statuses' drops 2 letters, else a final 's' not after another 's' is dropped;\n  (2) or both have at least PREFIX_WORDS words split on '_' and share their first PREFIX_WORDS words;\n  (3) or one name is the other's name followed by '_' and more.\n  Sorted.\n- def entity_class_counts(self) -> List[str]: reports '<folder path>: <n> <Suffix> classes' for each entity folder whose .py files define at module level a number n != 1 of classes whose name ends with the layer's suffix (Service under service/, Repository under storage/). Files are read at any depth, files under an exceptions/ folder left out. Sorted.\n- def init_only_packages(self) -> List[str]: reports '<folder path>' for each folder at any depth under <package>/service/ or <package>/storage/ whose only entry, __pycache__ left out, is one __init__.py. Sorted.\n- def services_outside_service_layer(self) -> List[str]: reports '<file path>:<line> <ClassName>' for each class defined in a .py file of a service package outside <package>/service/ when its name ends with one of SERVICE_SUFFIXES, or one of its bases is in SERVICE_BASES or ends with 'Service'. A base is read as its last dotted name, subscripts removed. Sorted.\nAll paths are posix and relative to root. No method raises.\nRepository test: tests/conventions/service_entities/test_service_entities.py asserts the four lists are [] on Path(__file__).resolve().parents[3].",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Scanner: only the layers and utils in a service package",
    "agent": "implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "tests/conventions/service_packages/service_package_scanner.py"
    ],
    "brief": "Write ServicePackageScanner, the first new convention of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences). It fails on any folder of a service package other than api, service, storage and utils (__pycache__ left out), and on a file directly in utils/. Services are found by their Dockerfile through service_folders of tests/conventions/helpers.py, so a new service needs no change (AGENT.md, Mono-repo). Rules: docs/technical/architecture/conventions.md.\n\nWrite it like tests/conventions/entity_folders/entity_folder_scanner.py:\n- one class, ClassVars in UPPER_CASE with Attributes;\n- Google docstrings, the two banners, typing from typing and no '|';\n- no module-level code but imports.\nDo not change tests/conventions/helpers.py: keep your constants as ClassVars. The repository-level test (test_service_packages.py) passes only after the devops moves. It is checked by K27, not here.\n\nInterface (the tests and the code meet on it): Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).\n- LAYERS: ClassVar[FrozenSet[str]] = frozenset({\"api\", \"service\", \"storage\", \"utils\"})\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"})\n- UTILS: ClassVar[str] = \"utils\"\n- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)\n- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in <service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.\n- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.\n- Neither method raises. A tree without backend/ gives [].\nRepository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(<repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].",
    "done_when": "`uv run pytest tests/conventions/service_packages/test_service_package_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/service_packages` and `uv run ruff format --check tests/conventions/service_packages/service_package_scanner.py` print no error.",
    "interface": "Module tests/conventions/service_packages/service_package_scanner.py: class ServicePackageScanner (no base).\n- LAYERS: ClassVar[FrozenSet[str]] = frozenset({\"api\", \"service\", \"storage\", \"utils\"})\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"})\n- UTILS: ClassVar[str] = \"utils\"\n- def __init__(self, root: Path) -> None   (stores self.root, the repository tree read)\n- def extra_folders(self) -> List[str]: walks every service, a folder of backend/ holding a Dockerfile, as given by tests.conventions.helpers.service_folders(root). In every service package, a folder directly in <service>/src/ that holds an __init__.py, it reports every sub-folder whose name is not in LAYERS, not in IGNORED and does not start with '.'. Each is given as its posix path relative to root (e.g. 'backend/sales/src/erp_sales/models'), sorted.\n- def loose_utils_files(self) -> List[str]: every file directly in a service package's utils/ folder other than __init__.py, as its posix path relative to root, sorted.\n- Neither method raises. A tree without backend/ gives [].\nRepository test: tests/conventions/service_packages/test_service_packages.py asserts ServicePackageScanner(<repo root>).extra_folders() == [] and .loose_utils_files() == [], with the repo root taken as Path(__file__).resolve().parents[3].",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "devops models, part 1: configuration, catalogs, paging, and the twins dropped",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K10",
      "K01"
    ],
    "files": [
      "backend/models/src/erp_models/configuration/**",
      "backend/models/src/erp_models/catalogs/**",
      "backend/models/src/erp_models/paging/**",
      "backend/models/tests/configuration/**",
      "backend/models/tests/catalogs/**",
      "backend/models/tests/paging/**",
      "backend/devops/src/erp_devops/**",
      "backend/devops/tests/**"
    ],
    "brief": "First of three steps that move devops's models into erp_models by kind. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): 'No models/ in any service ... the closed devops service included, is in erp_models, by kind'. This revises D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Kinds: AGENT.md, 'Models library', and docs/technical/architecture/repository-layout.md.\n\nIn this step:\n1. Move the configuration models to erp_models.configuration, the catalogs to erp_models.catalogs, and ListPage and PageFilter to erp_models.paging, exactly at the paths of the interface (MODELS). Their exceptions, enums and tests move with them, the tests to backend/models/tests/<kind>/<entity>/.\n2. Rename Devops to DevOps in the moved classes and exceptions (DevopsConfig -> DevOpsConfig, SEInvalidDevopsConfigException -> SEInvalidDevOpsConfigException ...).\n3. Drop the three twins. Delete erp_devops/models/no_payloads/, yaml_catalogs/ and operations/ with their tests, and make devops import erp_models.base.no_payload.NoPayload, erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog and SEOperationNotSupportedError from erp_models.exceptions.errors. Keep devops's own 405 handler, which now catches erp_models's error. If a devops twin has a public member the erp_models one lacks, keep erp_models's unchanged, adapt the devops callers, and say so in your hand-off.\n4. Rewrite every import in backend/devops (src and tests).\nMoves keep the code: only paths, imports and the Devops spelling change. Use a throwaway rewrite script outside the repository and delete it (TKT-27). The remaining devops models stay in erp_devops/models/ until the next two steps. Do not touch the files of K03 or K02 (report in blocked_by if one blocks you), tests/conventions, importers.yaml, READMEs or .graphify. Mid-chain failures of tests/conventions repository tests are expected and are not yours to fix.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the 'Twins', 'erp_models.configuration', 'erp_models.catalogs' and 'erp_models.paging' lines of MODELS:\n- erp_models.base.no_payload.NoPayload\n- erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog\n- SEOperationNotSupportedError from erp_models.exceptions.errors\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig\n- erp_models.catalogs: masking.masking_catalog.MaskingCatalog, masking.masking_rules.MaskingRules, sanitiser_catalog.sanitiser_catalog.SanitiserCatalog, security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter\nEach model's exceptions are in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes but for the tests of the pinned modules not written yet (the files of K03 and K02). `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and `ls backend/devops/src/erp_devops/models` shows none of the moved folders.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the 'Twins', 'erp_models.configuration', 'erp_models.catalogs' and 'erp_models.paging' lines of MODELS:\n- erp_models.base.no_payload.NoPayload\n- erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog\n- SEOperationNotSupportedError from erp_models.exceptions.errors\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig\n- erp_models.catalogs: masking.masking_catalog.MaskingCatalog, masking.masking_rules.MaskingRules, sanitiser_catalog.sanitiser_catalog.SanitiserCatalog, security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter\nEach model's exceptions are in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Shared libraries and platform: every entity folder in the singular",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K09"
    ],
    "files": [
      "backend/platform/src/**",
      "backend/platform/tests/**",
      "backend/shared/*/src/**",
      "backend/shared/*/tests/**",
      "plugins/**",
      "sdk/**"
    ],
    "brief": "Finish the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) outside devops and erp_models.\n1. Run EntityFolderScanner(Path('.')).plural_entity_folders() and mixed_entity_folders() of tests/conventions/entity_folders/entity_folder_scanner.py.\n2. Rename every folder they list under backend/shared/*, backend/platform, plugins/ and sdk/ (src and tests alike), and rewrite every import. Examples: erp_context api/problems, service/policies, company_contexts, storage/request_contexts; erp_metering storage/usage_events, metering_servers; erp_outbox storage/publishers, recording_publishers, service/outbox_relays; erp_country_rules storage/country_packs.\n3. A folder whose files start with its own name (rights/rights_*.py, country_rules/country_rules*.py) stays.\n4. In backend/platform, storage/error_codes/ holds only an exceptions/ package and no repository, which D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md: 'A folder of service/ or storage/ names an entity that has a service or a repository') rules out. Move its error family to the one repository that raises it (storage/<entity>/exceptions/<entity>_..._errors.py). If several repositories raise it, move it to storage/exceptions/. Then remove error_codes/.\nMoves keep the code. Use a throwaway script outside the repository and delete it (TKT-27). Do not touch tests/conventions, backend/models, backend/devops, any README or .graphify. A folder listed in NO_ENTITY_FOLDERS of tests/conventions/helpers.py (erp_outbox service/factories ...) stays.\n\nInterface (the tests and the code meet on it): Renamed modules keep their file and class names at their singular paths. Examples: erp_context.service.policy.*, erp_context.api.problem.*, erp_metering.storage.usage_event.*, erp_outbox.storage.publisher.*, erp_outbox.service.outbox_relay.*, erp_country_rules.storage.country_pack.*. The platform's error_codes family moves to erp_platform.storage.<entity>.exceptions (or erp_platform.storage.exceptions), with its class names unchanged.",
    "done_when": "For every package outside backend/devops, `python3 -c \"from pathlib import Path; from tests.conventions.entity_folders.entity_folder_scanner import EntityFolderScanner as S; s=S(Path('.')); print([x for x in s.plural_entity_folders()+s.mixed_entity_folders() if not x.startswith('backend/devops')])\"` prints []. The tests of backend/platform and of each backend/shared library pass, one package at a time with -n 2, and `uv run mypy backend/platform/src backend/shared/*/src` passes.",
    "interface": "Renamed modules keep their file and class names at their singular paths. Examples: erp_context.service.policy.*, erp_context.api.problem.*, erp_metering.storage.usage_event.*, erp_outbox.storage.publisher.*, erp_outbox.service.outbox_relay.*, erp_country_rules.storage.country_pack.*. The platform's error_codes family moves to erp_platform.storage.<entity>.exceptions (or erp_platform.storage.exceptions), with its class names unchanged.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "READMEs and graphs of backend/platform and the shared libraries",
    "agent": "doc-writer",
    "depends_on": [
      "K14"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/**",
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/**",
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/**",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/**",
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/**",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/**",
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/**",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/**",
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/**",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/**"
    ],
    "brief": "K10 and K14 renamed the plural entity folders of erp_models and of these packages, and rewrote their imports (D580 revision, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, applied by D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md). The platform's storage/error_codes/ family moved to its repository or to storage/exceptions/.\n\nFor each folder whose code changed (check with `git diff --stat` against HEAD), update its README:\n- the Structure tree and every link to a renamed file or folder;\n- How it works wherever it names a moved module;\n- then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\nLeave a README whose folder did not change alone, and say so in your hand-off. Follow TKT-29 and the readme skill (.claude/skills/readme/). Do not touch backend/README.md or backend/shared/README.md: they are container READMEs, redrawn at integration.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/platform, backend/shared/config, backend/shared/context, backend/shared/country-rules, backend/shared/entities, backend/shared/lifecycle, backend/shared/logging, backend/shared/metering, backend/shared/outbox and backend/shared/testing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "devops models, part 2: the records",
    "agent": "implementer",
    "depends_on": [
      "K13"
    ],
    "files": [
      "backend/models/src/erp_models/records/**",
      "backend/models/tests/records/**",
      "backend/devops/src/erp_devops/**",
      "backend/devops/tests/**",
      "tests/conventions/helpers.py"
    ],
    "brief": "Second step of the move of devops's models into erp_models by kind (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md; D580, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, for one singular folder per entity; kinds in docs/technical/architecture/repository-layout.md).\n1. Move every model of the 'erp_models.records' line of the interface, with its enums (in the folder named there), exceptions and tests, to erp_models.records.<entity>, and its tests to backend/models/tests/records/<entity>/. The records kind is new in the tree but listed by AGENT.md's Models library.\n2. Split the devops domain folders as the interface says. For example, audit/'s AuditEntry and its enums go to records/audit_entry/, while AuditPage and AuditQuery wait for step 3. The budgets/, copies/, github/ and intake/ folders split the same way.\n3. Rename Devops to DevOps in class, enum and exception names (DevOpsAgentRun, SEInvalidDevOpsAgentRunException ...).\n4. Rewrite every import in backend/devops.\n5. In tests/conventions/helpers.py, change only ENTITY_NAMED_FILES: the two devops BugOrFeatureRequest paths become backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py and backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py.\nMoves keep the code. Use a throwaway script outside the repository (TKT-27). Do not touch the files of K03 or K02, other parts of tests/conventions, importers.yaml, READMEs or .graphify.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the 'erp_models.records' line of MODELS:\n- audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n- budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n- bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n- company_profile.company_profile.CompanyProfile\n- company_snapshot.company_snapshot.CompanySnapshot\n- copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n- devops_agent_read.devops_agent_read.DevOpsAgentRead\n- devops_agent_right.devops_agent_right.DevOpsAgentRight\n- devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n- devops_agent_write.devops_agent_write.DevOpsAgentWrite\n- evaluation_case.evaluation_case.EvaluationCase\n- github_advisory.{github_advisory.GithubAdvisory, github_advisory_draft.GithubAdvisoryDraft}\n- github_installation_token.github_installation_token.GithubInstallationToken\n- github_issue.{github_issue_draft.GithubIssueDraft, github_issue_query.GithubIssueQuery} (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n- github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n- intake_record.{intake_record.IntakeRecord, intake_record_query.IntakeRecordQuery}\n- mask_region.mask_region.MaskRegion\n- masked_copy.masked_copy.MaskedCopy\n- masked_screenshot.masked_screenshot.MaskedScreenshot\n- reach.reach.Reach\n- request.request_status.RequestStatus (enums RequestKind, RequestState)\n- request_budget.request_budget.RequestBudget\n- run_cost.run_cost.RunCost\n- triage.{triage.Triage, triage_time_left.TriageTimeLeft} (enums Severity, TriageStage, TriageState)\n- user_feature.user_feature.UserFeature\n- user_ticket.user_ticket.UserTicket\n- vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\nAll of them sit under erp_models.records. tests/conventions/helpers.py ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", plus the two stand_in entries, unchanged}.\n\nPlan change of 2026-12-04 (approved by the person): DevOpsAgentRight, MaskedCopy and IntakeRecord are not moved here. They import AgentPermission, CopyState, IntakeRoute and IntakeSubmission, which K17 moves to erp_models.schema, and erp_models cannot import erp_devops: K17 moves them with those enums. Leave them in erp_devops/models.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes but for the tests of the pinned modules not written yet, `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and no model of the records line but DevOpsAgentRight, MaskedCopy and IntakeRecord is left in backend/devops/src/erp_devops/models (tests/boundary/test_agpl_boundary.py may fail on devops_agent_right.py until K17).",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the 'erp_models.records' line of MODELS:\n- audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n- budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n- bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n- company_profile.company_profile.CompanyProfile\n- company_snapshot.company_snapshot.CompanySnapshot\n- copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n- devops_agent_read.devops_agent_read.DevOpsAgentRead\n- devops_agent_right.devops_agent_right.DevOpsAgentRight\n- devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n- devops_agent_write.devops_agent_write.DevOpsAgentWrite\n- evaluation_case.evaluation_case.EvaluationCase\n- github_advisory.{github_advisory.GithubAdvisory, github_advisory_draft.GithubAdvisoryDraft}\n- github_installation_token.github_installation_token.GithubInstallationToken\n- github_issue.{github_issue_draft.GithubIssueDraft, github_issue_query.GithubIssueQuery} (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n- github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n- intake_record.{intake_record.IntakeRecord, intake_record_query.IntakeRecordQuery}\n- mask_region.mask_region.MaskRegion\n- masked_copy.masked_copy.MaskedCopy\n- masked_screenshot.masked_screenshot.MaskedScreenshot\n- reach.reach.Reach\n- request.request_status.RequestStatus (enums RequestKind, RequestState)\n- request_budget.request_budget.RequestBudget\n- run_cost.run_cost.RunCost\n- triage.{triage.Triage, triage_time_left.TriageTimeLeft} (enums Severity, TriageStage, TriageState)\n- user_feature.user_feature.UserFeature\n- user_ticket.user_ticket.UserTicket\n- vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\nAll of them sit under erp_models.records. tests/conventions/helpers.py ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", plus the two stand_in entries, unchanged}.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "devops models, part 3: requests and responses, and erp_devops/models removed",
    "agent": "implementer",
    "depends_on": [
      "K16",
      "K05"
    ],
    "files": [
      "backend/models/src/erp_models/schema/requests/**",
      "backend/models/src/erp_models/schema/responses/**",
      "backend/models/tests/schema/requests/**",
      "backend/models/tests/schema/responses/**",
      "backend/devops/src/erp_devops/**",
      "backend/devops/tests/**",
      "backend/models/src/erp_models/records/devops_agent_right/**",
      "backend/models/tests/records/devops_agent_right/**",
      "backend/models/src/erp_models/records/masked_copy/**",
      "backend/models/tests/records/masked_copy/**",
      "backend/models/src/erp_models/records/intake_record/**",
      "backend/models/tests/records/intake_record/**"
    ],
    "brief": "Last step of the move of devops's models (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md: 'No models/ in any service'; acceptance criterion 1 of TICKET.md; kinds of AGENT.md's Models library and docs/technical/architecture/repository-layout.md; one singular folder per entity, D580, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md).\n1. Move every model of the 'erp_models.schema.requests' and 'erp_models.schema.responses' lines of the interface, with its enums, exceptions and tests, to erp_models.schema.requests.<entity> and erp_models.schema.responses.<entity>. Mirror the tests in backend/models/tests/schema/requests|responses/<entity>/.\n2. Rename Devops to DevOps where it remains in a model name.\n3. Rewrite every import in backend/devops.\n4. Delete backend/devops/src/erp_devops/models/ and backend/devops/tests/models/ once empty.\n5. Check that grep -rn 'erp_devops.models' backend/devops prints nothing.\nThe OpenAPI schema names change with the renames, but its paths do not. backend/devops/tests/api/openapi_before.json is regenerated in K23, so a schema-name diff of test_openapi.py is expected until then: report it, do not regenerate it here. Moves keep the code. Use a throwaway script outside the repository (TKT-27). Do not touch the files of K03 or K02, tests/conventions, importers.yaml, READMEs or .graphify.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the schema lines of MODELS.\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n\nPlan change of 2026-12-04 (approved by the person): also move DevOpsAgentRight, MaskedCopy and IntakeRecord, the three records K16 left in erp_devops/models because they import enums of this step, to erp_models.records.devops_agent_right, erp_models.records.masked_copy and erp_models.records.intake_record as the interface pins them, with their exceptions and their tests in backend/models/tests/records/<entity>/, once AgentPermission, CopyState, IntakeRoute and IntakeSubmission are in erp_models.schema.",
    "done_when": "backend/devops/src/erp_devops/models does not exist. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the pinned modules not written yet and the OpenAPI schema-name comparison. `uv run --package erp-models pytest backend/models/tests -n 2` and `uv run mypy backend/devops/src backend/models/src` pass, and `uv run --package devops pytest backend/devops/tests/boundary -n 2` passes. DevOpsAgentRight, MaskedCopy and IntakeRecord are in erp_models.records.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers the schema lines of MODELS.\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem",
    "wave": 5
  },
  {
    "id": "K18",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K17",
      "K10"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/**"
    ],
    "brief": "Update backend/models/README.md (TKT-29, the readme skill in .claude/skills/readme/):\n- erp_models now holds the models of every service, the closed devops one included, by kind (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, revising D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md and D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md);\n- name the new kinds' folders in the tree: records/, schema/requests/, schema/responses/, and the configuration, catalogs and paging additions;\n- every entity folder is singular (D580 revision, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md);\n- importers.yaml now maps devops among the importers.\nUpdate How it works with its Mermaid diagram, Structure with its tree, and the links. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not touch backend/models/importers.yaml (redrawn at integration) or backend/README.md.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 6
  },
  {
    "id": "K19",
    "title": "devops: entities and lifecycle split into service, storage and utils",
    "agent": "implementer",
    "depends_on": [
      "K17",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/**",
      "backend/devops/tests/**",
      "tests/conventions/helpers.py"
    ],
    "brief": "Apply D581's table 'What moves in devops' (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) for entities/ and lifecycle/. Keep the D578 copies of the bases (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), as split by D581's Consequences.\n- entities/services/base.py -> service/bases/base.py (BaseService)\n- entities/services/auditing.py -> service/bases/auditing.py (AuditingService)\n- entities/repositories/base.py -> storage/bases/base.py (BaseRepository)\n- entities/entity_operations.py -> utils/entities/entity_operations.py (EntityOperations). storage/ may not import service/, so the common base goes to utils/.\n- lifecycle/runnables/*.py -> service/runnables/\n- lifecycle/factories/runnable_factory.py -> service/factories/runnable_factory.py\nThen remove entities/ and lifecycle/. The test folders follow their sources (tests/entities, tests/lifecycle -> tests/service/bases, tests/storage/bases, tests/utils/entities, tests/service/runnables, tests/service/factories). Rewrite every import. Keep within the folder limit of 5 (AGENT.md, File shape).\n\nIn tests/conventions/helpers.py, update NO_ENTITY_FOLDERS only:\n- remove backend/devops/src/erp_devops/lifecycle/runnables and backend/devops/tests/lifecycle/runnables;\n- add, each with its reason: backend/devops/src/erp_devops/service/bases ('The bases of the services are about no entity.'), backend/devops/tests/service/bases, backend/devops/src/erp_devops/storage/bases, backend/devops/tests/storage/bases, backend/devops/src/erp_devops/service/runnables and backend/devops/tests/service/runnables.\nAfter this step, ServicePackageScanner(Path('.')).extra_folders() lists nothing under backend/devops. Moves keep the code (docs/technical/architecture/service-and-repository-layers.md). Do not touch the files of K03 or K02.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers PACKAGE:\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService\n- erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.base_runnable.BaseRunnable, erp_devops.service.runnables.runnable.Runnable, erp_devops.service.runnables.async_runnable.AsyncRunnable\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\nEvery signature is unchanged. erp_devops holds only api/, service/, storage/ and utils/.",
    "done_when": "`python3 -c \"from pathlib import Path; from tests.conventions.service_packages.service_package_scanner import ServicePackageScanner as S; s=S(Path('.')); print(s.extra_folders(), s.loose_utils_files())\"` prints [] []. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the pinned modules not written yet and the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and `uv run pytest tests/conventions/entity_folders -n 2` reports no stale NO_ENTITY_FOLDERS path.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers PACKAGE:\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService\n- erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.base_runnable.BaseRunnable, erp_devops.service.runnables.runnable.Runnable, erp_devops.service.runnables.async_runnable.AsyncRunnable\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\nEvery signature is unchanged. erp_devops holds only api/, service/, storage/ and utils/.",
    "wave": 6
  },
  {
    "id": "K20",
    "title": "devops storage: one repository per entity, error families with their entity",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K02",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/**",
      "backend/devops/src/erp_devops/service/**",
      "backend/devops/src/erp_devops/api/**",
      "backend/devops/tests/storage/**",
      "backend/devops/tests/service/**",
      "backend/devops/tests/api/**",
      "backend/devops/tests/support/**",
      "backend/devops/tests/conftest.py"
    ],
    "brief": "Apply the storage rows of D581's 'In devops, applied by T1.46' (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md). The shape is that of docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n1. DevOpsAgentRepository merges DevopsAgentRunRepository (its CRUD, on runs_path) and DevopsAgentRightRepository (create_right, read_right and list_rights, on rights_path).\n2. BudgetRepository merges RequestBudgetRepository (CRUD, budgets_path) and BudgetNoticeRepository (create_notice, read_notice and list_notices, notices_path).\n3. CopyRepository absorbs CopyReadRepository (create_copy_read, read_copy_read and list_copy_reads, on audit_path).\n4. Keep each behaviour; the refused operations stay refused. Helpers are private methods of the merged class, with no second public repository class. Each Notes lists the commands and the unsupported operations.\n5. Move the error families as pinned: storage/exceptions/ gets github_errors.py and secret_errors.py; config/ goes to storage/configuration/exceptions/; intake_record/ goes to storage/request/exceptions/request_intake_record_errors.py. Every file's name starts with its folder's entity, the exceptions/__init__.py files re-export the families, and Devops becomes DevOps in every class name.\n6. Remove storage/devops_agent_right, devops_agent_run, request_budget, budget_notice, copy_read, config, intake_record, github and secret.\n7. Adapt the services and api/ that built or used the old repositories, and only that: the service merges come in the next tasks. The tests of the old repositories move into tests/storage/<entity>/ beside the files of K02, which you do not edit. Each merged repository keeps a parametrised test_unsupported_operations.py.\nAfter this step, ServiceEntityScanner reports nothing under erp_devops/storage.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers REPOSITORIES:\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository:\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Storage error families: erp_devops.storage.exceptions (github_errors.py, secret_errors.py), erp_devops.storage.configuration.exceptions, erp_devops.storage.request.exceptions, erp_devops.storage.devops_agent.exceptions, erp_devops.storage.budget.exceptions and erp_devops.storage.copy.exceptions. Class names are unchanged but for Devops -> DevOps.\n\nPlan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.",
    "done_when": "The K02 tests pass: `uv run --package devops pytest backend/devops/tests/storage -n 2`. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the not-yet-merged services' pinned tests and the OpenAPI schema names, and `uv run mypy backend/devops/src` passes. ServiceEntityScanner(Path('.')) reports no line containing 'erp_devops/storage' in twin_entity_folders(), entity_class_counts() and init_only_packages().",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers REPOSITORIES:\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of DevOpsAgentRun (create, read(key: str), list(query: Optional[int]); update and delete refused)\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of RequestBudget (create, read(key: int), list(query: int); update and delete refused)\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository:\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Storage error families: erp_devops.storage.exceptions (github_errors.py, secret_errors.py), erp_devops.storage.configuration.exceptions, erp_devops.storage.request.exceptions, erp_devops.storage.devops_agent.exceptions, erp_devops.storage.budget.exceptions and erp_devops.storage.copy.exceptions. Class names are unchanged but for Devops -> DevOps.",
    "wave": 7
  },
  {
    "id": "K21",
    "title": "devops services: DevOpsAgentService, BudgetService, CopyService, and assemblies dissolved",
    "agent": "implementer",
    "depends_on": [
      "K20",
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/**",
      "backend/devops/src/erp_devops/api/**",
      "backend/devops/tests/service/**",
      "backend/devops/tests/api/**",
      "backend/devops/tests/support/**",
      "tests/conventions/helpers.py",
      "backend/devops/tests/conftest.py"
    ],
    "brief": "Apply the service rows of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) for the agents, the budgets and the copies. Rule: 'No service outside the service layer ... A service builds its own repositories, and the other services it needs, from the configuration it is given ... api/ builds the services from the configuration and never a repository'. Shape: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n1. DevOpsAgentService in service/devops_agent/devops_agent.py merges DevopsAgentRunService and DevopsAgentRightsService. The rights become right(), rights() and change_right(), and the two error families go to service/devops_agent/exceptions/.\n2. BudgetService merges RunAdmissionService, as admit(), and BudgetServices: it builds its BudgetRepository and its CostService from its configuration.\n3. CostService(store) and QualityService(config, store) each build their DevOpsAgentRepository.\n4. CopyService in service/copy/copy.py merges CopyReadService and CopyServices. It builds its repositories, masker and guard, and gives refresh_factory(). The copy-refresh job stays a runnable built by its factory.\n5. Remove service/devops_agent_rights, devops_agent_run, run_admission, copy_read and assemblies.\n6. Update api/: AppFactory builds the services from each configuration section and imports no storage module; api/dependencies.py gets get_devops_agent_service; adapt BudgetsRouter, CopiesRouter and CostsRouter, and CopyMcpServer takes copy_service.\n7. Rename api/copy_mcp_servers/ to api/copy_mcp_server/ (D580 singular, docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), with its tests. Keep the router files and URLs; K23 merges and renames the routers.\n8. The old tests move into tests/service/<entity>/ beside the K03 files, which you do not edit. Each merged service keeps a parametrised test_unsupported_operations.py, and the Notes list every command and unsupported operation.\n9. In tests/conventions/helpers.py, remove the NO_ENTITY_FOLDERS entries of service/assemblies, src and tests.\nMoves keep the code. Sync methods come before async ones in each banner section.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers these SERVICES:\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. It raises SEDevOpsAgentRightForbiddenError, from erp_devops.service.devops_agent.exceptions.\n  - authorise, decide_read and decide_write unchanged\n- erp_devops.service.budget.budget.BudgetService:\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None\n  - async admit(self, request: int, kind: str) -> RunAdmission\n- CostService.__init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None\n- QualityService.__init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\nAnd these API changes:\n- get_devops_agent_service(request: Request) -> DevOpsAgentService\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n\nPlan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/devops_agent backend/devops/tests/service/budget backend/devops/tests/service/copy backend/devops/tests/service/cost backend/devops/tests/service/quality -n 2` passes (the K03 files included), with each folder run on its own if memory is short. `uv run --package devops pytest backend/devops/tests -n 2` passes but for the request/user_ticket pinned tests and the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and grep -rn 'erp_devops.storage' backend/devops/src/erp_devops/api prints nothing.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers these SERVICES:\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. It raises SEDevOpsAgentRightForbiddenError, from erp_devops.service.devops_agent.exceptions.\n  - authorise, decide_read and decide_write unchanged\n- erp_devops.service.budget.budget.BudgetService:\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None\n  - async admit(self, request: int, kind: str) -> RunAdmission\n- CostService.__init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None\n- QualityService.__init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\nAnd these API changes:\n- get_devops_agent_service(request: Request) -> DevOpsAgentService\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)",
    "wave": 8
  },
  {
    "id": "K22",
    "title": "devops services: RequestService with triage, UserTicketService with the draft, error families placed",
    "agent": "implementer",
    "depends_on": [
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/**",
      "backend/devops/src/erp_devops/api/**",
      "backend/devops/tests/service/**",
      "backend/devops/tests/api/**",
      "backend/devops/tests/support/**",
      "backend/devops/tests/conftest.py"
    ],
    "brief": "Apply the remaining service rows of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, 'In devops, applied by T1.46'). Shape: docs/technical/architecture/service-and-repository-layers.md and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n1. RequestService merges TriageService. rank, check, flag_late, acknowledge and resolve keep their names as sync methods. TriageService.create becomes create_triage. The triage operations it refused are dropped. targets and clock join the constructor, and AppFactory passes the triage targets section.\n2. RequestService takes the intake/, screenshot/ and triage/ error families into service/request/exceptions/, in files named request_intake_errors.py, request_screenshot_errors.py and request_triage_errors.py.\n3. UserTicketService merges TicketDraftService: TicketDraftService.get(None) becomes draft(), and the router get_draft uses get_user_ticket_service. Remove get_ticket_draft_service.\n4. ConfigurationService takes the devops_config/ family into service/configuration/exceptions/, renamed SEDevOpsConfig*.\n5. The read/ family goes to service/exceptions/read_errors.py, re-exported by service/exceptions/__init__.py.\n6. Remove service/triage, ticket_draft, intake, screenshot, read and devops_config, and any service folder that only re-exports another or holds only an __init__.py.\n7. The old tests follow their sources, beside the K03 files, which you do not edit. Each merged service keeps its test_unsupported_operations.py.\nAfter this step, ServiceEntityScanner reports nothing under backend/devops: no twin folders, exactly one class per entity folder, no init-only package and no service outside service/. Moves keep the code.\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers these SERVICES:\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]\n  - def check(self, triage: Triage) -> Triage\n  - def flag_late(self, triages: List[Triage]) -> List[Triage]\n  - def acknowledge(self, triage: Triage) -> Triage\n  - def resolve(self, triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - CRUD unchanged; errors in erp_devops.service.request.exceptions\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: async draft(self) -> TicketDraft\n- erp_devops.service.configuration.exceptions: the SEDevOpsConfig* family\n- erp_devops.service.exceptions: the read family, read_errors.py\n- get_ticket_draft_service removed from erp_devops.api.dependencies\n\nPlan change of 2026-12-04 (approved by the person): this task owns backend/devops/tests/conftest.py, whose shared fixtures (copies, reads and the other repositories) follow the merges of this task.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service -n 2` passes (the K03 files included). `uv run --package devops pytest backend/devops/tests -n 2` passes but for the OpenAPI schema names. `uv run mypy backend/devops/src` passes, and the four lists of ServiceEntityScanner(Path('.')) hold no 'backend/devops' line.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers these SERVICES:\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]\n  - def check(self, triage: Triage) -> Triage\n  - def flag_late(self, triages: List[Triage]) -> List[Triage]\n  - def acknowledge(self, triage: Triage) -> Triage\n  - def resolve(self, triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - CRUD unchanged; errors in erp_devops.service.request.exceptions\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: async draft(self) -> TicketDraft\n- erp_devops.service.configuration.exceptions: the SEDevOpsConfig* family\n- erp_devops.service.exceptions: the read family, read_errors.py\n- get_ticket_draft_service removed from erp_devops.api.dependencies",
    "wave": 9
  },
  {
    "id": "K23",
    "title": "devops api: one router per entity, singular folders, OpenAPI paths unchanged, DevOps everywhere",
    "agent": "implementer",
    "depends_on": [
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/**",
      "backend/devops/tests/api/**",
      "backend/devops/src/erp_devops/**",
      "backend/devops/tests/**"
    ],
    "brief": "Apply D581's api row (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): 'api/v1/devops_agents/devops_agent_router.py: One router — The routers of the agent runs and the agent rights. The URLs do not change'. Under the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), the folder is singular: api/v1/devops_agent/devops_agent_router.py.\n1. Merge api/v1/devops_agent_runs/devops_agent_run_router.py and api/v1/devops_agent_rights/devops_agent_rights_router.py into it, on one router, every path, method, status, tag and parameter unchanged. Both use get_devops_agent_service.\n2. Rename the plural api/v1 folders to the singular: budgets -> budget, copies -> copy, costs -> cost, requests -> request, user_features -> user_feature, user_tickets -> user_ticket. Keep the file names that already start with the new folder name, with tests/api/v1 mirrored and every import and router registration in AppFactory rewritten.\n3. Finish 'DevOps, not Devops, in every Python name of devops' (D581): every class, function, attribute, enum and exception name of backend/devops (src and tests) and of the moved erp_models modules. File and folder names stay lowercase devops. The front ends keep their names.\n4. Regenerate backend/devops/tests/api/openapi_before.json from app.openapi() with the script of .github/scripts/ that writes it, or as test_openapi.py documents. Its paths must be identical; only schema names change (D581, Consequences; TICKET.md criterion 5).\n\nInterface (the tests and the code meet on it): MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers API:\n- erp_devops.api.v1.devops_agent.devops_agent_router: the module-level router and the endpoints record_run, list_runs, authorise_read, get_run, change_right and list_rights, each with Depends(get_devops_agent_service). Every URL is unchanged.\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter\n- erp_devops.api.v1.copy.copy_router.CopiesRouter\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.request.requests\n- erp_devops.api.v1.user_feature.user_features\n- erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.audit.audit_router, unchanged",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes, test_openapi.py included. `python3 -c \"import json,subprocess; old=json.loads(subprocess.check_output(['git','show','HEAD:backend/devops/tests/api/openapi_before.json'])); new=json.load(open('backend/devops/tests/api/openapi_before.json')); print(sorted(old['paths'])==sorted(new['paths']) and all(sorted(old['paths'][p])==sorted(new['paths'][p]) for p in old['paths']))\"` prints True. `grep -rnE '\\bDevops[A-Z_]|\\b[A-Za-z]+Devops' backend/devops backend/models --include=*.py` prints nothing, and `uv run mypy backend/devops/src backend/models/src` passes.",
    "interface": "MODELS: the devops models move to erp_models. Moves keep the code, but every Devops in a class, enum or exception name becomes DevOps. Each model's exceptions go in <folder>/exceptions/<model>_exceptions.py, re-exported by exceptions/__init__.py, and the enums in <folder>/enums.py.\n- Twins (erp_models kept, devops copy deleted): erp_models.base.no_payload.NoPayload; erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog; SEOperationNotSupportedError from erp_models.exceptions.errors.\n- erp_models.configuration.<f>.<f>: budgets_config.BudgetsConfig, copies_config.CopiesConfig, devops_config.DevOpsConfig, github_app_config.GithubAppConfig, intake_config.IntakeConfig, mcp_config.McpConfig, mcp_server_entry.McpServerEntry, quality_config.QualityConfig, store_config.StoreConfig, triage_target.TriageTarget, triage_targets_config.TriageTargetsConfig.\n- erp_models.catalogs:\n  - masking.masking_catalog.MaskingCatalog\n  - masking.masking_rules.MaskingRules\n  - sanitiser_catalog.sanitiser_catalog.SanitiserCatalog\n  - security_term_catalog.security_term_catalog.SecurityTermCatalog\n- erp_models.paging: list_page.list_page.ListPage, page_filter.page_filter.PageFilter.\n- erp_models.records:\n  - audit_entry.audit_entry.AuditEntry (enums ActorRole, AuditDecision, AuditKind)\n  - budget_notice.budget_notice.BudgetNotice (enum BudgetNoticeKind)\n  - bug_or_feature_request.bug_or_feature_request.BugOrFeatureRequest\n  - company_profile.company_profile.CompanyProfile\n  - company_snapshot.company_snapshot.CompanySnapshot\n  - copy_read.copy_read.CopyRead (enums CopyTool, ReadOutcome)\n  - devops_agent_read.devops_agent_read.DevOpsAgentRead\n  - devops_agent_right.devops_agent_right.DevOpsAgentRight\n  - devops_agent_run.devops_agent_run.DevOpsAgentRun (enums ReadTarget, WorkKind, WriteKind)\n  - devops_agent_write.devops_agent_write.DevOpsAgentWrite\n  - evaluation_case.evaluation_case.EvaluationCase\n  - github_advisory.github_advisory.GithubAdvisory, github_advisory.github_advisory_draft.GithubAdvisoryDraft\n  - github_installation_token.github_installation_token.GithubInstallationToken\n  - github_issue.github_issue_draft.GithubIssueDraft, github_issue.github_issue_query.GithubIssueQuery (enums UserFeatureLabel, UserLabel, UserTicketLabel)\n  - github_sub_issue_link.github_sub_issue_link.GithubSubIssueLink\n  - intake_record.intake_record.IntakeRecord, intake_record.intake_record_query.IntakeRecordQuery\n  - mask_region.mask_region.MaskRegion\n  - masked_copy.masked_copy.MaskedCopy\n  - masked_screenshot.masked_screenshot.MaskedScreenshot\n  - reach.reach.Reach\n  - request.request_status.RequestStatus (enums RequestKind, RequestState)\n  - request_budget.request_budget.RequestBudget\n  - run_cost.run_cost.RunCost\n  - triage.triage.Triage, triage.triage_time_left.TriageTimeLeft (enums Severity, TriageStage, TriageState)\n  - user_feature.user_feature.UserFeature\n  - user_ticket.user_ticket.UserTicket\n  - vulnerability_case.vulnerability_case.VulnerabilityCase (enum VulnerabilitySeverity)\n- erp_models.schema.requests:\n  - audit_query.audit_query.AuditQuery\n  - intake_submission.intake_submission.IntakeSubmission (enum IntakeRoute)\n  - issue_filter.issue_filter.IssueFilter\n  - read.read.ReadRequest, read.read_issue.ReadIssue (enums FeatureState, ReadView, TicketState, TriageSeverity, TriageState)\n  - refresh.refresh.RefreshRequest\n  - request_filter.request_filter.RequestFilter\n  - right_change.right_change.RightChange (enums AgentPermission, RightAction)\n  - triage_creation.triage_creation.TriageCreation\n- erp_models.schema.responses:\n  - audit_page.audit_page.AuditPage\n  - budget_status.budget_status.BudgetStatus (enum BudgetState)\n  - copy_summary.copy_summary.CopySummary (enum CopyState)\n  - intake_receipt.intake_receipt.IntakeReceipt\n  - kind_cost.kind_cost.KindCost\n  - kind_quality.kind_quality.KindQuality\n  - kpi_figure.kpi_figure.KpiFigure\n  - quality_report.quality_report.QualityReport (enum KpiName)\n  - request_costs.request_costs.RequestCosts\n  - request_costs_page.request_costs_page.RequestCostsPage\n  - request_item.request_item.RequestItem\n  - run_admission.run_admission.RunAdmission (enum AdmissionDecision)\n  - service_health.service_health.ServiceHealth (enum ServiceHealthState)\n  - ticket_draft.ticket_draft.TicketDraft\n  - triage_summary.triage_summary.TriageSummary\n  - user_feature_item.user_feature_item.UserFeatureItem\n  - user_ticket_detail.user_ticket_detail.UserTicketDetail\n  - user_ticket_item.user_ticket_item.UserTicketItem\n- The tests of each model go in backend/models/tests/<same kind path>/test_<model>.py.\n\nPACKAGE: erp_devops holds only api/, service/, storage/ and utils/.\n- erp_devops.utils.entities.entity_operations.EntityOperations\n- erp_devops.service.bases.base.BaseService, erp_devops.service.bases.auditing.AuditingService\n- erp_devops.storage.bases.base.BaseRepository\n- erp_devops.service.runnables.{base_runnable.BaseRunnable, runnable.Runnable, async_runnable.AsyncRunnable}\n- erp_devops.service.factories.runnable_factory: the class of lifecycle/factories/runnable_factory.py, unchanged\n- service/jobs/copy_refresh_job.CopyRefreshJob and service/factories/copy_refresh_job_factory.CopyRefreshJobFactory, unchanged\n- service/masker/masker.Masker, service/health_data_guard/health_data_guard.HealthDataGuard, service/evaluation_set_builder/, service/kpi_calculator/, unchanged\n\nREPOSITORIES (storage/<entity>/<entity>.py, each on the base its predecessor had):\n- erp_devops.storage.devops_agent.devops_agent.DevOpsAgentRepository, generic over [DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, Optional[int]]:\n  - __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None\n  - async create(payload: DevOpsAgentRun) -> DevOpsAgentRun; async read(key: str) -> Optional[DevOpsAgentRun]; async list(query: Optional[int]) -> List[DevOpsAgentRun]; update and delete raise SEOperationNotSupportedError\n  - async create_right(self, payload: DevOpsAgentRight) -> DevOpsAgentRight\n  - async read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async list_rights(self, query: str) -> List[DevOpsAgentRight]\n- erp_devops.storage.budget.budget.BudgetRepository, generic over [RequestBudget, int, RequestBudget, NoPayload, int]:\n  - __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None\n  - create, read(key: int), list(query: int) -> List[RequestBudget]; update and delete refused\n  - async create_notice(self, payload: BudgetNotice) -> BudgetNotice\n  - async read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]\n  - async list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]\n- erp_devops.storage.copy.copy.CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload]):\n  - __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger] = None) -> None\n  - CRUD of MaskedCopy unchanged\n  - async create_copy_read(self, payload: CopyRead) -> CopyRead\n  - async read_copy_read(self, key: str) -> Optional[CopyRead]\n  - async list_copy_reads(self, query: Optional[str]) -> List[CopyRead]\n- Unchanged repositories: AuditRepository, CompanySourceRepository, ConfigurationRepository, JsonLinesRepository, RequestRepository, UserTicketRepository, VulnerabilityRepository.\n- Storage error families: storage/exceptions/github_errors.py and secret_errors.py (package erp_devops.storage.exceptions); the config/ family goes to storage/configuration/exceptions/configuration_storage_errors.py, intake_record/ to storage/request/exceptions/request_intake_record_errors.py, the devops_agent_right/ and devops_agent_run/ families to storage/devops_agent/exceptions/, budget_notice/ and request_budget/ to storage/budget/exceptions/, and copy_read/ to storage/copy/exceptions/. Class names are unchanged but for Devops -> DevOps.\n\nSERVICES (service/<entity>/<entity>.py):\n- erp_devops.service.devops_agent.devops_agent.DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int]):\n  - __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, audit_repository: Optional[AuditRepository] = None, logger: Optional[Logger] = None) -> None. By default the repositories are built on store.runs_path, store.rights_path and store.audit_path.\n  - create, get, list and the commands authorise(request: ReadRequest) -> AuditEntry, decide_read(...) and decide_write(repository: str, kind: WriteKind) -> AuditDecision, as DevopsAgentRunService had them; update and delete refused\n  - async rights(self, repository: str) -> List[DevOpsAgentRight]\n  - async right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]\n  - async change_right(self, change: RightChange) -> DevOpsAgentRight. A forbidden grant raises SEDevOpsAgentRightForbiddenError, audited RIGHT_REFUSED.\n  - Exceptions in erp_devops.service.devops_agent.exceptions: SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError, with the rest of both families renamed DevOps.\n- erp_devops.service.budget.budget.BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):\n  - __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository] = None, cost_service: Optional[CostService] = None, logger: Optional[Logger] = None) -> None. The default repository is BudgetRepository(Path(store.runs_path).parent / \"budgets.jsonl\", Path(store.runs_path).parent / \"budget_notices.jsonl\"), and the default cost service is CostService(store).\n  - set_budget, notices, status and evaluate unchanged\n  - async admit(self, request: int, kind: str) -> RunAdmission\n  - Exceptions in erp_devops.service.budget.exceptions, unchanged (SEBudgetRequestUnknownError ...)\n- erp_devops.service.cost.cost.CostService: __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.quality.quality.QualityService: __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository] = None, logger: Optional[Logger] = None) -> None. Its methods are unchanged.\n- erp_devops.service.copy.copy.CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload]):\n  - __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository] = None, company_source_repository: Optional[CompanySourceRepository] = None, masker: Optional[Masker] = None, guard: Optional[HealthDataGuard] = None, logger: Optional[Logger] = None) -> None. The defaults are CopyRepository(config.copies_dir, config.audit_path), CompanySourceRepository(config.source_dir), Masker(MaskingCatalog.load(config.masking_catalog_path)) and HealthDataGuard(config.health_data_sectors, config.hds_certified_path).\n  - def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory\n  - async get(self, run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue  # type: ignore[override]\n  - async copy_of(self, run_id: str) -> MaskedCopy\n  - create, update, delete and list raise SEOperationNotSupportedError\n  - Errors in erp_devops.service.copy.exceptions, unchanged names\n- erp_devops.service.request.request.RequestService:\n  - __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n  - CRUD unchanged\n  - the sync rank(reaches: Dict[int, Reach]) -> Dict[int, int], check(triage: Triage) -> Triage, flag_late(triages: List[Triage]) -> List[Triage], acknowledge(triage: Triage) -> Triage and resolve(triage: Triage) -> Triage\n  - async create_triage(self, payload: TriageCreation) -> Triage\n  - Errors in erp_devops.service.request.exceptions: the intake, screenshot and triage families, names unchanged\n- erp_devops.service.user_ticket.user_ticket.UserTicketService: constructor unchanged; adds async draft(self) -> TicketDraft\n- erp_devops.service.configuration.configuration.ConfigurationService also holds the devops_config/ family, in service/configuration/exceptions/, renamed SEDevOpsConfig*.\n- erp_devops.service.exceptions: read_errors.py, the former service/read/ family.\n- Unchanged: AuditService, HealthService, LogService, UserFeatureService.\n- Removed: RunAdmissionService, CopyReadService, CopyServices, BudgetServices, TriageService, TicketDraftService, DevopsAgentRunService, DevopsAgentRightsService.\n\nAPI:\n- erp_devops.api.dependencies: get_devops_agent_service(request: Request) -> DevOpsAgentService replaces get_agent_run_service and get_agent_rights_service; get_ticket_draft_service is removed; the other providers are unchanged.\n- AppFactory(config: DevOpsConfig, logger) builds every service from its configuration section and imports no storage module.\n- erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(copy_service: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.copy.copy_router.CopiesRouter(copies: CopyService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter(budgets: BudgetService, logger: Optional[Logger] = None)\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.request.requests, erp_devops.api.v1.user_feature.user_features, erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.devops_agent.devops_agent_router holds record_run, list_runs, authorise_read, get_run, change_right and list_rights on one router, every URL unchanged.\n\nThis step delivers API:\n- erp_devops.api.v1.devops_agent.devops_agent_router: the module-level router and the endpoints record_run, list_runs, authorise_read, get_run, change_right and list_rights, each with Depends(get_devops_agent_service). Every URL is unchanged.\n- erp_devops.api.v1.budget.budgets_router.BudgetsRouter\n- erp_devops.api.v1.copy.copy_router.CopiesRouter\n- erp_devops.api.v1.cost.costs_router.CostsRouter\n- erp_devops.api.v1.request.requests\n- erp_devops.api.v1.user_feature.user_features\n- erp_devops.api.v1.user_ticket.user_tickets\n- erp_devops.api.v1.quality.quality_router.QualityRouter\n- erp_devops.api.v1.audit.audit_router, unchanged",
    "wave": 10
  },
  {
    "id": "K24",
    "title": "AGENT.md: utils row, no devops exception, singular entity folders, the new tests",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K12",
      "K11",
      "K09"
    ],
    "files": [
      "AGENT.md"
    ],
    "brief": "Update AGENT.md as D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences) and the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) state. Keep the file's voice: plain British English, no em dash.\n- Layout: add a row `src/<service_pkg>/utils/` = 'The code several layers share, every file in a folder named after one entity or one purpose (utils/entities/)'. Remove the models/ row of the devops exception. The prose says a service package holds only api, service, storage and utils, and each layer may import utils, which imports only utils and erp_models.\n- 'One service and one repository per entity' gains:\n  - 'every operation on one entity in one class and one file', with the merged class's shape: the main record keeps the CRUD methods, and the other records and operations are named public methods;\n  - 'no service outside the service layer': a service builds its own repositories and the services it needs from its configuration, as optional constructor arguments, and api/ builds the services and never a repository.\n- Models library: remove 'Only the closed devops service ... keeps its own models/ package' and the matching bullet. Every service's models, the closed devops one included, are in erp_models.\n- Mono-repo: remove the same exception wherever it appears.\n- File shape: 'A folder's entity is its name made singular, so request_budgets/ holds the request_budget files' becomes 'A folder's entity is its name, so request_budget/ holds the request_budget files', and entity folders are named in the singular.\n- Rules a test enforces: name the new tests, tests/conventions/service_packages/ and tests/conventions/service_entities/, and the plural rule of tests/conventions/entity_folders/, linking docs/technical/architecture/conventions.md.\nState nothing D581, D580 or the code do not state (TKT-8).",
    "done_when": "`grep -n 'Only the closed devops service' AGENT.md` and `grep -n 'made singular' AGENT.md` print nothing, `grep -n 'utils/' AGENT.md` shows the Layout row, and `uv run pytest tests/layout/test_repository_paths.py -n 2` reports no stale path in AGENT.md.",
    "interface": "",
    "wave": 11
  },
  {
    "id": "K25",
    "title": "README and graph of backend/devops",
    "agent": "doc-writer",
    "depends_on": [
      "K23"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/**"
    ],
    "brief": "Rewrite backend/devops/README.md for the new package (TKT-29, the readme skill in .claude/skills/readme/, AGENT.md READMEs):\n- erp_devops holds only api/, service/, storage/ and utils/, and its models are in erp_models, which devops now depends on (D581, docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, revising D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md);\n- one service, repository and router per entity: DevOpsAgentService, BudgetService (with admit), CopyService, RequestService (with triage), UserTicketService (with the draft) and their repositories;\n- the bases are split between service/bases, storage/bases and utils/entities (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md);\n- the runnables are in service/runnables, service/factories and service/jobs;\n- the AGPL boundary now allows erp_models only.\nUpdate How it works with its Mermaid diagram, Structure with its tree, and every link to a moved file. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not touch backend/README.md, a container README redrawn at integration.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 11
  },
  {
    "id": "K26",
    "title": "Design pages: conventions, service and repository layers, repository layout",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K12",
      "K11",
      "K09",
      "K14"
    ],
    "files": [
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/**",
      "docs/functional/**",
      "packs/countries/README.md"
    ],
    "brief": "Bring the design pages in line with D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md), the D580 revision (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and D388 as revised (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).\n- conventions.md: add the two new tests (service_packages/, service_entities/), each with what it refuses and its link, and the plural rule of entity_folders/.\n- service-and-repository-layers.md:\n  - the closed devops service keeps its copies of the two bases, BaseService in service/bases/, BaseRepository in storage/bases/ and EntityOperations in utils/entities/;\n  - NoPayload and SEOperationNotSupportedError now come from erp_models, and devops keeps its own 405 handler;\n  - every operation on one entity sits in one class and one file, with the merged shape (main record CRUD, other records as named methods);\n  - a service builds its repositories when none is given, the conservative reading of D581 over 'never builds one itself';\n  - add the new tests to 'What the tests refuse'.\n- repository-layout.md: a service package holds api, service, storage and utils, erp_models holds every service's models by kind, records and schema/requests|responses included, and entity folders are singular.\n- Run tests/layout/test_repository_paths.py and fix every stale path it reports in docs/technical/ and docs/functional/. Paths it reports in READMEs and AGENT.md belong to other tasks: list them in your hand-off.\nThe specifications in docs/specs/ are read-only.\n\nPlan change of 2026-12-04 (approved by the person): this task owns packs/countries/README.md, whose links to erp_models/catalogs/countries/country_pack.py and erp_country_rules/storage/country_packs/country_pack.py follow this ticket's singular folders (catalogs/country/, storage/country_pack/).",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py -n 2` reports no path under docs/technical/ or docs/functional/, and the three pages name service_packages/, service_entities/ and utils/.",
    "interface": "",
    "wave": 11
  },
  {
    "id": "K27",
    "title": "Conventions: no closed-service exception, utils a layer, every new test green on the repository",
    "agent": "implementer",
    "depends_on": [
      "K23",
      "K14",
      "K05",
      "K12",
      "K11",
      "K09"
    ],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/convention_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "tests/conventions/loggers/test_logger_argument_d578_bases.py",
      "tests/conventions/shared_names/test_shared_name_scanner.py",
      "tests/conventions/entity_folders/entity_folder_scanner.py",
      "tests/conventions/entities/wiring/entity_wiring_scanner.py"
    ],
    "brief": "Close the conventions of D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md, Consequences): no models/ in any service (revising D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, and D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and utils/ shared by the layers. Rules page: docs/technical/architecture/conventions.md.\n1. In tests/conventions/helpers.py:\n   - remove CLOSED_SERVICES and closed_service();\n   - rename OPEN_SERVICE_LAYERS to SERVICE_LAYERS;\n   - give ALLOWED_IMPORTS the utils entries of the interface;\n   - check that ENTITY_NAMED_FILES and NO_ENTITY_FOLDERS name only existing paths, and add any devops no-entity folder still missing with its reason (service/masker, health_data_guard, evaluation_set_builder, kpi_calculator, factories, jobs, bases, runnables, api/exception_handlers, src and tests).\n2. In convention_scanner.py:\n   - services_missing_layers() wants SERVICE_LAYERS of every service;\n   - models_outside_the_library() and models_packages_outside_the_library() exempt only backend/models/src;\n   - layer_imports() judges utils;\n   - fix the docstrings that cite the closed exception.\n3. Update the other convention tests that still name a removed devops path (erp_devops/entities, lifecycle, models) in their fixtures, keeping what they test.\n4. Run the whole of tests/conventions, and fix any remaining finding by its owner's rule. A product-code finding outside tests/conventions goes back as blocked_by to the task that owns that code. Do not touch the tests of K05, K07, K06 or K04.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py:\n- CLOSED_SERVICES and closed_service() are removed.\n- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\").\n- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {\"api\": frozenset({\"api\", \"service\", \"models\", \"utils\"}), \"service\": frozenset({\"service\", \"storage\", \"models\", \"utils\"}), \"storage\": frozenset({\"storage\", \"models\", \"utils\"}), \"models\": frozenset({\"models\"}), \"utils\": frozenset({\"utils\", \"models\"})}.\n- ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\ntests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):\n- services_missing_layers() -> List[str] reports '<package> has no <layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.\n- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.\n- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.\n- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.\n\nPlan change of 2026-12-04 (approved by the person): this task owns tests/conventions/entities/wiring/entity_wiring_scanner.py. Its _is_entity counts the bases BaseService and BaseRepository as entities, so constructors_without_logger asks them for a constructor that the BASE_NAMES rule then refuses: _is_entity returns False for a class named in BASE_NAMES.",
    "done_when": "`uv run pytest tests/conventions -n 2` passes in full: test_service_packages.py, test_service_entities.py, test_entity_folders.py, test_models_library.py, test_utils_layer.py and test_transition_removed.py included. `uv run pytest tests/layout/test_repository_paths.py -n 2` reports no stale path in Python files, and `uv run ruff check tests/conventions` prints no error.",
    "interface": "tests/conventions/helpers.py:\n- CLOSED_SERVICES and closed_service() are removed.\n- OPEN_SERVICE_LAYERS is renamed SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\").\n- ALLOWED_IMPORTS: Dict[str, FrozenSet[str]] = {\"api\": frozenset({\"api\", \"service\", \"models\", \"utils\"}), \"service\": frozenset({\"service\", \"storage\", \"models\", \"utils\"}), \"storage\": frozenset({\"storage\", \"models\", \"utils\"}), \"models\": frozenset({\"models\"}), \"utils\": frozenset({\"utils\", \"models\"})}.\n- ENTITY_NAMED_FILES = {\"backend/models/src/erp_models/records/bug_or_feature_request/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/tests/records/bug_or_feature_request/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\ntests/conventions/convention_scanner.py, class ConventionScanner (every signature unchanged):\n- services_missing_layers() -> List[str] reports '<package> has no <layer>/' for each layer of SERVICE_LAYERS missing from any service package, closed or not.\n- models_outside_the_library() -> List[str] and models_packages_outside_the_library() -> List[str] judge the closed services like the others. Only backend/models/src is exempt.\n- layer_imports() -> List[str] treats utils as a layer with ALLOWED_IMPORTS['utils'], and lets api, service and storage import utils. Its report text is unchanged.\n- top_level_layer_packages() -> List[str] also reports a utils/ folder put straight under a src/.",
    "wave": 11
  },
  {
    "id": "K28",
    "title": "Restore the budget and copy merges the fixers undid",
    "agent": "implementer",
    "depends_on": [
      "K20",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/budget/**",
      "backend/devops/src/erp_devops/storage/budget_notice/**",
      "backend/devops/src/erp_devops/storage/copy/**",
      "backend/devops/src/erp_devops/storage/copy_read/**",
      "backend/devops/src/erp_devops/service/**",
      "backend/devops/src/erp_devops/api/**",
      "backend/devops/tests/storage/budget/**",
      "backend/devops/tests/storage/budget_notice/**",
      "backend/devops/tests/storage/copy/**",
      "backend/devops/tests/storage/copy_read/**",
      "backend/devops/tests/service/**",
      "backend/devops/tests/api/**",
      "backend/devops/tests/conftest.py"
    ],
    "brief": "Plan change of 2026-12-04 (approved by the person, L-69): restore the merges K20 delivered as this plan pins them, which two later fixers undid. One fixer brought storage/budget_notice/ and storage/copy_read/ back, and another deleted the tests K02 wrote first, so tests/conventions/service_entities/ fails on twin_entity_folders (budget/ with budget_notice/, copy/ with copy_read/). 1. BudgetRepository (backend/devops/src/erp_devops/storage/budget/budget.py) carries the notices as named public methods create_notice, read_notice and list_notices, and CopyRepository (storage/copy/copy.py) carries the copy reads as create_copy_read, read_copy_read and list_copy_reads, with the signatures of K20's interface in this plan; the operations the old repositories refused are dropped. K20's hand-off, /home/guillaume/Documents/Projects/Others/simple-erp/.git/erp/T1.46/applied/021-K20.patch, shows the merge as it was delivered: read it, and redo what still holds. 2. Delete the folders storage/budget_notice/ and storage/copy_read/; their exceptions go to storage/budget/exceptions/ and storage/copy/exceptions/, class names unchanged, re-exported by each package's __init__.py. Delete the test folders tests/storage/budget_notice/ and tests/storage/copy_read/. 3. Bring back K02's tests backend/devops/tests/storage/budget/budget/test_budget_notices.py and backend/devops/tests/storage/copy/copy/test_copy_reads.py exactly as K02 wrote them: git apply --include on those two paths of /home/guillaume/Documents/Projects/Others/simple-erp/.git/erp/T1.46/applied/002-K02.patch. Never change their assertions: make the code pass them. 4. Point every importer under service/, api/ and the tests at the merged repositories, so that no import of erp_devops.storage.budget_notice or erp_devops.storage.copy_read is left (grep shows none). No other folder of storage/ changes.",
    "done_when": "uv run --package devops pytest backend/devops/tests -n 2 passes, test_budget_notices.py and test_copy_reads.py among them; uv run pytest tests/conventions/service_entities -n 2 passes (no twin entity folder); grep -rn 'storage.budget_notice\\|storage.copy_read' backend/devops prints nothing.",
    "wave": 12,
    "interface": ""
  },
  {
    "id": "K29",
    "title": "The repository rule of the convention scanner follows D581",
    "agent": "implementer",
    "depends_on": [
      "K28"
    ],
    "files": [
      "tests/conventions/entities/entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "docs/technical/architecture/service-and-repository-layers.md"
    ],
    "brief": "Plan change of 2026-12-04 (approved by the person, L-71). Verifier round 1 failed tests/conventions/entities/test_entity_layers.py on the rule repositories_with_other_public_methods: EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py, written in T1.39) allows a repository only the five CRUD methods of REPOSITORY_METHODS, so it rejects BudgetRepository.create_notice, read_notice and list_notices and CopyRepository.create_copy_read, read_copy_read and list_copy_reads, which K20 and K28 deliver as this plan pins them. D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) says the main record of an entity keeps the CRUD methods of BaseService and BaseRepository and its other records become named public methods of the same class. 1. Change the rule so that a repository's public method passes when it is one of the five, or one of the five on another record of the entity: an async method named <operation>_<record>, its operation one of create, read, update, delete and list, its record snake_case (create_notice, list_notices, read_copy_read). Any other public method (find_by_name, a sync create_notice) still fails, with the message naming both forms. Keep the rule's name and the four RULES of TestEntityLayers, and update the scanner's docstrings and its REPOSITORY_METHODS attribute description, adding a ClassVar for the record pattern. 2. In tests/conventions/entities/test_entity_layer_scanner.py, keep the failing fixture find_by_name, and add the passing fixtures async create_notice, read_notice and list_notices, and a failing fixture of a sync create_notice. 3. In docs/technical/architecture/service-and-repository-layers.md, under 'Every service and repository, as AGENT.md states it', write that a repository's other records are named async methods <operation>_<record>, and that the scanner checks it. Never change backend/ code: the merges of K20 and K28 are the plan's interface.",
    "done_when": "uv run pytest tests/conventions/entities -n 2 passes, tests/conventions/entities/test_entity_layers.py included, with BudgetRepository and CopyRepository unchanged; the new fixtures fail without the scanner change; ruff check and ruff format --check pass on the two Python files.",
    "wave": 13,
    "interface": "EntityLayerScanner.repositories_with_other_public_methods() -> List[str] accepts the five methods and async <create|read|update|delete|list>_<record> methods, and returns every other public method of a repository as '<path>:<line>: public method <name> is neither one of the five nor one of them on another record'."
  },
  {
    "id": "K30",
    "title": "The convention scanners spell DevOps as one word",
    "agent": "implementer",
    "depends_on": [
      "K29"
    ],
    "files": [
      "tests/conventions/exceptions/exception_scanner.py",
      "tests/conventions/exceptions/test_exception_scanner.py",
      "tests/conventions/shapes/shape_scanner.py",
      "tests/conventions/shapes/test_shape_scanner.py",
      "tests/conventions/entities/entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py"
    ],
    "brief": "Plan change of 2026-12-04 (approved by the person, L-71). Review round 1 asked for the DevOps spelling of TICKET.md criterion 4 (no Python name holds Devops: DevOpsAgentService, DevOpsAgentRepository, SEDevOps*) and for the agent rights inside DevOpsAgentRepository (D581). The fixer did both, but two convention scanners no task owned contradict the spelling: (1) ExceptionScanner.WORD_BOUNDARY (tests/conventions/exceptions/exception_scanner.py, line 31), which ShapeScanner reuses (tests/conventions/shapes/shape_scanner.py, line 125), cuts DevOps into dev_ops, so test_shape_conventions.py::test_every_exception_is_in_the_file_of_its_model_or_family wants SEDevOpsAgentRun... in dev_ops_agent_run_*.py instead of devops_agent_run_*.py (49 exceptions reported misplaced); (2) EntityLayerScanner._pascal (tests/conventions/entities/entity_layer_scanner.py, line 104) capitalises each word, so the folder devops_agent expects DevopsAgentService and DevopsAgentRepository. Add ONE ClassVar of words with a special spelling, {'devops': 'DevOps'}, defined once in ExceptionScanner and reused by ShapeScanner and EntityLayerScanner (no second copy): a class name is cut to a file stem with that word kept whole (DevOps -> devops), and a snake-case folder name is turned into PascalCase with it (devops_agent -> DevOpsAgent). Add to each scanner's test a fixture that fails without the change (an SEDevOpsAgentRun... exception in devops_agent_run_*.py, a DevOpsAgentService in service/devops_agent/devops_agent.py) and one that still fails on the old spelling where the rule wants it. Keep RECORD_METHOD and everything K29 delivered. Never change backend/ or any other test: the code under backend/ is right and the scanners follow it.",
    "done_when": "uv run pytest tests/conventions -n 2 passes, test_shape_conventions.py and test_entity_layers.py included, against the integrated backend/ with the DevOps spelling; the new fixtures fail without the scanner change; the special spelling is defined once; ruff check and ruff format --check pass on the six files.",
    "wave": 14,
    "interface": "ExceptionScanner.SPECIAL_WORDS: ClassVar[Dict[str, str]] = {'devops': 'DevOps'} is the one table of words spelled specially; ExceptionScanner cuts a class name to its file stem keeping them whole, ShapeScanner reuses that cut, and EntityLayerScanner._pascal() returns DevOpsAgent for devops_agent."
  }
]
```

</details>
