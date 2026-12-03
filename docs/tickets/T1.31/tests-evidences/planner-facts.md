# 🧭 Planner facts: T1.31

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `dc0e7f06c` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.32** (open): `frontend/README.md`, `frontend/devops/.graphify/GRAPH_REPORT.md`, `frontend/devops/.graphify/graph.svg`, `frontend/devops/README.md`, `frontend/devops/e2e/fixtures/work.ts`, `frontend/devops/e2e/intake/report-a-bug.e2e.ts`, `frontend/devops/e2e/work/bugs/fix-pull-request.e2e.ts`, `frontend/devops/e2e/work/bugs/product-ticket.e2e.ts`, `frontend/devops/e2e/work/bugs/reproduce.e2e.ts`, `frontend/devops/e2e/work/bugs/root-cause.e2e.ts`, `frontend/devops/e2e/work/feature-requests/spec-checks.e2e.ts`, `frontend/devops/e2e/work/feature-requests/spec-pull-request.e2e.ts`, `frontend/devops/e2e/work/feature-requests/specs-feature.e2e.ts`, `frontend/devops/e2e/work/feature-requests/study.e2e.ts`, `frontend/devops/e2e/work/lists/agent-pull-requests.e2e.ts`, `frontend/devops/e2e/work/lists/agent-tickets.e2e.ts`, `frontend/devops/e2e/work/lists/reproductions.e2e.ts`, `frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts`, `frontend/devops/e2e/work/lists/specs-features.e2e.ts`, `frontend/devops/e2e/work/lists/study-notes.e2e.ts`, `frontend/devops/src/api/work/workClient.ts`, `frontend/devops/src/api/work/workTypes.ts`, `frontend/devops/src/locales/work/work.en.json`, `frontend/devops/src/locales/work/work.fr.json`, `frontend/devops/src/navigation/items.ts`, `frontend/devops/src/router/routes.ts`, `frontend/devops/src/shell/AppShell.vue`, `frontend/devops/src/views/work/bugs/FixPullRequestView.vue`, `frontend/devops/src/views/work/bugs/ProductTicketView.vue`, `frontend/devops/src/views/work/bugs/ReproduceView.vue`, `frontend/devops/src/views/work/bugs/RootCauseView.vue`, `frontend/devops/src/views/work/featureRequests/SpecChecksView.vue`, `frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue`, `frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue`, `frontend/devops/src/views/work/featureRequests/StudyView.vue`, `frontend/devops/src/views/work/lists/AgentPullRequestsListView.vue`, `frontend/devops/src/views/work/lists/AgentTicketsListView.vue`, `frontend/devops/src/views/work/lists/ReproductionsListView.vue`, `frontend/devops/src/views/work/lists/SpecCheckReportsListView.vue`, `frontend/devops/src/views/work/lists/SpecsFeaturesListView.vue`, `frontend/devops/src/views/work/lists/StudyNotesListView.vue`, `frontend/devops/src/work/MaskedText.vue`, `frontend/devops/src/components/shared/StateBadge.vue`, `frontend/devops/src/work/WorkListView.vue`, `frontend/devops/src/work/WorkScreenFrame.vue`, `frontend/devops/src/work/boardStatus.ts`, `frontend/devops/src/network/useOnline.ts`, `frontend/devops/src/work/workListTypes.ts`, `frontend/devops/tests/api/work/standInConsole.ts`, `frontend/devops/tests/api/work/workClient.test.ts`, `frontend/devops/tests/work/MaskedText.spec.ts`, `frontend/devops/tests/components/shared/StateBadge.spec.ts`, `frontend/devops/tests/work/WorkListView.spec.ts`, `frontend/devops/tests/work/WorkScreenFrame.spec.ts`, `frontend/devops/tests/work/boardStatus.spec.ts`, `frontend/devops/tests/work/useOnline.spec.ts`, `pnpm-lock.yaml`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `frontend/README.md` | T1.32 |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | T1.32 |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 34 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, frontend/devops). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/audit` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/budgets` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/budgets/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/copies` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/copies/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/copies/api/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/costs` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/costs/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/quality` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/quality/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/runs` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/runs/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/triage` | 4 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/v1/intake/requests` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/entities` | 5 of 5 | none |
| `backend/devops/tests/models/audit` | 4 of 5 | none |
| `backend/devops/tests/models/budgets` | 5 of 5 | none |
| `backend/devops/tests/models/copies` | 5 of 5 | none |
| `backend/devops/tests/models/copies/api` | 4 of 5 | none |
| `backend/devops/tests/models/costs` | 4 of 5 | none |
| `backend/devops/tests/models/github` | 4 of 5 | none |
| `backend/devops/tests/models/intake` | 5 of 5 | none |
| `backend/devops/tests/models/quality` | 5 of 5 | none |
| `backend/devops/tests/models/runs` | 5 of 5 | none |
| `backend/devops/tests/models/triage` | 4 of 5 | none |
| `backend/devops/tests/service/audit` | 4 of 5 | none |
| `backend/devops/tests/service/costs` | 4 of 5 | none |
| `backend/devops/tests/service/quality` | 5 of 5 | none |
| `backend/devops/tests/service/request/request_service/creation` | 5 of 5 | none |
| `backend/devops/tests/service/triage/triage_service` | 5 of 5 | none |
| `backend/devops/tests/service/user_ticket/user_ticket_service` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy_repository` | 5 of 5 | none |
| `backend/devops/tests/storage/request/request_repository` | 5 of 5 | none |
| `backend/devops/tests/storage/user_ticket/user_ticket_repository` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.28

- Not committed on `origin/develop` or `feature/tickets` yet: its interface is not known.
