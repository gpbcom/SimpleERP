# T1.20: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md)
- [🗃️ E-F25-07 Reproduction](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [📜 D578 Every service and repository built like devops's](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
<!-- /ticket:specs -->

## Summary

T1.20 is planned as 20 tasks in 7 waves. In this design the masked copy is a snapshot of the reporting company: its records, logs, events and metrics. The refresh job is the only code that reads the company's live data, from a source export folder. It masks the snapshot and saves one copy per run. A read-only MCP server reads nothing but these masked copies. It is tied to one run by the header `X-SimpleERP-Run` and gives the agents five read tools: status, logs, events, metrics and browse. It refuses another company and any unknown or write tool, and it records every read, allowed or refused, in a read audit. A company that holds health data (sector SC09), or whose sectors are unknown, is never copied: its copy record is set to `held_for_person` and the request goes to a person. On the Helm side, a new `devops` sub-chart goes into the umbrella chart, switched off by default. It gets no Kubernetes API rights, mounts the source folder read-only, accepts traffic only from the runners' namespace and can only reach DNS. Wave 1 has eight test-writer tasks: copy models, masking and configuration models, storage with the seeded-company test files, masking and the health-data check, the refresh job and read service, the HTTP API with its models and wiring, the MCP server, and the Helm chart. Waves 2 to 6 build the code one layer and one concern per task. Two doc-writer tasks update the READMEs: those of `infra/helm` and `infra` in wave 3, and those of `backend/devops` and `backend` in wave 7. The relayed request (`/issue-plan P1`) was the coordinator's: it asked nothing of this planner, and nothing was changed for it (TKT-19). No file was written.

## Assumptions

- The roadmap row and specifications give no non-functional measure, so the ticket touches no budget.
- The ticket builds no screen (service, refresh job and Helm chart); bug screens belong to T1.32.
- How a company holding health data is detected is not specified; conservative option: a company not known to be free of health data is not copied.
- Masking rules are not specified field by field; conservative option: mask every personal-data field and every secret.
- No audit format for reads is specified (REQ-T09-07 only says reads are audited); none is invented.
- The epic row E1.5 has no anchor of its own, so the link targets the Epics table (#epics).
- The ticket's code lives in the private closed-services repository per the roadmap's 'Where the code lives', not in this repository's backend/; the plan must settle where files go.
- No generated PROGRESS.md timing block was added; the scribe writes it at the end of the workflow.
- tests-evidences/ holds a .gitkeep so the folder exists.
- The roadmap row and the repository layout page (docs/technical/architecture/repository-layout.md) name `backend/devops` and `infra/helm` as the folders of the private repository, laid out like this one, so the plan writes the work at those paths. It takes T1.06's naming to follow the platform service: uv package `devops`, Python package `erp_devops`, `models/config/devops_config.py` (`DevopsConfig`), `api/app_factory.py` (`AppFactory`), a `/v1/health` route and `backend/devops/Dockerfile`. A task that finds other names changes the file T1.06 made for the same role and reports it.
- The masked copy is a snapshot of the reporting company (records, logs, events, metrics) that the refresh job reads from a source export folder (`copies.source_dir`). Until hosted companies exist, the source is the seeded company of the laptop profile, kept as JSON fixtures in the service's tests (acceptance criterion 7). The specifications do not say how the live namespace's export reaches the isolated cluster in hosting.
- The 'browser on that copy' is a read-only `copy_browse` MCP tool over the copy's pages (its record kinds and their masked records). A headless browser on a running SimpleERP instance of the copy is not built: the specifications do not size a running copy stack.
- A company 'holds health data' when one of its sectors is in `copies.health_data_sectors` (default SC09, the health-practices sector pack). A company whose sectors are unknown is also held, even with an HDS-certified path, as the most conservative option. `copies.hds_certified_path` defaults to false.
- 'The request goes to a person' is recorded as the copy state `held_for_person`, with a WARNING log, and the mcp-config refused with 409. The channel that tells a person (notification) is not specified; the intake of T1.08 already routes such companies to a person.
- Masking is as conservative as possible. It masks every field the catalog lists as personal data or secret (names, contact details, bank details, birth date, passwords, tokens, keys), their values wherever they appear in free text, and pattern matches (emails, phone numbers, IBANs, bearer tokens). Ids, amounts and metrics are kept. The catalog has one entry per country, falling back to `default`. Its `countries` map stays empty until the country packs (T11, P2) give their rules (BR-F25-01).
- The read audit is this service's own append-only JSON-lines record (run, company, tool as asked, served or refused, time, reason). T1.12's agent run record is not a prerequisite of T1.20 in the ticket graph, and the specifications give no audit format.
- The MCP server is built on the official `mcp` Python SDK, with streamable HTTP mounted at `/mcp`, stateless, with JSON responses. This adds a dependency to the devops `pyproject.toml` and changes `uv.lock`, a shared file under TKT-16's file lock.
- The job is bound to its run by the header `X-SimpleERP-Run`, which the service writes into the `--mcp-config` it serves. The MCP URL comes from the request's base URL, so no address goes into the configuration (AGENT.md). Each tool takes the `company_id` the agent asks for, so that a request for another customer can be refused and audited (BR-F25-04).
- The Helm sub-chart `devops` joins the umbrella, as the existing tests require for every chart folder, but is off by default: it belongs to the isolated cluster, not to a customer's SimpleERP. It gets no RBAC object and no mounted token, a read-only source volume, ingress only from the runners' namespace (value `networkPolicy.runnersNamespace`, default `runners`, since T1.01's namespace name is not known yet), and egress only to DNS.
- A copy is kept until the same run refreshes it again. Its deletion and retention after a run are not specified for T1.20.
- Company ids are plain strings in this service's own models. The type of the company in T1.06's E-F25-01 model is not known when planning.
- The relayed request `/issue-plan P1` was addressed to the coordinator. It asks nothing of this planner, and nothing was changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K12](#k12) | 3 of 3 |
| 3 | [K11](#k11), [K13](#k13), [K14](#k14), [K20](#k20) | 4 of 4 |
| 4 | [K15](#k15) | 1 of 1 |
| 5 | [K16](#k16), [K17](#k17), [K22](#k22) | 3 of 3 |
| 6 | [K18](#k18) | 1 of 1 |
| 7 | [K19](#k19) | 1 of 1 |
| 8 | [K21](#k21) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: copy domain models and their enums | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: masking rules, masking catalog, copies configuration and conf files | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests: copy storage repositories and the seeded-company fixtures | 🧪 test-writer | none | [K13](#k13), [K21](#k21) |
| 1 | [K04](#k04) Tests: masker and health-data check | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K05](#k05) Tests: refresh job, its factory, the read service and the service assembly | 🧪 test-writer | none | [K15](#k15), [K21](#k21), [K22](#k22) |
| 1 | [K06](#k06) Tests: copies HTTP API, its body models and its wiring | 🧪 test-writer | none | [K11](#k11), [K16](#k16), [K18](#k18) |
| 1 | [K07](#k07) Tests: the read-only MCP server of the copy | 🧪 test-writer | none | [K17](#k17), [K21](#k21) |
| 1 | [K08](#k08) Tests: the devops Helm chart of the isolated cluster | 🧪 test-writer | none | [K12](#k12) |
| 2 | [K09](#k09) Copy domain models, enums and exceptions | 🐍 implementer | [K01](#k01) | [K11](#k11), [K13](#k13), [K14](#k14) |
| 2 | [K10](#k10) Masking catalog, copies configuration and conf files | 🐍 implementer | [K02](#k02) | [K14](#k14), [K18](#k18) |
| 2 | [K12](#k12) Helm chart devops for the isolated cluster, in the umbrella and off by default | 🐍 implementer | [K08](#k08) | [K20](#k20) |
| 3 | [K11](#k11) Copies API body models | 🐍 implementer | [K06](#k06), [K09](#k09) | [K16](#k16) |
| 3 | [K13](#k13) Copy storage: company source, masked copies and read audit | 🐍 implementer | [K03](#k03), [K09](#k09) | [K15](#k15), [K21](#k21) |
| 3 | [K14](#k14) Masker and health-data check (service) | 🐍 implementer | [K04](#k04), [K09](#k09), [K10](#k10) | [K15](#k15) |
| 3 | [K20](#k20) READMEs of infra/helm and infra | 📝 doc-writer | [K12](#k12) | none |
| 4 | [K15](#k15) Refresh job, its factory, the read service and the service assembly | 🐍 implementer | [K05](#k05), [K13](#k13), [K14](#k14) | [K16](#k16), [K17](#k17), [K21](#k21), [K22](#k22) |
| 5 | [K16](#k16) Copies HTTP router (refresh, status, mcp-config) | 🐍 implementer | [K06](#k06), [K11](#k11), [K15](#k15) | [K18](#k18) |
| 5 | [K17](#k17) Read-only MCP server of the copy, and its dependency | 🐍 implementer | [K07](#k07), [K15](#k15) | [K18](#k18), [K21](#k21) |
| 6 | [K18](#k18) Wire the copies router and the MCP server into the devops application | 🐍 implementer | [K06](#k06), [K10](#k10), [K16](#k16), [K17](#k17), [K22](#k22) | [K19](#k19), [K21](#k21) |
| 7 | [K19](#k19) READMEs of backend/devops and backend | 📝 doc-writer | [K18](#k18) | [K21](#k21) |
| 8 | [K21](#k21) One singular CopyRepository in storage/copy/ instead of the three repositories of storage/copies/ (plan change asked by the person) | 🐍 implementer | [K03](#k03), [K05](#k05), [K07](#k07), [K13](#k13), [K15](#k15), [K17](#k17), [K18](#k18), [K19](#k19) | none |
| 5 | [K22](#k22) Devops' own lifecycle bases (AsyncRunnable, RunnableFactory): the closed service no longer imports erp_lifecycle (plan change approved by the person) | 🐍 implementer | [K05](#k05), [K15](#k15) | [K18](#k18) |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: copy domain models and their enums"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: masking rules, masking catalog, copies configuration and conf files"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: copy storage repositories and the seeded-company fixtures"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: masker and health-data check"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: refresh job, its factory, the read service and the service assembly"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: copies HTTP API, its body models and its wiring"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: the read-only MCP server of the copy"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: the devops Helm chart of the isolated cluster"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Copy domain models, enums and exceptions"]:::implementer
    K10["K10 · 🐍 implementer<br/>Masking catalog, copies configuration and conf files"]:::implementer
    K12["K12 · 🐍 implementer<br/>Helm chart devops for the isolated cluster, in the umbrella and off by default"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>Copies API body models"]:::implementer
    K13["K13 · 🐍 implementer<br/>Copy storage: company source, masked copies and read audit"]:::implementer
    K14["K14 · 🐍 implementer<br/>Masker and health-data check (service)"]:::implementer
    K20["K20 · 📝 doc-writer<br/>READMEs of infra/helm and infra"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Refresh job, its factory, the read service and the service assembly"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Copies HTTP router (refresh, status, mcp-config)"]:::implementer
    K17["K17 · 🐍 implementer<br/>Read-only MCP server of the copy, and its dependency"]:::implementer
    K22["K22 · 🐍 implementer<br/>Devops' own lifecycle bases (AsyncRunnable, RunnableFactory): the closed service no longer imports erp_lifecycle (plan change approved by the person)"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K18["K18 · 🐍 implementer<br/>Wire the copies router and the MCP server into the devops application"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K19["K19 · 📝 doc-writer<br/>READMEs of backend/devops and backend"]:::doc_writer
  end
  subgraph W8["Wave 8"]
    direction TB
    K21["K21 · 🐍 implementer<br/>One singular CopyRepository in storage/copy/ instead of the three repositories of storage/copies/ (plan change asked by the person)"]:::implementer
  end
  K01 --> K09
  K02 --> K10
  K08 --> K12
  K06 --> K11
  K09 --> K11
  K03 --> K13
  K09 --> K13
  K04 --> K14
  K09 --> K14
  K10 --> K14
  K12 --> K20
  K05 --> K15
  K13 --> K15
  K14 --> K15
  K06 --> K16
  K11 --> K16
  K15 --> K16
  K07 --> K17
  K15 --> K17
  K06 --> K18
  K10 --> K18
  K16 --> K18
  K17 --> K18
  K22 --> K18
  K18 --> K19
  K03 --> K21
  K05 --> K21
  K07 --> K21
  K13 --> K21
  K15 --> K21
  K17 --> K21
  K18 --> K21
  K19 --> K21
  K05 --> K22
  K15 --> K22
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: copy domain models and their enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/company_profiles/test_company_profile.py`
- `backend/devops/tests/models/company_snapshots/test_company_snapshot.py`
- `backend/devops/tests/models/masked_copies/test_masked_copy.py`
- `backend/devops/tests/models/copies/test_copy_read.py`
- `backend/devops/tests/models/copies/enums/test_copy_state.py`
- `backend/devops/tests/models/copies/enums/test_copy_tool.py`
- `backend/devops/tests/models/copies/enums/test_read_outcome.py`

**Done when:** `uv run ruff check backend/devops/tests/models/copies` and `uv run ruff format --check backend/devops/tests/models/copies` pass. Running `uv run --package devops pytest backend/devops/tests/models/company_profiles/test_company_profile.py backend/devops/tests/models/company_snapshots/test_company_snapshot.py backend/devops/tests/models/masked_copies/test_masked_copy.py backend/devops/tests/models/copies/test_copy_read.py backend/devops/tests/models/copies/enums -n 2` fails only because the `erp_devops.models.copies` modules that K09 writes are missing.

**Brief:**

Write the tests, first, of the copy domain models of T1.20 (docs/tickets/T1.20/TICKET.md). Service `backend/devops` (uv package `devops`, Python package `erp_devops`), whose skeleton T1.06 builds, laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md) and coded to AGENT.md (Tests, Pydantic models, Exceptions). Specifications applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).

Contracts to test. They live in `erp_devops.models.copies`, one class per file, named after the class. Exceptions are imported from `erp_devops.models.copies.exceptions`, and enums from `erp_devops.models.copies.enums`.
- `CompanyProfile` (company_profile.py, frozen, extra forbid). `company_id: str`: stripped, not empty. `country: str`: ISO 3166 alpha-2, upper-cased. `sectors: Optional[List[str]]`: sector codes `SCnn`; `None` means unknown, and an empty list is valid. Exceptions: `SEInvalidCompanyProfileException`, `SECompanyProfileInvalidCompanyId`, `SECompanyProfileInvalidCountry`, `SECompanyProfileInvalidSectors`.
- `CompanySnapshot` (company_snapshot.py): the live data the refresh job reads. It has the same `company_id`, `country` and `sectors` fields as `CompanyProfile`, plus: `records: Dict[str, List[Dict[str, JsonValue]]]` (record kind to records, default empty), `logs: List[str]` (default empty), `events: List[Dict[str, JsonValue]]` (default empty) and `metrics: Dict[str, float]` (default empty; bools are refused). Exceptions: `SEInvalidCompanySnapshotException` and `SECompanySnapshotInvalid<Field>` for each field.
- `MaskedCopy` (masked_copy.py, frozen). Fields: `run_id: str` (not empty), `company_id`, `country`, `state: CopyState`, `refreshed_at: datetime` (must carry a timezone), and `records`, `logs`, `events`, `metrics` shaped as in the snapshot, each empty by default. A model validator (`mode=after`) refuses any content on a copy whose state is not `ready`, with `SEMaskedCopyContentNotReady`. Other exceptions: `SEInvalidMaskedCopyException` and `SEMaskedCopyInvalid<Field>`.
- `CopyRead` (copy_read.py, frozen): one line of the read audit. Fields: `run_id`, `company_id`, `tool: str` (the tool name as asked, so that an unknown or write tool can be recorded; stripped, not empty), `outcome: ReadOutcome`, `read_at: datetime` (with a timezone) and `reason: Optional[str]`. A `refused` read without a reason raises `SECopyReadRefusalWithoutReason`. Other exceptions: `SEInvalidCopyReadException` and `SECopyReadInvalid<Field>`.
- Enums (`StrEnum`, `@unique`, one file each). `CopyState`: `refreshing`, `ready`, `held_for_person`, `failed`. `CopyTool`: `copy_status`, `copy_logs`, `copy_events`, `copy_metrics`, `copy_browse`. `ReadOutcome`: `served`, `refused`.

Each model gets the six tests of AGENT.md: defaults, full valid construction, `None` becomes the default, bad values refused (parametrised, each with its own exception, bools refused where a number is expected), unknown keys refused, and a round trip. Each enum gets a test of its members and values. Use one `Test<Subject>` class per file, no `__init__.py`, and sentence-like test names.

### <a id="k02"></a>K02: Tests: masking rules, masking catalog, copies configuration and conf files

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/masking/test_masking_rules.py`
- `backend/devops/tests/models/masking/test_masking_catalog.py`
- `backend/devops/tests/models/copies_configs/test_copies_config.py`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`
- `backend/devops/tests/conf/test_copies_conf.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the five test files. `uv run --package devops pytest backend/devops/tests/models/masking backend/devops/tests/models/config backend/devops/tests/conf/test_copies_conf.py -n 2` fails only because the modules and conf files that K10 writes are missing.

**Brief:**

Write the tests, first, of the masking and configuration models of T1.20 (docs/tickets/T1.20/TICKET.md). Service `backend/devops` (uv package `devops`, Python package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Pydantic models, Data and enums, Tests). Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), which says personal data and secrets are masked; BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), which says the masking follows the company's country; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), for the health-data sectors and the HDS exception; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).

Contracts:
- `erp_devops.models.masking.masking_rules.MaskingRules` (frozen, extra forbid). `personal_data_fields: List[str]`, `secret_fields: List[str]` (field names, stripped, lower-cased, not empty) and `text_patterns: List[str]` (each must compile as a Python regex, else `SEMaskingRulesInvalidTextPatterns`). Other exceptions: `SEInvalidMaskingRulesException` and `SEMaskingRulesInvalid<Field>`, from `erp_devops.models.masking.exceptions`.
- `erp_devops.models.masking.masking_catalog.MaskingCatalog` subclasses `YamlCatalog` (erp_models.catalogs.yaml_catalogs.yaml_catalog). Fields: `mask: str` (not empty, the replacement text), `default: MaskingRules` and `countries: Dict[str, MaskingRules]` (keys ISO alpha-2, upper-case, default empty). `rules_for(country: str) -> MaskingRules` returns the country's entry, else `default`. `UNREADABLE` is `SEMaskingCatalogUnreadable`, a subclass of `SEYamlCatalogUnreadable`. Test `load` on a file in tmp_path, on a missing file and on a non-mapping.
- `erp_devops.models.config.copies.copies_config.CopiesConfig` (extra forbid, validate_default). Fields and defaults: `source_dir: Path = data/sources`, `copies_dir: Path = data/copies`, `audit_path: Path = data/audit/copy_reads.jsonl`, `masking_catalog_path: Path = conf/catalogs/masking.yaml`, `health_data_sectors: List[str] = ["SC09"]` (not empty, each `SCnn`) and `hds_certified_path: bool = False` (only a real bool is accepted). Exceptions come from `erp_devops.models.config.copies.exceptions`.
- T1.06's root configuration model, assumed to be `erp_devops.models.config.devops_config.DevopsConfig` (if T1.06 named it otherwise, change the test file of that model and report it), gains `copies: CopiesConfig` with its default. Update its existing test so that the defaults and the round trip include the section.
- `test_copies_conf.py` (`TestCopiesConf`). `backend/devops/conf/app.yaml` writes out the `copies` section with every default. `conf/catalogs/masking.yaml` loads with `MaskingCatalog.load`. Its `default` lists at least these personal-data fields: name, first_name, last_name, email, phone, address, iban, bic, birth_date. It lists at least these secret fields: password, token, api_key, secret. Its `text_patterns` match an email address, a phone number written like `+33 6 12 34 56 78`, an IBAN like `FR7630006000011234567890189` and a `Bearer <token>`. Its `countries` is a mapping: country-specific lists come with the country packs (T11, P2).

Give every model the six tests of AGENT.md. Use one `Test<Subject>` class per file.

### <a id="k03"></a>K03: Tests: copy storage repositories and the seeded-company fixtures

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/copies/test_company_source_repository.py`
- `backend/devops/tests/storage/copies/test_masked_copy_repository.py`
- `backend/devops/tests/storage/copies/test_copy_read_audit_repository.py`
- `backend/devops/tests/fixtures/companies/seeded_company.json`
- `backend/devops/tests/fixtures/companies/health_practice.json`
- `backend/devops/tests/fixtures/companies/unknown_sectors.json`

**Done when:** The three fixture files parse as JSON with the content above. `uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/storage/copies`. `uv run --package devops pytest backend/devops/tests/storage/copies -n 2` fails only because the modules of K09 and K13 are missing.

**Brief:**

Write the storage tests of T1.20 (docs/tickets/T1.20/TICKET.md) and the seeded-company fixtures that every T1.20 test uses. Acceptance criterion 7 says the tests run on a seeded company of the laptop profile. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Tests: real files in tmp_path, no mocks). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), under which only the refresh job reads the live source and the agents read only copies; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which every read is audited; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md).

Fixtures: one `CompanySnapshot` JSON each, using the K01 contract (company_id, country, sectors, records, logs, events, metrics). Other tasks rely on exactly this content.
- `seeded_company.json`: company_id `C-laptop-seeded`, country `FR`, sectors [`SC03`]. records: customers [{id `CU-1`, name `Jeanne Martin`, email `jeanne.martin@example.fr`, phone `+33 6 12 34 56 78`, iban `FR7630006000011234567890189`, balance 1250.5}] and users [{id `U-1`, name `Paul Durand`, email `paul.durand@example.fr`, api_key `sk-test-0123456789abcdef`}]. logs: [`2027-03-01T10:00:00Z ERROR invoice INV-42 failed for jeanne.martin@example.fr`, `2027-03-01T10:00:01Z DEBUG Authorization: Bearer eyJhbGciOi.test.token`]. events: [{kind `invoice.failed`, at `2027-03-01T10:00:00Z`, detail `Customer Jeanne Martin, IBAN FR7630006000011234567890189`}]. metrics: {http_requests_per_minute 12.0, error_rate 0.02}.
- `health_practice.json`: company_id `C-laptop-health`, country `FR`, sectors [`SC09`], records {patients: [{id `PA-1`, name `Luc Bernard`, email `luc.bernard@example.fr`}]}.
- `unknown_sectors.json`: company_id `C-laptop-unknown`, country `FR`, sectors null, records {customers: [{id `CU-9`, name `Anne Petit`}]}.

Contracts. They live in `erp_devops.storage.copies`, with exceptions from `erp_devops.storage.copies.exceptions`: base `SECopyStorageError`, plus `SECompanySourceNotFoundError` and `SECopyStorageUnreadableError`.
- `company_source_repository.CompanySourceRepository(source_dir: Path, logger=None)`. `profile(company_id) -> CompanyProfile` reads only company_id, country and sectors of `<source_dir>/<company_id>.json`. `snapshot(company_id) -> CompanySnapshot` reads the whole file. A missing file raises `SECompanySourceNotFoundError`. Invalid JSON, or content the model refuses, raises `SECopyStorageUnreadableError`.
- `masked_copy_repository.MaskedCopyRepository(copies_dir: Path, logger=None)`. `save(copy: MaskedCopy) -> None` writes `<copies_dir>/<run_id>.json` and creates the folder if needed; a second save for the same run replaces the first. `get(run_id) -> Optional[MaskedCopy]` returns `None` for an unknown run. An unreadable file raises `SECopyStorageUnreadableError`.
- `copy_read_audit_repository.CopyReadAuditRepository(audit_path: Path, logger=None)`. `append(read: CopyRead) -> None` adds one JSON line and never rewrites earlier lines (test that the earlier bytes are unchanged). `reads(run_id: Optional[str] = None) -> List[CopyRead]` returns the reads in order, filtered by run.

Copy the fixtures into tmp_path in the tests. One `Test<Subject>` class per file.

### <a id="k04"></a>K04: Tests: masker and health-data check

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/masker/test_masker.py`
- `backend/devops/tests/service/health_data_guard/test_health_data_guard.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on both files. `uv run --package devops pytest backend/devops/tests/service/masking backend/devops/tests/service/eligibility -n 2` fails only because the modules of K09, K10 and K14 are missing.

**Brief:**

Write the service tests of the masking and of the health-data check of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 2, 5 and 6. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), under which personal data and secrets are masked; BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), under which the rules follow the company's country; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which a health-data company is excluded unless the path is HDS-certified; UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), acceptance criteria 1 and 3.

Contracts. Models come from K01 (`erp_devops.models.copies`) and K02 (`erp_devops.models.masking`).
- `erp_devops.service.masking.masker.Masker(catalog: MaskingCatalog, logger=None)`. `mask(snapshot: CompanySnapshot, run_id: str, refreshed_at: datetime) -> MaskedCopy` returns a copy in state `ready`, using `catalog.rules_for(snapshot.country)`. Masking works three ways: (1) the value of every field named in `personal_data_fields` or `secret_fields` (key matched case-insensitively, at any depth of records and events) becomes `catalog.mask`; (2) in every string of records, logs and events, each value of such a field found in the snapshot is replaced by the mask; (3) every match of `text_patterns` is replaced by the mask. Ids, amounts and metrics are kept. `mask_value(country: str, value: JsonValue) -> JsonValue` applies (1) and (3) to any value, for masking again on read.
- `erp_devops.service.eligibility.health_data_guard.HealthDataGuard(health_data_sectors: List[str], hds_certified_path: bool, logger=None)`. `allows(profile: CompanyProfile) -> bool` is False when sectors are unknown (`None`), even with an HDS-certified path. It is False when a sector is in health_data_sectors and the path is not certified. It is True for a company with no health sector, and True for a health company when `hds_certified_path` is True.

Tests. Build the catalogs in the test with `MaskingCatalog.model_validate`, and add one test that loads the service's real `conf/catalogs/masking.yaml`. Use the seeded fixture `backend/devops/tests/fixtures/companies/seeded_company.json` (written by K03; content: company `C-laptop-seeded`, FR, SC03, customers with name `Jeanne Martin`, email `jeanne.martin@example.fr`, phone `+33 6 12 34 56 78`, iban `FR7630006000011234567890189`, balance 1250.5; users with name `Paul Durand`, email `paul.durand@example.fr`, api_key `sk-test-0123456789abcdef`; logs naming `jeanne.martin@example.fr` and `Bearer eyJhbGciOi.test.token`; an event detail naming `Jeanne Martin` and the IBAN; metrics). Assert that none of these personal or secret values appears anywhere in the serialised masked copy, and that `CU-1`, `U-1`, `INV-42`, 1250.5 and the metrics stay. For country rules, use a catalog whose `FR` entry also masks `balance`: an FR company has its balance masked, and a `DE` company falls back to `default` and keeps it. For the guard, test a health company with and without HDS, a company with unknown sectors, and a company with no health sector.

### <a id="k05"></a>K05: Tests: refresh job, its factory, the read service and the service assembly

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15), [K21](#k21), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/jobs/test_copy_refresh_job.py`
- `backend/devops/tests/service/copy_read/test_copy_read.py`
- `backend/devops/tests/service/assemblies/test_copy_services.py`
- `backend/devops/tests/service/copy_read/test_copy_read.py`
- `backend/devops/tests/service/factories/test_copy_refresh_job_factory.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/service/copies` and `backend/devops/tests/service/factories/copies`. Their pytest run fails only because the modules of K09, K10, K13, K14 and K15 are missing.

**Brief:**

Write the service tests of the refresh job and of the read service of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 1 to 5 and 7. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Lifecycle and factories, Tests). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), under which the copy is refreshed for a run and is never the live namespace; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), under which another customer's data is refused; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which there is no copy and the request goes to a person; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which a write is refused and a read is audited; UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md); D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md).

The tests build real repositories in tmp_path (`CompanySourceRepository`, `MaskedCopyRepository` and `CopyReadAuditRepository` of K03's contract), the real `Masker` and `HealthDataGuard` of K04's contract, and the fixtures `backend/devops/tests/fixtures/companies/{seeded_company,health_practice,unknown_sectors}.json` (company ids `C-laptop-seeded`, `C-laptop-health`, `C-laptop-unknown`; personal values listed in K03). Put the shared fixtures in conftest.py.

Contracts. Exceptions come from `erp_devops.service.copies.exceptions`: base `SECopyError`, plus `SECopyNotFoundError`, `SECopyReadRefusedError` and `SECopyRefreshFailedError`.
- `erp_devops.service.copies.copy_refresh_job.CopyRefreshJob(AsyncRunnable)`, constructed with (run_id, company_id, source, copies, guard, masker, logger=None). After `await job.execute()`, it exposes the `state: CopyState` and `copy: Optional[MaskedCopy]` attributes. An allowed company gets a `ready`, masked copy saved for the run, with `refreshed_at` timezone-aware. A health company, or one with unknown sectors, gets a `held_for_person` record saved with no records, logs, events or metrics: no copy, and none of its fixture values in the saved file. An unknown company gets a `failed` record saved and `SECopyRefreshFailedError` raised. Refreshing the same run again replaces the copy.
- `erp_devops.service.factories.copies.copy_refresh_job_factory.CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob])` takes the same inputs. `create()` returns a new job, not yet initialised, at each call.
- `erp_devops.service.copies.copy_read_service.CopyReadService(copies, audit, masker, logger=None)`. `copy_of(run_id) -> MaskedCopy` raises `SECopyNotFoundError` for an unknown run. `read(run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue` raises `SECopyReadRefusedError` and appends one `refused` CopyRead, with its reason, when the tool is not a `CopyTool` value (`write_record`, `delete_copy`, `exec`: any write or unknown tool), the run has no copy, the copy is not `ready`, `company_id` is not the copy's company, or a browse page is not a record kind. A served read appends one `served` CopyRead and returns: for `copy_status`, {run_id, company_id, state, refreshed_at}; for `copy_logs`, the log lines; for `copy_events`, the events; for `copy_metrics`, the metrics; for `copy_browse`, the list of record kinds when page is None, else that kind's records. Every answer goes through `masker.mask_value` again. Assert that no personal value of the fixtures appears in any answer.
- `erp_devops.service.copies.copy_services.CopyServices(config: CopiesConfig, logger=None)` is the service-layer assembly that the api layer calls, since api never imports storage. It loads `MaskingCatalog` from `config.masking_catalog_path` and builds the repositories and the guard. `read_service` is a property that returns the same `CopyReadService` each time. `refresh_factory(run_id, company_id) -> CopyRefreshJobFactory` builds a factory. Test it with a `CopiesConfig` pointing at tmp_path and at the service's `conf/catalogs/masking.yaml` by absolute path.

### <a id="k06"></a>K06: Tests: copies HTTP API, its body models and its wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K16](#k16), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/refresh/test_refresh.py`
- `backend/devops/tests/models/copies/api/test_copy_summary.py`
- `backend/devops/tests/models/mcp_server_entries/test_mcp_server_entry.py`
- `backend/devops/tests/models/mcp_configs/test_mcp_config.py`
- `backend/devops/tests/api/v1/copies/test_copy_router.py`
- `backend/devops/tests/api/v1/copies/test_copy_wiring.py`
- `backend/devops/tests/api/v1/copies/conftest.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/models/copies/api` and `backend/devops/tests/api/v1/copies`. Their pytest run fails only because the modules of K11, K16 and K18 are missing.

**Brief:**

Write the tests of the copies HTTP API of T1.20 (docs/tickets/T1.20/TICKET.md), with its body models and its wiring in the application. They cover acceptance criteria 1, 5 and 7, end to end on the seeded company. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Layout: api calls service only; Tests). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), under which the copy is given to the job as an MCP server through `--mcp-config`; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).

Contracts.
- Body models in `erp_devops.models.copies.api`, with exceptions from `erp_devops.models.copies.api.exceptions`. `RefreshRequest(run_id, company_id)`, both stripped and not empty. `CopySummary(run_id, company_id, state: CopyState, refreshed_at: datetime with timezone)`. `McpServerEntry(type: str, which must be "http"; url: str, an http or https URL; headers: Dict[str, str])`. `McpConfig(mcp_servers: Dict[str, McpServerEntry])`, serialised under the alias `mcpServers` (by_alias), which is the shape `claude --mcp-config` reads. Six model tests each.
- `erp_devops.api.v1.copies.copies_router.CopiesRouter(services: CopyServices, logger=None)` (CopyServices is K05's contract), with a `router` property returning an `APIRouter` with prefix `/v1/copies`. `POST /v1/copies` takes a `RefreshRequest`, refreshes the copy through `services.refresh_factory(...)`, and answers 200 with a `CopySummary` whose state is `ready`, or `held_for_person` for a health or unknown-sector company. An unknown company answers 404. `GET /v1/copies/{run_id}` answers 200 with the `CopySummary`, or 404. `GET /v1/copies/{run_id}/mcp-config` answers 200 with an `McpConfig` holding one server `simpleerp-copy`: type `http`, url `<request base url>mcp/`, headers {`X-SimpleERP-Run`: run_id}. It answers 409 when the copy is not `ready`, as for a held health company, and 404 for an unknown run. PUT, PATCH and DELETE on these paths answer 405. No answer body holds a personal value of the fixtures. In test_copies_router.py, mount the router on a bare `FastAPI()`, with a `CopyServices` over a `CopiesConfig` pointing at tmp_path, the fixtures copied into its `source_dir`, and the service's `conf/catalogs/masking.yaml` by absolute path.
- Wiring (test_copies_wiring.py). T1.06's application factory `erp_devops.api.app_factory.AppFactory(config, logger).build()`, given a `DevopsConfig` whose `copies` section points at tmp_path, serves the `/v1/copies` routes and mounts the MCP server at `/mcp`. Run end to end with `TestClient(app)` as a context manager, so that the lifespan runs: POST a refresh for `C-laptop-seeded` (ready); GET its mcp-config; then POST to `/mcp/` a JSON-RPC `tools/call` of `copy_logs` with arguments {company_id: `C-laptop-seeded`} and headers `Accept: application/json, text/event-stream` and `X-SimpleERP-Run`. The answer holds the masked log lines and no personal value. POST a refresh for `C-laptop-health`: it is `held_for_person`, and its mcp-config answers 409. Use the fixtures `backend/devops/tests/fixtures/companies/*.json` that K03 writes (contents listed in K03).

### <a id="k07"></a>K07: Tests: the read-only MCP server of the copy

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/copy_mcp_servers/test_copy_mcp_server.py`
- `backend/devops/tests/api/copy_mcp_servers/conftest.py`
- `backend/devops/tests/api/copy_mcp_servers/helpers.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/api/mcp`. `uv run --package devops pytest backend/devops/tests/api/mcp -n 2` fails only because the modules of K15 and K17 are missing.

**Brief:**

Write the tests of the MCP server of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 1 to 4: the job reads only the masked copy; logs and data come back masked; a write is refused; every read is audited; another customer is refused. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), "a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy ... and a browser on that copy"; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).

Contract. `erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(read_service: CopyReadService, logger=None)` (CopyReadService is K05's contract), built on the official `mcp` Python SDK with the streamable HTTP transport, stateless, with JSON responses. `asgi_app()` returns the ASGI application that serves the MCP endpoint at its root, to be mounted at `/mcp`. `lifespan()` returns an async context manager that starts and stops the SDK's session manager. The server reads the run from the request header `X-SimpleERP-Run`. It lists exactly the five tools named by `CopyTool` (copy_status, copy_logs, copy_events, copy_metrics, copy_browse), each with a required `company_id: str` argument (copy_browse also takes an optional `page: str`), and each annotated `readOnlyHint: true`. A call is answered from `read_service.read(...)`. A refusal comes back as an MCP tool error (`isError: true`) or a JSON-RPC error, with a reason that names no personal value.

Tests. In helpers.py and conftest.py, build a real `CopyReadService` over tmp_path repositories. Hold a `ready` copy made by the real `Masker`, from `backend/devops/tests/fixtures/companies/seeded_company.json` with the service's `conf/catalogs/masking.yaml`, and a `held_for_person` record for `C-laptop-health`. Build a FastAPI app whose lifespan enters `server.lifespan()` and which mounts `server.asgi_app()` at `/mcp`, and run it with `TestClient` as a context manager. POST JSON-RPC 2.0 to `/mcp/` with `Accept: application/json, text/event-stream`. Cases:
- `initialize` succeeds.
- `tools/list` returns exactly the five tools, all read-only.
- Each tool, called with the run's company, is served. Its text contains none of the fixture's personal or secret values (Jeanne Martin, jeanne.martin@example.fr, +33 6 12 34 56 78, FR7630006000011234567890189, Paul Durand, paul.durand@example.fr, sk-test-0123456789abcdef, eyJhbGciOi.test.token) and keeps `INV-42`. One `served` audit line is added per call.
- `tools/call` of `write_record`, `delete_copy` or `exec` is refused, with one `refused` audit line naming the tool.
- A `company_id` of another company is refused and audited.
- A missing `X-SimpleERP-Run` header is refused.
- The held health company's run is refused.

### <a id="k08"></a>K08: Tests: the devops Helm chart of the isolated cluster

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/devops/test_devops_chart.py`
- `tests/infra/helm/devops/test_devops_values.py`

**Done when:** `uv run ruff check tests/infra/helm/devops` and `uv run ruff format --check tests/infra/helm/devops` pass. `uv run pytest tests/infra/helm/devops -n 2` fails only because the chart of K12 is missing.

**Brief:**

Write the tests of the Helm chart `infra/helm/charts/devops` of T1.20 (docs/tickets/T1.20/TICKET.md). It installs the copy service and its MCP server in the isolated cluster. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md): production is read only from a masked copy, never from the live namespace, and only GitHub and the AI gateway are reachable from the runners; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): read-only; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Follow the style of the existing `tests/infra/helm/test_rendering.py` and `test_values.py`: one `Test<Subject>` class per file, rendering with `helm template` and skipped when helm is not on the PATH, and values read with yaml. The folder `tests/infra/helm/` already holds 4 files, so these go in the sub-folder `tests/infra/helm/devops/`.

Contract of the chart (K12 builds it).
- `infra/helm/charts/devops/Chart.yaml`: name `devops`, apiVersion v2, type application, version and appVersion 0.1.0.
- Its values write out the same defaults as the other charts (enabled true, replicaCount 1, env {}, resources {}, podSecurityContext {}, securityContext {}, nodeSelector {}, tolerations [], affinity {}, and the `global.image` block). They also set `image.name: devops`, containerPort 8000, service.port 8000, service.type ClusterIP, probe.path `/v1/health`, `source.claimName: ""` and `networkPolicy.runnersNamespace: runners`. No key names a secret.
- The chart rendered alone with `--set global.image.tag=abc1234` gives exactly one Deployment, Service, ServiceAccount and NetworkPolicy. The image is `ghcr.io/gpbcom/simpleerp-devops:abc1234`.
- The pod uses that ServiceAccount, and both the ServiceAccount and the pod set `automountServiceAccountToken: false`. No Role, RoleBinding, ClusterRole, ClusterRoleBinding or Secret is rendered: the pod has no right on any namespace.
- The source volume is mounted with `readOnly: true`. It is an emptyDir when `source.claimName` is empty, and a persistentVolumeClaim with that claim, still read-only, when set. A `copies` volume (emptyDir) is mounted writable.
- The NetworkPolicy selects the devops pod, with policyTypes Ingress and Egress. Ingress comes only from the namespace whose `kubernetes.io/metadata.name` is `networkPolicy.runnersNamespace`, on the container port. Egress goes only to DNS (port 53, UDP and TCP).
- The Deployment and Service names are `simpleerp-devops`.
- The umbrella `infra/helm/Chart.yaml` depends on `devops` with condition `devops.enabled`, and `infra/helm/values.yaml` sets `devops.enabled: false`. Rendering the umbrella with default values gives no devops resource; with `--set devops.enabled=true` it does.
- Every value a template reads is written out in the chart's values, and templates read values only by full paths.

### <a id="k09"></a>K09: Copy domain models, enums and exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11), [K13](#k13), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/copies/__init__.py`
- `backend/devops/src/erp_devops/models/company_profiles/company_profile.py`
- `backend/devops/src/erp_devops/models/company_snapshots/company_snapshot.py`
- `backend/devops/src/erp_devops/models/masked_copies/masked_copy.py`
- `backend/devops/src/erp_devops/models/copies/copy_read.py`
- `backend/devops/src/erp_devops/models/copies/enums/`
- `backend/devops/src/erp_devops/models/copies/exceptions/`
- `backend/devops/src/erp_devops/models/copies/enums.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/company_profiles/test_company_profile.py backend/devops/tests/models/company_snapshots/test_company_snapshot.py backend/devops/tests/models/masked_copies/test_masked_copy.py backend/devops/tests/models/copies/test_copy_read.py backend/devops/tests/models/copies/enums -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models/copies` passes, and `uv run mypy backend/devops/src` reports no error in these files.

**Brief:**

Implement the copy domain models that K01's tests specify, in `backend/devops/src/erp_devops/models/copies/`: `CompanyProfile`, `CompanySnapshot`, `MaskedCopy` (its model validator refuses content on a copy that is not ready) and `CopyRead` (a refused read needs a reason). Also implement the enums `CopyState`, `CopyTool` and `ReadOutcome` in `enums/`, re-exported by its `__init__.py`, and every exception in `exceptions/`, re-exported through a sorted `__all__`. Keep at most five Python files per folder: dispatch the exceptions into one sub-folder per model (for example `exceptions/masked_copy/`). Read the tests in `backend/devops/tests/models/copies/` (test_company_profile.py, test_company_snapshot.py, test_masked_copy.py, test_copy_read.py, enums/) and make them pass without changing them; a wrong test goes back to its owner (TKT-19). Follow AGENT.md: one class per file, `Field(description=...)` and a `validate_<field>` `mode=before` validator raising its own exception for every field, `extra=forbid`, `frozen=True` where the tests need it, `Optional`/`List`/`Dict` with no `|`, Google docstrings, no logging in models, and `JsonValue` for raw input. Specifications applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Service skeleton by T1.06 (uv package `devops`).

### <a id="k10"></a>K10: Masking catalog, copies configuration and conf files

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K14](#k14), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/masking/`
- `backend/devops/src/erp_devops/models/config/copies/`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/config/exceptions/`
- `backend/devops/conf/app.yaml`
- `backend/devops/conf/catalogs/masking.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/masking backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models` and `uv run mypy backend/devops/src` pass on these files.

**Brief:**

Implement, to K02's tests (`backend/devops/tests/models/masking/`, `tests/models/config/copies/`, `tests/models/config/test_devops_config.py`, `tests/conf/test_copies_conf.py`):
- `MaskingRules` and `MaskingCatalog` (a `YamlCatalog` subclass with `rules_for(country)`, and `UNREADABLE = SEMaskingCatalogUnreadable`, a subclass of `SEYamlCatalogUnreadable`) in `erp_devops/models/masking/`, with their exceptions.
- `CopiesConfig` in `erp_devops/models/config/copies/`, with its exceptions.
- The `copies: CopiesConfig` section on T1.06's root `DevopsConfig`, in `models/config/devops_config.py` (assumed name; if T1.06 named it otherwise, change that file and report it). Add a root-config exception under `models/config/exceptions/` only if the section needs one.
- The `copies:` section of `backend/devops/conf/app.yaml`, with every default written out.
- `backend/devops/conf/catalogs/masking.yaml`, with `mask: "[masked]"`, `countries: {}` and a `default` holding the personal-data fields (at least name, first_name, last_name, email, phone, address, iban, bic, birth_date), the secret fields (at least password, token, api_key, secret) and the `text_patterns` for email addresses, phone numbers, IBANs and `Bearer` tokens that the tests check. Write each pattern so that it compiles in Python `re`.
No data is hard-coded in Python: the lists live in the catalog and the health sectors (`SC09`) in the configuration. Follow AGENT.md: Pydantic models, Data and enums, Exceptions, Typing, and no `|`. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md): the per-country entries come with the country packs (T11, P2), and the catalog falls back to `default` until then; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md): `health_data_sectors` and `hds_certified_path`, false by default; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k12"></a>K12: Helm chart devops for the isolated cluster, in the umbrella and off by default

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K08](#k08) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `infra/helm/charts/devops/`
- `infra/helm/Chart.yaml`
- `infra/helm/values.yaml`

**Done when:** `uv run pytest tests/infra/helm -n 2` passes. `helm lint --strict --set global.image.tag=abc1234 infra/helm/charts/devops` and `helm lint --strict --set global.image.tag=abc1234 infra/helm` pass. `bash .github/scripts/check_helm.sh infra/helm abc1234 <scratch dir>` exits 0 where helm and kubeconform are installed. Remove the scratch dir afterwards.

**Brief:**

Build the Helm sub-chart `infra/helm/charts/devops/` to K08's tests (`tests/infra/helm/devops/`), in the style of `infra/helm/charts/platform/`. Its files: `Chart.yaml`, `values.yaml` with every default written out and commented, `.helmignore`, and in `templates/`: `_helpers.tpl`, `deployment.yaml`, `service.yaml`, `serviceaccount.yaml` and `networkpolicy.yaml`.
- The Deployment runs the `devops` image (`<global.image.prefix>-devops:<tag or appVersion>`) on containerPort 8000, with liveness and readiness probes on `probe.path` (`/v1/health`, T1.06's health route, assumed).
- The pod sets `automountServiceAccountToken: false` and uses its own ServiceAccount, which also sets it false. Render no RBAC object at all: the copy service has no right on any namespace, so it can never read the live namespace (D442).
- The source export volume is mounted read-only: an emptyDir when `source.claimName` is empty, else that PVC. A writable emptyDir is mounted for `copies`.
- The NetworkPolicy lets in only traffic from the namespace named `networkPolicy.runnersNamespace` (default `runners`; set it to T1.01's runners namespace at install), on the service port. It lets out only DNS (port 53 UDP and TCP).
- The Service is a ClusterIP. No Secret, and no key naming a secret.
Add `devops` to the umbrella `infra/helm/Chart.yaml` dependencies (version 0.1.0, condition `devops.enabled`), and `devops: enabled: false` to `infra/helm/values.yaml`, with a comment saying it is the closed DevOps service of the isolated cluster, never installed with a customer's SimpleERP. The existing `tests/infra/helm/` tests must keep passing. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The image comes from T1.06's `backend/devops/Dockerfile`. Do not change the tests; report a wrong one (TKT-19).

### <a id="k11"></a>K11: Copies API body models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/copies/api/`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/copies/api -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models/copies/api` and `uv run mypy backend/devops/src` pass on these files.

**Brief:**

Implement, in `backend/devops/src/erp_devops/models/copies/api/`, the HTTP body models that K06's tests specify (`backend/devops/tests/models/copies/api/`). They are `RefreshRequest`, `CopySummary` (using K09's `CopyState`), `McpServerEntry` and `McpConfig`. `McpConfig` serialises `mcp_servers` under the alias `mcpServers`, so its JSON is the file `claude --mcp-config` reads. Put their exceptions in `api/exceptions/`, re-exported by its `__init__.py`. Each folder holds at most five Python files. Follow AGENT.md: Pydantic models, a validator per field, `extra=forbid`, no `|`, Google docstrings. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), under which the masked copy is given to the job as an MCP server through `--mcp-config`; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k13"></a>K13: Copy storage: company source, masked copies and read audit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09) | [K15](#k15), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copies/`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/copies -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/storage/copies` and `uv run mypy backend/devops/src` pass on these files.

**Brief:**

Implement, in `backend/devops/src/erp_devops/storage/copies/`, the three repositories that K03's tests specify (`backend/devops/tests/storage/copies/`):
- `CompanySourceRepository` (`profile`, `snapshot`): the only reader of the company's live data, from `<source_dir>/<company_id>.json`.
- `MaskedCopyRepository` (`save`, `get`): one JSON file per run in `copies_dir`.
- `CopyReadAuditRepository` (`append`, `reads`): an append-only JSON-lines audit of every read.
Put the exceptions in `exceptions/` (`SECopyStorageError`, `SECompanySourceNotFoundError`, `SECopyStorageUnreadableError`), re-exported by its `__init__.py`. The storage layer only reads and writes, and holds no business rule: masking and the health-data check live in the service layer. Follow AGENT.md: the logger as last constructor argument; DEBUG for steps, INFO for what was done, ERROR just before raising; never log a record's value (log ids and counts only); `encoding="utf-8"`; keep the cause with `from error`; no `|`. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which every read is audited, and BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k14"></a>K14: Masker and health-data check (service)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K09](#k09), [K10](#k10) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/masking/`
- `backend/devops/src/erp_devops/service/eligibility/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/masking backend/devops/tests/service/eligibility -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/service` and `uv run mypy backend/devops/src` pass on these files.

**Brief:**

Implement the two classes that K04's tests specify (`backend/devops/tests/service/masker/test_masker.py`, `tests/service/eligibility/test_health_data_guard.py`):
- `erp_devops.service.masking.masker.Masker`, with `mask(snapshot, run_id, refreshed_at) -> MaskedCopy` and `mask_value(country, value) -> JsonValue`. It applies `catalog.rules_for(country)` three ways: (1) personal-data and secret fields matched by name, case-insensitively, at any depth; (2) the values of those fields wherever they appear in free text; (3) `text_patterns`. Ids, amounts and metrics are kept.
- `erp_devops.service.eligibility.health_data_guard.HealthDataGuard.allows(profile)`. It returns False for unknown sectors, and False for a health sector unless `hds_certified_path` is set.
Follow AGENT.md: one class per file, logger last, Google docstrings, no `|`. Log decisions at DEBUG and outcomes at INFO, counting the fields masked but never logging a value. Log a held company at WARNING, naming only its id and that it goes to a person. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md) and D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k20"></a>K20: READMEs of infra/helm and infra

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K12](#k12) | none |

**Files** (only this task may change them in its wave):

- `infra/helm/README.md`
- `infra/helm/.graphify/`
- `infra/README.md`
- `infra/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra` each print nothing.

**Brief:**

Update `infra/helm/README.md` and `infra/README.md` for the new sub-chart `infra/helm/charts/devops`, keeping the shape of the root README (`readme` skill, `.claude/skills/readme/`; TKT-29; AGENT.md "READMEs").
- Status, Overview and Mermaid: the umbrella now lists `devops`, off by default (`devops.enabled: false`). It is the closed DevOps service of the isolated cluster, never installed with a customer's SimpleERP (D442, docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md).
- How it works: the devops pod has no Kubernetes API right (no RBAC object, no mounted token), mounts its source export read-only, and is reached only from the runners' namespace while reaching only DNS. This keeps it read-only and away from the live namespace (REQ-T09-07, docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md; BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md).
- Configuration: the values `devops.enabled`, `source.claimName` and `networkPolicy.runnersNamespace`.
- Structure: the tree with `charts/devops/`.
Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py graph --folder infra`. Write plain British English with no em dashes, and invent nothing (TKT-8).

### <a id="k15"></a>K15: Refresh job, its factory, the read service and the service assembly

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K13](#k13), [K14](#k14) | [K16](#k16), [K17](#k17), [K21](#k21), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/copies/`
- `backend/devops/src/erp_devops/service/factories/__init__.py`
- `backend/devops/src/erp_devops/service/factories/copies/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/service` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement, to K05's tests (`backend/devops/tests/service/copies/`, `tests/service/factories/copies/`):
- `CopyRefreshJob`, an `AsyncRunnable` of `erp_lifecycle` with only `initialize`, `run` and `close`, whose results are read from the `state` and `copy` attributes. It runs: profile, then the health-data check; then either a held record for a person with no snapshot read, or snapshot, mask and save. A missing source saves a `failed` record and raises `SECopyRefreshFailedError`.
- `CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob])` in `service/factories/copies/`. The factory is the only place that calls the job's constructor. Create `service/factories/__init__.py` if T1.06 has none, and leave it as it is otherwise.
- `CopyReadService`, with `copy_of` and `read`. `read` refuses any tool that is not a `CopyTool`, a run without a copy, a copy that is not ready, another company and an unknown browse page. It audits every read, served or refused, through `CopyReadAuditRepository`, and masks every answer again with `Masker.mask_value`.
- `CopyServices(config: CopiesConfig)`, the service-layer assembly the api layer uses, since api never imports storage. It loads the masking catalog and builds the repositories, the guard and the masker, then exposes the `read_service` property and `refresh_factory(run_id, company_id)`.
- The exceptions in `service/copies/exceptions/`: `SECopyError`, `SECopyNotFoundError`, `SECopyReadRefusedError`, `SECopyRefreshFailedError`.
Follow AGENT.md: Lifecycle and factories, at most five files per folder, logger last, an ERROR log just before each raise, a WARNING for a refused read naming the run, the tool and the reason but never a value, and no `|`. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k16"></a>K16: Copies HTTP router (refresh, status, mcp-config)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K06](#k06), [K11](#k11), [K15](#k15) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/copies/`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/copies/test_copy_router.py -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/copies` and `uv run mypy backend/devops/src` pass on these files.

**Brief:**

Implement `erp_devops.api.v1.copies.copies_router.CopiesRouter(services: CopyServices, logger=None)` and its `Depends` providers in `backend/devops/src/erp_devops/api/v1/copies/`, to K06's router tests (`backend/devops/tests/api/v1/copies/test_copy_router.py`). The `router` property returns an `APIRouter` with prefix `/v1/copies`:
- `POST` with a `RefreshRequest` runs the job built by `services.refresh_factory(...).create()` with `execute()`, and answers a `CopySummary` (ready, or held_for_person for a health or unknown-sector company). An unknown company answers 404.
- `GET /{run_id}` answers the `CopySummary`, or 404.
- `GET /{run_id}/mcp-config` answers the `McpConfig` with one server `simpleerp-copy`: type http, url `<request base url>mcp/`, header `X-SimpleERP-Run` set to the run id. It answers 409 when the copy is not ready, and 404 for an unknown run.
Route no other method. The api layer imports `service` and `models` only, never `storage`, and holds no business rule. Answer errors in the problem format of T1.06's exception handler if it exists, with messages that name no personal value. Follow AGENT.md (Layout, Logging, Typing, no `|`). Do not touch `api/app_factory.py`: K18 wires the router. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), on `--mcp-config`; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which the request goes to a person; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k17"></a>K17: Read-only MCP server of the copy, and its dependency

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K15](#k15) | [K18](#k18), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/mcp/`
- `backend/devops/pyproject.toml`
- `uv.lock`

**Done when:** `uv lock --check` passes. `uv run --package devops pytest backend/devops/tests/api/mcp -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/mcp` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement `erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(read_service: CopyReadService, logger=None)` in `backend/devops/src/erp_devops/api/mcp/`, to K07's tests (`backend/devops/tests/api/mcp/`). Build it on the official `mcp` Python SDK: add `mcp` to the dependencies of `backend/devops/pyproject.toml`, then run `uv lock` to update `uv.lock`.
- `asgi_app()` returns the streamable HTTP application, stateless and with JSON responses, served at its root and mounted at `/mcp` by K18.
- `lifespan()` returns the async context manager of the session manager. Do not name a method `start`, `stop` or `run` (AGENT.md conventions).
- Register exactly the five `CopyTool` tools as bound methods (no nested function, no module-level server), each with a `company_id` argument (`copy_browse` also takes an optional `page`) and the annotation `readOnlyHint: true`.
- Read the run from the `X-SimpleERP-Run` header of the request. Answer every call from `read_service.read(...)`.
- Turn `SECopyReadRefusedError`, and any call of an unknown or write tool, into an MCP tool error. Route unknown tools through `read_service.read` too, so that they are audited as refused (REQ-T09-07). A missing header is refused.
The MCP server is in the api layer and calls only the service layer. Follow AGENT.md (File shape, Logging without values, Typing, no `|`, `object` only where the SDK forces it). Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), "a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy ... and a browser on that copy"; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md). Report the SDK version you pinned and why. Do not change the tests; report a wrong one (TKT-19).

### <a id="k18"></a>K18: Wire the copies router and the MCP server into the devops application

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K06](#k06), [K10](#k10), [K16](#k16), [K17](#k17), [K22](#k22) | [K19](#k19), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/app_lifespan.py`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/test_app_lifespan.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes in full. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions -n 2` passes. Served from its folder with `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000`, the application answers on `/openapi.json` with the `/v1/copies` paths.

**Brief:**

Wire T1.20 into `AppFactory.build()` of T1.06's application factory `backend/devops/src/erp_devops/api/app_factory.py`. Steps:
- Build one `CopyServices(config.copies)`.
- Include `CopiesRouter(services).router`.
- Mount `CopyMcpServer(services.read_service).asgi_app()` at `/mcp`, and enter its `lifespan()` inside the application's lifespan (`AppLifespan`, `backend/devops/src/erp_devops/api/app_lifespan.py`), so that the session manager starts with the application and stops with it.
The api layer imports only `service` and `models`. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count. Make K06's wiring test `backend/devops/tests/api/v1/copies/test_copy_wiring.py` pass. It runs end to end on the seeded company of the laptop profile (acceptance criterion 7): refresh, mcp-config, an MCP read masked and audited, and a health company held for a person. Follow AGENT.md (Layout, Lifecycle, Logging). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests; report a wrong one (TKT-19).

### <a id="k19"></a>K19: READMEs of backend/devops and backend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K18](#k18) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/README.md`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` each print nothing.

**Brief:**

Update the README of `backend/devops` (written by T1.06), then that of `backend`, to the shape of the root README with the `readme` skill (`.claude/skills/readme/`), as TKT-29 and AGENT.md "READMEs" require. In `backend/devops/README.md`, explain T1.20's masked copy and its MCP server:
- Business logic: the agents read only a masked copy of the reporting company, never the live namespace (D442, docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md; BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Personal data and secrets are masked, by the country's rules (BR-F25-01, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md). A health-data company is never copied and goes to a person (BR-F25-13, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). Writes are refused and reads audited (REQ-T09-07, docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). This serves UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).
- How it works, step by step, each step linked to its file: the refresh request, the health-data check, the source snapshot, the masking, the saved copy, the mcp-config, the five MCP tools, the run header and the read audit. Include a Mermaid diagram.
- Configuration: the `copies` section and `conf/catalogs/masking.yaml`.
- Structure: the tree.
- Usage: the endpoints and `--mcp-config`.
Say what comes later: the bug job (T1.21), hosted companies' sources, and the country-specific lists (T11). Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for each of the two folders. Write plain British English with no em dashes, and invent nothing (TKT-8). Also describe erp_devops/lifecycle/ (the closed service's own Runnable, AsyncRunnable and RunnableFactory, kept apart from the AGPL erp_lifecycle by D388) in the README's structure and how it works.

### <a id="k21"></a>K21: One singular CopyRepository in storage/copy/ instead of the three repositories of storage/copies/ (plan change asked by the person)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K03](#k03), [K05](#k05), [K07](#k07), [K13](#k13), [K15](#k15), [K17](#k17), [K18](#k18), [K19](#k19) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copies/`
- `backend/devops/src/erp_devops/storage/copy/`
- `backend/devops/src/erp_devops/service/copies/`
- `backend/devops/src/erp_devops/service/factories/copies/`
- `backend/devops/src/erp_devops/api/mcp/`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/tests/storage/copies/`
- `backend/devops/tests/storage/copy/`
- `backend/devops/tests/service/copies/`
- `backend/devops/tests/service/factories/copies/`
- `backend/devops/tests/api/mcp/`
- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/.graphify/`
- `backend/devops/src/erp_devops/api/v1/copies/copy_router.py`
- `backend/devops/tests/models/copies/enums/`
- `backend/devops/tests/models/copies/test_enums.py`

**Done when:** `ls backend/devops/src/erp_devops/storage/copies` fails; `grep -rn 'CompanySourceRepository\|MaskedCopyRepository\|CopyReadAuditRepository\|storage.copies' backend/devops` prints nothing; storage/copy/copy_repository.py holds the one class CopyRepository; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing.

**Brief:**

Ticket T1.20 (docs/tickets/T1.20/TICKET.md), plan change asked by the person on 2026-12-01: every repository of backend/devops/src/erp_devops/storage/copies/ is merged into ONE singular file and ONE singular class. Today the folder holds three: CompanySourceRepository (company_source_repository.py: profile, snapshot, reading the live company data), MaskedCopyRepository (masked_copy_repository.py: save, get, one masked copy per run) and CopyReadAuditRepository (copy_read_audit_repository.py: append, reads, the record of every read). Replace them with one class `CopyRepository` in backend/devops/src/erp_devops/storage/copy/copy.py (singular entity folder, as storage/agent_run/ and storage/request/), with its error family in storage/copy/exceptions/copy_storage_errors.py (the SECopyStorageError family, moved). Build it like the other devops repositories (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, and storage/request/request_repository.py): it subclasses erp_devops' BaseRepository for the masked copy (create = save a copy, read = get the copy of a run, list as the base allows, the operations it does not support raising SEOperationNotSupportedError through _unsupported), and keeps the live-source reads and the read records as named commands of the same class, listed in its Notes; its constructor takes the source folder, the copies folder and the read-record path, then `logger: Optional[Logger] = None` last. Every helper under the Internal Helpers Methods banner starts with an underscore, sync methods come before async ones, and blocking file work runs in private sync helpers called through asyncio.to_thread if the methods are async. Delete storage/copies/ and its three modules, leave no second copy of any of them (no redundancy), and update every caller: service/copies/ (copy_services.py, copy_refresh_job.py, copy_read_service.py), service/factories/copies/, api/ and their tests. Merge the three test files of tests/storage/copies/ into tests/storage/copy/ (a folder of the source's name with several test classes if one file would hold more than one class, AGENT.md Tests), keeping every case they assert, and update the conftest and helpers of tests/service/copies/, tests/service/factories/copies/ and tests/api/mcp/. Update backend/devops/README.md where it names the three repositories, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Change no behaviour. Plan change approved by the person on 2026-12-01 (second): (1) CopyRepository.read is async, so CopyReadService.copy_of is async: in backend/devops/src/erp_devops/api/v1/copies/copy_router.py await it at the status and mcp_config endpoints (`copy = await self.services.read_service.copy_of(run_id)`), so test_copies_router.py and test_copies_wiring.py pass unchanged. (2) AGENT.md mirrors each enums.py by one test_enums.py with one TestEnums class, and tests/conventions/ fails on a folder named enums: merge backend/devops/tests/models/copies/enums/test_copy_state.py, test_copy_tool.py and test_read_outcome.py into backend/devops/tests/models/copies/test_enums.py (one TestEnums class, every existing assertion kept), then delete the folder tests/models/copies/enums/. Leave service/copies/copy_services.py as it is (T1.44 folds it).

### <a id="k22"></a>K22: Devops' own lifecycle bases (AsyncRunnable, RunnableFactory): the closed service no longer imports erp_lifecycle (plan change approved by the person)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K05](#k05), [K15](#k15) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/lifecycle/`
- `backend/devops/tests/lifecycle/`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`
- `backend/devops/src/erp_devops/service/factories/copy_refresh_job_factory.py`

**Done when:** `grep -rn 'erp_lifecycle' backend/devops` prints nothing; `uv run --package devops pytest backend/devops/tests -n 2` passes, test_agpl_boundary.py included; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.

**Brief:**

Ticket T1.20 (docs/tickets/T1.20/TICKET.md), plan change approved by the person on 2026-12-01. CopyRefreshJob (service/copies/copy_refresh_job.py) imports erp_lifecycle.runnables.async_runnable.AsyncRunnable and CopyRefreshJobFactory (service/factories/copies/copy_refresh_job_factory.py) imports erp_lifecycle.factories.runnable_factory.RunnableFactory. erp_lifecycle is AGPL, and the closed devops service may neither import nor link it (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), so backend/devops/tests/boundary/test_agpl_boundary.py fails. Give the closed service its own lifecycle bases, as it already has its own entity bases in erp_devops/entities/ (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md: each edition keeps its own copy, aligned in shape): create backend/devops/src/erp_devops/lifecycle/ with runnables/runnable.py (Runnable), runnables/async_runnable.py (AsyncRunnable) and factories/runnable_factory.py (RunnableFactory), written for the closed service with the same public shape as erp_lifecycle's (initialize, run, close, execute that closes whatever happens, the factory's abstract create), never copied text from the AGPL files but written from that described behaviour, one class per file, Google docstrings, the logger as last constructor argument, helpers starting with an underscore, sync methods before async ones. Point CopyRefreshJob and CopyRefreshJobFactory at these bases and change nothing else in them. Add their tests in backend/devops/tests/lifecycle/ (execute calls initialize, run and close in order, close runs when run raises, close is safe after a failed initialize). Leave no import of erp_lifecycle anywhere under backend/devops and no erp-lifecycle dependency in backend/devops/pyproject.toml.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: copy domain models and their enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/company_profiles/test_company_profile.py",
      "backend/devops/tests/models/company_snapshots/test_company_snapshot.py",
      "backend/devops/tests/models/masked_copies/test_masked_copy.py",
      "backend/devops/tests/models/copies/test_copy_read.py",
      "backend/devops/tests/models/copies/enums/test_copy_state.py",
      "backend/devops/tests/models/copies/enums/test_copy_tool.py",
      "backend/devops/tests/models/copies/enums/test_read_outcome.py"
    ],
    "brief": "Write the tests, first, of the copy domain models of T1.20 (docs/tickets/T1.20/TICKET.md). Service `backend/devops` (uv package `devops`, Python package `erp_devops`), whose skeleton T1.06 builds, laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md) and coded to AGENT.md (Tests, Pydantic models, Exceptions). Specifications applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).\n\nContracts to test. They live in `erp_devops.models.copies`, one class per file, named after the class. Exceptions are imported from `erp_devops.models.copies.exceptions`, and enums from `erp_devops.models.copies.enums`.\n- `CompanyProfile` (company_profile.py, frozen, extra forbid). `company_id: str`: stripped, not empty. `country: str`: ISO 3166 alpha-2, upper-cased. `sectors: Optional[List[str]]`: sector codes `SCnn`; `None` means unknown, and an empty list is valid. Exceptions: `SEInvalidCompanyProfileException`, `SECompanyProfileInvalidCompanyId`, `SECompanyProfileInvalidCountry`, `SECompanyProfileInvalidSectors`.\n- `CompanySnapshot` (company_snapshot.py): the live data the refresh job reads. It has the same `company_id`, `country` and `sectors` fields as `CompanyProfile`, plus: `records: Dict[str, List[Dict[str, JsonValue]]]` (record kind to records, default empty), `logs: List[str]` (default empty), `events: List[Dict[str, JsonValue]]` (default empty) and `metrics: Dict[str, float]` (default empty; bools are refused). Exceptions: `SEInvalidCompanySnapshotException` and `SECompanySnapshotInvalid<Field>` for each field.\n- `MaskedCopy` (masked_copy.py, frozen). Fields: `run_id: str` (not empty), `company_id`, `country`, `state: CopyState`, `refreshed_at: datetime` (must carry a timezone), and `records`, `logs`, `events`, `metrics` shaped as in the snapshot, each empty by default. A model validator (`mode=after`) refuses any content on a copy whose state is not `ready`, with `SEMaskedCopyContentNotReady`. Other exceptions: `SEInvalidMaskedCopyException` and `SEMaskedCopyInvalid<Field>`.\n- `CopyRead` (copy_read.py, frozen): one line of the read audit. Fields: `run_id`, `company_id`, `tool: str` (the tool name as asked, so that an unknown or write tool can be recorded; stripped, not empty), `outcome: ReadOutcome`, `read_at: datetime` (with a timezone) and `reason: Optional[str]`. A `refused` read without a reason raises `SECopyReadRefusalWithoutReason`. Other exceptions: `SEInvalidCopyReadException` and `SECopyReadInvalid<Field>`.\n- Enums (`StrEnum`, `@unique`, one file each). `CopyState`: `refreshing`, `ready`, `held_for_person`, `failed`. `CopyTool`: `copy_status`, `copy_logs`, `copy_events`, `copy_metrics`, `copy_browse`. `ReadOutcome`: `served`, `refused`.\n\nEach model gets the six tests of AGENT.md: defaults, full valid construction, `None` becomes the default, bad values refused (parametrised, each with its own exception, bools refused where a number is expected), unknown keys refused, and a round trip. Each enum gets a test of its members and values. Use one `Test<Subject>` class per file, no `__init__.py`, and sentence-like test names.",
    "done_when": "`uv run ruff check backend/devops/tests/models/copies` and `uv run ruff format --check backend/devops/tests/models/copies` pass. Running `uv run --package devops pytest backend/devops/tests/models/company_profiles/test_company_profile.py backend/devops/tests/models/company_snapshots/test_company_snapshot.py backend/devops/tests/models/masked_copies/test_masked_copy.py backend/devops/tests/models/copies/test_copy_read.py backend/devops/tests/models/copies/enums -n 2` fails only because the `erp_devops.models.copies` modules that K09 writes are missing.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: masking rules, masking catalog, copies configuration and conf files",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/masking/test_masking_rules.py",
      "backend/devops/tests/models/masking/test_masking_catalog.py",
      "backend/devops/tests/models/copies_configs/test_copies_config.py",
      "backend/devops/tests/models/devops_configs/test_devops_config.py",
      "backend/devops/tests/conf/test_copies_conf.py"
    ],
    "brief": "Write the tests, first, of the masking and configuration models of T1.20 (docs/tickets/T1.20/TICKET.md). Service `backend/devops` (uv package `devops`, Python package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Pydantic models, Data and enums, Tests). Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), which says personal data and secrets are masked; BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), which says the masking follows the company's country; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), for the health-data sectors and the HDS exception; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).\n\nContracts:\n- `erp_devops.models.masking.masking_rules.MaskingRules` (frozen, extra forbid). `personal_data_fields: List[str]`, `secret_fields: List[str]` (field names, stripped, lower-cased, not empty) and `text_patterns: List[str]` (each must compile as a Python regex, else `SEMaskingRulesInvalidTextPatterns`). Other exceptions: `SEInvalidMaskingRulesException` and `SEMaskingRulesInvalid<Field>`, from `erp_devops.models.masking.exceptions`.\n- `erp_devops.models.masking.masking_catalog.MaskingCatalog` subclasses `YamlCatalog` (erp_models.catalogs.yaml_catalogs.yaml_catalog). Fields: `mask: str` (not empty, the replacement text), `default: MaskingRules` and `countries: Dict[str, MaskingRules]` (keys ISO alpha-2, upper-case, default empty). `rules_for(country: str) -> MaskingRules` returns the country's entry, else `default`. `UNREADABLE` is `SEMaskingCatalogUnreadable`, a subclass of `SEYamlCatalogUnreadable`. Test `load` on a file in tmp_path, on a missing file and on a non-mapping.\n- `erp_devops.models.config.copies.copies_config.CopiesConfig` (extra forbid, validate_default). Fields and defaults: `source_dir: Path = data/sources`, `copies_dir: Path = data/copies`, `audit_path: Path = data/audit/copy_reads.jsonl`, `masking_catalog_path: Path = conf/catalogs/masking.yaml`, `health_data_sectors: List[str] = [\"SC09\"]` (not empty, each `SCnn`) and `hds_certified_path: bool = False` (only a real bool is accepted). Exceptions come from `erp_devops.models.config.copies.exceptions`.\n- T1.06's root configuration model, assumed to be `erp_devops.models.config.devops_config.DevopsConfig` (if T1.06 named it otherwise, change the test file of that model and report it), gains `copies: CopiesConfig` with its default. Update its existing test so that the defaults and the round trip include the section.\n- `test_copies_conf.py` (`TestCopiesConf`). `backend/devops/conf/app.yaml` writes out the `copies` section with every default. `conf/catalogs/masking.yaml` loads with `MaskingCatalog.load`. Its `default` lists at least these personal-data fields: name, first_name, last_name, email, phone, address, iban, bic, birth_date. It lists at least these secret fields: password, token, api_key, secret. Its `text_patterns` match an email address, a phone number written like `+33 6 12 34 56 78`, an IBAN like `FR7630006000011234567890189` and a `Bearer <token>`. Its `countries` is a mapping: country-specific lists come with the country packs (T11, P2).\n\nGive every model the six tests of AGENT.md. Use one `Test<Subject>` class per file.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the five test files. `uv run --package devops pytest backend/devops/tests/models/masking backend/devops/tests/models/config backend/devops/tests/conf/test_copies_conf.py -n 2` fails only because the modules and conf files that K10 writes are missing.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: copy storage repositories and the seeded-company fixtures",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/copies/test_company_source_repository.py",
      "backend/devops/tests/storage/copies/test_masked_copy_repository.py",
      "backend/devops/tests/storage/copies/test_copy_read_audit_repository.py",
      "backend/devops/tests/fixtures/companies/seeded_company.json",
      "backend/devops/tests/fixtures/companies/health_practice.json",
      "backend/devops/tests/fixtures/companies/unknown_sectors.json"
    ],
    "brief": "Write the storage tests of T1.20 (docs/tickets/T1.20/TICKET.md) and the seeded-company fixtures that every T1.20 test uses. Acceptance criterion 7 says the tests run on a seeded company of the laptop profile. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Tests: real files in tmp_path, no mocks). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), under which only the refresh job reads the live source and the agents read only copies; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which every read is audited; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md).\n\nFixtures: one `CompanySnapshot` JSON each, using the K01 contract (company_id, country, sectors, records, logs, events, metrics). Other tasks rely on exactly this content.\n- `seeded_company.json`: company_id `C-laptop-seeded`, country `FR`, sectors [`SC03`]. records: customers [{id `CU-1`, name `Jeanne Martin`, email `jeanne.martin@example.fr`, phone `+33 6 12 34 56 78`, iban `FR7630006000011234567890189`, balance 1250.5}] and users [{id `U-1`, name `Paul Durand`, email `paul.durand@example.fr`, api_key `sk-test-0123456789abcdef`}]. logs: [`2027-03-01T10:00:00Z ERROR invoice INV-42 failed for jeanne.martin@example.fr`, `2027-03-01T10:00:01Z DEBUG Authorization: Bearer eyJhbGciOi.test.token`]. events: [{kind `invoice.failed`, at `2027-03-01T10:00:00Z`, detail `Customer Jeanne Martin, IBAN FR7630006000011234567890189`}]. metrics: {http_requests_per_minute 12.0, error_rate 0.02}.\n- `health_practice.json`: company_id `C-laptop-health`, country `FR`, sectors [`SC09`], records {patients: [{id `PA-1`, name `Luc Bernard`, email `luc.bernard@example.fr`}]}.\n- `unknown_sectors.json`: company_id `C-laptop-unknown`, country `FR`, sectors null, records {customers: [{id `CU-9`, name `Anne Petit`}]}.\n\nContracts. They live in `erp_devops.storage.copies`, with exceptions from `erp_devops.storage.copies.exceptions`: base `SECopyStorageError`, plus `SECompanySourceNotFoundError` and `SECopyStorageUnreadableError`.\n- `company_source_repository.CompanySourceRepository(source_dir: Path, logger=None)`. `profile(company_id) -> CompanyProfile` reads only company_id, country and sectors of `<source_dir>/<company_id>.json`. `snapshot(company_id) -> CompanySnapshot` reads the whole file. A missing file raises `SECompanySourceNotFoundError`. Invalid JSON, or content the model refuses, raises `SECopyStorageUnreadableError`.\n- `masked_copy_repository.MaskedCopyRepository(copies_dir: Path, logger=None)`. `save(copy: MaskedCopy) -> None` writes `<copies_dir>/<run_id>.json` and creates the folder if needed; a second save for the same run replaces the first. `get(run_id) -> Optional[MaskedCopy]` returns `None` for an unknown run. An unreadable file raises `SECopyStorageUnreadableError`.\n- `copy_read_audit_repository.CopyReadAuditRepository(audit_path: Path, logger=None)`. `append(read: CopyRead) -> None` adds one JSON line and never rewrites earlier lines (test that the earlier bytes are unchanged). `reads(run_id: Optional[str] = None) -> List[CopyRead]` returns the reads in order, filtered by run.\n\nCopy the fixtures into tmp_path in the tests. One `Test<Subject>` class per file.",
    "done_when": "The three fixture files parse as JSON with the content above. `uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/storage/copies`. `uv run --package devops pytest backend/devops/tests/storage/copies -n 2` fails only because the modules of K09 and K13 are missing.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: masker and health-data check",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/masker/test_masker.py",
      "backend/devops/tests/service/health_data_guard/test_health_data_guard.py"
    ],
    "brief": "Write the service tests of the masking and of the health-data check of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 2, 5 and 6. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), under which personal data and secrets are masked; BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), under which the rules follow the company's country; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which a health-data company is excluded unless the path is HDS-certified; UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), acceptance criteria 1 and 3.\n\nContracts. Models come from K01 (`erp_devops.models.copies`) and K02 (`erp_devops.models.masking`).\n- `erp_devops.service.masking.masker.Masker(catalog: MaskingCatalog, logger=None)`. `mask(snapshot: CompanySnapshot, run_id: str, refreshed_at: datetime) -> MaskedCopy` returns a copy in state `ready`, using `catalog.rules_for(snapshot.country)`. Masking works three ways: (1) the value of every field named in `personal_data_fields` or `secret_fields` (key matched case-insensitively, at any depth of records and events) becomes `catalog.mask`; (2) in every string of records, logs and events, each value of such a field found in the snapshot is replaced by the mask; (3) every match of `text_patterns` is replaced by the mask. Ids, amounts and metrics are kept. `mask_value(country: str, value: JsonValue) -> JsonValue` applies (1) and (3) to any value, for masking again on read.\n- `erp_devops.service.eligibility.health_data_guard.HealthDataGuard(health_data_sectors: List[str], hds_certified_path: bool, logger=None)`. `allows(profile: CompanyProfile) -> bool` is False when sectors are unknown (`None`), even with an HDS-certified path. It is False when a sector is in health_data_sectors and the path is not certified. It is True for a company with no health sector, and True for a health company when `hds_certified_path` is True.\n\nTests. Build the catalogs in the test with `MaskingCatalog.model_validate`, and add one test that loads the service's real `conf/catalogs/masking.yaml`. Use the seeded fixture `backend/devops/tests/fixtures/companies/seeded_company.json` (written by K03; content: company `C-laptop-seeded`, FR, SC03, customers with name `Jeanne Martin`, email `jeanne.martin@example.fr`, phone `+33 6 12 34 56 78`, iban `FR7630006000011234567890189`, balance 1250.5; users with name `Paul Durand`, email `paul.durand@example.fr`, api_key `sk-test-0123456789abcdef`; logs naming `jeanne.martin@example.fr` and `Bearer eyJhbGciOi.test.token`; an event detail naming `Jeanne Martin` and the IBAN; metrics). Assert that none of these personal or secret values appears anywhere in the serialised masked copy, and that `CU-1`, `U-1`, `INV-42`, 1250.5 and the metrics stay. For country rules, use a catalog whose `FR` entry also masks `balance`: an FR company has its balance masked, and a `DE` company falls back to `default` and keeps it. For the guard, test a health company with and without HDS, a company with unknown sectors, and a company with no health sector.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on both files. `uv run --package devops pytest backend/devops/tests/service/masking backend/devops/tests/service/eligibility -n 2` fails only because the modules of K09, K10 and K14 are missing.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: refresh job, its factory, the read service and the service assembly",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/jobs/test_copy_refresh_job.py",
      "backend/devops/tests/service/copy_read/test_copy_read.py",
      "backend/devops/tests/service/assemblies/test_copy_services.py",
      "backend/devops/tests/service/copy_read/test_copy_read.py",
      "backend/devops/tests/service/factories/test_copy_refresh_job_factory.py"
    ],
    "brief": "Write the service tests of the refresh job and of the read service of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 1 to 5 and 7. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Lifecycle and factories, Tests). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), under which the copy is refreshed for a run and is never the live namespace; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), under which another customer's data is refused; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which there is no copy and the request goes to a person; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which a write is refused and a read is audited; UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md); D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md).\n\nThe tests build real repositories in tmp_path (`CompanySourceRepository`, `MaskedCopyRepository` and `CopyReadAuditRepository` of K03's contract), the real `Masker` and `HealthDataGuard` of K04's contract, and the fixtures `backend/devops/tests/fixtures/companies/{seeded_company,health_practice,unknown_sectors}.json` (company ids `C-laptop-seeded`, `C-laptop-health`, `C-laptop-unknown`; personal values listed in K03). Put the shared fixtures in conftest.py.\n\nContracts. Exceptions come from `erp_devops.service.copies.exceptions`: base `SECopyError`, plus `SECopyNotFoundError`, `SECopyReadRefusedError` and `SECopyRefreshFailedError`.\n- `erp_devops.service.copies.copy_refresh_job.CopyRefreshJob(AsyncRunnable)`, constructed with (run_id, company_id, source, copies, guard, masker, logger=None). After `await job.execute()`, it exposes the `state: CopyState` and `copy: Optional[MaskedCopy]` attributes. An allowed company gets a `ready`, masked copy saved for the run, with `refreshed_at` timezone-aware. A health company, or one with unknown sectors, gets a `held_for_person` record saved with no records, logs, events or metrics: no copy, and none of its fixture values in the saved file. An unknown company gets a `failed` record saved and `SECopyRefreshFailedError` raised. Refreshing the same run again replaces the copy.\n- `erp_devops.service.factories.copies.copy_refresh_job_factory.CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob])` takes the same inputs. `create()` returns a new job, not yet initialised, at each call.\n- `erp_devops.service.copies.copy_read_service.CopyReadService(copies, audit, masker, logger=None)`. `copy_of(run_id) -> MaskedCopy` raises `SECopyNotFoundError` for an unknown run. `read(run_id: str, tool: str, company_id: str, page: Optional[str] = None) -> JsonValue` raises `SECopyReadRefusedError` and appends one `refused` CopyRead, with its reason, when the tool is not a `CopyTool` value (`write_record`, `delete_copy`, `exec`: any write or unknown tool), the run has no copy, the copy is not `ready`, `company_id` is not the copy's company, or a browse page is not a record kind. A served read appends one `served` CopyRead and returns: for `copy_status`, {run_id, company_id, state, refreshed_at}; for `copy_logs`, the log lines; for `copy_events`, the events; for `copy_metrics`, the metrics; for `copy_browse`, the list of record kinds when page is None, else that kind's records. Every answer goes through `masker.mask_value` again. Assert that no personal value of the fixtures appears in any answer.\n- `erp_devops.service.copies.copy_services.CopyServices(config: CopiesConfig, logger=None)` is the service-layer assembly that the api layer calls, since api never imports storage. It loads `MaskingCatalog` from `config.masking_catalog_path` and builds the repositories and the guard. `read_service` is a property that returns the same `CopyReadService` each time. `refresh_factory(run_id, company_id) -> CopyRefreshJobFactory` builds a factory. Test it with a `CopiesConfig` pointing at tmp_path and at the service's `conf/catalogs/masking.yaml` by absolute path.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/service/copies` and `backend/devops/tests/service/factories/copies`. Their pytest run fails only because the modules of K09, K10, K13, K14 and K15 are missing.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: copies HTTP API, its body models and its wiring",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/refresh/test_refresh.py",
      "backend/devops/tests/models/copies/api/test_copy_summary.py",
      "backend/devops/tests/models/mcp_server_entries/test_mcp_server_entry.py",
      "backend/devops/tests/models/mcp_configs/test_mcp_config.py",
      "backend/devops/tests/api/v1/copies/test_copy_router.py",
      "backend/devops/tests/api/v1/copies/test_copy_wiring.py",
      "backend/devops/tests/api/v1/copies/conftest.py"
    ],
    "brief": "Write the tests of the copies HTTP API of T1.20 (docs/tickets/T1.20/TICKET.md), with its body models and its wiring in the application. They cover acceptance criteria 1, 5 and 7, end to end on the seeded company. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md (Layout: api calls service only; Tests). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), under which the copy is given to the job as an MCP server through `--mcp-config`; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md).\n\nContracts.\n- Body models in `erp_devops.models.copies.api`, with exceptions from `erp_devops.models.copies.api.exceptions`. `RefreshRequest(run_id, company_id)`, both stripped and not empty. `CopySummary(run_id, company_id, state: CopyState, refreshed_at: datetime with timezone)`. `McpServerEntry(type: str, which must be \"http\"; url: str, an http or https URL; headers: Dict[str, str])`. `McpConfig(mcp_servers: Dict[str, McpServerEntry])`, serialised under the alias `mcpServers` (by_alias), which is the shape `claude --mcp-config` reads. Six model tests each.\n- `erp_devops.api.v1.copies.copies_router.CopiesRouter(services: CopyServices, logger=None)` (CopyServices is K05's contract), with a `router` property returning an `APIRouter` with prefix `/v1/copies`. `POST /v1/copies` takes a `RefreshRequest`, refreshes the copy through `services.refresh_factory(...)`, and answers 200 with a `CopySummary` whose state is `ready`, or `held_for_person` for a health or unknown-sector company. An unknown company answers 404. `GET /v1/copies/{run_id}` answers 200 with the `CopySummary`, or 404. `GET /v1/copies/{run_id}/mcp-config` answers 200 with an `McpConfig` holding one server `simpleerp-copy`: type `http`, url `<request base url>mcp/`, headers {`X-SimpleERP-Run`: run_id}. It answers 409 when the copy is not `ready`, as for a held health company, and 404 for an unknown run. PUT, PATCH and DELETE on these paths answer 405. No answer body holds a personal value of the fixtures. In test_copies_router.py, mount the router on a bare `FastAPI()`, with a `CopyServices` over a `CopiesConfig` pointing at tmp_path, the fixtures copied into its `source_dir`, and the service's `conf/catalogs/masking.yaml` by absolute path.\n- Wiring (test_copies_wiring.py). T1.06's application factory `erp_devops.api.app_factory.AppFactory(config, logger).build()`, given a `DevopsConfig` whose `copies` section points at tmp_path, serves the `/v1/copies` routes and mounts the MCP server at `/mcp`. Run end to end with `TestClient(app)` as a context manager, so that the lifespan runs: POST a refresh for `C-laptop-seeded` (ready); GET its mcp-config; then POST to `/mcp/` a JSON-RPC `tools/call` of `copy_logs` with arguments {company_id: `C-laptop-seeded`} and headers `Accept: application/json, text/event-stream` and `X-SimpleERP-Run`. The answer holds the masked log lines and no personal value. POST a refresh for `C-laptop-health`: it is `held_for_person`, and its mcp-config answers 409. Use the fixtures `backend/devops/tests/fixtures/companies/*.json` that K03 writes (contents listed in K03).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/models/copies/api` and `backend/devops/tests/api/v1/copies`. Their pytest run fails only because the modules of K11, K16 and K18 are missing.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: the read-only MCP server of the copy",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/copy_mcp_servers/test_copy_mcp_server.py",
      "backend/devops/tests/api/copy_mcp_servers/conftest.py",
      "backend/devops/tests/api/copy_mcp_servers/helpers.py"
    ],
    "brief": "Write the tests of the MCP server of T1.20 (docs/tickets/T1.20/TICKET.md), acceptance criteria 1 to 4: the job reads only the masked copy; logs and data come back masked; a write is refused; every read is audited; another customer is refused. Service `backend/devops` (package `erp_devops`, skeleton by T1.06), coded to AGENT.md. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), \"a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy ... and a browser on that copy\"; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).\n\nContract. `erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(read_service: CopyReadService, logger=None)` (CopyReadService is K05's contract), built on the official `mcp` Python SDK with the streamable HTTP transport, stateless, with JSON responses. `asgi_app()` returns the ASGI application that serves the MCP endpoint at its root, to be mounted at `/mcp`. `lifespan()` returns an async context manager that starts and stops the SDK's session manager. The server reads the run from the request header `X-SimpleERP-Run`. It lists exactly the five tools named by `CopyTool` (copy_status, copy_logs, copy_events, copy_metrics, copy_browse), each with a required `company_id: str` argument (copy_browse also takes an optional `page: str`), and each annotated `readOnlyHint: true`. A call is answered from `read_service.read(...)`. A refusal comes back as an MCP tool error (`isError: true`) or a JSON-RPC error, with a reason that names no personal value.\n\nTests. In helpers.py and conftest.py, build a real `CopyReadService` over tmp_path repositories. Hold a `ready` copy made by the real `Masker`, from `backend/devops/tests/fixtures/companies/seeded_company.json` with the service's `conf/catalogs/masking.yaml`, and a `held_for_person` record for `C-laptop-health`. Build a FastAPI app whose lifespan enters `server.lifespan()` and which mounts `server.asgi_app()` at `/mcp`, and run it with `TestClient` as a context manager. POST JSON-RPC 2.0 to `/mcp/` with `Accept: application/json, text/event-stream`. Cases:\n- `initialize` succeeds.\n- `tools/list` returns exactly the five tools, all read-only.\n- Each tool, called with the run's company, is served. Its text contains none of the fixture's personal or secret values (Jeanne Martin, jeanne.martin@example.fr, +33 6 12 34 56 78, FR7630006000011234567890189, Paul Durand, paul.durand@example.fr, sk-test-0123456789abcdef, eyJhbGciOi.test.token) and keeps `INV-42`. One `served` audit line is added per call.\n- `tools/call` of `write_record`, `delete_copy` or `exec` is refused, with one `refused` audit line naming the tool.\n- A `company_id` of another company is refused and audited.\n- A missing `X-SimpleERP-Run` header is refused.\n- The held health company's run is refused.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on `backend/devops/tests/api/mcp`. `uv run --package devops pytest backend/devops/tests/api/mcp -n 2` fails only because the modules of K15 and K17 are missing.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: the devops Helm chart of the isolated cluster",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/devops/test_devops_chart.py",
      "tests/infra/helm/devops/test_devops_values.py"
    ],
    "brief": "Write the tests of the Helm chart `infra/helm/charts/devops` of T1.20 (docs/tickets/T1.20/TICKET.md). It installs the copy service and its MCP server in the isolated cluster. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md): production is read only from a masked copy, never from the live namespace, and only GitHub and the AI gateway are reachable from the runners; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): read-only; BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Follow the style of the existing `tests/infra/helm/test_rendering.py` and `test_values.py`: one `Test<Subject>` class per file, rendering with `helm template` and skipped when helm is not on the PATH, and values read with yaml. The folder `tests/infra/helm/` already holds 4 files, so these go in the sub-folder `tests/infra/helm/devops/`.\n\nContract of the chart (K12 builds it).\n- `infra/helm/charts/devops/Chart.yaml`: name `devops`, apiVersion v2, type application, version and appVersion 0.1.0.\n- Its values write out the same defaults as the other charts (enabled true, replicaCount 1, env {}, resources {}, podSecurityContext {}, securityContext {}, nodeSelector {}, tolerations [], affinity {}, and the `global.image` block). They also set `image.name: devops`, containerPort 8000, service.port 8000, service.type ClusterIP, probe.path `/v1/health`, `source.claimName: \"\"` and `networkPolicy.runnersNamespace: runners`. No key names a secret.\n- The chart rendered alone with `--set global.image.tag=abc1234` gives exactly one Deployment, Service, ServiceAccount and NetworkPolicy. The image is `ghcr.io/gpbcom/simpleerp-devops:abc1234`.\n- The pod uses that ServiceAccount, and both the ServiceAccount and the pod set `automountServiceAccountToken: false`. No Role, RoleBinding, ClusterRole, ClusterRoleBinding or Secret is rendered: the pod has no right on any namespace.\n- The source volume is mounted with `readOnly: true`. It is an emptyDir when `source.claimName` is empty, and a persistentVolumeClaim with that claim, still read-only, when set. A `copies` volume (emptyDir) is mounted writable.\n- The NetworkPolicy selects the devops pod, with policyTypes Ingress and Egress. Ingress comes only from the namespace whose `kubernetes.io/metadata.name` is `networkPolicy.runnersNamespace`, on the container port. Egress goes only to DNS (port 53, UDP and TCP).\n- The Deployment and Service names are `simpleerp-devops`.\n- The umbrella `infra/helm/Chart.yaml` depends on `devops` with condition `devops.enabled`, and `infra/helm/values.yaml` sets `devops.enabled: false`. Rendering the umbrella with default values gives no devops resource; with `--set devops.enabled=true` it does.\n- Every value a template reads is written out in the chart's values, and templates read values only by full paths.",
    "done_when": "`uv run ruff check tests/infra/helm/devops` and `uv run ruff format --check tests/infra/helm/devops` pass. `uv run pytest tests/infra/helm/devops -n 2` fails only because the chart of K12 is missing.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Copy domain models, enums and exceptions",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/copies/__init__.py",
      "backend/devops/src/erp_devops/models/company_profiles/company_profile.py",
      "backend/devops/src/erp_devops/models/company_snapshots/company_snapshot.py",
      "backend/devops/src/erp_devops/models/masked_copies/masked_copy.py",
      "backend/devops/src/erp_devops/models/copies/copy_read.py",
      "backend/devops/src/erp_devops/models/copies/enums/",
      "backend/devops/src/erp_devops/models/copies/exceptions/",
      "backend/devops/src/erp_devops/models/copies/enums.py"
    ],
    "brief": "Implement the copy domain models that K01's tests specify, in `backend/devops/src/erp_devops/models/copies/`: `CompanyProfile`, `CompanySnapshot`, `MaskedCopy` (its model validator refuses content on a copy that is not ready) and `CopyRead` (a refused read needs a reason). Also implement the enums `CopyState`, `CopyTool` and `ReadOutcome` in `enums/`, re-exported by its `__init__.py`, and every exception in `exceptions/`, re-exported through a sorted `__all__`. Keep at most five Python files per folder: dispatch the exceptions into one sub-folder per model (for example `exceptions/masked_copy/`). Read the tests in `backend/devops/tests/models/copies/` (test_company_profile.py, test_company_snapshot.py, test_masked_copy.py, test_copy_read.py, enums/) and make them pass without changing them; a wrong test goes back to its owner (TKT-19). Follow AGENT.md: one class per file, `Field(description=...)` and a `validate_<field>` `mode=before` validator raising its own exception for every field, `extra=forbid`, `frozen=True` where the tests need it, `Optional`/`List`/`Dict` with no `|`, Google docstrings, no logging in models, and `JsonValue` for raw input. Specifications applied: E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Service skeleton by T1.06 (uv package `devops`).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/company_profiles/test_company_profile.py backend/devops/tests/models/company_snapshots/test_company_snapshot.py backend/devops/tests/models/masked_copies/test_masked_copy.py backend/devops/tests/models/copies/test_copy_read.py backend/devops/tests/models/copies/enums -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models/copies` passes, and `uv run mypy backend/devops/src` reports no error in these files.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Masking catalog, copies configuration and conf files",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/masking/",
      "backend/devops/src/erp_devops/models/config/copies/",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/config/exceptions/",
      "backend/devops/conf/app.yaml",
      "backend/devops/conf/catalogs/masking.yaml"
    ],
    "brief": "Implement, to K02's tests (`backend/devops/tests/models/masking/`, `tests/models/config/copies/`, `tests/models/config/test_devops_config.py`, `tests/conf/test_copies_conf.py`):\n- `MaskingRules` and `MaskingCatalog` (a `YamlCatalog` subclass with `rules_for(country)`, and `UNREADABLE = SEMaskingCatalogUnreadable`, a subclass of `SEYamlCatalogUnreadable`) in `erp_devops/models/masking/`, with their exceptions.\n- `CopiesConfig` in `erp_devops/models/config/copies/`, with its exceptions.\n- The `copies: CopiesConfig` section on T1.06's root `DevopsConfig`, in `models/config/devops_config.py` (assumed name; if T1.06 named it otherwise, change that file and report it). Add a root-config exception under `models/config/exceptions/` only if the section needs one.\n- The `copies:` section of `backend/devops/conf/app.yaml`, with every default written out.\n- `backend/devops/conf/catalogs/masking.yaml`, with `mask: \"[masked]\"`, `countries: {}` and a `default` holding the personal-data fields (at least name, first_name, last_name, email, phone, address, iban, bic, birth_date), the secret fields (at least password, token, api_key, secret) and the `text_patterns` for email addresses, phone numbers, IBANs and `Bearer` tokens that the tests check. Write each pattern so that it compiles in Python `re`.\nNo data is hard-coded in Python: the lists live in the catalog and the health sectors (`SC09`) in the configuration. Follow AGENT.md: Pydantic models, Data and enums, Exceptions, Typing, and no `|`. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md): the per-country entries come with the country packs (T11, P2), and the catalog falls back to `default` until then; BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md): `health_data_sectors` and `hds_certified_path`, false by default; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/masking backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models` and `uv run mypy backend/devops/src` pass on these files.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Helm chart devops for the isolated cluster, in the umbrella and off by default",
    "agent": "implementer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "infra/helm/charts/devops/",
      "infra/helm/Chart.yaml",
      "infra/helm/values.yaml"
    ],
    "brief": "Build the Helm sub-chart `infra/helm/charts/devops/` to K08's tests (`tests/infra/helm/devops/`), in the style of `infra/helm/charts/platform/`. Its files: `Chart.yaml`, `values.yaml` with every default written out and commented, `.helmignore`, and in `templates/`: `_helpers.tpl`, `deployment.yaml`, `service.yaml`, `serviceaccount.yaml` and `networkpolicy.yaml`.\n- The Deployment runs the `devops` image (`<global.image.prefix>-devops:<tag or appVersion>`) on containerPort 8000, with liveness and readiness probes on `probe.path` (`/v1/health`, T1.06's health route, assumed).\n- The pod sets `automountServiceAccountToken: false` and uses its own ServiceAccount, which also sets it false. Render no RBAC object at all: the copy service has no right on any namespace, so it can never read the live namespace (D442).\n- The source export volume is mounted read-only: an emptyDir when `source.claimName` is empty, else that PVC. A writable emptyDir is mounted for `copies`.\n- The NetworkPolicy lets in only traffic from the namespace named `networkPolicy.runnersNamespace` (default `runners`; set it to T1.01's runners namespace at install), on the service port. It lets out only DNS (port 53 UDP and TCP).\n- The Service is a ClusterIP. No Secret, and no key naming a secret.\nAdd `devops` to the umbrella `infra/helm/Chart.yaml` dependencies (version 0.1.0, condition `devops.enabled`), and `devops: enabled: false` to `infra/helm/values.yaml`, with a comment saying it is the closed DevOps service of the isolated cluster, never installed with a customer's SimpleERP. The existing `tests/infra/helm/` tests must keep passing. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The image comes from T1.06's `backend/devops/Dockerfile`. Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run pytest tests/infra/helm -n 2` passes. `helm lint --strict --set global.image.tag=abc1234 infra/helm/charts/devops` and `helm lint --strict --set global.image.tag=abc1234 infra/helm` pass. `bash .github/scripts/check_helm.sh infra/helm abc1234 <scratch dir>` exits 0 where helm and kubeconform are installed. Remove the scratch dir afterwards.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Copies API body models",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/copies/api/"
    ],
    "brief": "Implement, in `backend/devops/src/erp_devops/models/copies/api/`, the HTTP body models that K06's tests specify (`backend/devops/tests/models/copies/api/`). They are `RefreshRequest`, `CopySummary` (using K09's `CopyState`), `McpServerEntry` and `McpConfig`. `McpConfig` serialises `mcp_servers` under the alias `mcpServers`, so its JSON is the file `claude --mcp-config` reads. Put their exceptions in `api/exceptions/`, re-exported by its `__init__.py`. Each folder holds at most five Python files. Follow AGENT.md: Pydantic models, a validator per field, `extra=forbid`, no `|`, Google docstrings. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), under which the masked copy is given to the job as an MCP server through `--mcp-config`; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/copies/api -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/models/copies/api` and `uv run mypy backend/devops/src` pass on these files.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Copy storage: company source, masked copies and read audit",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/copies/"
    ],
    "brief": "Implement, in `backend/devops/src/erp_devops/storage/copies/`, the three repositories that K03's tests specify (`backend/devops/tests/storage/copies/`):\n- `CompanySourceRepository` (`profile`, `snapshot`): the only reader of the company's live data, from `<source_dir>/<company_id>.json`.\n- `MaskedCopyRepository` (`save`, `get`): one JSON file per run in `copies_dir`.\n- `CopyReadAuditRepository` (`append`, `reads`): an append-only JSON-lines audit of every read.\nPut the exceptions in `exceptions/` (`SECopyStorageError`, `SECompanySourceNotFoundError`, `SECopyStorageUnreadableError`), re-exported by its `__init__.py`. The storage layer only reads and writes, and holds no business rule: masking and the health-data check live in the service layer. Follow AGENT.md: the logger as last constructor argument; DEBUG for steps, INFO for what was done, ERROR just before raising; never log a record's value (log ids and counts only); `encoding=\"utf-8\"`; keep the cause with `from error`; no `|`. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), under which every read is audited, and BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/copies -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/storage/copies` and `uv run mypy backend/devops/src` pass on these files.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Masker and health-data check (service)",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/masking/",
      "backend/devops/src/erp_devops/service/eligibility/"
    ],
    "brief": "Implement the two classes that K04's tests specify (`backend/devops/tests/service/masker/test_masker.py`, `tests/service/eligibility/test_health_data_guard.py`):\n- `erp_devops.service.masking.masker.Masker`, with `mask(snapshot, run_id, refreshed_at) -> MaskedCopy` and `mask_value(country, value) -> JsonValue`. It applies `catalog.rules_for(country)` three ways: (1) personal-data and secret fields matched by name, case-insensitively, at any depth; (2) the values of those fields wherever they appear in free text; (3) `text_patterns`. Ids, amounts and metrics are kept.\n- `erp_devops.service.eligibility.health_data_guard.HealthDataGuard.allows(profile)`. It returns False for unknown sectors, and False for a health sector unless `hds_certified_path` is set.\nFollow AGENT.md: one class per file, logger last, Google docstrings, no `|`. Log decisions at DEBUG and outcomes at INFO, counting the fields masked but never logging a value. Log a held company at WARNING, naming only its id and that it goes to a person. Specifications applied: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md) and D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/masking backend/devops/tests/service/eligibility -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/service` and `uv run mypy backend/devops/src` pass on these files.",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "READMEs of infra/helm and infra",
    "agent": "doc-writer",
    "depends_on": [
      "K12"
    ],
    "files": [
      "infra/helm/README.md",
      "infra/helm/.graphify/",
      "infra/README.md",
      "infra/.graphify/"
    ],
    "brief": "Update `infra/helm/README.md` and `infra/README.md` for the new sub-chart `infra/helm/charts/devops`, keeping the shape of the root README (`readme` skill, `.claude/skills/readme/`; TKT-29; AGENT.md \"READMEs\").\n- Status, Overview and Mermaid: the umbrella now lists `devops`, off by default (`devops.enabled: false`). It is the closed DevOps service of the isolated cluster, never installed with a customer's SimpleERP (D442, docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md).\n- How it works: the devops pod has no Kubernetes API right (no RBAC object, no mounted token), mounts its source export read-only, and is reached only from the runners' namespace while reaching only DNS. This keeps it read-only and away from the live namespace (REQ-T09-07, docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md; BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md).\n- Configuration: the values `devops.enabled`, `source.claimName` and `networkPolicy.runnersNamespace`.\n- Structure: the tree with `charts/devops/`.\nRedraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py graph --folder infra`. Write plain British English with no em dashes, and invent nothing (TKT-8).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra` each print nothing.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Refresh job, its factory, the read service and the service assembly",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K13",
      "K14"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/copies/",
      "backend/devops/src/erp_devops/service/factories/__init__.py",
      "backend/devops/src/erp_devops/service/factories/copies/"
    ],
    "brief": "Implement, to K05's tests (`backend/devops/tests/service/copies/`, `tests/service/factories/copies/`):\n- `CopyRefreshJob`, an `AsyncRunnable` of `erp_lifecycle` with only `initialize`, `run` and `close`, whose results are read from the `state` and `copy` attributes. It runs: profile, then the health-data check; then either a held record for a person with no snapshot read, or snapshot, mask and save. A missing source saves a `failed` record and raises `SECopyRefreshFailedError`.\n- `CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob])` in `service/factories/copies/`. The factory is the only place that calls the job's constructor. Create `service/factories/__init__.py` if T1.06 has none, and leave it as it is otherwise.\n- `CopyReadService`, with `copy_of` and `read`. `read` refuses any tool that is not a `CopyTool`, a run without a copy, a copy that is not ready, another company and an unknown browse page. It audits every read, served or refused, through `CopyReadAuditRepository`, and masks every answer again with `Masker.mask_value`.\n- `CopyServices(config: CopiesConfig)`, the service-layer assembly the api layer uses, since api never imports storage. It loads the masking catalog and builds the repositories, the guard and the masker, then exposes the `read_service` property and `refresh_factory(run_id, company_id)`.\n- The exceptions in `service/copies/exceptions/`: `SECopyError`, `SECopyNotFoundError`, `SECopyReadRefusedError`, `SECopyRefreshFailedError`.\nFollow AGENT.md: Lifecycle and factories, at most five files per folder, logger last, an ERROR log just before each raise, a WARNING for a refused read naming the run, the tool and the reason but never a value, and no `|`. Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md), E-F25-07 (docs/specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/service` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Copies HTTP router (refresh, status, mcp-config)",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K11",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/copies/"
    ],
    "brief": "Implement `erp_devops.api.v1.copies.copies_router.CopiesRouter(services: CopyServices, logger=None)` and its `Depends` providers in `backend/devops/src/erp_devops/api/v1/copies/`, to K06's router tests (`backend/devops/tests/api/v1/copies/test_copy_router.py`). The `router` property returns an `APIRouter` with prefix `/v1/copies`:\n- `POST` with a `RefreshRequest` runs the job built by `services.refresh_factory(...).create()` with `execute()`, and answers a `CopySummary` (ready, or held_for_person for a health or unknown-sector company). An unknown company answers 404.\n- `GET /{run_id}` answers the `CopySummary`, or 404.\n- `GET /{run_id}/mcp-config` answers the `McpConfig` with one server `simpleerp-copy`: type http, url `<request base url>mcp/`, header `X-SimpleERP-Run` set to the run id. It answers 409 when the copy is not ready, and 404 for an unknown run.\nRoute no other method. The api layer imports `service` and `models` only, never `storage`, and holds no business rule. Answer errors in the problem format of T1.06's exception handler if it exists, with messages that name no personal value. Follow AGENT.md (Layout, Logging, Typing, no `|`). Do not touch `api/app_factory.py`: K18 wires the router. Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), on `--mcp-config`; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), under which the request goes to a person; REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/copies/test_copy_router.py -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/copies` and `uv run mypy backend/devops/src` pass on these files.",
    "wave": 5
  },
  {
    "id": "K17",
    "title": "Read-only MCP server of the copy, and its dependency",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/mcp/",
      "backend/devops/pyproject.toml",
      "uv.lock"
    ],
    "brief": "Implement `erp_devops.api.mcp.copy_mcp_server.CopyMcpServer(read_service: CopyReadService, logger=None)` in `backend/devops/src/erp_devops/api/mcp/`, to K07's tests (`backend/devops/tests/api/mcp/`). Build it on the official `mcp` Python SDK: add `mcp` to the dependencies of `backend/devops/pyproject.toml`, then run `uv lock` to update `uv.lock`.\n- `asgi_app()` returns the streamable HTTP application, stateless and with JSON responses, served at its root and mounted at `/mcp` by K18.\n- `lifespan()` returns the async context manager of the session manager. Do not name a method `start`, `stop` or `run` (AGENT.md conventions).\n- Register exactly the five `CopyTool` tools as bound methods (no nested function, no module-level server), each with a `company_id` argument (`copy_browse` also takes an optional `page`) and the annotation `readOnlyHint: true`.\n- Read the run from the `X-SimpleERP-Run` header of the request. Answer every call from `read_service.read(...)`.\n- Turn `SECopyReadRefusedError`, and any call of an unknown or write tool, into an MCP tool error. Route unknown tools through `read_service.read` too, so that they are audited as refused (REQ-T09-07). A missing header is refused.\nThe MCP server is in the api layer and calls only the service layer. Follow AGENT.md (File shape, Logging without values, Typing, no `|`, `object` only where the SDK forces it). Specifications applied: the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), \"a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy ... and a browser on that copy\"; D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md); REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md); BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md); UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md). Report the SDK version you pinned and why. Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv lock --check` passes. `uv run --package devops pytest backend/devops/tests/api/mcp -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/mcp` and `uv run mypy backend/devops/src` pass.",
    "wave": 5
  },
  {
    "id": "K18",
    "title": "Wire the copies router and the MCP server into the devops application",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K10",
      "K16",
      "K17",
      "K22"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/app_lifespan.py",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/test_app_lifespan.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Wire T1.20 into `AppFactory.build()` of T1.06's application factory `backend/devops/src/erp_devops/api/app_factory.py`. Steps:\n- Build one `CopyServices(config.copies)`.\n- Include `CopiesRouter(services).router`.\n- Mount `CopyMcpServer(services.read_service).asgi_app()` at `/mcp`, and enter its `lifespan()` inside the application's lifespan (`AppLifespan`, `backend/devops/src/erp_devops/api/app_lifespan.py`), so that the session manager starts with the application and stops with it.\nThe api layer imports only `service` and `models`. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count. Make K06's wiring test `backend/devops/tests/api/v1/copies/test_copy_wiring.py` pass. It runs end to end on the seeded company of the laptop profile (acceptance criterion 7): refresh, mcp-config, an MCP read masked and audited, and a health company held for a person. Follow AGENT.md (Layout, Lifecycle, Logging). Specifications applied: D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), REQ-T09-07 (docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-13 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Do not change the tests; report a wrong one (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes in full. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions -n 2` passes. Served from its folder with `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000`, the application answers on `/openapi.json` with the `/v1/copies` paths.",
    "wave": 6
  },
  {
    "id": "K19",
    "title": "READMEs of backend/devops and backend",
    "agent": "doc-writer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/README.md",
      "backend/.graphify/"
    ],
    "brief": "Update the README of `backend/devops` (written by T1.06), then that of `backend`, to the shape of the root README with the `readme` skill (`.claude/skills/readme/`), as TKT-29 and AGENT.md \"READMEs\" require. In `backend/devops/README.md`, explain T1.20's masked copy and its MCP server:\n- Business logic: the agents read only a masked copy of the reporting company, never the live namespace (D442, docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md; BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Personal data and secrets are masked, by the country's rules (BR-F25-01, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md). A health-data company is never copied and goes to a person (BR-F25-13, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md). Writes are refused and reads audited (REQ-T09-07, docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md). This serves UC-F25-08 (docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).\n- How it works, step by step, each step linked to its file: the refresh request, the health-data check, the source snapshot, the masking, the saved copy, the mcp-config, the five MCP tools, the run header and the read audit. Include a Mermaid diagram.\n- Configuration: the `copies` section and `conf/catalogs/masking.yaml`.\n- Structure: the tree.\n- Usage: the endpoints and `--mcp-config`.\nSay what comes later: the bug job (T1.21), hosted companies' sources, and the country-specific lists (T11). Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for each of the two folders. Write plain British English with no em dashes, and invent nothing (TKT-8). Also describe erp_devops/lifecycle/ (the closed service's own Runnable, AsyncRunnable and RunnableFactory, kept apart from the AGPL erp_lifecycle by D388) in the README's structure and how it works.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` each print nothing.",
    "wave": 7
  },
  {
    "id": "K21",
    "title": "One singular CopyRepository in storage/copy/ instead of the three repositories of storage/copies/ (plan change asked by the person)",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K05",
      "K07",
      "K13",
      "K15",
      "K17",
      "K18",
      "K19"
    ],
    "wave": 8,
    "files": [
      "backend/devops/src/erp_devops/storage/copies/",
      "backend/devops/src/erp_devops/storage/copy/",
      "backend/devops/src/erp_devops/service/copies/",
      "backend/devops/src/erp_devops/service/factories/copies/",
      "backend/devops/src/erp_devops/api/mcp/",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/tests/storage/copies/",
      "backend/devops/tests/storage/copy/",
      "backend/devops/tests/service/copies/",
      "backend/devops/tests/service/factories/copies/",
      "backend/devops/tests/api/mcp/",
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/.graphify/",
      "backend/devops/src/erp_devops/api/v1/copies/copy_router.py",
      "backend/devops/tests/models/copies/enums/",
      "backend/devops/tests/models/copies/test_enums.py"
    ],
    "brief": "Ticket T1.20 (docs/tickets/T1.20/TICKET.md), plan change asked by the person on 2026-12-01: every repository of backend/devops/src/erp_devops/storage/copies/ is merged into ONE singular file and ONE singular class. Today the folder holds three: CompanySourceRepository (company_source_repository.py: profile, snapshot, reading the live company data), MaskedCopyRepository (masked_copy_repository.py: save, get, one masked copy per run) and CopyReadAuditRepository (copy_read_audit_repository.py: append, reads, the record of every read). Replace them with one class `CopyRepository` in backend/devops/src/erp_devops/storage/copy/copy.py (singular entity folder, as storage/agent_run/ and storage/request/), with its error family in storage/copy/exceptions/copy_storage_errors.py (the SECopyStorageError family, moved). Build it like the other devops repositories (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, and storage/request/request_repository.py): it subclasses erp_devops' BaseRepository for the masked copy (create = save a copy, read = get the copy of a run, list as the base allows, the operations it does not support raising SEOperationNotSupportedError through _unsupported), and keeps the live-source reads and the read records as named commands of the same class, listed in its Notes; its constructor takes the source folder, the copies folder and the read-record path, then `logger: Optional[Logger] = None` last. Every helper under the Internal Helpers Methods banner starts with an underscore, sync methods come before async ones, and blocking file work runs in private sync helpers called through asyncio.to_thread if the methods are async. Delete storage/copies/ and its three modules, leave no second copy of any of them (no redundancy), and update every caller: service/copies/ (copy_services.py, copy_refresh_job.py, copy_read_service.py), service/factories/copies/, api/ and their tests. Merge the three test files of tests/storage/copies/ into tests/storage/copy/ (a folder of the source's name with several test classes if one file would hold more than one class, AGENT.md Tests), keeping every case they assert, and update the conftest and helpers of tests/service/copies/, tests/service/factories/copies/ and tests/api/mcp/. Update backend/devops/README.md where it names the three repositories, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Change no behaviour. Plan change approved by the person on 2026-12-01 (second): (1) CopyRepository.read is async, so CopyReadService.copy_of is async: in backend/devops/src/erp_devops/api/v1/copies/copy_router.py await it at the status and mcp_config endpoints (`copy = await self.services.read_service.copy_of(run_id)`), so test_copies_router.py and test_copies_wiring.py pass unchanged. (2) AGENT.md mirrors each enums.py by one test_enums.py with one TestEnums class, and tests/conventions/ fails on a folder named enums: merge backend/devops/tests/models/copies/enums/test_copy_state.py, test_copy_tool.py and test_read_outcome.py into backend/devops/tests/models/copies/test_enums.py (one TestEnums class, every existing assertion kept), then delete the folder tests/models/copies/enums/. Leave service/copies/copy_services.py as it is (T1.44 folds it).",
    "done_when": "`ls backend/devops/src/erp_devops/storage/copies` fails; `grep -rn 'CompanySourceRepository\\|MaskedCopyRepository\\|CopyReadAuditRepository\\|storage.copies' backend/devops` prints nothing; storage/copy/copy_repository.py holds the one class CopyRepository; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing."
  },
  {
    "id": "K22",
    "title": "Devops' own lifecycle bases (AsyncRunnable, RunnableFactory): the closed service no longer imports erp_lifecycle (plan change approved by the person)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K15"
    ],
    "wave": 5,
    "files": [
      "backend/devops/src/erp_devops/lifecycle/",
      "backend/devops/tests/lifecycle/",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py",
      "backend/devops/src/erp_devops/service/factories/copy_refresh_job_factory.py"
    ],
    "brief": "Ticket T1.20 (docs/tickets/T1.20/TICKET.md), plan change approved by the person on 2026-12-01. CopyRefreshJob (service/copies/copy_refresh_job.py) imports erp_lifecycle.runnables.async_runnable.AsyncRunnable and CopyRefreshJobFactory (service/factories/copies/copy_refresh_job_factory.py) imports erp_lifecycle.factories.runnable_factory.RunnableFactory. erp_lifecycle is AGPL, and the closed devops service may neither import nor link it (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), so backend/devops/tests/boundary/test_agpl_boundary.py fails. Give the closed service its own lifecycle bases, as it already has its own entity bases in erp_devops/entities/ (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md: each edition keeps its own copy, aligned in shape): create backend/devops/src/erp_devops/lifecycle/ with runnables/runnable.py (Runnable), runnables/async_runnable.py (AsyncRunnable) and factories/runnable_factory.py (RunnableFactory), written for the closed service with the same public shape as erp_lifecycle's (initialize, run, close, execute that closes whatever happens, the factory's abstract create), never copied text from the AGPL files but written from that described behaviour, one class per file, Google docstrings, the logger as last constructor argument, helpers starting with an underscore, sync methods before async ones. Point CopyRefreshJob and CopyRefreshJobFactory at these bases and change nothing else in them. Add their tests in backend/devops/tests/lifecycle/ (execute calls initialize, run and close in order, close runs when run raises, close is safe after a failed initialize). Leave no import of erp_lifecycle anywhere under backend/devops and no erp-lifecycle dependency in backend/devops/pyproject.toml.",
    "done_when": "`grep -rn 'erp_lifecycle' backend/devops` prints nothing; `uv run --package devops pytest backend/devops/tests -n 2` passes, test_agpl_boundary.py included; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass."
  }
]
```

</details>
