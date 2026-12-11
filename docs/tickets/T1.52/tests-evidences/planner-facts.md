# 🧭 Planner facts: T1.52

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `a7966b6b3` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.36** (open): `docs/technical/delivery/ci-cd-and-stages.md`, `docs/technical/operations/devops.md`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `docs/technical/delivery/ci-cd-and-stages.md` | T1.36 |
| `docs/technical/operations/devops.md` | T1.36 |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 33 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (infra/helm, tests/infra). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `tests/infra/helm` | 4 of 5 | none |
| `tests/infra/helm/runners` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.20

Commits on `origin/develop`: `2d949225f` T1.20: Masked copy and its MCP server.

- `erp_devops.storage.copy.exceptions`: re-exports `SECompanySourceNotFoundError`, `SECompanySourceStorageError`, `SECompanySourceUnreadableError`, `SECopyReadStorageError`, `SECopyReadUnreadableError`, `SECopyStorageError`, `SECopyStorageUnreadableError`
- `erp_devops.storage.copy.exceptions.copy_storage_errors`: class `SECopyStorageError(Exception)`; class `SECopyStorageUnreadableError(SECopyStorageError)`
