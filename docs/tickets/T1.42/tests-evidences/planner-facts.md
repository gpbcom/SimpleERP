# 🧭 Planner facts: T1.42

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `53398ab91` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.19** (open): `.github/scripts/erp_ci/spec_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py`, `.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py`, `.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py`, `.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py`, `.github/scripts/erp_ci/spec_checks/report/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/ai_findings.py`, `.github/scripts/erp_ci/spec_checks/report/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/commands/report_command.py`, `.github/scripts/erp_ci/spec_checks/report/report.py`, `.github/scripts/erp_ci/spec_checks/report/report_comment.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py`, `.github/scripts/spec_checks/new_statements.py`, `.github/scripts/spec_checks/report.py`, `.github/scripts/spec_checks/tool_checks.py`, `.github/workflows/spec-checks.yml`, `docs/technical/delivery/ci-cd-and-stages.md`, `tests/ci/spec_checks/new_statements/helpers.py`, `tests/ci/spec_checks/new_statements/test_new_statements.py`, `tests/ci/spec_checks/new_statements/test_resolver_reuse.py`, `tests/ci/spec_checks/new_statements/test_unsourced_values.py`, `tests/ci/spec_checks/report/helpers.py`, `tests/ci/spec_checks/report/test_ai_findings.py`, `tests/ci/spec_checks/report/test_report_comment.py`, `tests/ci/spec_checks/report/test_report_resolver_reuse.py`, `tests/ci/spec_checks/report/test_report_result.py`, `tests/ci/spec_checks/report/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/helpers.py`, `tests/ci/spec_checks/tool_checks/test_id_check.py`, `tests/ci/spec_checks/tool_checks/test_link_check.py`, `tests/ci/spec_checks/tool_checks/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/test_template_check.py`, `tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py`, `tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`, `tests/ci/workflows/test_workflow_security.py`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `docs/technical/delivery/ci-cd-and-stages.md` | T1.19 |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 32 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/models, backend/platform, backend/shared, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/models/src/erp_models/errors/error_catalogs/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/errors/error_code_entries/exceptions` | 5 of 5 | none |
| `backend/models/src/erp_models/events/event_envelopes/exceptions/fields` | 5 of 5 | none |
| `backend/models/src/erp_models/ids/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/money/money/exceptions` | 4 of 5 | none |
| `backend/models/tests/catalogs/yaml_catalog` | 4 of 5 | none |
| `backend/platform/src/erp_platform/models/problems/exceptions` | 5 of 5 | none |
| `backend/shared/config/src/erp_config/models/exceptions/loading` | 5 of 5 | none |
| `backend/shared/config/tests/loading/app_config_loader` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/context` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/context/exceptions/context_config` | 5 of 5 | none |
| `backend/shared/context/src/erp_context/models/context/exceptions/record_ref` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/access` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/codes/identity` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/problems/identity` | 5 of 5 | none |
| `backend/shared/context/src/erp_context/models/rights/exceptions` | 4 of 5 | none |
| `backend/shared/context/tests/api/rights` | 4 of 5 | none |
| `backend/shared/context/tests/models/context` | 4 of 5 | none |
| `backend/shared/context/tests/service/rights` | 4 of 5 | none |
| `backend/shared/country-rules/src/erp_country_rules/models/exceptions/errors` | 4 of 5 | none |
| `backend/shared/country-rules/src/erp_country_rules/models/exceptions/packs` | 5 of 5 | none |
| `backend/shared/country-rules/src/erp_country_rules/models/exceptions/rules` | 4 of 5 | none |
| `backend/shared/country-rules/src/erp_country_rules/models/exceptions/versions` | 5 of 5 | none |
| `backend/shared/country-rules/tests/service/rules/country_rules` | 4 of 5 | none |
| `backend/shared/lifecycle/tests/runnables` | 4 of 5 | none |
| `backend/shared/metering/src/erp_metering/models/calls` | 4 of 5 | none |
| `backend/shared/metering/src/erp_metering/models/calls/exceptions/paid_call/scope` | 5 of 5 | none |
| `backend/shared/metering/src/erp_metering/models/events/exceptions/usage_event/fields` | 5 of 5 | none |
| `backend/shared/metering/src/erp_metering/models/metering/exceptions` | 5 of 5 | none |
| `backend/shared/metering/tests/models/calls` | 4 of 5 | none |
| `backend/shared/metering/tests/service/metering/metering_client` | 4 of 5 | none |
| `backend/shared/outbox/tests/service/relay` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/postgres/exceptions/config` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/postgres/exceptions/connection` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/postgres/exceptions/server` | 4 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/stand_in/exceptions/answer` | 4 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/stand_in/exceptions/request` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/stand_in/exceptions/route` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/stand_in/exceptions/server` | 4 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/synthetic/exceptions/catalog` | 5 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/synthetic/exceptions/company` | 4 of 5 | none |
| `backend/shared/testing/src/erp_testing/models/synthetic/exceptions/user` | 5 of 5 | none |
| `backend/shared/testing/tests/models/synthetic` | 4 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.41

- Not committed on `origin/develop` or `feature/tickets` yet: its interface is not known.
