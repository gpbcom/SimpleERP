🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D576 Repository layout after mega-trends

# 📜 D576 Repository layout after mega-trends

**Status:** ✅ decided

## Context

[D438](d438-repository-layout.md) laid out the mono-repo: the services in `backend/services/<service>/`, each layered
`models`, `storage`, `service` and `api`, the shared libraries in `backend/shared/`, the shared models in
`backend/models/`, and `AGENT.md` put one class in each file, so every enum in its own file of an `enums/` folder and
every exception in its own file. After P0 and the first tickets of P1, the code had 360 exception files in the models
layers and `erp_models`, 11 `enums/` folders, Pydantic models in the `models/` package of 8 open packages, and service
and storage layers made of helper classes beside the services (16 service classes and 4 storage classes in the `devops`
service). The owner compared this layout with the one of the mega-trends project (`gpbcom/mega-trends`): one models
library organised by kind, an `enums.py` per domain folder, exceptions grouped per model, one service per entity
mirroring the API resources, and a generic base repository.

## Options

- **Keep D438 as it is.** Nothing moves, but the file counts keep growing and the layers keep their helper classes.
- **Take the mega-trends layout whole**: every package a top-level member, one shared storage library, shared Docker
  base images, one root `tests/`, `__main__.py` and console scripts. It drops `backend/shared/`, the self-contained
  locked images, the tests beside each package and the rule that no package has a command line
  ([D406](d406-back-end.md)).
- **Take its patterns that fit SimpleERP's rules**: the services move up to `backend/<service>/`, every model of the
  open product goes into `erp_models` organised by kind, one `enums.py` per folder, exceptions grouped per model, one
  service and one repository per entity on one abstract base per layer, and the closed `devops` service keeps its own
  models and copies ([D388](../vision/d388-hosted-edition-open-core.md)).
- Within that option: `erp_models` by owner or by kind; service helpers as collaborator classes or as private methods;
  no base class, one base per operation, or one base per layer with all five operations; the bases in the models
  library, in a new shared library, or copied into each service.
- To bring it into P1: freeze P1 until the refactor is done, convert `devops` at the end of P1, refactor after P1, or
  convert `devops` first and the open product beside the remaining tickets.

## Choice

The third option, with these rules:

- **Services.** Every micro-service sits directly under `backend/`, as `backend/<service>/`, and is recognised by its
  `Dockerfile`. The shared libraries stay in `backend/shared/<lib>/` and the models library in `backend/models/`. The
  names stay: folder `backend/<service>`, distribution `<service>`, import `erp_<service>`; when a library already holds
  that import name, the service takes `erp_<service>_service` (the planned `config` service is `erp_config_service`).
  A service's package holds the layers `api`, `service` and `storage`.
- **Models library.** Every Pydantic model, enum and model exception of the open product is defined once, in
  `backend/models/src/erp_models/`, organised by kind, never by the package that uses it: `base/` (the model base
  classes and `NoPayload`), `exceptions/` (the `SE` bases, and in `errors/` the error families the libraries raise),
  `ids/`, `money/`, `times/`, `idempotency/` (value objects), `paging/`, `events/`, `catalogs/<domain>/` (YAML
  catalogues and their entries), `configuration/` (every configuration section), `context/` (who acts and what they may
  do), `schema/requests/<domain>/` and `schema/responses/<domain>/` (HTTP bodies), `outputs/<domain>/` (computed
  results that are no HTTP body), `records/<domain>/` (business records) and `testing/<domain>/` (models only tests and
  `erp_testing` use). A new kind comes with a decision. No Pydantic model sits outside `backend/models/`, except in the
  closed `devops` service.
- **`importers.yaml`.** `backend/models/importers.yaml` maps each module of `erp_models` to the workspace packages that
  import it. It is generated from the imports, never edited by hand, and checked by a test; CI's change detection and
  the start rule's areas read it, so that a change to one model selects only the packages that import it.
- **Enums.** Each folder's enums are in one `enums.py`, sorted by name, with a `test_enums.py` beside its tests. No
  folder is named `enums`.
- **Exceptions.** A model's exceptions share `exceptions/<model>_exceptions.py`, its base `SEInvalid<Model>Exception`
  first; an error family, `SE<Domain>Error` and its subclasses, shares `exceptions/<domain>_errors.py`. Each
  `exceptions/__init__.py` re-exports them.
- **One service and one repository per entity, strict.** An entity is a resource of the API. A service's `service/`
  layer holds one `service/<entity>/<entity>_service.py` with its one `<Entity>Service` class per entity, and its
  `storage/` layer one `storage/<entity>/<entity>_repository.py` with its one `<Entity>Repository` class per entity
  that has stored data. Each folder holds nothing else but its `exceptions/`; `service/exceptions/` and
  `storage/exceptions/` hold the error families several entities share, and `service/factories/` and `service/jobs/`
  the runnables. Every helper becomes a private method of the service or the repository that uses it: there is no
  `common/` and no collaborator class. A service may call the repository of another entity. An entity with no stored
  data has no repository. These rules apply to the micro-services, not to `backend/shared/`, and the api layer is not
  affected.
- **One abstract generic base per layer.** `BaseRepository` and `BaseService`, abstract, generic (PEP 695 syntax, no
  `TypeVar` at module level) and `async`, are in a new shared library `erp-entities` (`backend/shared/entities/`,
  import `erp_entities`, AGPL-3.0-only, depending on `erp-models` only). Every `<Entity>Repository` subclasses
  `BaseRepository` and implements its five methods `create`, `read`, `update`, `delete` and `list`; every
  `<Entity>Service` subclasses `BaseService` and implements `create`, `get`, `update`, `delete` and `list`.
  - Their type parameters are the record or resource, its key (`Hashable`, `None` for a single resource), what a
    creation and a change carry, and what a list filters on; `NoPayload`, an empty frozen model, stands for a payload
    or a query an entity never takes.
  - **An operation the entity does not support logs at `ERROR` and raises `SEOperationNotSupportedError`**
    (`erp_models`), which a global problem+json handler answers 405; its route is not exposed.
  - `get` returns the resource or `None`, which the router answers 404. A single resource answers `get(None)`.
  - The repository's `list` returns every matching record in order; the service builds the page, its cursor and its
    facets (`CursorPage`).
  - A repository has no other public method. A service's reads go through the five; a business command is a named
    public method beside them, listed in its docstring's `Notes:`.
  - "Classes that share a method name share a base class" is scoped to one layer: classes of one layer that share a
    public method name share a base class, and private methods may repeat across the services or the repositories of
    one package.
- **Endpoints and docstrings.** Every endpoint of a service's `api/` is an `async def`. Every endpoint's docstring
  holds its OpenAPI description, then a line `\f`, then its Google sections, so that `/openapi.json` publishes the
  description alone; no other docstring holds `\f`. In every docstring of `backend/`, `plugins/`, `sdk/` and the
  harness (`.claude/`, `.github/scripts/`), tests left out, the summary line is followed only by Google sections
  (`Attributes:`, `Args:`, `Returns:`, `Yields:`, `Raises:`, `Notes:`): every explanation, usage or other detail sits
  under `Notes:`. Those sections are complete: `Args:` lists every parameter but `self` and `cls`, a function that
  returns a value has `Returns:` (or `Yields:`), and one whose own body raises has `Raises:` (added by the owner on
  2 December 2026). A test of `tests/conventions/` enforces each of the four (T1.44).
- **Logs everywhere but in the Pydantic models.** Every endpoint logs at `INFO` what it did, at least once, so that
  each request can be traced. Every other function and method of `backend/`, `plugins/`, `sdk/` and the harness
  logs at each level that applies to it: `DEBUG` for its decisions and small steps, `INFO` for what it actually did,
  `WARNING` for a degraded result it recovers from and `ERROR` just before each `raise`. The Pydantic models never
  log, and one-line getters and predicates, data holders and code that runs for every event stay silent, their
  outcome logged one level up, as `AGENT.md` says. Tests of `tests/conventions/` enforce the endpoint's `INFO` and
  the `ERROR` before a `raise`, and refuse a function of more than one statement that logs nothing (T1.45).
- **The closed `devops` service** ([D388](../vision/d388-hosted-edition-open-core.md)) keeps a `models/` package of its
  own, in the same shape (`enums.py`, grouped exceptions), and its own copies of the two bases, `NoPayload`, the error
  and its handler, written separately and bound on `pydantic.BaseModel`, because it may not link or copy AGPL code; the
  AGPL boundary test keeps passing.
- **Left out:** a shared storage library, shared Docker base images, a single root `tests/`, `__main__.py` and console
  scripts ([D406](d406-back-end.md)). SimpleERP's `Runnable` lifecycle, its factories and its five Python files per
  folder stay.
- **Into P1, `devops` converted first.** The refactor is epic E1.10 of
  [P1](../../00-vision/roadmap/phases/02-p1-devops-agents.md#epics), tickets T1.37 to T1.45: the services move under
  `backend/` (T1.37), then `devops` takes `enums.py` and grouped exceptions (T1.38) and its services and repositories
  on its own bases (T1.40), with `erp-entities` built beside them (T1.39); the remaining `devops` tickets then resume
  on the new layout, while the open product is converted beside them (T1.41 to T1.43); the last ticket removes the
  transition, rewrites the documents of the done tickets and enforces the endpoint and docstring rules (T1.44), and the
  logs are completed everywhere but in the Pydantic models (T1.45), before the factory acceptance run.
- **Consistent at each step.** Every ticket of E1.10 updates, in its own pull request, every document, specification,
  README (with its graph, TKT-29), infrastructure file and workflow that names what it moves, so that no page
  contradicts the code and no command, image build or deployment breaks between two tickets. A test of the repository
  fails when one of them names a path that no longer exists (T1.37).

## Decided by

The owner, on 2026-11-29, on the layout proposal after mega-trends (not kept in the repository).

## Consequences

- **Revises [D438](d438-repository-layout.md)**: the services move from `backend/services/<service>/` to
  `backend/<service>/`, a service's `models` layer goes into `erp_models` (except in `devops`), and the one-class-per-file
  rule gains its two exceptions, `enums.py` and the grouped exception files. The rest of D438 stands.
- **`AGENT.md` changes with the tickets that enforce each rule**, each rule with its test in `tests/conventions/`:
  - Layout and Mono-repo: `backend/<service>/` recognised by its `Dockerfile`, the layers `api`, `service`, `storage`,
    the import names (T1.37);
  - File shape, Data and enums, Exceptions, Tests: `enums.py`, the grouped exception files, no `enums` folder, an enum
    only in an `enums.py`, an exception only in its model's or its family's file (T1.38);
  - the service and storage layers: one `<Entity>Service` and one `<Entity>Repository` per entity, on `BaseService` and
    `BaseRepository`, the five methods, `SEOperationNotSupportedError` answered 405, `get(None)` and `NoPayload`, the
    shared-name rule scoped to one layer (T1.39);
  - a new Models library section, and no Pydantic model outside `backend/models/src/` except in `backend/devops/` (T1.42);
  - `CLAUDE.md`'s pointer to this layout, once the transition list is removed (T1.44).
- **Until every package is converted**, the new rules skip the packages of a transition list of `tests/conventions/`,
  and the harness, CI and the start rule read both layouts. T1.44 removes the list and the support of the old layout.
- **The paths move with the code.** T1.37 rewrites `backend/services/<service>` as `backend/<service>` by script
  everywhere but in the documents of done tickets: the specifications and the roadmap with its ticket graph, the
  technical pages, the READMEs, `AGENT.md`, the infrastructure, `compose.e2e.yaml`, the Dockerfiles, the workflows,
  `.github/dependabot.yml`, the Bruno collections, the front-end packages, the tests and the open tickets' documents.
  T1.38 and T1.41 to T1.43 rewrite the module paths of the enums, exceptions and models they move, in the same files.
  T1.44 rewrites the documents of done tickets, so that their check scripts still print nothing.
- **The open `devops` plans are planned again**: those of T1.12, T1.20 and T1.25 to T1.31 plan service-layer helper
  classes, storage helper classes, `enums/` folders and one-exception-per-file models that these rules remove, so their
  task graphs change; T1.33 names `devops` paths only in its text, and T1.37 rewrites them.
- **`openapi.json` and the front ends do not change**: an entity whose `POST` answers less than its resource (the
  intake receipt of `POST /v1/intake/requests`) has its router map the resource to the answer.
- Rules out: helper or collaborator classes in a service's `service/` and `storage/` layers, `enums/` folders, one
  exception per file, a models layer in an open service, and the four patterns left out above.
- Follow-up: once side by side in `erp_models`, `ProblemDetails` (platform) and `Problem` (context) are both
  problem+json bodies; this decision does not merge them.

Revised by [D581](d581-a-service-package-holds-only-its-layers-and-utils.md) on 2026-12-03: a service package holds
only `api`, `service`, `storage` and `utils`, and the closed `devops` service keeps no `models/` package: its models
move into `erp_models`, by kind. Its copies of the two bases stay, each in the layer it serves. "One `<Entity>Service`
and one `<Entity>Repository` per entity" means every operation on one entity in one class and one file, in each layer,
and no service lives outside the service layer.

## Related

- [D438 Repository layout](d438-repository-layout.md)
- [D406 Back end](d406-back-end.md)
- [D388 Hosted edition: closed services around the open core](../vision/d388-hosted-edition-open-core.md)
- [Repository layout](../../../technical/architecture/repository-layout.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D575](../foundations/d575-answers-of-2026-11-27-on-the-last-open-points.md) · ⬆️ [Up](README.md) · ➡️ [D577](d577-no-any-and-no-object-in-type-annotations.md)
