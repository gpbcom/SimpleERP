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

- A product file is named after its entity or its action, never after its layer: `service/customer/customer.py`
  holds `CustomerService`, and `storage/customer/customer.py` holds `CustomerRepository`
  ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)). The class keeps
  its `Service` or `Repository` suffix, so the file name does not repeat the layer.
- The rule is checked by `ENTITY_NAMED_FILES` of `tests/conventions/helpers.py`, which lists the four files that
  keep another name: `models/requests/bug_or_feature_request.py` and `testing/stand_in/stand_in_request.py` of their
  packages, with their tests. Any other file in an entity folder follows the entity name.
- The abstract bases are `erp_entities.service.base` (`BaseService`) and `erp_entities.storage.base`
  (`BaseRepository`), in `backend/shared/entities/`.
- The closed `devops` service keeps its own copies of the two bases, `BaseService` in `service/bases/`, `BaseRepository`
  in `storage/bases/` and `EntityOperations` in `utils/entities/`, because it may not link or copy AGPL code
  ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)).

## The rules

- An entity is a resource of the API. One `service/<entity>/<entity>.py` holds one `<Entity>Service`, and one
  `storage/<entity>/<entity>.py` holds one `<Entity>Repository`, for each entity that has stored data. An entity with no
  stored data has no repository.
- The folders of `service/` and `storage/` are grouped by domain, and a file is named after its entity without its
  folders' prefix: `service/github/user/ticket/ticket.py` holds the USER ticket, and `service/request/triage.py` holds
  the triage of a request ([D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)).
- No file name ends in a kind word: `api/app.py` holds `AppFactory`, `api/v1/spend/budget.py` holds the router of the
  budget, which mirrors `service/spend/budget.py`, and `api/exception_handlers/run_problem.py` holds `RunProblemHandler`
  ([D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)).
- Each entity folder holds nothing else but its `exceptions/`. `service/exceptions/` and `storage/exceptions/` hold the
  error families several entities share, and `service/factories/` and `service/jobs/` hold the runnables. A service
  package holds only `api/`, `service/`, `storage/` and `utils/`
  ([D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)):
  `utils/` holds the code several layers share, such as the bases of a closed service.
- Every helper is a private method of the service or repository that uses it. There is no `common/` folder and no
  collaborator class. A service may call the repository of another entity.
- **Every operation on one entity sits in one class and one file**, the merged shape of
  [D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md): the five
  operations of the entity are its `<Entity>Service` methods, its other records are options of its repository's five
  operations ([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md)), and a
  business command is a named public method of that same service, never a second service beside it. `service/<entity>/<entity>.py` holds the one class, and a
  second entity's service never lives in the first entity's folder.
- `BaseService` and `BaseRepository` are abstract, generic in PEP 695 syntax, with no module-level `TypeVar`, and
  `async`. Their type parameters are the record or resource, its key (`None` for a single resource), what a creation and
  a change carry, and what a list filters on.
- **The bases have no `__init__`.** A service or repository takes its logger as the last constructor argument, and
  takes each repository it uses as a constructor parameter, named after its entity. When none is given, the service
  builds its own repository in the constructor, the conservative reading of D581 over "never builds one itself".
- Every `<Entity>Repository` implements `create`, `read`, `update`, `delete` and `list`, as `async` methods. It has no
  other public method. Its `list` returns one page, which the database filters, sorts and cuts
  ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). The repositories of `devops`
  are `SqlRepository` subclasses (`storage/bases/sql.py`), which run SQLAlchemy expressions on the `Database` of the
  service, never SQL text. A list is bounded by `limit()`. A list of the rows of one parent, of the keys given or
  of aggregated rows is documented by its `Notes:` line, with its `where()` or `group_by()` call, as
  [the rules a test enforces](conventions.md) lists.
- **The database is the one place of the data** ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
  A service writes several repositories in one unit of work with `Database.transaction()`: the block commits when it
  ends well, and a nested call joins the open transaction. The service opens it, not the repositories.
- **A repository holds its queries and converts through the adapters** ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).
  Its tables, database settings and migrations are in `common-storage-lib`, which every service's storage layer may
  import. A write is `_add(adapter.to_rows(...))`, and a read is `_records`, then the adapter's `to_model`. The adapter
  of a table is the only code that knows both the table and its model. The service's `Database` subclasses the library's
  `Database`, and its startup job, `service/jobs/database_job.py`, opens it.
- Every `<Entity>Service` implements `create`, `get`, `update`, `delete` and `list`, as `async` methods. `get` returns the
  resource or `None`, which the router answers 404. A single resource is read with `get(None)`.
- Blocking work sits in private sync helpers, called through `asyncio.to_thread`. Sync methods are declared before the
  async ones of their section.
- `NoPayload` (`erp_models.base.no_payload`), an empty frozen model, stands for a payload or a query the entity never
  takes. It comes from `erp_models`, as does `SEOperationNotSupportedError`.
- A repository has the five operations and no other public method, for the entity's main record and for its other
  records alike ([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), which revises
  the named methods of [D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)).
  Another record is an option of one of the five operations, not a method of its own: `rights = await
  self.agents.list(record=AgentRecord.RIGHT, repository="gpbcom/SimpleERP")` reads the rights of an agent. Any other public
  method, such as `find_by_name` or `list_rights`, or a sync one, is refused by `EntityLayerScanner` in
  `tests/conventions/entities/`, and by `tests/conventions/repository_options/`.
- **The options of the five operations** are typed. The bases end each operation with `**kwargs: Unpack[RepositoryOptions]`,
  an empty `TypedDict` of `erp_entities.storage.internals.options`, which a repository's own options extend. A repository
  that takes options overrides the operation with `@override` and its own `TypedDict`, and has one `@overload` per kind
  of result. The `TypedDict` of each operation is one file of `internals/<entity>/<operation>.py`, and the kinds of result
  are the `record` enum of `internals/enums.py`, the only file other folders may import from `internals/`. `internals/`
  is private to its folder. A read that locks its row is `read(key, for_update=True)`, and `create` takes no option.
  Each `@overload` stub has its own Google docstring, judged by the docstring rules, and no log, since a stub has no body.
- An operation the entity does not support is refused through `_unsupported(operation)`, a private helper of the base.
  It logs at `ERROR` and returns `SEOperationNotSupportedError` (`erp_models.exceptions.errors`), and the operation
  raises it: `raise self._unsupported("<operation>")`. The helper's own `ERROR` line is the log of that refusal, so the
  operation adds none. Each edition answers the error with its own 405 handler:
  `OperationNotSupportedHandler` of `erp_context` for the open product, and the copy in `devops` for the closed service,
  which keeps its own 405 handler ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Its route is
  not exposed.
- A business command, beyond the five methods, is a named public method of the service. Its `Notes:` lists every command
  and every unsupported operation of the class.
- Each service and each repository has a parametrised `test_unsupported_operations.py` in its tests folder, which checks
  each refused operation raises `SEOperationNotSupportedError`.
- The closed `devops` service keeps its own copies of the two bases and of its 405 handler, because it may not link or
  copy AGPL code. `NoPayload` and `SEOperationNotSupportedError` come from `erp_models`, which every edition may import.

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
- `tests/conventions/service_packages/` (`service_package_scanner.py`, run by `test_service_packages.py`): a service
  package whose folder is not one of `api/`, `service/`, `storage/` and `utils/`, or that holds a file at its top level.
  A service is found by its `Dockerfile`, so a new service is covered without a change to the tests.
- `tests/conventions/service_entities/` (`service_entity_scanner.py`, run by `test_service_entities.py`): an entity split
  across several service classes or folders, which the merged shape of one class and one file refuses. The classes are read with the AST, so no code is imported.

Each scanner has its own test file beside it, which checks each breach is found and its clean twin is not.

## Every service and repository, as AGENT.md states it

Each service and repository is built the way the `devops` service's are:

- It has the five async operations `create`, `get` or `read`, `update`, `delete` and `list`. A service reads an entity
  with `get`, and a repository with `read`.
- An operation the entity does not support is written `raise self._unsupported("<operation>")`. `_unsupported` returns
  the error, and never raises it.
- Its constructor takes the logger last, as `logger: Optional[Logger] = None` (see [Logging](../../../AGENT.md#logging)).
- A service receives each repository it uses through its constructor, named after its entity, as in
  `self.customer_repository`, and builds one itself only when none is given. It never names it `repository`.
- Its `Notes:` list the commands it runs and the operations it does not support.
- Its tests include a parametrised `test_unsupported_operations.py`.
- Each edition answers an unsupported operation with a 405 from its own handler.

