🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D586 Kebab-case router tags, and `api/v1/` mirrors `service/`

# 📜 D586 Kebab-case router tags, and `api/v1/` mirrors `service/`

**Status:** ✅ decided

## Context

[D582](d582-folders-grouped-by-domain.md) grouped the folders of `service/` and `storage/` of `devops` by domain, and
[D584](d584-no-kind-suffix-in-file-names.md) and [D585](d585-endpoints-follow-the-fastapi-standard.md) named and wrote
the routers of `api/v1/`. None of them said how a router is tagged, nor that `api/v1/` follows the domains of
`service/`. On 9 December 2026 `backend/devops` and `backend/platform` showed three gaps:

- **The tags have no one format.** The OpenAPI tags of `devops` are `Health`, `Audit`, `Costs`, `Budgets`, `Copies`,
  `Quality`, `Agent runs`, `agent-rights`, `Intake requests`, `User features`, `User tickets`, `Request statuses`,
  `Request votes` and `Vulnerability cases`, and `platform` has `Health`. Most are words with capitals and spaces, one
  is in kebab case. Some are set on the `APIRouter`, and those of `api/v1/devops_agent/devops_agent.py` on each
  decorator. `AppFactory.TAGS` of each `api/app.py` repeats the names in the OpenAPI document's metadata.
- **`api/v1/` does not follow `service/`.** The routers sit in one flat row of entity folders (`api/v1/audit/`,
  `budget/`, `cost/`, `devops_agent/`, `quality/`, `user_feature/`, `user_ticket/`, `vulnerability_case/`...), while
  their services are grouped by domain (`service/platform/audit.py`, `service/spend/budget.py`,
  `service/agent/quality.py`, `service/github/user/feature.py`...). Only `api/v1/request/` and `api/v1/copy/` match.
- **The health-data check has a domain folder of its own.** D582 moved `HealthDataGuard` to
  `service/health_data_guard/utils/guard.py`, a folder that holds nothing else, beside the domain folders.

## Options

- **Keep the tags and the tree.** Nothing moves, but the OpenAPI document keeps mixed tag names, and a reader cannot
  find a router from its service, nor the reverse.
- **Rename the tags only.** The tags are made uniform, but `api/v1/` keeps its own tree.
- **The three rules of the owner.** Every tag in kebab case, `api/v1/` aligned on `service/` folder by folder and file
  by file, and the health-data check moved into the `platform` domain.

## Choice

**The three rules of the owner**:

- **Rule 1, the tags.** Every endpoint of every service carries one tag, written in kebab case, and the format is the
  same for all of them. A router whose endpoints share one tag sets it once, on `APIRouter(tags=[...])`. The one
  exception, confirmed by the owner on 9 December 2026, is `api/v1/agent/devops_agent.py`: it serves two collections,
  the runs and the rights, as `DevOpsAgentService` does, so it keeps two tags, `agent-runs` and `agent-rights`, each on
  its decorators. Splitting it would break rule 3.
  `AppFactory.TAGS` names the same tags, each with its description. The tags of `devops` become `health`, `audit`,
  `costs`, `budgets`, `copies`, `quality`, `agent-runs`, `agent-rights`, `intake-requests`, `user-features`,
  `user-tickets`, `request-statuses`, `request-votes` and `vulnerability-cases`, and that of `platform` `health`.
- **Rule 2, the health-data check.** `service/health_data_guard/utils/guard.py` moves to
  `service/platform/utils/guard.py`, and the folder `service/health_data_guard/` is removed. Its test moves the same
  way, to `tests/service/platform/utils/test_guard.py`.
- **Rule 3, the API tree.** The folders and file names of `api/v1/` are those of `service/`: a router is at the path
  of the service module it serves, `api/v1/<domain>/<entity>.py` for `service/<domain>/<entity>.py`. For `devops`:

  | Router today | Router after D586 | Its service |
  | --- | --- | --- |
  | `api/v1/audit/audit.py` | `api/v1/platform/audit.py` | `service/platform/audit.py` |
  | `api/v1/health/health.py` | `api/v1/platform/health.py` | `service/platform/health.py` |
  | `api/v1/budget/budget.py` | `api/v1/spend/budget.py` | `service/spend/budget.py` |
  | `api/v1/cost/cost.py` | `api/v1/spend/cost.py` | `service/spend/cost.py` |
  | `api/v1/devops_agent/devops_agent.py` | `api/v1/agent/devops_agent.py` | `service/agent/devops_agent.py` |
  | `api/v1/quality/quality.py` | `api/v1/agent/quality.py` | `service/agent/quality.py` |
  | `api/v1/user_feature/user_feature.py` | `api/v1/github/user/feature.py` | `service/github/user/feature.py` |
  | `api/v1/user_ticket/user_ticket.py` | `api/v1/github/user/ticket/ticket.py` | `service/github/user/ticket/ticket.py` |
  | `api/v1/vulnerability_case/vulnerability_case.py` | `api/v1/github/vulnerability_case.py` | `service/github/vulnerability_case.py` |
  | `api/v1/copy/copy.py` | unchanged | `service/copy/copy.py` |
  | `api/v1/request/request.py`, `status.py`, `vote.py` | unchanged | `service/request/request.py`, `status.py`, `vote.py` |

  `api/v1/resource.py` and the `api/v1/routers/` folder of D585 have no service counterpart and are the only
  exceptions. In `platform`, `api/v1/health/health.py` already mirrors `service/health/health.py`. The tests of
  `api/v1/` mirror the new tree, as every test folder mirrors its source.
- **The HTTP contract does not change** but for the tags: every path, method, role, status code, body, problem,
  summary and `operationId` stays as it is.

## Decided by

The owner, on 9 December 2026, during phase P1, in these words: "1) The tags of the router format is uniform across
ALL endpoints of the porject and follow the kebab case (example: agents-runs). 2) The following directory :
backend/devops/src/erp_devops/service/health_data_guard/utils MUST BE MOVED HERE :
backend/devops/src/erp_devops/service/platform, and therefore remove
backend/devops/src/erp_devops/service/health_data_guard folder. 3) The folder arborescence and naming of the API layer
(here: backend/devops/src/erp_devops/api/v1) MUST be aligned on what is done for the services layer (here:
backend/devops/src/erp_devops/service)."

The three rules are applied by [T1.48](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-48), beside the
conversion of D585, so that each router is moved and converted once.

## Consequences

- **Supersedes D582's example for the health-data check**: `service/health_data_guard/utils/guard.py` becomes
  `service/platform/utils/guard.py`, and `health_data_guard/` leaves D582's target groups. `platform/` holds the audit,
  the logs, the health, the configuration and, in its `utils/`, the health-data check.
- **Refines [D584](d584-no-kind-suffix-in-file-names.md) and D582's extension to `api/v1/`**: a router is no longer
  `api/v1/<entity>/<entity>.py` in a folder of its own, but at the path of its service module under `api/v1/`. Its
  module, its `router` and its endpoints keep the shape of D585.
- **Tests of `tests/conventions/`** fail on a tag that is not in kebab case, on an endpoint without exactly one tag, on
  a tag missing from `AppFactory.TAGS`, and on a router module of `api/v1/` with no service module at the same path, but
  `api/v1/resource.py` and `api/v1/routers/`; each fails on a fixture of its breach and passes on the repository. The
  domain areas of `tests/conventions/helpers.py` list the domains of `service/` for `api/v1/`, and lose
  `health_data_guard`, as does the layout test of the guard.
- **The OpenAPI documents change only in their tags**: `backend/devops/tests/api/openapi-before.json` and
  `backend/platform/openapi.json` are regenerated, and the Bruno collection of `platform`, whose folders are named after
  the first tag, keeps its `health/` folder. No front end reads the tags: the generated API client is built from the
  paths and the schemas.
- **`AGENT.md`, the conventions page and the documents** that name a moved file are updated with T1.48, and the README
  of `devops` and its graph are redrawn (TKT-29).
- Rules out: a tag with capitals, spaces or underscores, an endpoint with no tag or two, and a router folder that
  `service/` does not have.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - The tags keep the groups of today and their words, in kebab case. The owner's example reads "agents-runs", but the
    tag is `agent-runs`, the word of the path `/v1/agent-runs` and of the tag `Agent runs`. A tag names its collection,
    in the plural where the collection is a list (`costs`, `copies`, `user-tickets`), and stays singular where the
    resource is one report (`audit`, `health`, `quality`).
  - "ALL endpoints of the project" covers every service with an `api/` layer, `devops` and `platform` today. Rule 3,
    stated for `devops`, is judged on every service, and `platform` already passes.
  - The class names do not change, and the paths, roles and `operationId`s of the OpenAPI document stay as they are.

## Related

- [D582 Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md): its
  example for the health-data check is superseded, and its extension to `api/v1/` refined.
- [D584 No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md): the router's path, which
  D586 refines.
- [D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md):
  the shape of a router, which D586 keeps.
- [D583 Hyphens, not underscores, in values and file names](d583-hyphens-not-underscores-in-values-and-file-names.md):
  the kebab case that D586 gives the tags.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md) · ⬆️ [Up](README.md) · ➡️ [D587 Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md)
