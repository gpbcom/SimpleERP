🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`

# 📜 D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`

**Status:** ✅ decided

## Context

[D576](d576-repository-layout-after-mega-trends.md) made every endpoint of an `api/` layer an `async def`, and
[D584](d584-no-kind-suffix-in-file-names.md) named each router module `api/v1/<entity>/<entity>.py`. Neither said how a
router is written, so on 9 December 2026 `backend/devops` held two styles:

- **The FastAPI standard**, as in `api/v1/devops_agent/devops_agent.py`: a module-level `router = APIRouter(prefix=...)`,
  module-level `async def` endpoints decorated with `@router.get(...)` and the like, and the services reached through
  `Depends(get_<x>)` providers of `api/dependencies.py`, which read the services that `AppFactory` stores on
  `app.state`.
- **A class per router**, on the abstract `ResourceRouter` of `api/v1/resource.py`: seven classes
  (`budget/budget.py`, `copy/copy.py`, `cost/cost.py`, `quality/quality.py`, `request/status.py`, `request/vote.py` and
  `vulnerability_case/vulnerability_case.py`), each built by `AppFactory` with its services passed to the constructor,
  and each building its `APIRouter` from its own methods.

The class style hides the endpoints from the tools that read a FastAPI module (the OpenAPI export, the route listings
and the `Depends` overrides of the tests), and it needs a constructor call in `AppFactory` for every router that the
standard does not need.

## Options

- **Keep both styles.** Nothing changes. A new router is written in either style, and the two keep growing apart.
- **The standard everywhere.** Every router is a module-level `APIRouter` with decorated endpoints, and
  `ResourceRouter` goes.
- **The standard, with an exception.** Every router is written to the standard unless it cannot be converted. A router
  that truly cannot is a class that inherits from `ResourceRouter`, kept in one folder where it is easy to find and
  to judge.

## Choice

**The standard, with an exception**, as the owner worded it: every class that inherits from `ResourceRouter` is in a
`routers/` sub-folder just under `api/v1/` of the service (`backend/devops/src/erp_devops/api/v1/routers/`), and only
if it cannot be converted into standard FastAPI endpoints. Every endpoint follows the FastAPI standard, as
`api/v1/devops_agent/devops_agent.py` does:

- **A router module** is `api/v1/<entity>/<entity>.py`, or `api/v1/<domain>/<entity>.py` in a folder grouped by domain
  ([D582](d582-folders-grouped-by-domain.md)). It holds its module-level `router = APIRouter(prefix=...)` and the
  `async def` endpoints it decorates, and no class.
- **The services** come through `Depends(get_<x>)` providers of `api/dependencies.py`, which read what `AppFactory`
  stores on `app.state`. A router never builds a service.
- **A router that cannot be converted** is a `ResourceRouter` subclass in `api/v1/routers/<entity>.py`, with the reason
  it cannot be converted in the `Notes:` of its docstring. No class that inherits from `ResourceRouter` is anywhere
  else, and `api/v1/resource.py` stays only while one such class exists.
- **The HTTP contract does not change.** Every path, method, role, status code, body, problem, summary, tag and
  `operationId` of the OpenAPI document stays as it is.
  [D586](d586-kebab-case-tags-and-api-mirrors-service.md) then writes the tags in kebab case.

## Decided by

The owner, on 9 December 2026, during phase P1, in these words: "All the classes that inherit from ResourceRouter MUST
be in a "routers" subfolder JUST UNDER backend/devops/src/erp_devops/api/v1 ONLY IF they cannot be converted into
standard FastAPI endpoints. All endpoint MUST follow the FastAPI standard (example:
backend/devops/src/erp_devops/api/v1/devops_agent/devops_agent.py)."

The owner chose that [T1.35](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-35) converts the status and vote
routers in its own plan (task K36), and that
[T1.48](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-48) converts the others, before T1.29, T1.30 and T1.31,
which are planned again on the new style.

## Consequences

- **T1.35 converts** `api/v1/request/status.py` and `api/v1/request/vote.py`. **T1.48 converts** the budget, copy,
  cost, quality and vulnerability-case routers, removes `api/v1/resource.py` once no subclass is left, and moves to
  `api/v1/routers/` any router that truly cannot be converted, with the reason in its docstring.
- **A test of `tests/conventions/`** fails on a class that inherits from `ResourceRouter` outside `api/v1/routers/`, and
  on a router module that holds a class, and passes on the repository. `AGENT.md`'s Layout and File shape say the rule
  from this decision, and T1.48 adds the test to
  [the conventions page](../../../technical/architecture/conventions.md) once it exists.
- **The OpenAPI document of `devops` is unchanged**, but for descriptions that follow a docstring, so
  `backend/devops/tests/api/openapi-before.json` is regenerated only for those.
- **The later `devops` tickets wait for T1.48**: T1.29, T1.30 and T1.31 are planned again so that their new routers are
  born in the standard style and nothing is converted twice.
- **The `devops` README and its graph** are updated (TKT-29).
- Rules out: a new `ResourceRouter` subclass outside `api/v1/routers/`, a router module that holds a class, and a router
  that builds its own service.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - "Cannot be converted" means that a router depends on something a module-level router cannot express. A router that
    is only more convenient as a class is converted.
  - The rule is stated for `backend/devops`, the only service with `ResourceRouter` subclasses. The test judges every
    service, so a new one is covered.
  - A router that is moved to `api/v1/routers/` keeps its path, its endpoints and its D584 name.

## Related

- [D576 Repository layout after the mega-trends](d576-repository-layout-after-mega-trends.md): every endpoint an
  `async def`, which D585 refines.
- [D584 No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md): a router is
  `api/v1/<entity>/<entity>.py`, which D585 refines.
- [D582 Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D584 No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md) · ⬆️ [Up](README.md) · ➡️ [D586 Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md)
