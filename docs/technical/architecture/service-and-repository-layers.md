# The service and repository layers

The shape of every service's `service/` and `storage/` layers: one `<Entity>Service` and one `<Entity>Repository` per
entity, on the abstract bases of `erp_entities`
([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)), built in the one shape of
[D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). `AGENT.md` states the
rule in one line and points here. `tests/conventions/entities/` and `tests/conventions/shared_names/` enforce every rule
below, and no package is skipped.

## Layers and files

```mermaid
flowchart LR
    Router["api/v1 router"] --> Service["service/&lt;entity&gt;/&lt;entity&gt;.py<br/>&lt;Entity&gt;Service"]
    Service --> Repository["storage/&lt;entity&gt;/&lt;entity&gt;.py<br/>&lt;Entity&gt;Repository"]
    Service -. subclasses .-> BaseService["erp_entities.service.base<br/>BaseService"]
    Repository -. subclasses .-> BaseRepository["erp_entities.storage.base<br/>BaseRepository"]
```

- A product file is named after its entity or its action, never after its layer: `service/customers/customers.py`
  holds `CustomerService`, and `storage/customers/customers.py` holds `CustomerRepository`
  ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)). The class keeps
  its `Service` or `Repository` suffix, so the file name does not repeat the layer.
- The rule is checked by `ENTITY_NAMED_FILES` of `tests/conventions/helpers.py`, which lists the four files that
  keep another name: `models/requests/bug_or_feature_request.py` and `testing/stand_in/stand_in_request.py` of their
  packages, with their tests. Any other file in an entity folder follows the entity name.
- The abstract bases are `erp_entities.service.base` (`BaseService`) and `erp_entities.storage.base`
  (`BaseRepository`), in `backend/shared/entities/`.

## The rules

- An entity is a resource of the API. One `service/<entity>/<entity>.py` holds one `<Entity>Service`, and one
  `storage/<entity>/<entity>.py` holds one `<Entity>Repository`, for each entity that has stored data. An entity with no
  stored data has no repository.
- Each entity folder holds nothing else but its `exceptions/`. `service/exceptions/` and `storage/exceptions/` hold the
  error families several entities share, and `service/factories/` and `service/jobs/` hold the runnables.
- Every helper is a private method of the service or repository that uses it. There is no `common/` folder and no
  collaborator class. A service may call the repository of another entity.
- `BaseService` and `BaseRepository` are abstract, generic in PEP 695 syntax, with no module-level `TypeVar`, and
  `async`. Their type parameters are the record or resource, its key (`None` for a single resource), what a creation and
  a change carry, and what a list filters on.
- **The bases have no `__init__`.** A service or repository takes its logger as the last constructor argument, and
  takes each repository it uses as a constructor parameter, built by default inside the constructor and named after its
  entity.
- Every `<Entity>Repository` implements `create`, `read`, `update`, `delete` and `list`, as `async` methods. It has no
  other public method. Its `list` returns every matching record in order, and the service builds the page.
- Every `<Entity>Service` implements `create`, `get`, `update`, `delete` and `list`, as `async` methods. `get` returns the
  resource or `None`, which the router answers 404. A single resource is read with `get(None)`.
- Blocking work sits in private sync helpers, called through `asyncio.to_thread`. Sync methods are declared before the
  async ones of their section.
- `NoPayload` (`erp_models.base.no_payload`), an empty frozen model, stands for a payload or a query the entity never
  takes.
- An operation the entity does not support is refused through `_unsupported(operation)`, a private helper of the base.
  It logs at `ERROR` and returns `SEOperationNotSupportedError` (`erp_models.exceptions.errors`), and the operation
  raises it: `raise self._unsupported("<operation>")`. The helper's own `ERROR` line is the log of that refusal, so the
  operation adds none. Each edition answers the error with its own 405 handler:
  `OperationNotSupportedHandler` of `erp_context` for the open product, and the copy in `devops` for the closed service
  ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Its route is not exposed.
- A business command, beyond the five methods, is a named public method of the service. Its `Notes:` lists every command
  and every unsupported operation of the class.
- Each service and each repository has a parametrised `test_unsupported_operations.py` in its tests folder, which checks
  each refused operation raises `SEOperationNotSupportedError`.
- The closed `devops` service keeps its own copies of the two bases, of `NoPayload` and of the error and its handler,
  because it may not link or copy AGPL code.

## Logs

Every method of a service and of a repository logs, at each level that applies to it, as [Logging](../../../AGENT.md#logging)
sets out:

- `DEBUG` for the decisions and small steps it takes;
- `INFO` for what it actually did;
- `WARNING` for a degraded result it recovers from;
- `ERROR` just before it raises a failure.

Each service and repository takes its logger as the last constructor argument. The logs of the layers are checked by
`tests/conventions/logs/`, which holds the scanners for the endpoint logs, the logs before a raise and the silent
functions. Its rules are listed in [the conventions](conventions.md).

## One layer, one base per public method name

Classes of one layer that share a public method name share a base class: the services of one package all come from
`BaseService`, and its repositories from `BaseRepository`. The services of one package, or its repositories, may repeat
a private method name. A public method name shared by classes of one layer without a common base fails
`tests/conventions/shared_names/`.

## What the tests refuse

The tests of `tests/conventions/` run on every Python package. None is skipped: the `LAYOUT_PENDING` and
`ENTITY_LAYERS_PENDING` lists are gone.

- `tests/conventions/entities/entity_layer_scanner.py` (run by `test_entity_layers.py`): a service or a repository
  outside its `<entity>/<entity>.py` file, a second entity class in one, and a class that does not subclass its base.
- `tests/conventions/entities/operations/` (`entity_operation_scanner.py`, run by `test_entity_operations.py`): the five
  operations are `async`, a repository reads with `read` and not `get`, a refused operation is
  `raise self._unsupported("<operation>")` with its exact body, and no sync method follows an async one.
- `tests/conventions/entities/wiring/` (`entity_wiring_scanner.py`, run by `test_entity_wiring.py`): the logger is the last
  constructor argument, the repositories are injected, the `Notes:` lists the commands and the unsupported operations,
  and each class has its `test_unsupported_operations.py`.
- `tests/conventions/shared_names/`: a public method name shared by classes of one layer that does not come from a shared
  base class.

Each scanner has its own test file beside it, which checks each breach is found and its clean twin is not.

## Every service and repository, as AGENT.md states it

Each service and repository is built the way the `devops` service's are:

- It has the five async operations `create`, `get` or `read`, `update`, `delete` and `list`. A service reads an entity
  with `get`, and a repository with `read`.
- An operation the entity does not support is written `raise self._unsupported("<operation>")`. `_unsupported` returns
  the error, and never raises it.
- Its constructor takes the logger last, as `logger: Optional[Logger] = None` (see [Logging](../../../AGENT.md#logging)).
- A service receives each repository it uses through its constructor, named after its entity, as in
  `self.customer_repository`. It never builds one itself, and never names it `repository`.
- Its `Notes:` list the commands it runs and the operations it does not support.
- Its tests include a parametrised `test_unsupported_operations.py`.
- Each edition answers an unsupported operation with a 405 from its own handler.

