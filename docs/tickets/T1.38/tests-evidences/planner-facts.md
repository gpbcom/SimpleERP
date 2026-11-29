# 🧭 Planner facts: T1.38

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/models/config/intake/exceptions/github_app_config/identity` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/config/intake/exceptions/intake_config/paths` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions/github_issue` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions/github_issue_draft` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions/user_feature` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions/user_ticket` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions/intake_record` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions/intake_submission` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions/mask_region` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/reach/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/enums` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/list_page` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/page_filter` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/read_issue` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/request_filter` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/request_item/details` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/request_item/identity` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/ticket_draft` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/triage_summary` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/user_feature_item` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/user_ticket_detail/scalars` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/reads/exceptions/user_ticket_item` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/requests/exceptions/bug_or_feature_request` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/requests/exceptions/request_status` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/sanitising/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/triage/exceptions/triage/fields` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/vulnerabilities/exceptions/fields` | 5 of 5 | none |
| `backend/devops/src/erp_devops/service/reads` | 4 of 5 | none |
| `backend/devops/tests/api/v1/intake/requests` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 4 of 5 | none |
| `backend/devops/tests/service/intake/intake_service` | 5 of 5 | none |
| `backend/devops/tests/service/triage/triage_service` | 5 of 5 | none |
| `backend/devops/tests/storage/github/github_app_client` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.37

- Not committed on `origin/develop` or `feature/tickets` yet: its interface is not known.
