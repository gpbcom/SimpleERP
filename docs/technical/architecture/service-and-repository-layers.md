# The service and repository layers

The shape of every service's `service/` and `storage/` layers: one `<Entity>Service` and one `<Entity>Repository` per
entity, on the abstract bases of `erp_entities`
([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)). `AGENT.md` states the rule in
one line and points here; `tests/conventions/entities/` and `tests/conventions/shared_names/` enforce every rule below.

## The rules

An entity is a resource of the API. The rules below are checked by `tests/conventions/entities/` and
`tests/conventions/shared_names/`, and they skip the packages of `LAYOUT_PENDING` in `tests/conventions/helpers.py` until
their tickets convert them.

- One `service/<entity>/<entity>_service.py` holds one `<Entity>Service`, and one `storage/<entity>/<entity>_repository.py`
  holds one `<Entity>Repository`, for each entity that has stored data. An entity with no stored data has no repository.
- Each entity folder holds nothing else but its `exceptions/`. `service/exceptions/` and `storage/exceptions/` hold the
  error families several entities share, and `service/factories/` and `service/jobs/` hold the runnables.
- Every helper is a private method of the service or repository that uses it. There is no `common/` folder and no
  collaborator class. A service may call the repository of another entity.
- `BaseService` and `BaseRepository` are in `erp_entities` (`backend/shared/entities/`, the `erp_entities.service.base_service`
  and `erp_entities.storage.base_repository` modules). Both are abstract, generic in PEP 695 syntax, with no module-level
  `TypeVar`, and `async`. Their type parameters are the record or resource, its key (`None` for a single resource), what a
  creation and a change carry, and what a list filters on.
- Every `<Entity>Repository` subclasses `BaseRepository` and implements `create`, `read`, `update`, `delete` and `list`. It
  has no other public method. Its `list` returns every matching record in order, and the service builds the page.
- Every `<Entity>Service` subclasses `BaseService` and implements `create`, `get`, `update`, `delete` and `list`.
- `get` returns the resource or `None`, which the router answers 404. A single resource is read with `get(None)`.
- `NoPayload` (`erp_models.base.no_payload`), an empty frozen model, stands for a payload or a query the entity never takes.
- An operation the entity does not support logs at `ERROR` and raises `SEOperationNotSupportedError`
  (`erp_models.exceptions.errors`). `OperationNotSupportedHandler` of `erp_context` answers it 405 as problem+json, and its
  route is not exposed.
- A business command, beyond the five methods, is a named public method of the service, listed in the `Notes:` of its
  docstring.
- The closed `devops` service ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)) keeps its own copies
  of the two bases, of `NoPayload` and of the error and its handler, because it may not link or copy AGPL code.

## One layer, one base per public method name

Classes of one layer that share a public method name share a base class: the services of one package all come from
`BaseService`, and its repositories from `BaseRepository`. The services of one package, or its repositories, may repeat
a private method name. A public method name shared by classes of one layer without a common base fails
`tests/conventions/shared_names/`.

## What the tests refuse

- A service or a repository outside its `<entity>/<entity>_service.py` or `<entity>_repository.py` file, or a second
  entity class in one (`tests/conventions/entities/`).
- A repository with a public method beyond `create`, `read`, `update`, `delete` and `list`, or a service or repository
  that does not subclass its base (`tests/conventions/entities/`).
- A public method name shared by classes of one layer that does not come from a shared base class
  (`tests/conventions/shared_names/`).

The packages on `LAYOUT_PENDING` in `tests/conventions/helpers.py` are skipped until their ticket converts them (T1.40
for `devops`, T1.43 for `platform`); T1.44 empties the list.
