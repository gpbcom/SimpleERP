# T1.41 Plan: Open product `enums.py` and grouped exceptions

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [Repository layout](../../technical/architecture/repository-layout.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.41 brings the shapes of T1.38 (D576) to every open package: each `enums/` folder becomes one `enums.py` (platform contracts and health, context refusals and rights, testing stand_in), and every one-exception file of erp_models, the seven libraries with exceptions (config, context, country-rules, logging, metering, outbox, testing) and platform is grouped into `exceptions/<model>_exceptions.py` or `exceptions/<domain>_errors.py`, using T1.38's codemod. Wave 1 has six test-writer tasks, tests first (TKT-4): the StrEnum conventions test of backend/models moves to `enums.py`, the base-exception tests move and the test-helper exceptions are grouped, `test_enums.py` is written for platform, context and testing, the grouped-exception tests of the five libraries config, country-rules, logging, metering and outbox are written (K25), and the open packages leave the transition list of T1.38's rules (K23; LAYOUT_PENDING stays for the rules of T1.39, T1.42 and T1.43), so that those rules judge each package as soon as it is converted. Wave 2 converts the five libraries, erp_models, platform, context and testing against their tests. Wave 3 writes the READMEs and graphs of every converted package and updates architecture.md. No outside file imports an exception or enum sub-module by its path (checked), so every conversion stays inside its own package's exceptions/enums folders.

## Assumptions

- The roadmap row names no use case, business rule, entity, flow or requirement; the criteria restate its done-when and D576 without adding facts.
- The codemod and the transition list are those T1.38 delivers; T1.38 is a prerequisite and the plan reads them as they stand.
- backend/platform is the folder until T1.37 merges; the plan uses whichever exists when it is made.
- T1.44 removes the transition list for good, so this ticket only takes these packages off it.
- I had no shell, so I made tests-evidences/ by writing a .gitkeep file in it. I did not run check_ticket.py.
- T1.38, the prerequisite, was not committed when this plan was made: the facts list its interface as unknown, and no PLAN.md exists for it. Every conversion task runs T1.38's codemod as it stands at run time (named in docs/tickets/T1.38/IMPLEMENTATION.md). If it is missing, the task reports blocked_by instead of writing a codemod of its own.
- T1.37 has not merged, so platform is planned in backend/services/platform. If it has moved to backend/platform by run time, the platform tasks report it so that the plan is updated (TKT-11).
- tests/conventions/helpers.py has one transition list, LAYOUT_PENDING, which the rules of T1.39, T1.42 and T1.43 also read. Taking platform and the libraries off it would apply those rules before their tickets. So the open packages leave only the list of T1.38's rules: T1.38's own list if it has one, otherwise a new SHAPES_PENDING. LAYOUT_PENDING stays as it is until T1.42, T1.43 and T1.44.
- The grouped file names follow the D576 rule (<model>_exceptions.py with its base first, <domain>_errors.py for an error family). The SE roots of erp_models go in exceptions/base_exceptions.py, the name docs/technical/delivery/ci-cd-and-stages.md already uses.
- No file outside an exceptions/ or enums/ folder imports an exception or enum sub-module by its path (checked with a search when planning). So each conversion stays inside its own package's folders, and the existing tests, which import from the packages, are not rewritten.
- The exception tests keep their subjects' names (test_se_*.py, test_access_errors.py, test_outbox_exceptions.py). Only erp_models' three base-exception tests move into a folder named after base_exceptions.py, as AGENT.md asks when one source file needs several test classes.
- The two one-exception test-helper files of backend/models/tests/catalogs/yaml_catalog/ are grouped into sample_catalog_exceptions.py, because criterion 1 leaves no one-exception file in an open package.
- erp-lifecycle has neither enums nor exceptions. It needs no code change and no README update, and it only leaves the shapes transition list.
- The container READMEs (backend/, backend/shared/, backend/) belong to no task: ticket_tree.py integrate redraws them (TKT-29).
- The only docs/ page that names the moved shapes is docs/technical/architecture/architecture.md. The roadmap mentions in docs/specs/ are not module paths, and docs/specs/ is read-only. ci-cd-and-stages.md is held by T1.19 and needs no change.
- Some waves hold more than eight tasks (wave 2 has nine, wave 3 has ten). The plan relies on the runner, which starts at most eight agents at once (`MAX_PARALLEL` of `.claude/workflows/ticket-run.js`, TKT-4), rather than adding dependencies that do not exist.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K23](#k23), [K25](#k25) | 6 of 6 |
| 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | 8 of 9 |
| 3 | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K24](#k24) | 8 of 10 |
| 4 | [K26](#k26) | 1 of 1 |
| 5 | [K27](#k27) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 2 | [K01](#k01) erp_config: grouped exceptions | 🐍 implementer | [K25](#k25), [K23](#k23) | [K10](#k10), [K24](#k24) |
| 2 | [K02](#k02) erp_country_rules: grouped exceptions | 🐍 implementer | [K25](#k25), [K23](#k23) | [K11](#k11), [K24](#k24) |
| 2 | [K03](#k03) erp_logging: grouped exceptions | 🐍 implementer | [K25](#k25), [K23](#k23) | [K12](#k12), [K24](#k24), [K27](#k27) |
| 2 | [K04](#k04) erp_metering: grouped exceptions | 🐍 implementer | [K25](#k25), [K23](#k23) | [K13](#k13), [K24](#k24) |
| 2 | [K05](#k05) erp_outbox: grouped exceptions | 🐍 implementer | [K25](#k25), [K23](#k23) | [K14](#k14), [K24](#k24) |
| 1 | [K06](#k06) erp_context test_enums.py for refusals and rights | 🧪 test-writer | none | [K15](#k15), [K26](#k26) |
| 1 | [K07](#k07) erp_models tests: StrEnum conventions on enums.py, base exceptions tests, grouped test-helper exceptions | 🧪 test-writer | none | [K16](#k16), [K26](#k26) |
| 1 | [K08](#k08) platform test_enums.py for contracts and health | 🧪 test-writer | none | [K17](#k17) |
| 1 | [K09](#k09) erp_testing test_enums.py for stand_in | 🧪 test-writer | none | [K18](#k18) |
| 3 | [K10](#k10) README and graph of backend/shared/config | 📝 doc-writer | [K01](#k01) | none |
| 3 | [K11](#k11) README and graph of backend/shared/country-rules | 📝 doc-writer | [K02](#k02) | none |
| 3 | [K12](#k12) README and graph of backend/shared/logging | 📝 doc-writer | [K03](#k03) | none |
| 3 | [K13](#k13) README and graph of backend/shared/metering | 📝 doc-writer | [K04](#k04) | none |
| 3 | [K14](#k14) README and graph of backend/shared/outbox | 📝 doc-writer | [K05](#k05) | none |
| 2 | [K15](#k15) erp_context: enums.py and grouped exceptions | 🐍 implementer | [K06](#k06), [K23](#k23) | [K19](#k19), [K24](#k24) |
| 2 | [K16](#k16) erp_models: grouped exceptions | 🐍 implementer | [K07](#k07), [K23](#k23) | [K20](#k20), [K24](#k24), [K26](#k26) |
| 2 | [K17](#k17) platform: enums.py and grouped exceptions in models, service and storage | 🐍 implementer | [K08](#k08), [K23](#k23) | [K21](#k21), [K24](#k24) |
| 2 | [K18](#k18) erp_testing: enums.py and grouped exceptions | 🐍 implementer | [K09](#k09), [K23](#k23) | [K22](#k22), [K24](#k24) |
| 3 | [K19](#k19) README and graph of backend/shared/context | 📝 doc-writer | [K15](#k15) | none |
| 3 | [K20](#k20) README and graph of backend/models | 📝 doc-writer | [K16](#k16) | none |
| 3 | [K21](#k21) README and graph of the platform service | 📝 doc-writer | [K17](#k17) | none |
| 3 | [K22](#k22) README and graph of backend/shared/testing | 📝 doc-writer | [K18](#k18) | none |
| 1 | [K23](#k23) Conventions: the open packages leave the transition list of T1.38's rules | 🧪 test-writer | none | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K24](#k24) |
| 3 | [K24](#k24) Architecture page: the open packages have enums.py and grouped exceptions | 📝 doc-writer | [K23](#k23), [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | none |
| 1 | [K25](#k25) Tests of the grouped exceptions of erp_config, erp_country_rules, erp_logging, erp_metering and erp_outbox | 🧪 test-writer | none | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K27](#k27) |
| 4 | [K26](#k26) Clear the three verification blockers: context test import mode, sample catalog exceptions folder, SE roots in the shape scanner | 🐍 implementer | [K06](#k06), [K07](#k07), [K16](#k16) | [K27](#k27) |
| 5 | [K27](#k27) Rename erp_logging's errors file to logging_setup_errors.py and fix the entities README link | 🐍 implementer | [K03](#k03), [K25](#k25), [K26](#k26) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K06["K06 · 🧪 test-writer<br/>erp_context test_enums.py for refusals and rights"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>erp_models tests: StrEnum conventions on enums.py, base exceptions tests, grouped test-helper exceptions"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>platform test_enums.py for contracts and health"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>erp_testing test_enums.py for stand_in"]:::test_writer
    K23["K23 · 🧪 test-writer<br/>Conventions: the open packages leave the transition list of T1.38's rules"]:::test_writer
    K25["K25 · 🧪 test-writer<br/>Tests of the grouped exceptions of erp_config, erp_country_rules, erp_logging, erp_metering and erp_outbox"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K01["K01 · 🐍 implementer<br/>erp_config: grouped exceptions"]:::implementer
    K02["K02 · 🐍 implementer<br/>erp_country_rules: grouped exceptions"]:::implementer
    K03["K03 · 🐍 implementer<br/>erp_logging: grouped exceptions"]:::implementer
    K04["K04 · 🐍 implementer<br/>erp_metering: grouped exceptions"]:::implementer
    K05["K05 · 🐍 implementer<br/>erp_outbox: grouped exceptions"]:::implementer
    K15["K15 · 🐍 implementer<br/>erp_context: enums.py and grouped exceptions"]:::implementer
    K16["K16 · 🐍 implementer<br/>erp_models: grouped exceptions"]:::implementer
    K17["K17 · 🐍 implementer<br/>platform: enums.py and grouped exceptions in models, service and storage"]:::implementer
    K18["K18 · 🐍 implementer<br/>erp_testing: enums.py and grouped exceptions"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K10["K10 · 📝 doc-writer<br/>README and graph of backend/shared/config"]:::doc_writer
    K11["K11 · 📝 doc-writer<br/>README and graph of backend/shared/country-rules"]:::doc_writer
    K12["K12 · 📝 doc-writer<br/>README and graph of backend/shared/logging"]:::doc_writer
    K13["K13 · 📝 doc-writer<br/>README and graph of backend/shared/metering"]:::doc_writer
    K14["K14 · 📝 doc-writer<br/>README and graph of backend/shared/outbox"]:::doc_writer
    K19["K19 · 📝 doc-writer<br/>README and graph of backend/shared/context"]:::doc_writer
    K20["K20 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
    K21["K21 · 📝 doc-writer<br/>README and graph of the platform service"]:::doc_writer
    K22["K22 · 📝 doc-writer<br/>README and graph of backend/shared/testing"]:::doc_writer
    K24["K24 · 📝 doc-writer<br/>Architecture page: the open packages have enums.py and grouped exceptions"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K26["K26 · 🐍 implementer<br/>Clear the three verification blockers: context test import mode, sample catalog exceptions folder, SE roots in the shape scanner"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K27["K27 · 🐍 implementer<br/>Rename erp_logging's errors file to logging_setup_errors.py and fix the entities README link"]:::implementer
  end
  K25 --> K01
  K23 --> K01
  K25 --> K02
  K23 --> K02
  K25 --> K03
  K23 --> K03
  K25 --> K04
  K23 --> K04
  K25 --> K05
  K23 --> K05
  K01 --> K10
  K02 --> K11
  K03 --> K12
  K04 --> K13
  K05 --> K14
  K06 --> K15
  K23 --> K15
  K07 --> K16
  K23 --> K16
  K08 --> K17
  K23 --> K17
  K09 --> K18
  K23 --> K18
  K15 --> K19
  K16 --> K20
  K17 --> K21
  K18 --> K22
  K23 --> K24
  K01 --> K24
  K02 --> K24
  K03 --> K24
  K04 --> K24
  K05 --> K24
  K15 --> K24
  K16 --> K24
  K17 --> K24
  K18 --> K24
  K06 --> K26
  K07 --> K26
  K16 --> K26
  K03 --> K27
  K25 --> K27
  K26 --> K27
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: erp_config: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K25](#k25), [K23](#k23) | [K10](#k10), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/shared/config/src/erp_config/models/exceptions/`

**Done when:** `uv run --package erp-config pytest backend/shared/config/tests -n 2`, `uv run mypy backend/shared/config/src` and `uv run ruff check backend/shared/config` pass. `backend/shared/config/src/erp_config/models/exceptions/` holds only `__init__.py`, `app_config_errors.py` and `config_section_exceptions.py`. `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.

**Brief:**

Group the exceptions of `erp_config` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": a model's exceptions in `exceptions/<model>_exceptions.py` with `SEInvalid<Model>Exception` first, an error family `SE<Domain>Error` and its subclasses in `exceptions/<domain>_errors.py`, and each `exceptions/__init__.py` re-exports them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run the harness codemod T1.38 delivered (named in docs/tickets/T1.38/IMPLEMENTATION.md, under `.claude/scripts/`) on `backend/shared/config` only. Make the result match the interface exactly.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19) and never write your own.
- Remove `models/exceptions/loading/`, `models/exceptions/sections/` and every one-exception file. `erp_models.exceptions.errors.configuration` re-exports every class through a sorted `__all__`.
- Keep bases, docstrings and messages unchanged. No caller imports a sub-module by its path (checked), and the tests are left as they are.

AGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.

Your tests are K25's `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` (`TestConfigExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.
- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.
- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.

The sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.

### <a id="k02"></a>K02: erp_country_rules: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K25](#k25), [K23](#k23) | [K11](#k11), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/src/erp_country_rules/models/exceptions/`

**Done when:** `uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2`, `uv run mypy backend/shared/country-rules/src` and `uv run ruff check backend/shared/country-rules` pass. `models/exceptions/` holds only `__init__.py` and the five grouped files of the interface. `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.

**Brief:**

Group the exceptions of `erp_country_rules` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": model exceptions in `<model>_exceptions.py` with `SEInvalid<Model>Exception` first, error families in `<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/country-rules` only. Make the result match the interface.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Remove the sub-folders `config/`, `errors/`, `packs/`, `rules/` and `versions/` of `models/exceptions/`. The folder then holds exactly the five grouped files, the folder limit.
- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked), and the tests are left unchanged.

AGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.

Your tests are K25's `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` (`TestCountryRulesExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.
- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.
- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.
- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.
- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.
- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.

Order: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.

### <a id="k03"></a>K03: erp_logging: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K25](#k25), [K23](#k23) | [K12](#k12), [K24](#k24), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/src/erp_logging/models/exceptions/`

**Done when:** `uv run --package erp-logging pytest backend/shared/logging/tests -n 2`, `uv run mypy backend/shared/logging/src` and `uv run ruff check backend/shared/logging` pass. `models/exceptions/` holds only `__init__.py` and `logging_errors.py`. `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.

**Brief:**

Group the three exceptions of `erp_logging` into one error-family file (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": an error family `SE<Domain>Error` and its subclasses share `exceptions/<domain>_errors.py`, re-exported by `exceptions/__init__.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/logging` only.
- Read the three classes' bases. The family's root goes first, then the others sorted by name, a subclass after its base.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Keep bases, docstrings and messages. The tests are left unchanged.

AGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.

Your tests are K25's `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` (`TestLoggingExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.
- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.

### <a id="k04"></a>K04: erp_metering: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K25](#k25), [K23](#k23) | [K13](#k13), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/src/erp_metering/models/calls/exceptions/`
- `backend/shared/metering/src/erp_metering/models/events/exceptions/`
- `backend/shared/metering/src/erp_metering/models/metering/exceptions/`

**Done when:** `uv run --package erp-metering pytest backend/shared/metering/tests -n 2`, `uv run mypy backend/shared/metering/src` and `uv run ruff check backend/shared/metering` pass. The three `exceptions/` folders hold only `__init__.py` and the grouped files of the interface. `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.

**Brief:**

Group the exceptions of `erp_metering` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": model exceptions in `<model>_exceptions.py` with `SEInvalid<Model>Exception` first, error families in `<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/metering` only. Make the result match the interface.
- Remove every sub-folder of the three `exceptions/` folders: `budget_check/`, `paid_call/` with `paid_call/scope/`, `reservation/`, `settlement/`, `usage_event/` with `usage_event/fields/`.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Keep bases, docstrings and messages. The tests are left unchanged.

AGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.

Your tests are K25's `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` (`TestMeteringExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.
- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.
- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.
- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.
- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.
- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.
- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.

Order: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.

### <a id="k05"></a>K05: erp_outbox: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K25](#k25), [K23](#k23) | [K14](#k14), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/src/erp_outbox/models/exceptions/`

**Done when:** `uv run --package erp-outbox pytest backend/shared/outbox/tests -n 2`, `uv run mypy backend/shared/outbox/src` and `uv run ruff check backend/shared/outbox` pass. `models/exceptions/` holds only `__init__.py` and `outbox_errors.py`. `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.

**Brief:**

Group the exceptions of `erp_outbox` into one error-family file (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": `SE<Domain>Error` and its subclasses share `exceptions/<domain>_errors.py`, re-exported by `exceptions/__init__.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/outbox` only.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- `tests/models/exceptions/test_outbox_exceptions.py` imports `from erp_outbox.models import exceptions` and the three classes from the package. It must keep passing unchanged.
- Keep bases, docstrings and messages.

AGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.

Your tests are K25's `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` (`TestOutboxExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.
- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.

### <a id="k06"></a>K06: erp_context test_enums.py for refusals and rights

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/tests/models/refusals/test_enums.py`
- `backend/shared/context/tests/models/refusals/test_enums.py`
- `backend/shared/context/tests/models/rights/test_enums.py`
- `backend/shared/context/tests/models/rights/test_enums.py`

**Done when:** `uv run --package erp-context pytest backend/shared/context/tests/models/refusals/test_enums.py backend/shared/context/tests/models/rights/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K15 lands. No `enums/` folder is left under `backend/shared/context/tests`. `uv run ruff check backend/shared/context/tests/models` passes.

**Brief:**

Write the `test_enums.py` files of `erp_context` before its conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums": one `enums.py` per folder, sorted by name, with its `test_enums.py`, and no folder named `enums`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

For `tests/models/refusals/` (RefusalReason) and `tests/models/rights/` (PolicyEffect):
- Move every assertion of `enums/test_refusal_reason.py` (resp. `enums/test_policy_effect.py`) into `test_enums.py`, one class `TestEnums`.
- Delete the old file and its tests `enums/` folder.
- Add a test that `Path(erp_context.models.<area>.enums.__file__).name == "enums.py"`, which fails until K15 lands.
- Add a test that the enum is a `StrEnum` with unique values.
- Keep importing from `erp_context.models.<area>.enums`. `tests/models/refusals/exceptions/test_access_errors.py` keeps working unchanged: do not edit it.

AGENT.md, Tests: names as sentences, parametrize the members, no mocks, no `|` unions. Format only your files.

Interface (the tests and the code meet on it): erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.

Enums:
- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.
- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.
- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.

Grouped exceptions:
- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.
- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.
- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.
- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.
- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.
- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.
- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).
- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).
- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.

Order in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.

### <a id="k07"></a>K07: erp_models tests: StrEnum conventions on enums.py, base exceptions tests, grouped test-helper exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/test_str_enum_conventions.py`
- `backend/models/tests/exceptions/se_errors/test_se_error.py`
- `backend/models/tests/exceptions/se_exceptions/test_se_exception.py`
- `backend/models/tests/exceptions/se_invalid_model_exceptions/test_se_invalid_model_exception.py`
- `backend/models/tests/exceptions/se_errors/test_se_error.py`
- `backend/models/tests/exceptions/se_exceptions/test_se_exception.py`
- `backend/models/tests/exceptions/se_invalid_model_exceptions/test_se_invalid_model_exception.py`
- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`
- `backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py`
- `backend/models/tests/catalogs/yaml_catalog/se_sample_catalog_invalid_names.py`
- `backend/models/tests/catalogs/sample_catalogs/sample_catalog.py`
- `backend/models/tests/catalogs/yaml_catalogs/test_yaml_catalog.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/test_str_enum_conventions.py backend/models/tests/catalogs -n 2` passes. The tests in `backend/models/tests/exceptions/base_exceptions/` load and fail only on the `__module__` assertions until K16 lands. `uv run ruff check backend/models/tests` passes. No `test_se_*.py` is left directly in `backend/models/tests/exceptions/`.

**Brief:**

Write the tests of the `erp_models` conversion (T1.41) before the code. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums" and "Exceptions", and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). See docs/technical/architecture/repository-layout.md for the target layout.

1. **StrEnum conventions test** (`backend/models/tests/test_str_enum_conventions.py`, acceptance criterion 2 of docs/tickets/T1.41/TICKET.md): rewrite `TestStrEnumConventions` so that it checks `enums.py` instead of `enums/` folders. `offenders(root)` reports: a `StrEnum` class in a file not named `enums.py`; a `StrEnum` without `@unique`; a member missing from `Attributes:`; the classes of one `enums.py` not sorted by name; and any folder named `enums` under `root`. Drop the re-export check: `enums.py` is the module itself. `write_tree` writes `root/payments/enums.py`. Keep `test_the_real_tree_has_no_offender` on `src/erp_models`. Parametrise one case per broken rule (`no-unique`, `not-in-enums-py`, `member-missing-from-attributes`, `not-sorted`, `enums-folder`), each reported exactly once. Keep the tests that a non-StrEnum class and a missing tree report nothing.
2. **Base exceptions tests:** D576 groups `SEException`, `SEError` and `SEInvalidModelException` into `erp_models/exceptions/base_exceptions.py`, the name docs/technical/delivery/ci-cd-and-stages.md already uses. Move the three `backend/models/tests/exceptions/test_se_*.py` files into the folder `backend/models/tests/exceptions/base_exceptions/` (AGENT.md, Tests: one folder per source file that needs several test classes) and delete the old files. Keep every assertion. Add one assertion per class that `<Class>.__module__ == "erp_models.exceptions.base_exceptions"`, so the tests fail until K16 lands. Keep importing from the package `erp_models.exceptions`.
3. **Test-helper exceptions:** no one-exception file may remain in an open package (criterion 1). Merge `se_sample_catalog_invalid_names.py` and `se_sample_catalog_unreadable.py` into `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`, with the same classes and bases, sorted by name. Delete the two files, and update the imports of `sample_catalog.py` and `test_yaml_catalog.py`.

Follow AGENT.md, Tests: one `Test<Subject>` class per file, test names as sentences, no unittest.mock, no `|` unions. Run `uv run ruff format` on the files you edited only.

Interface (the tests and the code meet on it): erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.

Grouped modules (src = backend/models/src/erp_models):
- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == "erp_models.exceptions.base_exceptions"`. Re-exported by `erp_models.exceptions`.
- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.
- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.
- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.
- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.
- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.
- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.
- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.
- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.
- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.
- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.
- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.

Order in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.

Test side:
- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.
- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.

### <a id="k08"></a>K08: platform test_enums.py for contracts and health

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/outputs/contracts/test_enums.py`
- `backend/models/tests/outputs/contracts/test_enums.py`
- `backend/models/tests/schema/health_status/test_enums.py`
- `backend/models/tests/schema/health_status/test_enums.py`

**Done when:** `uv run --package platform pytest backend/models/tests/outputs/contracts/test_enums.py backend/models/tests/schema/health_status/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K17 lands. No `enums/` folder is left under `backend/platform/tests`. `uv run ruff check backend/platform/tests/models` passes.

**Brief:**

Write the `test_enums.py` files of the platform service before its conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums": each folder's enums are in one `enums.py`, sorted by name, with a `test_enums.py` beside its tests, and no folder is named `enums`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The service is still in `backend/services/platform` (T1.37 not merged). If T1.37 has merged by the time you run, the same files are under `backend/platform`: report it in `blocked_by` rather than writing elsewhere.

For each of `tests/models/contracts/` and `tests/models/health/`:
- Move every assertion of `enums/test_contract_change_kind.py` (resp. `enums/test_health_state.py`) into `test_enums.py`, one class `TestEnums`.
- Delete the old file. The tests' `enums/` folder disappears with it.
- Add one test that the module is a file: `from erp_models.catalogs.refusals import enums` then `Path(enums.__file__).name == "enums.py"`. This test fails until K17 lands.
- Add one test that the enum is a `StrEnum` decorated `@unique`: its values are unique, and `issubclass(<Enum>, StrEnum)`.
- Keep importing the enum from `erp_platform.models.<area>.enums`.

Follow AGENT.md, Tests: names as sentences, `pytest.mark.parametrize` for the members, no mocks, no `|` unions. Format only your files.

Interface (the tests and the code meet on it): platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.

Enums:
- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.
- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.
- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.

Grouped exceptions:
- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.
- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.
- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.
- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.
- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.
- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.
- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.
- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.

Order in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.

Your two `test_enums.py` files share one basename, which pytest's default import mode refuses when they are collected together. K17 adds `--import-mode=importlib` to `backend/platform/pyproject.toml` (plan change approved on 2026-11-29). Prove each file loads on its own (`pytest --collect-only <file>`), and do not edit that file or report it as blocking.

### <a id="k09"></a>K09: erp_testing test_enums.py for stand_in

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/testing/stand_in/test_enums.py`

**Done when:** `uv run --package erp-testing pytest backend/models/tests/testing/stand_in/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K18 lands. `uv run ruff check backend/shared/testing/tests/models/stand_in` passes.

**Brief:**

Write the `test_enums.py` of `erp_testing`'s stand-in models before the conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums": one `enums.py` per folder with its `test_enums.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

Create `backend/models/tests/testing/stand_in/test_enums.py` with one class `TestEnums` for `HttpMethod`. Read `backend/models/src/erp_models/testing/stand_in/enums.py` for its members. Cover:
- each member's value (parametrised);
- that it is a `StrEnum` with unique values;
- that `Path(erp_models.testing.stand_in.enums.__file__).name == "enums.py"`, which fails until K18 lands.

Import from `erp_models.testing.stand_in.enums`. AGENT.md, Tests: names as sentences, no mocks, no `|` unions. Format only your file.

Interface (the tests and the code meet on it): erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.

Enums:
- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.

Grouped exceptions:
- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.
- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.
- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.
- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.
- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.
- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.
- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.
- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.
- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.
- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.
- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.

Order in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.

### <a id="k10"></a>K10: README and graph of backend/shared/config

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K01](#k01) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/config/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Relink every link to a removed exception file (`models/exceptions/loading/*`, `sections/*`) to `models/exceptions/app_config_errors.py` or `config_section_exceptions.py`.
- Update the 📁 Structure tree and any prose on the exceptions' layout.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/config`.

Keep the root README's shape (`readme` skill). Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k11"></a>K11: README and graph of backend/shared/country-rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K02](#k02) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/country-rules` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/country-rules/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Relink every link to a removed exception file to its grouped module: `country_rules_config_exceptions.py`, `country_rules_errors.py`, `country_pack_exceptions.py`, `country_rule_exceptions.py` or `rule_version_exceptions.py`, all in `models/exceptions/`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/country-rules`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k12"></a>K12: README and graph of backend/shared/logging

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K03](#k03) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/logging/README.md` for its grouped error family (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Lines 80 and 83 link `src/erp_logging/models/exceptions/se_logging_config_unreadable_error.py` and `se_logging_config_invalid_error.py`. Relink them, and any other link to a removed file, to `src/erp_logging/models/exceptions/logging_errors.py`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k13"></a>K13: README and graph of backend/shared/metering

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/metering/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Line 90 links `src/erp_metering/models/metering/exceptions/se_metering_budget_exhausted_error.py`. Relink it to `metering_errors.py`.
- Relink every other removed exception file to its grouped module: `budget_check_exceptions.py`, `paid_call_exceptions.py`, `reservation_exceptions.py`, `settlement_exceptions.py` or `usage_event_exceptions.py`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/metering`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k14"></a>K14: README and graph of backend/shared/outbox

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K05](#k05) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/outbox/README.md` for its grouped error family (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Line 88 links `src/erp_outbox/models/exceptions/se_outbox_store_error.py`. Relink it, and every other removed exception file, to `src/erp_outbox/models/exceptions/outbox_errors.py`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k15"></a>K15: erp_context: enums.py and grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06), [K23](#k23) | [K19](#k19), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/context/enums.py`
- `backend/shared/context/src/erp_context/models/refusals/enums/`
- `backend/shared/context/src/erp_context/models/rights/enums.py`
- `backend/shared/context/src/erp_context/models/rights/enums/`
- `backend/shared/context/src/erp_context/models/context/exceptions/`
- `backend/shared/context/src/erp_context/models/refusals/exceptions/`
- `backend/shared/context/src/erp_context/models/rights/exceptions/`

**Done when:** `uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, including `tests/models/refusals/test_enums.py` and `tests/models/rights/test_enums.py`. `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context` pass. `find backend/shared/context/src -type d -name enums` prints nothing. Every `exceptions/` folder holds only `__init__.py` and grouped files.

**Brief:**

Convert `erp_context` to the shapes of D576 (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums" (one `enums.py` per folder, sorted by name, no folder named `enums`) and "Exceptions" (`<model>_exceptions.py` with its base first, `<domain>_errors.py` per error family, re-exported by each `exceptions/__init__.py`). Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/context` only. Make the result match the interface.
- `models/refusals/enums/` becomes `models/refusals/enums.py`, and `models/rights/enums/` becomes `models/rights/enums.py`. Each is a `@unique StrEnum` with its `Attributes:`, and the folders are removed.
- Every sub-folder of the three `exceptions/` folders is removed (`context_config/`, `record_ref/`, `request_context/`, `user_context/`, `access/`, `catalogs/`, `codes/` with `identity/` and `keys/`, `problems/` with `identity/` and `message/`).
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked). Do not edit tests: K06 owns the new ones.

AGENT.md: Exceptions, Data and enums, Imports, no `|` unions. Format only your edited files.

K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.

Enums:
- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.
- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.
- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.

Grouped exceptions:
- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.
- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.
- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.
- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.
- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.
- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.
- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).
- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).
- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.

Order in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.

### <a id="k16"></a>K16: erp_models: grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K07](#k07), [K23](#k23) | [K20](#k20), [K24](#k24), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/exceptions/`
- `backend/models/src/erp_models/base/exceptions/`
- `backend/models/src/erp_models/catalogs/yaml_catalogs/exceptions/`
- `backend/models/src/erp_models/errors/error_catalogs/exceptions/`
- `backend/models/src/erp_models/errors/error_code_entries/exceptions/`
- `backend/models/src/erp_models/events/event_envelopes/exceptions/`
- `backend/models/src/erp_models/idempotency/idempotency_keys/exceptions/`
- `backend/models/src/erp_models/ids/exceptions/`
- `backend/models/src/erp_models/money/money/exceptions/`
- `backend/models/src/erp_models/paging/cursor_pages/exceptions/`
- `backend/models/src/erp_models/times/utc_timestamps/exceptions/`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2` passes, including the `__module__` tests of `tests/exceptions/base_exceptions/` and `test_str_enum_conventions.py`. `uv run mypy backend/models/src` and `uv run ruff check backend/models` pass. `find backend/models/src -type d -name enums -o -type d -path '*exceptions/*' -not -name __pycache__` prints nothing. Every `exceptions/` folder holds only `__init__.py` and `*_exceptions.py` or `*_errors.py` files.

**Brief:**

Group every exception of `erp_models` per model or per error family (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": a model's exceptions share `exceptions/<model>_exceptions.py` with its base `SEInvalid<Model>Exception` first, and each `exceptions/__init__.py` re-exports them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run the harness codemod T1.38 delivered (it is named in docs/tickets/T1.38/IMPLEMENTATION.md, under `.claude/scripts/`) on `backend/models` only. Then make the result match the interface exactly. The SE roots go in `exceptions/base_exceptions.py`, the name docs/technical/delivery/ci-cd-and-stages.md uses, even if the codemod picks another name.
- If the codemod does not exist, or would write a file outside your files, stop and report it in `blocked_by` (TKT-19). Never write a codemod of your own.
- Remove every one-exception file and the sub-folder `events/exceptions/fields/`.
- Keep every class's base, docstring and message unchanged.
- Each `exceptions/__init__.py` imports from its grouped files and re-exports through a sorted `__all__`.
- No caller outside these folders imports an exception sub-module by its path (checked when planning), so no other file changes. If one does, report it in `blocked_by`.
- Do not touch the tests: K07 owns them.

AGENT.md: Exceptions, Imports (`from __future__ import annotations` first), Docstrings, no `|` unions. Run `uv run ruff format` on your edited files only.

K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.

Grouped modules (src = backend/models/src/erp_models):
- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == "erp_models.exceptions.base_exceptions"`. Re-exported by `erp_models.exceptions`.
- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.
- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.
- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.
- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.
- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.
- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.
- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.
- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.
- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.
- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.
- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.

Order in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.

Test side:
- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.
- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.

### <a id="k17"></a>K17: platform: enums.py and grouped exceptions in models, service and storage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K08](#k08), [K23](#k23) | [K21](#k21), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/outputs/contracts/enums.py`
- `backend/platform/src/erp_platform/models/contracts/enums/`
- `backend/models/src/erp_models/schema/health_status/enums.py`
- `backend/platform/src/erp_platform/models/health/enums/`
- `backend/platform/src/erp_platform/models/config/exceptions/`
- `backend/platform/src/erp_platform/models/contracts/exceptions/`
- `backend/platform/src/erp_platform/models/health/exceptions/`
- `backend/platform/src/erp_platform/models/problems/exceptions/`
- `backend/platform/src/erp_platform/service/problems/exceptions/`
- `backend/platform/src/erp_platform/storage/catalogs/exceptions/`
- `backend/platform/pyproject.toml`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` passes, including both `test_enums.py`. `uv run mypy backend/platform/src` and `uv run ruff check backend/platform` pass. `docker build -f backend/platform/Dockerfile .` builds. `backend/platform/openapi.json` is unchanged. No `enums` folder is left under `backend/platform/src`.

**Brief:**

Convert the `platform` service to the shapes of D576 in every layer (T1.41, acceptance criteria 1 and 3). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums" and "Exceptions". Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The service is in `backend/services/platform` (T1.37 not merged when planned). If it has moved to `backend/platform`, report it in `blocked_by` so that the plan is updated (TKT-11).

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on the platform folder only. Make the result match the interface.
- `models/contracts/enums/` becomes `models/contracts/enums.py`, and `models/health/enums/` becomes `models/health/enums.py`. The folders are removed.
- The sub-folders of `models/contracts/exceptions/` (`contract_change/`, `contract_report/`, `document/`) are removed.
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Keep bases, docstrings and messages. `openapi.json` must not change: enum class names and values stay. The Dockerfile copies folders, not modules, and stays unchanged. Do not edit tests.

AGENT.md: Exceptions, Data and enums, Imports, layers (each layer keeps importing only what it imports today), no `|` unions. Format only your edited files.

K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.

Enums:
- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.
- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.
- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.

Grouped exceptions:
- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.
- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.
- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.
- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.
- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.
- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.
- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.
- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.

Order in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.

You also own `backend/platform/pyproject.toml` (plan change approved by the person on 2026-11-29, TKT-11): add `--import-mode=importlib` to the `addopts` of its `[tool.pytest.ini_options]`, which becomes `"--strict-markers --timeout=300 --import-mode=importlib"`, the same line as `backend/devops/pyproject.toml`. K08's two `tests/models/<area>/test_enums.py` share one basename in folders without `__init__.py`, and pytest's default import mode refuses them together. Change nothing else in that file.

### <a id="k18"></a>K18: erp_testing: enums.py and grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K09](#k09), [K23](#k23) | [K22](#k22), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/testing/stand_in/enums.py`
- `backend/shared/testing/src/erp_testing/models/stand_in/enums/`
- `backend/shared/testing/src/erp_testing/models/postgres/exceptions/`
- `backend/shared/testing/src/erp_testing/models/stand_in/exceptions/`
- `backend/shared/testing/src/erp_testing/models/synthetic/exceptions/`

**Done when:** `uv run --package erp-testing pytest backend/shared/testing/tests -n 2` passes, including `tests/models/stand_in/test_enums.py`. `uv run mypy backend/shared/testing/src` and `uv run ruff check backend/shared/testing` pass. No `enums` folder is left under `backend/shared/testing/src`. Every `exceptions/` folder holds only `__init__.py` and grouped files.

**Brief:**

Convert `erp_testing` to the shapes of D576 (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Enums" and "Exceptions". Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/testing` only. Make the result match the interface.
- `models/stand_in/enums/` becomes `models/stand_in/enums.py` and the folder is removed.
- Every sub-folder of the three `exceptions/` folders is removed (`config/`, `connection/`, `server/`, `answer/`, `request/`, `route/`, `builder/`, `catalog/` with `names/`, `company/`, `user/`).
- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).
- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked). Do not edit tests.

AGENT.md: Exceptions, Data and enums, Imports, no `|` unions. Format only your edited files.

K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.

Interface (the tests and the code meet on it): erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.

Enums:
- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.

Grouped exceptions:
- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.
- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.
- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.
- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.
- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.
- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.
- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.
- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.
- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.
- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.
- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.

Order in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.

### <a id="k19"></a>K19: README and graph of backend/shared/context

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/context/README.md` for its `enums.py` modules and grouped exceptions (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Relink every link to `models/refusals/enums/*`, `models/rights/enums/*` or a removed exception file to its new module: `enums.py`, or the grouped `*_exceptions.py` / `access_errors.py`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k20"></a>K20: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing. No link in `backend/models/README.md` points to a missing file. `uv run pytest tests/layout/test_repository_paths.py` passes if T1.37 has delivered it.

**Brief:**

Update `backend/models/README.md` for the grouped exceptions of `erp_models` (T1.41, TKT-29, D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438: docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md).

- Relink every file link to a removed one-exception file to its grouped module. For example, lines 120 to 122 link `src/erp_models/exceptions/se_exception.py`, `se_error.py` and `se_invalid_model_exception.py`, which all become `src/erp_models/exceptions/base_exceptions.py`.
- Rewrite the prose that says an enum's `enums/` package re-exports it (around line 171). It now says each folder's enums are in one `enums.py` and each model's exceptions in `exceptions/<model>_exceptions.py`, citing D576.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`.

Keep the shape of the root README (the `readme` skill). Do not edit the container READMEs (`backend/README.md`, `backend/shared/README.md`): `ticket_tree.py integrate` redraws them.

### <a id="k21"></a>K21: README and graph of the platform service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/platform/README.md` for its `enums.py` modules and grouped exceptions in models, service and storage (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Relink every link to `models/contracts/enums/*`, `models/health/enums/*` or a removed exception file to its new module (`enums.py`, `*_exceptions.py`, `*_errors.py`).
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.

Keep the root README's shape. Leave the container READMEs (`backend/README.md`, `backend/services/README.md`) to `ticket_tree.py integrate`.

### <a id="k22"></a>K22: README and graph of backend/shared/testing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/testing` prints nothing, and no link of the README points to a missing file.

**Brief:**

Update `backend/shared/testing/README.md` for its `enums.py` and grouped exceptions (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.

- Relink every link to `models/stand_in/enums/*` or a removed exception file to its new module: `models/stand_in/enums.py`, or the grouped files of `postgres/`, `stand_in/` and `synthetic/` `exceptions/`.
- Update the 📁 Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/testing`.

Keep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.

### <a id="k23"></a>K23: Conventions: the open packages leave the transition list of T1.38's rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/layouts/test_layout_pending.py`
- `tests/conventions/layouts/test_shapes_pending.py`

**Done when:** `uv run pytest tests/conventions/layouts -n 2` passes. `uv run ruff check tests/conventions` passes. `uv run pytest tests/conventions -n 2` fails only on the shape findings of the open packages whose conversion has not landed yet; once K01 to K05 and K15 to K18 are integrated, it passes with the open packages off the shapes list and T1.38's rules find nothing in `backend/models`, `backend/shared/*` and platform (the verifier's run).

**Brief:**

Take the open packages off the transition list of the conventions rules T1.38 added (T1.41, acceptance criterion 2). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), Consequences: "Until every package is converted, the new rules skip the packages of a transition list of `tests/conventions/`", and T1.44 removes the list. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

`tests/conventions/helpers.py` holds `LAYOUT_PENDING`, one list read through `layout_pending()`. It also covers the rules of T1.39 (layers on `erp_entities`), T1.42 (models in `erp_models`) and T1.43 (entities). Those rules must keep skipping `platform` and the libraries, so do not empty `LAYOUT_PENDING`.
- If T1.38 already gave its rules (enums.py, no folder named `enums`, an enum only in an `enums.py`, an exception only in its model's or family's file) a list of their own, remove from it every open package: `erp-models`, `erp-config`, `erp-context`, `erp-country-rules`, `erp-lifecycle`, `erp-logging`, `erp-metering`, `erp-outbox`, `erp-testing`, `platform`.
- Otherwise add `SHAPES_PENDING` and `shapes_pending()` per the interface, empty after this ticket. T1.38's rules decide through `layout_converted()`, which is defined in `tests/conventions/helpers.py`, your file, and is used by T1.38's rules only: make `layout_converted(folder)` read `SHAPES_PENDING` instead of `LAYOUT_PENDING` (True when the folder's manifest names a distribution that is not in `SHAPES_PENDING`), so that no rule module of T1.38 changes. Only if a rule module of T1.38 reads `LAYOUT_PENDING` or `layout_pending` directly for those shapes, report its exact path in `blocked_by` (TKT-19) instead of editing it.
- Write `tests/conventions/layouts/test_shapes_pending.py`: every name of the shapes list is a workspace package; a listed package is pending and an unlisted one is not (tmp_path fixtures like `test_layout_pending.py`); and no open package (`backend/models`, `backend/shared/*`, platform) is on it.
- Update `test_layout_pending.py` only if its expectations change.

AGENT.md: Tests, Typing (no `|`), the comments of `helpers.py` in the style of its neighbours.

This task runs first, in wave 1, before the conversions (TKT-4): the list is written against the target of the interface, so the shape rules fail on each open package until its conversion task (K01 to K05, K15 to K18), which depends on this one, lands.

Interface (the tests and the code meet on it): tests/conventions/helpers.py (T1.41):
- `LAYOUT_PENDING: FrozenSet[str]` is unchanged. It still skips packages for the rules of T1.39, T1.42 and T1.43.
- `SHAPES_PENDING: FrozenSet[str] = frozenset()`: the workspace packages, by distribution name, that the rules of T1.38 (enums.py and grouped exceptions) still skip. It is empty after T1.41. If T1.38 already defines such a list under another name, that name is kept instead.
- `def shapes_pending(package_folder: Path) -> bool`: returns `distribution_name(package_folder) in SHAPES_PENDING`.
- `def layout_converted(package_folder: Path) -> bool` (T1.38's) keeps its name and signature, and reads `SHAPES_PENDING` instead of `LAYOUT_PENDING`: True when the folder's manifest names a distribution not in `SHAPES_PENDING`, False for a folder with no manifest or no name.
- tests/conventions/layouts/test_shapes_pending.py: `class TestShapesPending` with `test_every_pending_name_is_a_workspace_package`, `test_a_listed_package_is_pending_and_an_unlisted_one_is_not`, `test_no_open_package_is_pending`.

### <a id="k24"></a>K24: Architecture page: the open packages have enums.py and grouped exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K23](#k23), [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/architecture.md`

**Done when:** Lines 31 to 33 of the page no longer claim `enums/` folders or one exception per file in the open packages. `python3 .claude/scripts/tickets/tree/ticket_tree.py docs T1.41`, or the repository's link check, finds no dead link in the page.

**Brief:**

Update `docs/technical/architecture/architecture.md`, lines 31 to 33, for T1.41 (D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438: docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md). The page says that until E1.10 is merged, the open services still hold "a `models` layer, `enums/` folders and one exception per file".

After this ticket, the open packages (`erp_models`, the libraries of `backend/shared/`, `platform`) have their enums in `enums.py` and their exceptions grouped, and the conventions rules of those shapes cover them. Only the `models` layer (T1.42) and the per-entity services and repositories (T1.43) remain until their tickets. State only that, linking D576. Do not change `docs/specs/`, which is read-only, or `docs/technical/delivery/ci-cd-and-stages.md`, which T1.19 holds.

### <a id="k25"></a>K25: Tests of the grouped exceptions of erp_config, erp_country_rules, erp_logging, erp_metering and erp_outbox

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py`
- `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py`
- `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py`
- `backend/shared/metering/tests/models/test_metering_exceptions_layout.py`
- `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py backend/shared/metering/tests/models/test_metering_exceptions_layout.py backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` reports no error. Run with `uv run --package <lib> pytest <file>`, each file fails only on the `__module__`, folder-content and order assertions of the grouped modules not written yet. `uv run ruff check` and `uv run ruff format --check` pass on the five files.

**Brief:**

Write first, and red, the tests that the exception grouping of five libraries of `backend/shared/` must pass (T1.41, acceptance criterion 1), so that each conversion task (K01 to K05) depends on its tests (TKT-4). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), "Exceptions": a model's exceptions in `exceptions/<model>_exceptions.py` with `SEInvalid<Model>Exception` first, an error family `SE<Domain>Error` and its subclasses in `exceptions/<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them through a sorted `__all__`, and no one-exception file left. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

Files, one class each, in the style of `backend/models/tests/exceptions/base_exceptions/` (K07):
- `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py`, class `TestConfigExceptionsLayout`, for the interface block [K01].
- `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py`, class `TestCountryRulesExceptionsLayout`, for the interface block [K02].
- `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py`, class `TestLoggingExceptionsLayout`, for the interface block [K03].
- `backend/shared/metering/tests/models/test_metering_exceptions_layout.py`, class `TestMeteringExceptionsLayout`, for the interface block [K04].
- `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py`, class `TestOutboxExceptionsLayout`, for the interface block [K05].

In each, for the library's block of the interface, and with no mock:
- every class named is importable from its package (`erp_<lib>.models[.<area>].exceptions`) and its `__module__` is the grouped module named, such as `erp_models.exceptions.errors.configuration.app_config_errors` (this fails until the conversion lands);
- each package's `__all__` is sorted and holds exactly the classes the block names for it;
- each listed `exceptions/` folder of `src/`, found from `Path(<package>.__file__)`, holds only `__init__.py` and the grouped files named, with no sub-folder but `__pycache__`;
- in each grouped file, read with `ast`, the first top-level class is the base the block names first, and every other class comes after its base;
- each class keeps its base (`issubclass` against the root the block names).
Parametrise one case per class or per file. Do not touch the existing tests of these libraries (`backend/models/tests/exceptions/errors/test_outbox_exceptions.py` stays as it is): the conversion tasks leave them unchanged. Use the full import paths only, never a module path of a one-exception file.

AGENT.md, Tests: names as sentences, `pytest.mark.parametrize`, no `|` unions, no `__init__.py`. Run `uv run ruff format` on your files only. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4); the files import only modules that exist today (the packages `erp_<lib>.models...exceptions`), so a collection error is your own to fix.

Interface (the tests and the code meet on it): The grouped exception modules of five libraries of backend/shared/, which K01 to K05 write (T1.41, D576). Each block is, word for word, the interface of the task named.

[K01] erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.
- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.
- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.

The sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.

[K02] erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.
- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.
- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.
- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.
- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.
- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.

Order: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.

[K03] erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.
- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.

[K04] erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.
- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.
- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.
- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.
- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.
- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.
- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.

Order: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.

[K05] erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.
- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.

Test side (K25): one file and one class per library, `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` with `TestConfigExceptionsLayout` (K01); `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` with `TestCountryRulesExceptionsLayout` (K02); `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` with `TestLoggingExceptionsLayout` (K03); `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` with `TestMeteringExceptionsLayout` (K04); `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` with `TestOutboxExceptionsLayout` (K05).

### <a id="k26"></a>K26: Clear the three verification blockers: context test import mode, sample catalog exceptions folder, SE roots in the shape scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K07](#k07), [K16](#k16) | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/pyproject.toml`
- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`
- `backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py`
- `backend/models/tests/catalogs/sample_catalogs/sample_catalog.py`
- `backend/models/tests/catalogs/yaml_catalogs/test_yaml_catalog.py`
- `tests/conventions/shapes/shape_scanner.py`
- `tests/conventions/shapes/test_shape_scanner.py`

**Done when:** `uv run pytest tests/conventions -n 2` passes; `uv run --package erp-context pytest backend/shared/context/tests -n 2` collects and passes both `test_enums.py` files; `uv run --package erp-models pytest backend/models/tests/catalogs -n 2` passes; `git ls-files backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py` lists nothing once integrated (the file exists only under `exceptions/`); `uv run ruff check` and `uv run ruff format --check` pass on the edited files.

**Brief:**

Verification round 1 of T1.41 failed on three things no task of the plan owned (added with the person's approval on 2026-11-29, TKT-11). Fix exactly these, nothing else:

1. `backend/shared/context/pyproject.toml`: in `[tool.pytest.ini_options]`, set `addopts = "--strict-markers --timeout=300 --import-mode=importlib"`, as `backend/platform/pyproject.toml` and `backend/devops/pyproject.toml` already do. Two test files share the basename `test_enums.py` (`tests/models/refusals/test_enums.py`, `tests/models/rights/test_enums.py`) and tests folders have no `__init__.py` (AGENT.md, Tests), so the default import mode cannot collect both.

2. Move `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py` to `backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py` (no `__init__.py`: tests folders have none), and update its two importers, `sample_catalog.py` and `test_yaml_catalog.py`, to `from tests.catalogs.yaml_catalog.exceptions.sample_catalog_exceptions import ...`. The one-class-per-file convention allows a grouped file only inside a folder named `exceptions` (`tests/conventions/convention_scanner.py`, `grouped_file`); the file content does not change.

3. `tests/conventions/shapes/shape_scanner.py`: `misplaced_exceptions()` reports `backend/models/src/erp_models/exceptions/base_exceptions.py` lines 6, 20 and 34, the three roots of the SE hierarchy (`SEException`, `SEError`, `SEInvalidModelException`), because they fit neither grouped-file pattern (`<model>_exceptions.py` opened by `SEInvalid<Model>Exception`, `<domain>_errors.py` opened by `SE<Domain>Error`). Accept exactly these three class names in exactly that file, and nowhere else: add a `ClassVar` (for example `SE_ROOTS_FILE` and `SE_ROOTS`) listed under `Attributes:` with the reason in `Notes:` (they are the bases every grouped file derives from, so no grouped file can open with them). Do not widen any other rule. In `tests/conventions/shapes/test_shape_scanner.py`, add tests that (a) a tree with those three roots in `erp_models/exceptions/base_exceptions.py` reports nothing, and (b) the same three classes in any other file are still reported. Keep every existing broken-tree case failing its rule exactly once.

Assumption (TKT-8): no specification states where the SE roots live; the narrowest exemption is the conservative choice. Follow AGENT.md (no `|`, docstrings, banners, imports).

### <a id="k27"></a>K27: Rename erp_logging's errors file to logging_setup_errors.py and fix the entities README link

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K03](#k03), [K25](#k25), [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py`
- `backend/models/src/erp_models/exceptions/errors/configuration/logging_setup_errors.py`
- `backend/shared/logging/src/erp_logging/models/exceptions/__init__.py`
- `backend/shared/entities/README.md`

**Done when:** `uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes; `uv run pytest tests/conventions -n 2` reports nothing in `backend/shared/logging` or `backend/shared/entities`; `uv run pytest tests/layout/test_repository_paths.py` passes; `python3 .claude/scripts/docs/readmes.py check` prints nothing about `backend/shared/entities`; `logging_errors.py` no longer exists; ruff check and ruff format --check pass on the edited files.

**Brief:**

Second plan change, approved by the person on 2026-11-29 (TKT-11). Verification of T1.41 still fails on two things no task owned:

1. `backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py` opens with its family base `SELoggingSetupError`. The shape convention (`tests/conventions/shapes/shape_scanner.py`) wants a `<domain>_errors.py` file named after the base it opens with, so the file must be `logging_setup_errors.py`, and the layout test `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` (fixed by K25) already expects `erp_models.exceptions.errors.configuration.logging_setup_errors`. Rename the file with `git mv`-equivalent semantics: create `logging_setup_errors.py` with exactly the same content and delete `logging_errors.py`; update the import in `__init__.py` (keep its sorted `__all__`, the public import path `erp_logging.models.exceptions` does not change). Do not rename any class.

2. `backend/shared/entities/README.md` line 99 links to `../../models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py`, which T1.41 grouped into `../../models/src/erp_models/exceptions/errors/operation_not_supported_errors.py`. Point the link at the grouped file; change nothing else in the README (the graph stays as it is unless `readmes.py check` asks for a redraw, then run `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`).

Follow AGENT.md.

Interface: `from erp_logging.models.exceptions import SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError` keeps working; only the module behind it changes to `erp_models.exceptions.errors.configuration.logging_setup_errors`.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "erp_config: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K25",
      "K23"
    ],
    "files": [
      "backend/shared/config/src/erp_config/models/exceptions/"
    ],
    "brief": "Group the exceptions of `erp_config` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": a model's exceptions in `exceptions/<model>_exceptions.py` with `SEInvalid<Model>Exception` first, an error family `SE<Domain>Error` and its subclasses in `exceptions/<domain>_errors.py`, and each `exceptions/__init__.py` re-exports them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run the harness codemod T1.38 delivered (named in docs/tickets/T1.38/IMPLEMENTATION.md, under `.claude/scripts/`) on `backend/shared/config` only. Make the result match the interface exactly.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19) and never write your own.\n- Remove `models/exceptions/loading/`, `models/exceptions/sections/` and every one-exception file. `erp_models.exceptions.errors.configuration` re-exports every class through a sorted `__all__`.\n- Keep bases, docstrings and messages unchanged. No caller imports a sub-module by its path (checked), and the tests are left as they are.\n\nAGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.\n\nYour tests are K25's `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` (`TestConfigExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.\n- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.\n\nThe sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-config pytest backend/shared/config/tests -n 2`, `uv run mypy backend/shared/config/src` and `uv run ruff check backend/shared/config` pass. `backend/shared/config/src/erp_config/models/exceptions/` holds only `__init__.py`, `app_config_errors.py` and `config_section_exceptions.py`. `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.",
    "interface": "erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.\n- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.\n\nThe sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K02",
    "title": "erp_country_rules: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K25",
      "K23"
    ],
    "files": [
      "backend/shared/country-rules/src/erp_country_rules/models/exceptions/"
    ],
    "brief": "Group the exceptions of `erp_country_rules` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": model exceptions in `<model>_exceptions.py` with `SEInvalid<Model>Exception` first, error families in `<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/country-rules` only. Make the result match the interface.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Remove the sub-folders `config/`, `errors/`, `packs/`, `rules/` and `versions/` of `models/exceptions/`. The folder then holds exactly the five grouped files, the folder limit.\n- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked), and the tests are left unchanged.\n\nAGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.\n\nYour tests are K25's `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` (`TestCountryRulesExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.\n- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.\n- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.\n- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.\n- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.\n\nOrder: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2`, `uv run mypy backend/shared/country-rules/src` and `uv run ruff check backend/shared/country-rules` pass. `models/exceptions/` holds only `__init__.py` and the five grouped files of the interface. `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.",
    "interface": "erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.\n- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.\n- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.\n- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.\n- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.\n\nOrder: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K03",
    "title": "erp_logging: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K25",
      "K23"
    ],
    "files": [
      "backend/shared/logging/src/erp_logging/models/exceptions/"
    ],
    "brief": "Group the three exceptions of `erp_logging` into one error-family file (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": an error family `SE<Domain>Error` and its subclasses share `exceptions/<domain>_errors.py`, re-exported by `exceptions/__init__.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/logging` only.\n- Read the three classes' bases. The family's root goes first, then the others sorted by name, a subclass after its base.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Keep bases, docstrings and messages. The tests are left unchanged.\n\nAGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.\n\nYour tests are K25's `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` (`TestLoggingExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.",
    "done_when": "`uv run --package erp-logging pytest backend/shared/logging/tests -n 2`, `uv run mypy backend/shared/logging/src` and `uv run ruff check backend/shared/logging` pass. `models/exceptions/` holds only `__init__.py` and `logging_errors.py`. `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.",
    "interface": "erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.",
    "wave": 2
  },
  {
    "id": "K04",
    "title": "erp_metering: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K25",
      "K23"
    ],
    "files": [
      "backend/shared/metering/src/erp_metering/models/calls/exceptions/",
      "backend/shared/metering/src/erp_metering/models/events/exceptions/",
      "backend/shared/metering/src/erp_metering/models/metering/exceptions/"
    ],
    "brief": "Group the exceptions of `erp_metering` (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": model exceptions in `<model>_exceptions.py` with `SEInvalid<Model>Exception` first, error families in `<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/metering` only. Make the result match the interface.\n- Remove every sub-folder of the three `exceptions/` folders: `budget_check/`, `paid_call/` with `paid_call/scope/`, `reservation/`, `settlement/`, `usage_event/` with `usage_event/fields/`.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Keep bases, docstrings and messages. The tests are left unchanged.\n\nAGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.\n\nYour tests are K25's `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` (`TestMeteringExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.\n- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.\n- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.\n- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.\n- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.\n- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.\n- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.\n\nOrder: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-metering pytest backend/shared/metering/tests -n 2`, `uv run mypy backend/shared/metering/src` and `uv run ruff check backend/shared/metering` pass. The three `exceptions/` folders hold only `__init__.py` and the grouped files of the interface. `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.",
    "interface": "erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.\n- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.\n- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.\n- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.\n- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.\n- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.\n- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.\n\nOrder: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K05",
    "title": "erp_outbox: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K25",
      "K23"
    ],
    "files": [
      "backend/shared/outbox/src/erp_outbox/models/exceptions/"
    ],
    "brief": "Group the exceptions of `erp_outbox` into one error-family file (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": `SE<Domain>Error` and its subclasses share `exceptions/<domain>_errors.py`, re-exported by `exceptions/__init__.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/outbox` only.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- `tests/models/exceptions/test_outbox_exceptions.py` imports `from erp_outbox.models import exceptions` and the three classes from the package. It must keep passing unchanged.\n- Keep bases, docstrings and messages.\n\nAGENT.md: Exceptions, Imports, no `|` unions. Format only your edited files.\n\nYour tests are K25's `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` (`TestOutboxExceptionsLayout`): they check the grouped modules of the interface and must pass; do not change them. K23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.",
    "done_when": "`uv run --package erp-outbox pytest backend/shared/outbox/tests -n 2`, `uv run mypy backend/shared/outbox/src` and `uv run ruff check backend/shared/outbox` pass. `models/exceptions/` holds only `__init__.py` and `outbox_errors.py`. `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` passes, and `uv run pytest tests/conventions -n 2` reports no finding under the package's folder.",
    "interface": "erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "erp_context test_enums.py for refusals and rights",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/context/tests/models/refusals/test_enums.py",
      "backend/shared/context/tests/models/refusals/test_enums.py",
      "backend/shared/context/tests/models/rights/test_enums.py",
      "backend/shared/context/tests/models/rights/test_enums.py"
    ],
    "brief": "Write the `test_enums.py` files of `erp_context` before its conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\": one `enums.py` per folder, sorted by name, with its `test_enums.py`, and no folder named `enums`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nFor `tests/models/refusals/` (RefusalReason) and `tests/models/rights/` (PolicyEffect):\n- Move every assertion of `enums/test_refusal_reason.py` (resp. `enums/test_policy_effect.py`) into `test_enums.py`, one class `TestEnums`.\n- Delete the old file and its tests `enums/` folder.\n- Add a test that `Path(erp_context.models.<area>.enums.__file__).name == \"enums.py\"`, which fails until K15 lands.\n- Add a test that the enum is a `StrEnum` with unique values.\n- Keep importing from `erp_context.models.<area>.enums`. `tests/models/refusals/exceptions/test_access_errors.py` keeps working unchanged: do not edit it.\n\nAGENT.md, Tests: names as sentences, parametrize the members, no mocks, no `|` unions. Format only your files.\n\nInterface (the tests and the code meet on it): erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.\n- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.\n- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.\n\nGrouped exceptions:\n- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.\n- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.\n- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.\n- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.\n- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.\n- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.\n- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).\n- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).\n- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-context pytest backend/shared/context/tests/models/refusals/test_enums.py backend/shared/context/tests/models/rights/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K15 lands. No `enums/` folder is left under `backend/shared/context/tests`. `uv run ruff check backend/shared/context/tests/models` passes.",
    "interface": "erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.\n- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.\n- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.\n\nGrouped exceptions:\n- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.\n- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.\n- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.\n- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.\n- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.\n- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.\n- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).\n- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).\n- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "erp_models tests: StrEnum conventions on enums.py, base exceptions tests, grouped test-helper exceptions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/test_str_enum_conventions.py",
      "backend/models/tests/exceptions/se_errors/test_se_error.py",
      "backend/models/tests/exceptions/se_exceptions/test_se_exception.py",
      "backend/models/tests/exceptions/se_invalid_model_exceptions/test_se_invalid_model_exception.py",
      "backend/models/tests/exceptions/se_errors/test_se_error.py",
      "backend/models/tests/exceptions/se_exceptions/test_se_exception.py",
      "backend/models/tests/exceptions/se_invalid_model_exceptions/test_se_invalid_model_exception.py",
      "backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py",
      "backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py",
      "backend/models/tests/catalogs/yaml_catalog/se_sample_catalog_invalid_names.py",
      "backend/models/tests/catalogs/sample_catalogs/sample_catalog.py",
      "backend/models/tests/catalogs/yaml_catalogs/test_yaml_catalog.py"
    ],
    "brief": "Write the tests of the `erp_models` conversion (T1.41) before the code. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\" and \"Exceptions\", and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). See docs/technical/architecture/repository-layout.md for the target layout.\n\n1. **StrEnum conventions test** (`backend/models/tests/test_str_enum_conventions.py`, acceptance criterion 2 of docs/tickets/T1.41/TICKET.md): rewrite `TestStrEnumConventions` so that it checks `enums.py` instead of `enums/` folders. `offenders(root)` reports: a `StrEnum` class in a file not named `enums.py`; a `StrEnum` without `@unique`; a member missing from `Attributes:`; the classes of one `enums.py` not sorted by name; and any folder named `enums` under `root`. Drop the re-export check: `enums.py` is the module itself. `write_tree` writes `root/payments/enums.py`. Keep `test_the_real_tree_has_no_offender` on `src/erp_models`. Parametrise one case per broken rule (`no-unique`, `not-in-enums-py`, `member-missing-from-attributes`, `not-sorted`, `enums-folder`), each reported exactly once. Keep the tests that a non-StrEnum class and a missing tree report nothing.\n2. **Base exceptions tests:** D576 groups `SEException`, `SEError` and `SEInvalidModelException` into `erp_models/exceptions/base_exceptions.py`, the name docs/technical/delivery/ci-cd-and-stages.md already uses. Move the three `backend/models/tests/exceptions/test_se_*.py` files into the folder `backend/models/tests/exceptions/base_exceptions/` (AGENT.md, Tests: one folder per source file that needs several test classes) and delete the old files. Keep every assertion. Add one assertion per class that `<Class>.__module__ == \"erp_models.exceptions.base_exceptions\"`, so the tests fail until K16 lands. Keep importing from the package `erp_models.exceptions`.\n3. **Test-helper exceptions:** no one-exception file may remain in an open package (criterion 1). Merge `se_sample_catalog_invalid_names.py` and `se_sample_catalog_unreadable.py` into `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`, with the same classes and bases, sorted by name. Delete the two files, and update the imports of `sample_catalog.py` and `test_yaml_catalog.py`.\n\nFollow AGENT.md, Tests: one `Test<Subject>` class per file, test names as sentences, no unittest.mock, no `|` unions. Run `uv run ruff format` on the files you edited only.\n\nInterface (the tests and the code meet on it): erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.\n\nGrouped modules (src = backend/models/src/erp_models):\n- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == \"erp_models.exceptions.base_exceptions\"`. Re-exported by `erp_models.exceptions`.\n- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.\n- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.\n- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.\n- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.\n- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.\n- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.\n- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.\n- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.\n- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.\n- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.\n- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.\n\nOrder in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.\n\nTest side:\n- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.\n- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/test_str_enum_conventions.py backend/models/tests/catalogs -n 2` passes. The tests in `backend/models/tests/exceptions/base_exceptions/` load and fail only on the `__module__` assertions until K16 lands. `uv run ruff check backend/models/tests` passes. No `test_se_*.py` is left directly in `backend/models/tests/exceptions/`.",
    "interface": "erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.\n\nGrouped modules (src = backend/models/src/erp_models):\n- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == \"erp_models.exceptions.base_exceptions\"`. Re-exported by `erp_models.exceptions`.\n- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.\n- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.\n- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.\n- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.\n- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.\n- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.\n- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.\n- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.\n- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.\n- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.\n- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.\n\nOrder in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.\n\nTest side:\n- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.\n- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "platform test_enums.py for contracts and health",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/outputs/contracts/test_enums.py",
      "backend/models/tests/outputs/contracts/test_enums.py",
      "backend/models/tests/schema/health_status/test_enums.py",
      "backend/models/tests/schema/health_status/test_enums.py"
    ],
    "brief": "Write the `test_enums.py` files of the platform service before its conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\": each folder's enums are in one `enums.py`, sorted by name, with a `test_enums.py` beside its tests, and no folder is named `enums`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The service is still in `backend/services/platform` (T1.37 not merged). If T1.37 has merged by the time you run, the same files are under `backend/platform`: report it in `blocked_by` rather than writing elsewhere.\n\nFor each of `tests/models/contracts/` and `tests/models/health/`:\n- Move every assertion of `enums/test_contract_change_kind.py` (resp. `enums/test_health_state.py`) into `test_enums.py`, one class `TestEnums`.\n- Delete the old file. The tests' `enums/` folder disappears with it.\n- Add one test that the module is a file: `from erp_models.catalogs.refusals import enums` then `Path(enums.__file__).name == \"enums.py\"`. This test fails until K17 lands.\n- Add one test that the enum is a `StrEnum` decorated `@unique`: its values are unique, and `issubclass(<Enum>, StrEnum)`.\n- Keep importing the enum from `erp_platform.models.<area>.enums`.\n\nFollow AGENT.md, Tests: names as sentences, `pytest.mark.parametrize` for the members, no mocks, no `|` unions. Format only your files.\n\nInterface (the tests and the code meet on it): platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.\n- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.\n- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.\n\nGrouped exceptions:\n- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.\n- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.\n- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.\n- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.\n- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.\n- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.\n- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.\n- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.\n\nOrder in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.\n\nYour two `test_enums.py` files share one basename, which pytest's default import mode refuses when they are collected together. K17 adds `--import-mode=importlib` to `backend/platform/pyproject.toml` (plan change approved on 2026-11-29). Prove each file loads on its own (`pytest --collect-only <file>`), and do not edit that file or report it as blocking.",
    "done_when": "`uv run --package platform pytest backend/models/tests/outputs/contracts/test_enums.py backend/models/tests/schema/health_status/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K17 lands. No `enums/` folder is left under `backend/platform/tests`. `uv run ruff check backend/platform/tests/models` passes.",
    "interface": "platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.\n- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.\n- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.\n\nGrouped exceptions:\n- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.\n- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.\n- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.\n- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.\n- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.\n- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.\n- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.\n- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.\n\nOrder in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "erp_testing test_enums.py for stand_in",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/testing/stand_in/test_enums.py"
    ],
    "brief": "Write the `test_enums.py` of `erp_testing`'s stand-in models before the conversion (T1.41). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\": one `enums.py` per folder with its `test_enums.py`. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nCreate `backend/models/tests/testing/stand_in/test_enums.py` with one class `TestEnums` for `HttpMethod`. Read `backend/models/src/erp_models/testing/stand_in/enums.py` for its members. Cover:\n- each member's value (parametrised);\n- that it is a `StrEnum` with unique values;\n- that `Path(erp_models.testing.stand_in.enums.__file__).name == \"enums.py\"`, which fails until K18 lands.\n\nImport from `erp_models.testing.stand_in.enums`. AGENT.md, Tests: names as sentences, no mocks, no `|` unions. Format only your file.\n\nInterface (the tests and the code meet on it): erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.\n\nGrouped exceptions:\n- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.\n- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.\n- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.\n- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.\n- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.\n- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.\n- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.\n- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.\n- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.\n- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.\n- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-testing pytest backend/models/tests/testing/stand_in/test_enums.py -n 2` runs, and fails only on the `enums.py` file test until K18 lands. `uv run ruff check backend/shared/testing/tests/models/stand_in` passes.",
    "interface": "erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.\n\nGrouped exceptions:\n- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.\n- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.\n- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.\n- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.\n- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.\n- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.\n- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.\n- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.\n- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.\n- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.\n- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "README and graph of backend/shared/config",
    "agent": "doc-writer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/"
    ],
    "brief": "Update `backend/shared/config/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Relink every link to a removed exception file (`models/exceptions/loading/*`, `sections/*`) to `models/exceptions/app_config_errors.py` or `config_section_exceptions.py`.\n- Update the 📁 Structure tree and any prose on the exceptions' layout.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/config`.\n\nKeep the root README's shape (`readme` skill). Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "README and graph of backend/shared/country-rules",
    "agent": "doc-writer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/"
    ],
    "brief": "Update `backend/shared/country-rules/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Relink every link to a removed exception file to its grouped module: `country_rules_config_exceptions.py`, `country_rules_errors.py`, `country_pack_exceptions.py`, `country_rule_exceptions.py` or `rule_version_exceptions.py`, all in `models/exceptions/`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/country-rules`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/country-rules` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "README and graph of backend/shared/logging",
    "agent": "doc-writer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/"
    ],
    "brief": "Update `backend/shared/logging/README.md` for its grouped error family (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Lines 80 and 83 link `src/erp_logging/models/exceptions/se_logging_config_unreadable_error.py` and `se_logging_config_invalid_error.py`. Relink them, and any other link to a removed file, to `src/erp_logging/models/exceptions/logging_errors.py`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "README and graph of backend/shared/metering",
    "agent": "doc-writer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/"
    ],
    "brief": "Update `backend/shared/metering/README.md` for its grouped exceptions (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Line 90 links `src/erp_metering/models/metering/exceptions/se_metering_budget_exhausted_error.py`. Relink it to `metering_errors.py`.\n- Relink every other removed exception file to its grouped module: `budget_check_exceptions.py`, `paid_call_exceptions.py`, `reservation_exceptions.py`, `settlement_exceptions.py` or `usage_event_exceptions.py`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/metering`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "README and graph of backend/shared/outbox",
    "agent": "doc-writer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/"
    ],
    "brief": "Update `backend/shared/outbox/README.md` for its grouped error family (T1.41, TKT-29). The grouping follows D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Line 88 links `src/erp_outbox/models/exceptions/se_outbox_store_error.py`. Relink it, and every other removed exception file, to `src/erp_outbox/models/exceptions/outbox_errors.py`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "erp_context: enums.py and grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K23"
    ],
    "files": [
      "backend/models/src/erp_models/context/enums.py",
      "backend/shared/context/src/erp_context/models/refusals/enums/",
      "backend/shared/context/src/erp_context/models/rights/enums.py",
      "backend/shared/context/src/erp_context/models/rights/enums/",
      "backend/shared/context/src/erp_context/models/context/exceptions/",
      "backend/shared/context/src/erp_context/models/refusals/exceptions/",
      "backend/shared/context/src/erp_context/models/rights/exceptions/"
    ],
    "brief": "Convert `erp_context` to the shapes of D576 (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\" (one `enums.py` per folder, sorted by name, no folder named `enums`) and \"Exceptions\" (`<model>_exceptions.py` with its base first, `<domain>_errors.py` per error family, re-exported by each `exceptions/__init__.py`). Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/context` only. Make the result match the interface.\n- `models/refusals/enums/` becomes `models/refusals/enums.py`, and `models/rights/enums/` becomes `models/rights/enums.py`. Each is a `@unique StrEnum` with its `Attributes:`, and the folders are removed.\n- Every sub-folder of the three `exceptions/` folders is removed (`context_config/`, `record_ref/`, `request_context/`, `user_context/`, `access/`, `catalogs/`, `codes/` with `identity/` and `keys/`, `problems/` with `identity/` and `message/`).\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked). Do not edit tests: K06 owns the new ones.\n\nAGENT.md: Exceptions, Data and enums, Imports, no `|` unions. Format only your edited files.\n\nK23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.\n- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.\n- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.\n\nGrouped exceptions:\n- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.\n- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.\n- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.\n- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.\n- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.\n- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.\n- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).\n- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).\n- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, including `tests/models/refusals/test_enums.py` and `tests/models/rights/test_enums.py`. `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context` pass. `find backend/shared/context/src -type d -name enums` prints nothing. Every `exceptions/` folder holds only `__init__.py` and grouped files.",
    "interface": "erp_context (backend/shared/context/src/erp_context, T1.41, D576). Import paths do not change: `erp_context.models.<area>.enums` and `erp_context.models.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/refusals/enums.py`: `RefusalReason(StrEnum)`, `@unique`, members unchanged.\n- `models/rights/enums.py`: `PolicyEffect(StrEnum)`, `@unique`, members unchanged.\n- Both modules' `__file__` end in `enums.py`. No `enums/` folder is left.\n\nGrouped exceptions:\n- `models/context/exceptions/context_config_exceptions.py`: `SEInvalidContextConfigException`, `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`.\n- `models/context/exceptions/record_ref_exceptions.py`: `SEInvalidRecordRefException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`.\n- `models/context/exceptions/request_context_exceptions.py`: `SEInvalidRequestContextException`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`.\n- `models/context/exceptions/user_context_exceptions.py`: `SEInvalidUserContextException`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`.\n- `models/refusals/exceptions/access_errors.py`: `SEAccessDeniedError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`.\n- `models/refusals/exceptions/refusal_catalog_exceptions.py`: `SEInvalidRefusalCatalogException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`.\n- `models/refusals/exceptions/refusal_code_exceptions.py`: `SEInvalidRefusalCodeException` and the seven `SERefusalCodeInvalid*` (`ActionKey`, `Code`, `Reason`, `Reference`, `Status`, `TitleKey`, `WhyKey`).\n- `models/refusals/exceptions/problem_exceptions.py`: `SEInvalidProblemException` and the eight `SEProblemInvalid*` (`Action`, `Code`, `Detail`, `Instance`, `Reference`, `Status`, `Title`, `Type`).\n- `models/rights/exceptions/rights_decision_exceptions.py`: `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "erp_models: grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K23"
    ],
    "files": [
      "backend/models/src/erp_models/exceptions/",
      "backend/models/src/erp_models/base/exceptions/",
      "backend/models/src/erp_models/catalogs/yaml_catalogs/exceptions/",
      "backend/models/src/erp_models/errors/error_catalogs/exceptions/",
      "backend/models/src/erp_models/errors/error_code_entries/exceptions/",
      "backend/models/src/erp_models/events/event_envelopes/exceptions/",
      "backend/models/src/erp_models/idempotency/idempotency_keys/exceptions/",
      "backend/models/src/erp_models/ids/exceptions/",
      "backend/models/src/erp_models/money/money/exceptions/",
      "backend/models/src/erp_models/paging/cursor_pages/exceptions/",
      "backend/models/src/erp_models/times/utc_timestamps/exceptions/"
    ],
    "brief": "Group every exception of `erp_models` per model or per error family (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": a model's exceptions share `exceptions/<model>_exceptions.py` with its base `SEInvalid<Model>Exception` first, and each `exceptions/__init__.py` re-exports them. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run the harness codemod T1.38 delivered (it is named in docs/tickets/T1.38/IMPLEMENTATION.md, under `.claude/scripts/`) on `backend/models` only. Then make the result match the interface exactly. The SE roots go in `exceptions/base_exceptions.py`, the name docs/technical/delivery/ci-cd-and-stages.md uses, even if the codemod picks another name.\n- If the codemod does not exist, or would write a file outside your files, stop and report it in `blocked_by` (TKT-19). Never write a codemod of your own.\n- Remove every one-exception file and the sub-folder `events/exceptions/fields/`.\n- Keep every class's base, docstring and message unchanged.\n- Each `exceptions/__init__.py` imports from its grouped files and re-exports through a sorted `__all__`.\n- No caller outside these folders imports an exception sub-module by its path (checked when planning), so no other file changes. If one does, report it in `blocked_by`.\n- Do not touch the tests: K07 owns them.\n\nAGENT.md: Exceptions, Imports (`from __future__ import annotations` first), Docstrings, no `|` unions. Run `uv run ruff format` on your edited files only.\n\nK23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.\n\nGrouped modules (src = backend/models/src/erp_models):\n- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == \"erp_models.exceptions.base_exceptions\"`. Re-exported by `erp_models.exceptions`.\n- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.\n- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.\n- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.\n- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.\n- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.\n- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.\n- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.\n- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.\n- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.\n- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.\n- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.\n\nOrder in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.\n\nTest side:\n- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.\n- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2` passes, including the `__module__` tests of `tests/exceptions/base_exceptions/` and `test_str_enum_conventions.py`. `uv run mypy backend/models/src` and `uv run ruff check backend/models` pass. `find backend/models/src -type d -name enums -o -type d -path '*exceptions/*' -not -name __pycache__` prints nothing. Every `exceptions/` folder holds only `__init__.py` and `*_exceptions.py` or `*_errors.py` files.",
    "interface": "erp_models (T1.41, D576). The import paths callers use do not change: every exception is still imported from its package `erp_models.<area>.exceptions`, re-exported through a sorted `__all__`.\n\nGrouped modules (src = backend/models/src/erp_models):\n- `exceptions/base_exceptions.py`: `SEException`, `SEError`, `SEInvalidModelException`, with the bases they have today. `<Class>.__module__ == \"erp_models.exceptions.base_exceptions\"`. Re-exported by `erp_models.exceptions`.\n- `base/exceptions/opaque_id_exceptions.py`: `SEInvalidOpaqueIdException`, `SEOpaqueIdInvalidValue`.\n- `catalogs/exceptions/yaml_catalog_exceptions.py`: `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`.\n- `errors/catalogs/exceptions/error_catalog_exceptions.py`: `SEInvalidErrorCatalogException`, `SEErrorCatalogInvalidCodes`, `SEErrorCatalogUnknownCode`, `SEErrorCatalogUnreadable`.\n- `errors/entries/exceptions/error_code_entry_exceptions.py`: `SEInvalidErrorCodeEntryException`, `SEErrorCodeEntryInvalidAction`, `SEErrorCodeEntryInvalidReference`, `SEErrorCodeEntryInvalidTitle`, `SEErrorCodeEntryInvalidWhy`.\n- `events/exceptions/event_envelope_exceptions.py`: `SEInvalidEventEnvelopeException` and the five `SEEventEnvelopeInvalid*` (`CompanyId`, `EventId`, `EventType`, `OccurredAt`, `Payload`). The folder `events/exceptions/fields/` is removed.\n- `idempotency/exceptions/idempotency_key_exceptions.py`: `SEInvalidIdempotencyKeyException`, `SEIdempotencyKeyInvalidValue`.\n- `ids/exceptions/company_id_exceptions.py`: `SEInvalidCompanyIdException`, `SECompanyIdInvalidValue`.\n- `ids/exceptions/record_id_exceptions.py`: `SEInvalidRecordIdException`, `SERecordIdInvalidValue`.\n- `money/exceptions/money_exceptions.py`: `SEInvalidMoneyException`, `SEMoneyCurrencyMismatch`, `SEMoneyInvalidAmount`, `SEMoneyInvalidCurrency`.\n- `paging/exceptions/cursor_page_exceptions.py`: `SEInvalidCursorPageException`, `SECursorPageInvalidItems`, `SECursorPageInvalidNextCursor`.\n- `times/exceptions/utc_timestamp_exceptions.py`: `SEInvalidUtcTimestampException`, `SEUtcTimestampInvalidInstant`.\n\nOrder in each file: the model base `SEInvalid<Model>Exception` (or the root class) first, then the others sorted by name, a subclass always after its base. Each `exceptions/` folder holds only `__init__.py` and its grouped files. erp_models has no enum, and no folder named `enums`.\n\nTest side:\n- `backend/models/tests/test_str_enum_conventions.py::TestStrEnumConventions.offenders(self, root: Path) -> List[str]` reports a StrEnum outside a file named `enums.py`, a missing `@unique`, a member missing from `Attributes:`, unsorted classes in one `enums.py`, and a folder named `enums`. `write_tree(self, root: Path, source: str) -> None` writes `root/payments/enums.py`.\n- `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py`: `SESampleCatalogInvalidNames(Exception)`, `SESampleCatalogUnreadable(SEYamlCatalogUnreadable)`.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "platform: enums.py and grouped exceptions in models, service and storage",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K23"
    ],
    "files": [
      "backend/models/src/erp_models/outputs/contracts/enums.py",
      "backend/platform/src/erp_platform/models/contracts/enums/",
      "backend/models/src/erp_models/schema/health_status/enums.py",
      "backend/platform/src/erp_platform/models/health/enums/",
      "backend/platform/src/erp_platform/models/config/exceptions/",
      "backend/platform/src/erp_platform/models/contracts/exceptions/",
      "backend/platform/src/erp_platform/models/health/exceptions/",
      "backend/platform/src/erp_platform/models/problems/exceptions/",
      "backend/platform/src/erp_platform/service/problems/exceptions/",
      "backend/platform/src/erp_platform/storage/catalogs/exceptions/",
      "backend/platform/pyproject.toml"
    ],
    "brief": "Convert the `platform` service to the shapes of D576 in every layer (T1.41, acceptance criteria 1 and 3). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\" and \"Exceptions\". Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The service is in `backend/services/platform` (T1.37 not merged when planned). If it has moved to `backend/platform`, report it in `blocked_by` so that the plan is updated (TKT-11).\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on the platform folder only. Make the result match the interface.\n- `models/contracts/enums/` becomes `models/contracts/enums.py`, and `models/health/enums/` becomes `models/health/enums.py`. The folders are removed.\n- The sub-folders of `models/contracts/exceptions/` (`contract_change/`, `contract_report/`, `document/`) are removed.\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Keep bases, docstrings and messages. `openapi.json` must not change: enum class names and values stay. The Dockerfile copies folders, not modules, and stays unchanged. Do not edit tests.\n\nAGENT.md: Exceptions, Data and enums, Imports, layers (each layer keeps importing only what it imports today), no `|` unions. Format only your edited files.\n\nK23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.\n- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.\n- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.\n\nGrouped exceptions:\n- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.\n- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.\n- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.\n- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.\n- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.\n- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.\n- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.\n- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.\n\nOrder in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.\n\nYou also own `backend/platform/pyproject.toml` (plan change approved by the person on 2026-11-29, TKT-11): add `--import-mode=importlib` to the `addopts` of its `[tool.pytest.ini_options]`, which becomes `\"--strict-markers --timeout=300 --import-mode=importlib\"`, the same line as `backend/devops/pyproject.toml`. K08's two `tests/models/<area>/test_enums.py` share one basename in folders without `__init__.py`, and pytest's default import mode refuses them together. Change nothing else in that file.",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` passes, including both `test_enums.py`. `uv run mypy backend/platform/src` and `uv run ruff check backend/platform` pass. `docker build -f backend/platform/Dockerfile .` builds. `backend/platform/openapi.json` is unchanged. No `enums` folder is left under `backend/platform/src`.",
    "interface": "platform (backend/platform/src/erp_platform, T1.41, D576). Import paths do not change: enums from `erp_platform.models.<area>.enums`, exceptions from `erp_platform.<layer>.<area>.exceptions`, each package re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/contracts/enums.py` (a module, no `enums/` folder): `ContractChangeKind(StrEnum)`, `@unique`, members unchanged.\n- `models/health/enums.py`: `HealthState(StrEnum)`, `@unique`, members unchanged.\n- `erp_models.outputs.contracts.enums.__file__` and `erp_models.schema.responses.health.enums.__file__` end in `enums.py`.\n\nGrouped exceptions:\n- `models/config/exceptions/platform_config_exceptions.py`: `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`.\n- `models/contracts/exceptions/contract_change_exceptions.py`: `SEInvalidContractChangeException`, `SEContractChangeInvalidKind`, `SEContractChangeInvalidLocation`.\n- `models/contracts/exceptions/contract_report_exceptions.py`: `SEInvalidContractReportException`, `SEContractReportInvalidBreakingChanges`, `SEContractReportInvalidStale`.\n- `models/contracts/exceptions/open_api_document_errors.py`: `SEOpenApiDocumentError`, `SEOpenApiDocumentUnreadableError`.\n- `models/health/exceptions/health_status_exceptions.py`: `SEInvalidHealthStatusException`, `SEHealthStatusInvalidStatus`.\n- `models/problems/exceptions/problem_details_exceptions.py`: `SEInvalidProblemDetailsException`, `SEProblemDetailsInvalidCode`, `SEProblemDetailsInvalidDetail`, `SEProblemDetailsInvalidStatus`, `SEProblemDetailsInvalidTitle`.\n- `service/problems/exceptions/problem_errors.py`: `SEProblemError`, `SEProblemUnknownCodeError`.\n- `storage/catalogs/exceptions/error_code_storage_errors.py`: `SEErrorCodeStorageError`, `SEErrorCodeCatalogUnreadableError`.\n\nOrder in each file: the model base or the family base first, then the others sorted by name. The sub-folders of `models/contracts/exceptions/` are removed. Each `exceptions/` folder holds only `__init__.py` and its grouped files. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K18",
    "title": "erp_testing: enums.py and grouped exceptions",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K23"
    ],
    "files": [
      "backend/models/src/erp_models/testing/stand_in/enums.py",
      "backend/shared/testing/src/erp_testing/models/stand_in/enums/",
      "backend/shared/testing/src/erp_testing/models/postgres/exceptions/",
      "backend/shared/testing/src/erp_testing/models/stand_in/exceptions/",
      "backend/shared/testing/src/erp_testing/models/synthetic/exceptions/"
    ],
    "brief": "Convert `erp_testing` to the shapes of D576 (T1.41, acceptance criterion 1). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Enums\" and \"Exceptions\". Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\n- Run T1.38's harness codemod (named in docs/tickets/T1.38/IMPLEMENTATION.md) on `backend/shared/testing` only. Make the result match the interface.\n- `models/stand_in/enums/` becomes `models/stand_in/enums.py` and the folder is removed.\n- Every sub-folder of the three `exceptions/` folders is removed (`config/`, `connection/`, `server/`, `answer/`, `request/`, `route/`, `builder/`, `catalog/` with `names/`, `company/`, `user/`).\n- If the codemod is missing, or would write outside your files, report it in `blocked_by` (TKT-19).\n- Keep bases, docstrings and messages. No caller imports a sub-module by its path (checked). Do not edit tests.\n\nAGENT.md: Exceptions, Data and enums, Imports, no `|` unions. Format only your edited files.\n\nK23 has taken the open packages off the transition list of T1.38's shape rules, so `tests/conventions/` now judges your package: it must report no shape finding under your folder.\n\nInterface (the tests and the code meet on it): erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.\n\nGrouped exceptions:\n- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.\n- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.\n- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.\n- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.\n- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.\n- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.\n- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.\n- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.\n- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.\n- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.\n- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.",
    "done_when": "`uv run --package erp-testing pytest backend/shared/testing/tests -n 2` passes, including `tests/models/stand_in/test_enums.py`. `uv run mypy backend/shared/testing/src` and `uv run ruff check backend/shared/testing` pass. No `enums` folder is left under `backend/shared/testing/src`. Every `exceptions/` folder holds only `__init__.py` and grouped files.",
    "interface": "erp_testing (backend/shared/testing/src/erp_testing, T1.41, D576). Import paths do not change: `erp_models.testing.postgres.<area>.enums` and `erp_models.testing.postgres.<area>.exceptions`, each re-exporting through a sorted `__all__`.\n\nEnums:\n- `models/stand_in/enums.py`: `HttpMethod(StrEnum)`, `@unique`, members unchanged. `erp_models.testing.stand_in.enums.__file__` ends in `enums.py`, and no `enums/` folder is left.\n\nGrouped exceptions:\n- `models/postgres/exceptions/postgres_server_config_exceptions.py`: `SEInvalidPostgresServerConfigException`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidSearchDirs`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`.\n- `models/postgres/exceptions/postgres_connection_exceptions.py`: `SEInvalidPostgresConnectionException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`.\n- `models/postgres/exceptions/postgres_test_server_errors.py`: `SEPostgresTestServerError`, `SEPostgresBinariesNotFoundError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`.\n- `models/stand_in/exceptions/stand_in_answer_exceptions.py`: `SEInvalidStandInAnswerException`, `SEStandInAnswerInvalidBody`, `SEStandInAnswerInvalidHeaders`, `SEStandInAnswerInvalidStatus`.\n- `models/stand_in/exceptions/stand_in_request_exceptions.py`: `SEInvalidStandInRequestException`, `SEStandInRequestInvalidBody`, `SEStandInRequestInvalidHeaders`, `SEStandInRequestInvalidMethod`, `SEStandInRequestInvalidPath`.\n- `models/stand_in/exceptions/stand_in_route_exceptions.py`: `SEInvalidStandInRouteException`, `SEStandInRouteInvalidMany`, `SEStandInRouteInvalidMethod`, `SEStandInRouteInvalidModel`, `SEStandInRouteInvalidPath`.\n- `models/stand_in/exceptions/stand_in_server_errors.py`: `SEStandInServerError`, `SEStandInServerNoEmptyValueError`, `SEStandInServerNotStartedError`, `SEStandInServerUnknownRouteError`.\n- `models/synthetic/exceptions/synthetic_data_errors.py`: `SESyntheticDataError`, `SESyntheticSectorUnknownError`.\n- `models/synthetic/exceptions/synthetic_catalog_exceptions.py`: `SEInvalidSyntheticCatalogException`, `SESyntheticCatalogInvalidCompanyWords`, `SESyntheticCatalogInvalidEmailDomain`, `SESyntheticCatalogInvalidFirstNames`, `SESyntheticCatalogInvalidLastNames`, `SESyntheticCatalogInvalidSectors`, `SESyntheticCatalogUnreadable`.\n- `models/synthetic/exceptions/synthetic_company_exceptions.py`: `SEInvalidSyntheticCompanyException`, `SESyntheticCompanyInvalidId`, `SESyntheticCompanyInvalidName`, `SESyntheticCompanyInvalidSector`.\n- `models/synthetic/exceptions/synthetic_user_exceptions.py`: `SEInvalidSyntheticUserException`, `SESyntheticUserInvalidCompanyId`, `SESyntheticUserInvalidEmail`, `SESyntheticUserInvalidId`, `SESyntheticUserInvalidName`.\n\nOrder in each file: the model or family base first, then the others sorted by name, a subclass always after its base. Every sub-folder of an `exceptions/` folder is removed. Bases, messages and docstrings are unchanged.",
    "wave": 2
  },
  {
    "id": "K19",
    "title": "README and graph of backend/shared/context",
    "agent": "doc-writer",
    "depends_on": [
      "K15"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/"
    ],
    "brief": "Update `backend/shared/context/README.md` for its `enums.py` modules and grouped exceptions (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Relink every link to `models/refusals/enums/*`, `models/rights/enums/*` or a removed exception file to its new module: `enums.py`, or the grouped `*_exceptions.py` / `access_errors.py`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K16"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/"
    ],
    "brief": "Update `backend/models/README.md` for the grouped exceptions of `erp_models` (T1.41, TKT-29, D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438: docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md).\n\n- Relink every file link to a removed one-exception file to its grouped module. For example, lines 120 to 122 link `src/erp_models/exceptions/se_exception.py`, `se_error.py` and `se_invalid_model_exception.py`, which all become `src/erp_models/exceptions/base_exceptions.py`.\n- Rewrite the prose that says an enum's `enums/` package re-exports it (around line 171). It now says each folder's enums are in one `enums.py` and each model's exceptions in `exceptions/<model>_exceptions.py`, citing D576.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`.\n\nKeep the shape of the root README (the `readme` skill). Do not edit the container READMEs (`backend/README.md`, `backend/shared/README.md`): `ticket_tree.py integrate` redraws them.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing. No link in `backend/models/README.md` points to a missing file. `uv run pytest tests/layout/test_repository_paths.py` passes if T1.37 has delivered it.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "README and graph of the platform service",
    "agent": "doc-writer",
    "depends_on": [
      "K17"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/"
    ],
    "brief": "Update `backend/services/platform/README.md` for its `enums.py` modules and grouped exceptions in models, service and storage (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Relink every link to `models/contracts/enums/*`, `models/health/enums/*` or a removed exception file to its new module (`enums.py`, `*_exceptions.py`, `*_errors.py`).\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/services/platform`.\n\nKeep the root README's shape. Leave the container READMEs (`backend/README.md`, `backend/services/README.md`) to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K22",
    "title": "README and graph of backend/shared/testing",
    "agent": "doc-writer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/"
    ],
    "brief": "Update `backend/shared/testing/README.md` for its `enums.py` and grouped exceptions (T1.41, TKT-29). The changes follow D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); see docs/technical/architecture/repository-layout.md.\n\n- Relink every link to `models/stand_in/enums/*` or a removed exception file to its new module: `models/stand_in/enums.py`, or the grouped files of `postgres/`, `stand_in/` and `synthetic/` `exceptions/`.\n- Update the 📁 Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/testing`.\n\nKeep the root README's shape. Leave the container READMEs to `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/testing` prints nothing, and no link of the README points to a missing file.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K23",
    "title": "Conventions: the open packages leave the transition list of T1.38's rules",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/layouts/test_layout_pending.py",
      "tests/conventions/layouts/test_shapes_pending.py"
    ],
    "brief": "Take the open packages off the transition list of the conventions rules T1.38 added (T1.41, acceptance criterion 2). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), Consequences: \"Until every package is converted, the new rules skip the packages of a transition list of `tests/conventions/`\", and T1.44 removes the list. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\n`tests/conventions/helpers.py` holds `LAYOUT_PENDING`, one list read through `layout_pending()`. It also covers the rules of T1.39 (layers on `erp_entities`), T1.42 (models in `erp_models`) and T1.43 (entities). Those rules must keep skipping `platform` and the libraries, so do not empty `LAYOUT_PENDING`.\n- If T1.38 already gave its rules (enums.py, no folder named `enums`, an enum only in an `enums.py`, an exception only in its model's or family's file) a list of their own, remove from it every open package: `erp-models`, `erp-config`, `erp-context`, `erp-country-rules`, `erp-lifecycle`, `erp-logging`, `erp-metering`, `erp-outbox`, `erp-testing`, `platform`.\n- Otherwise add `SHAPES_PENDING` and `shapes_pending()` per the interface, empty after this ticket. T1.38's rules decide through `layout_converted()`, which is defined in `tests/conventions/helpers.py`, your file, and is used by T1.38's rules only: make `layout_converted(folder)` read `SHAPES_PENDING` instead of `LAYOUT_PENDING` (True when the folder's manifest names a distribution that is not in `SHAPES_PENDING`), so that no rule module of T1.38 changes. Only if a rule module of T1.38 reads `LAYOUT_PENDING` or `layout_pending` directly for those shapes, report its exact path in `blocked_by` (TKT-19) instead of editing it.\n- Write `tests/conventions/layouts/test_shapes_pending.py`: every name of the shapes list is a workspace package; a listed package is pending and an unlisted one is not (tmp_path fixtures like `test_layout_pending.py`); and no open package (`backend/models`, `backend/shared/*`, platform) is on it.\n- Update `test_layout_pending.py` only if its expectations change.\n\nAGENT.md: Tests, Typing (no `|`), the comments of `helpers.py` in the style of its neighbours.\n\nThis task runs first, in wave 1, before the conversions (TKT-4): the list is written against the target of the interface, so the shape rules fail on each open package until its conversion task (K01 to K05, K15 to K18), which depends on this one, lands.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py (T1.41):\n- `LAYOUT_PENDING: FrozenSet[str]` is unchanged. It still skips packages for the rules of T1.39, T1.42 and T1.43.\n- `SHAPES_PENDING: FrozenSet[str] = frozenset()`: the workspace packages, by distribution name, that the rules of T1.38 (enums.py and grouped exceptions) still skip. It is empty after T1.41. If T1.38 already defines such a list under another name, that name is kept instead.\n- `def shapes_pending(package_folder: Path) -> bool`: returns `distribution_name(package_folder) in SHAPES_PENDING`.\n- `def layout_converted(package_folder: Path) -> bool` (T1.38's) keeps its name and signature, and reads `SHAPES_PENDING` instead of `LAYOUT_PENDING`: True when the folder's manifest names a distribution not in `SHAPES_PENDING`, False for a folder with no manifest or no name.\n- tests/conventions/layouts/test_shapes_pending.py: `class TestShapesPending` with `test_every_pending_name_is_a_workspace_package`, `test_a_listed_package_is_pending_and_an_unlisted_one_is_not`, `test_no_open_package_is_pending`.",
    "done_when": "`uv run pytest tests/conventions/layouts -n 2` passes. `uv run ruff check tests/conventions` passes. `uv run pytest tests/conventions -n 2` fails only on the shape findings of the open packages whose conversion has not landed yet; once K01 to K05 and K15 to K18 are integrated, it passes with the open packages off the shapes list and T1.38's rules find nothing in `backend/models`, `backend/shared/*` and platform (the verifier's run).",
    "interface": "tests/conventions/helpers.py (T1.41):\n- `LAYOUT_PENDING: FrozenSet[str]` is unchanged. It still skips packages for the rules of T1.39, T1.42 and T1.43.\n- `SHAPES_PENDING: FrozenSet[str] = frozenset()`: the workspace packages, by distribution name, that the rules of T1.38 (enums.py and grouped exceptions) still skip. It is empty after T1.41. If T1.38 already defines such a list under another name, that name is kept instead.\n- `def shapes_pending(package_folder: Path) -> bool`: returns `distribution_name(package_folder) in SHAPES_PENDING`.\n- `def layout_converted(package_folder: Path) -> bool` (T1.38's) keeps its name and signature, and reads `SHAPES_PENDING` instead of `LAYOUT_PENDING`: True when the folder's manifest names a distribution not in `SHAPES_PENDING`, False for a folder with no manifest or no name.\n- tests/conventions/layouts/test_shapes_pending.py: `class TestShapesPending` with `test_every_pending_name_is_a_workspace_package`, `test_a_listed_package_is_pending_and_an_unlisted_one_is_not`, `test_no_open_package_is_pending`.",
    "wave": 1
  },
  {
    "id": "K24",
    "title": "Architecture page: the open packages have enums.py and grouped exceptions",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K01",
      "K02",
      "K03",
      "K04",
      "K05",
      "K15",
      "K16",
      "K17",
      "K18"
    ],
    "files": [
      "docs/technical/architecture/architecture.md"
    ],
    "brief": "Update `docs/technical/architecture/architecture.md`, lines 31 to 33, for T1.41 (D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438: docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md). The page says that until E1.10 is merged, the open services still hold \"a `models` layer, `enums/` folders and one exception per file\".\n\nAfter this ticket, the open packages (`erp_models`, the libraries of `backend/shared/`, `platform`) have their enums in `enums.py` and their exceptions grouped, and the conventions rules of those shapes cover them. Only the `models` layer (T1.42) and the per-entity services and repositories (T1.43) remain until their tickets. State only that, linking D576. Do not change `docs/specs/`, which is read-only, or `docs/technical/delivery/ci-cd-and-stages.md`, which T1.19 holds.",
    "done_when": "Lines 31 to 33 of the page no longer claim `enums/` folders or one exception per file in the open packages. `python3 .claude/scripts/tickets/tree/ticket_tree.py docs T1.41`, or the repository's link check, finds no dead link in the page.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K25",
    "title": "Tests of the grouped exceptions of erp_config, erp_country_rules, erp_logging, erp_metering and erp_outbox",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py",
      "backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py",
      "backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py",
      "backend/shared/metering/tests/models/test_metering_exceptions_layout.py",
      "backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py"
    ],
    "brief": "Write first, and red, the tests that the exception grouping of five libraries of `backend/shared/` must pass (T1.41, acceptance criterion 1), so that each conversion task (K01 to K05) depends on its tests (TKT-4). Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), \"Exceptions\": a model's exceptions in `exceptions/<model>_exceptions.py` with `SEInvalid<Model>Exception` first, an error family `SE<Domain>Error` and its subclasses in `exceptions/<domain>_errors.py`, each `exceptions/__init__.py` re-exporting them through a sorted `__all__`, and no one-exception file left. Also apply D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nFiles, one class each, in the style of `backend/models/tests/exceptions/base_exceptions/` (K07):\n- `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py`, class `TestConfigExceptionsLayout`, for the interface block [K01].\n- `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py`, class `TestCountryRulesExceptionsLayout`, for the interface block [K02].\n- `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py`, class `TestLoggingExceptionsLayout`, for the interface block [K03].\n- `backend/shared/metering/tests/models/test_metering_exceptions_layout.py`, class `TestMeteringExceptionsLayout`, for the interface block [K04].\n- `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py`, class `TestOutboxExceptionsLayout`, for the interface block [K05].\n\nIn each, for the library's block of the interface, and with no mock:\n- every class named is importable from its package (`erp_<lib>.models[.<area>].exceptions`) and its `__module__` is the grouped module named, such as `erp_models.exceptions.errors.configuration.app_config_errors` (this fails until the conversion lands);\n- each package's `__all__` is sorted and holds exactly the classes the block names for it;\n- each listed `exceptions/` folder of `src/`, found from `Path(<package>.__file__)`, holds only `__init__.py` and the grouped files named, with no sub-folder but `__pycache__`;\n- in each grouped file, read with `ast`, the first top-level class is the base the block names first, and every other class comes after its base;\n- each class keeps its base (`issubclass` against the root the block names).\nParametrise one case per class or per file. Do not touch the existing tests of these libraries (`backend/models/tests/exceptions/errors/test_outbox_exceptions.py` stays as it is): the conversion tasks leave them unchanged. Use the full import paths only, never a module path of a one-exception file.\n\nAGENT.md, Tests: names as sentences, `pytest.mark.parametrize`, no `|` unions, no `__init__.py`. Run `uv run ruff format` on your files only. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4); the files import only modules that exist today (the packages `erp_<lib>.models...exceptions`), so a collection error is your own to fix.\n\nInterface (the tests and the code meet on it): The grouped exception modules of five libraries of backend/shared/, which K01 to K05 write (T1.41, D576). Each block is, word for word, the interface of the task named.\n\n[K01] erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.\n- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.\n\nThe sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.\n\n[K02] erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.\n- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.\n- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.\n- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.\n- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.\n\nOrder: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.\n\n[K03] erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.\n\n[K04] erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.\n- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.\n- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.\n- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.\n- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.\n- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.\n- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.\n\nOrder: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.\n\n[K05] erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.\n\nTest side (K25): one file and one class per library, `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` with `TestConfigExceptionsLayout` (K01); `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` with `TestCountryRulesExceptionsLayout` (K02); `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` with `TestLoggingExceptionsLayout` (K03); `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` with `TestMeteringExceptionsLayout` (K04); `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` with `TestOutboxExceptionsLayout` (K05).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py backend/shared/metering/tests/models/test_metering_exceptions_layout.py backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` reports no error. Run with `uv run --package <lib> pytest <file>`, each file fails only on the `__module__`, folder-content and order assertions of the grouped modules not written yet. `uv run ruff check` and `uv run ruff format --check` pass on the five files.",
    "interface": "The grouped exception modules of five libraries of backend/shared/, which K01 to K05 write (T1.41, D576). Each block is, word for word, the interface of the task named.\n\n[K01] erp_config (backend/shared/config/src/erp_config, T1.41, D576). The import path does not change: `from erp_models.exceptions.errors.configuration import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/app_config_errors.py`: `SEAppConfigError` first, then `SEAppConfigInvalidError`, `SEAppConfigMissingDefaultError`, `SEAppConfigUnknownOverrideError`, `SEAppConfigUnreadableError`.\n- `models/exceptions/config_section_exceptions.py`: `SEInvalidConfigSectionException` first, then `SEConfigSectionInvalidKey`.\n\nThe sub-folders `loading/` and `sections/` are removed. Bases, messages and docstrings are unchanged.\n\n[K02] erp_country_rules (backend/shared/country-rules/src/erp_country_rules, T1.41, D576). The import path does not change: `from erp_models.catalogs.countries.exceptions import <Class>`, re-exported through a sorted `__all__`.\n- `models/exceptions/country_rules_config_exceptions.py`: `SEInvalidCountryRulesConfigException`, `SECountryRulesConfigInvalidPacksDir`.\n- `models/exceptions/country_rules_errors.py`: `SECountryRulesError` first, then `SECountryPackNotFoundError`, `SECountryRuleNotFoundError`, `SECountryRuleNotInForceError`.\n- `models/exceptions/country_pack_exceptions.py`: `SEInvalidCountryPackException`, `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`.\n- `models/exceptions/country_rule_exceptions.py`: `SEInvalidCountryRuleException`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`.\n- `models/exceptions/rule_version_exceptions.py`: `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`.\n\nOrder: base first, then sorted by name. The sub-folders are removed. Bases, messages and docstrings are unchanged.\n\n[K03] erp_logging (backend/shared/logging/src/erp_logging, T1.41, D576). The import path does not change: `from erp_logging.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/logging_errors.py`: `SELoggingSetupError`, `SELoggingConfigInvalidError`, `SELoggingConfigUnreadableError`, each with its current base, the family root first. The three one-exception files are removed.\n\n[K04] erp_metering (backend/shared/metering/src/erp_metering, T1.41, D576). Import paths do not change: `erp_models.schema.health_status.<area>.exceptions`, each with a sorted `__all__`.\n- `models/calls/exceptions/budget_check_exceptions.py`: `SEInvalidBudgetCheckException`, `SEBudgetCheckInvalidWithinBudget`.\n- `models/calls/exceptions/paid_call_exceptions.py`: `SEInvalidPaidCallException`, `SEPaidCallInvalidCompanyId`, `SEPaidCallInvalidConnector`, `SEPaidCallInvalidEstimatedCost`, `SEPaidCallInvalidFeature`, `SEPaidCallInvalidLegalDuty`, `SEPaidCallInvalidModule`, `SEPaidCallInvalidUserId`.\n- `models/calls/exceptions/reservation_exceptions.py`: `SEInvalidReservationException`, `SEReservationInvalidReservationId`.\n- `models/calls/exceptions/settlement_exceptions.py`: `SEInvalidSettlementException`, `SESettlementInvalidActualCost`, `SESettlementInvalidReservationId`.\n- `models/events/exceptions/usage_event_exceptions.py`: `SEInvalidUsageEventException`, `SEUsageEventInvalidActualCost`, `SEUsageEventInvalidCall`, `SEUsageEventInvalidOverBudget`, `SEUsageEventInvalidReservationId`, `SEUsageEventInvalidSettledAt`.\n- `models/metering/exceptions/metering_errors.py`: `SEMeteringError` first, then `SEMeteringBudgetExhaustedError`, `SEMeteringReservationRefusedError`, `SEMeteringServerUnavailableError`, `SEMeteringUsageEventNotWrittenError`.\n\nOrder: base first, then sorted by name, a subclass after its base. Bases, messages and docstrings are unchanged.\n\n[K05] erp_outbox (backend/shared/outbox/src/erp_outbox, T1.41, D576). The import path does not change: `from erp_outbox.models.exceptions import <Class>`, with a sorted `__all__`.\n- `models/exceptions/outbox_errors.py`: `SEOutboxError` first, then `SEOutboxPublishError`, `SEOutboxStoreError`. The three one-exception files are removed.\n\nTest side (K25): one file and one class per library, `backend/shared/config/tests/models/exceptions/test_config_exceptions_layout.py` with `TestConfigExceptionsLayout` (K01); `backend/shared/country-rules/tests/models/exceptions/test_country_rules_exceptions_layout.py` with `TestCountryRulesExceptionsLayout` (K02); `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` with `TestLoggingExceptionsLayout` (K03); `backend/shared/metering/tests/models/test_metering_exceptions_layout.py` with `TestMeteringExceptionsLayout` (K04); `backend/shared/outbox/tests/models/exceptions/test_outbox_exceptions_layout.py` with `TestOutboxExceptionsLayout` (K05).",
    "wave": 1
  },
  {
    "id": "K26",
    "title": "Clear the three verification blockers: context test import mode, sample catalog exceptions folder, SE roots in the shape scanner",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K07",
      "K16"
    ],
    "files": [
      "backend/shared/context/pyproject.toml",
      "backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py",
      "backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py",
      "backend/models/tests/catalogs/sample_catalogs/sample_catalog.py",
      "backend/models/tests/catalogs/yaml_catalogs/test_yaml_catalog.py",
      "tests/conventions/shapes/shape_scanner.py",
      "tests/conventions/shapes/test_shape_scanner.py"
    ],
    "brief": "Verification round 1 of T1.41 failed on three things no task of the plan owned (added with the person's approval on 2026-11-29, TKT-11). Fix exactly these, nothing else:\n\n1. `backend/shared/context/pyproject.toml`: in `[tool.pytest.ini_options]`, set `addopts = \"--strict-markers --timeout=300 --import-mode=importlib\"`, as `backend/platform/pyproject.toml` and `backend/devops/pyproject.toml` already do. Two test files share the basename `test_enums.py` (`tests/models/refusals/test_enums.py`, `tests/models/rights/test_enums.py`) and tests folders have no `__init__.py` (AGENT.md, Tests), so the default import mode cannot collect both.\n\n2. Move `backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py` to `backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py` (no `__init__.py`: tests folders have none), and update its two importers, `sample_catalog.py` and `test_yaml_catalog.py`, to `from tests.catalogs.yaml_catalog.exceptions.sample_catalog_exceptions import ...`. The one-class-per-file convention allows a grouped file only inside a folder named `exceptions` (`tests/conventions/convention_scanner.py`, `grouped_file`); the file content does not change.\n\n3. `tests/conventions/shapes/shape_scanner.py`: `misplaced_exceptions()` reports `backend/models/src/erp_models/exceptions/base_exceptions.py` lines 6, 20 and 34, the three roots of the SE hierarchy (`SEException`, `SEError`, `SEInvalidModelException`), because they fit neither grouped-file pattern (`<model>_exceptions.py` opened by `SEInvalid<Model>Exception`, `<domain>_errors.py` opened by `SE<Domain>Error`). Accept exactly these three class names in exactly that file, and nowhere else: add a `ClassVar` (for example `SE_ROOTS_FILE` and `SE_ROOTS`) listed under `Attributes:` with the reason in `Notes:` (they are the bases every grouped file derives from, so no grouped file can open with them). Do not widen any other rule. In `tests/conventions/shapes/test_shape_scanner.py`, add tests that (a) a tree with those three roots in `erp_models/exceptions/base_exceptions.py` reports nothing, and (b) the same three classes in any other file are still reported. Keep every existing broken-tree case failing its rule exactly once.\n\nAssumption (TKT-8): no specification states where the SE roots live; the narrowest exemption is the conservative choice. Follow AGENT.md (no `|`, docstrings, banners, imports).",
    "done_when": "`uv run pytest tests/conventions -n 2` passes; `uv run --package erp-context pytest backend/shared/context/tests -n 2` collects and passes both `test_enums.py` files; `uv run --package erp-models pytest backend/models/tests/catalogs -n 2` passes; `git ls-files backend/models/tests/catalogs/yaml_catalog/sample_catalog_exceptions.py` lists nothing once integrated (the file exists only under `exceptions/`); `uv run ruff check` and `uv run ruff format --check` pass on the edited files.",
    "interface": "No import path of `src/` changes. Test helpers: `tests.catalogs.yaml_catalog.exceptions.sample_catalog_exceptions` replaces `tests.catalogs.yaml_catalog.sample_catalog_exceptions`. `ShapeScanner.misplaced_exceptions()` keeps its signature and output shape; it no longer lists the three SE roots of `erp_models/exceptions/base_exceptions.py`.",
    "wave": 4
  },
  {
    "id": "K27",
    "title": "Rename erp_logging's errors file to logging_setup_errors.py and fix the entities README link",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K25",
      "K26"
    ],
    "files": [
      "backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py",
      "backend/models/src/erp_models/exceptions/errors/configuration/logging_setup_errors.py",
      "backend/shared/logging/src/erp_logging/models/exceptions/__init__.py",
      "backend/shared/entities/README.md"
    ],
    "brief": "Second plan change, approved by the person on 2026-11-29 (TKT-11). Verification of T1.41 still fails on two things no task owned:\n\n1. `backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py` opens with its family base `SELoggingSetupError`. The shape convention (`tests/conventions/shapes/shape_scanner.py`) wants a `<domain>_errors.py` file named after the base it opens with, so the file must be `logging_setup_errors.py`, and the layout test `backend/shared/logging/tests/models/exceptions/test_logging_exceptions_layout.py` (fixed by K25) already expects `erp_models.exceptions.errors.configuration.logging_setup_errors`. Rename the file with `git mv`-equivalent semantics: create `logging_setup_errors.py` with exactly the same content and delete `logging_errors.py`; update the import in `__init__.py` (keep its sorted `__all__`, the public import path `erp_logging.models.exceptions` does not change). Do not rename any class.\n\n2. `backend/shared/entities/README.md` line 99 links to `../../models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py`, which T1.41 grouped into `../../models/src/erp_models/exceptions/errors/operation_not_supported_errors.py`. Point the link at the grouped file; change nothing else in the README (the graph stays as it is unless `readmes.py check` asks for a redraw, then run `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`).\n\nFollow AGENT.md.\n\nInterface: `from erp_logging.models.exceptions import SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError` keeps working; only the module behind it changes to `erp_models.exceptions.errors.configuration.logging_setup_errors`.",
    "done_when": "`uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes; `uv run pytest tests/conventions -n 2` reports nothing in `backend/shared/logging` or `backend/shared/entities`; `uv run pytest tests/layout/test_repository_paths.py` passes; `python3 .claude/scripts/docs/readmes.py check` prints nothing about `backend/shared/entities`; `logging_errors.py` no longer exists; ruff check and ruff format --check pass on the edited files.",
    "interface": "`from erp_logging.models.exceptions import SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError` keeps working; only the module behind it changes to `erp_models.exceptions.errors.configuration.logging_setup_errors`.",
    "wave": 5
  }
]
```

</details>
