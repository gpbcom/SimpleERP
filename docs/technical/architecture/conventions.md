# Rules a test enforces

The rules that `tests/conventions/` and the other tests enforce, as listed in `AGENT.md`. Each link points back
into `AGENT.md`, where the rule's section is.

`tests/conventions/` fails on any of these, in `src/` and `tests/` unless stated:

- More than one top-level class in a file, whatever the kind of class.
- More than five Python files in a folder, not counting `__init__.py` and `conftest.py`.
- A folder named `enums`, an enum outside its folder's `enums.py`, an `enums.py` unsorted or without its
  `test_enums.py`, an exception outside its grouped file, or a grouped file not opened by its base. See
  [File shape](../../../AGENT.md#file-shape).
- A nested function.
- `@staticmethod`. Use an instance method or a `@classmethod`.
- `Any` or `object` in a type annotation, in any Python file of the repository, the harness's included. See
  [Typing](../../../AGENT.md#typing).
- An import package of a `src/` folder without its `py.typed` marker (`tests/conventions/type_markers/`). Without it,
  CI's mypy, run on one package at a time, reads the package as untyped and its classes as `Any`. See
  [Typing](../../../AGENT.md#typing).
- A command line, in the packages of `backend/`, `plugins/` and `sdk/`: a `cli` module or package, a `__main__.py`, a
  console script in a `pyproject.toml`, and, in `src/`, an argument parser or a read of `sys.argv`. See
  [Layout](../../../AGENT.md#layout).
- A sync `def` endpoint in an `api/` layer. Every endpoint is an `async def`. See [Layout](../../../AGENT.md#layout).
- An endpoint docstring without its `\f` line before its sections, or a `\f` in any other docstring. See
  [Docstrings and comments](../../../AGENT.md#docstrings-and-comments).
- A docstring of `backend/`, `plugins/`, `sdk/` or the harness with prose after its summary line outside `Notes:`, or
  without the `Args:`, `Returns:` or `Raises:` its code needs. See [Docstrings and comments](../../../AGENT.md#docstrings-and-comments).
- A class, function or method of a test file without such a docstring, the files of
  `tests/conventions/docstrings/backlog/backlog.txt` left out, or a line of that backlog whose file is gone or is now
  documented. See [Tests](../../../AGENT.md#tests).
- A service or repository whose `create`, `get` or `read`, `update`, `delete` or `list` is not `async`. See
  [Layout](../../../AGENT.md#layout).
- A service with `read`, or a repository with `get`. See [Layout](../../../AGENT.md#layout).
- An `_unsupported` helper that raises instead of returning the error, or an unsupported operation whose body is not
  `raise self._unsupported("<operation>")`, with at most its one `INFO` log `Start <operation> ...` before it. The
  log comes first, so an unsupported call is traced too. See [Layout](../../../AGENT.md#layout) and
  [Logging](../../../AGENT.md#logging).
- A service or repository without `__init__`, or whose last constructor parameter is not `logger: Optional[Logger] = None`.
  See [Layout](../../../AGENT.md#layout).
- A service that builds a repository it cannot be given, or names it `repository`. See [Layout](../../../AGENT.md#layout).
- A service or repository whose `Notes:` omit a command beyond the five operations, or an unsupported operation. See
  [Layout](../../../AGENT.md#layout).
- A service or repository without a parametrised `test_unsupported_operations.py`. See [Layout](../../../AGENT.md#layout).
- A router module of `api/v1/` that does not mirror its service module (`api/v1/<domain>/<entity>.py` for
  `service/<domain>/<entity>.py`), or a router module that holds a class, or a `ResourceRouter` subclass outside
  `api/v1/routers/`, or a `ResourceRouter` base without a subclass. Checked by `tests/conventions/api_mirror/` and
  `tests/conventions/routers/`, which hold the scanners. See [File shape](../../../AGENT.md#file-shape) and
  [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- An endpoint without one tag, or with two (its router's and its decorator's), or a tag not in kebab case, on a router,
  a decorator or `AppFactory.TAGS`, or an endpoint tag missing from `AppFactory.TAGS`. Checked by `tests/conventions/tags/`,
  which holds the tag scanner. See [Layout](../../../AGENT.md#layout) and
  [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- An endpoint whose return annotation is not a Pydantic model of `erp_models` or a `List` of one (a dictionary, a
  `JsonValue`, a `JSONResponse` or another `Response`), an endpoint whose body builds and returns a `JSONResponse(...)`,
  or a `None` return without `status_code=204` on its decorator. Checked by `tests/conventions/responses/`, which holds
  the response scanner. A fixed status code goes on the decorator, and one that depends on the outcome on an injected
  `response: Response`, with the other codes in `responses=`. The A2A and MCP endpoints and the exception handlers are
  out of the rule. See
  [Layout](../../../AGENT.md#layout) and
  [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- A public method (a name without a leading underscore) or an endpoint of `backend/`, `plugins/` or `sdk/` that takes
  or returns `Dict[str, JsonValue]`, alone or nested in `Optional`, `List` or `Union`, and a generic base class typed
  with it. Private methods, the validators of `erp_models`, the `RootModel` bases, `tests/` and the harness are left
  out, and `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py` is the only allow-list. Checked by
  `tests/conventions/signatures/`, which holds the signature scanner. See
  [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- A Python file of `backend/`, `plugins/` or `sdk/` whose name ends in `_service`, `_repository`, `_store`, `_response`,
  `_request`, `_router`, `_handler`, `_middleware`, `_lifespan` or `_factory`, but for the files listed in
  `tests/conventions/helpers.py`, named after an entity whose own name ends in that word. Checked by
  `tests/conventions/file_names/`, which also checks that `listed_paths_missing` names real files and that a router is
  `api/v1/<domain>/<entity>.py`, as `api/v1/spend/budget.py`, for the domain folders of
  [D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)
  ([D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)). See
  [File shape](../../../AGENT.md#file-shape).
- A class outside `src/models/` that logs and does not take `logger: Optional[Logger] = None` as its last constructor
  argument, set with `self.logger = logger if logger else getLogger(__name__)` or passed last to `super().__init__`. See
  [Logging](../../../AGENT.md#logging).
- A call that builds a class with a logger argument, positional or keyword, in the scanned services (`backend/devops/src`
  for now): each class makes its own logger. Checked by `tests/conventions/logger_passing/`. See
  [Logging](../../../AGENT.md#logging).
- An endpoint of an `api/` layer, or a public method of a `<Entity>Service` or `<Entity>Repository`, whose first
  statement is not an `INFO` log `Start <operation> ...`. Checked by `tests/conventions/logs/entry_logs/`, which holds
  the entry scanner. An unsupported operation's body may start with that one `INFO` log before its `raise`. See
  [Logging](../../../AGENT.md#logging) and
  [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- A `case` block of a `match` with no `INFO` log naming its branch, outside code marked `- Runs for every event`.
  Checked by `tests/conventions/logs/case_logs/`. See [Logging](../../../AGENT.md#logging) and
  [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- A service's `conf/logger.yaml` without the JSON-lines file handler or the context filter. Checked by
  `tests/conventions/logs/logger_files/`. See [Logging](../../../AGENT.md#logging) and
  [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- An identifier of a company, a record, a user or a request held as a `str`, where D591 asks for a `CompanyId`,
  `RecordId`, `UserId` or `RequestId`. No test checks this rule: the reviewer does. See
  [Naming](../../../AGENT.md#naming) and
  [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).
- A `raise` with no `ERROR` log before it in its block. See [Logging](../../../AGENT.md#logging).
- A function of more than one statement that logs nothing, the exempt kinds left out. See
  [Logging](../../../AGENT.md#logging).
- A method under a class's "Internal Helpers Methods" banner whose name does not start with an underscore. See
  [File shape](../../../AGENT.md#file-shape).
- An attribute starting with an underscore: `self.process`, never `self._process`. Methods may start with one. The only
  exception is a name a third-party protocol owns, listed in `tests/conventions/helpers.py`.
- An import that [Layout](../../../AGENT.md#layout) does not allow.
- A Pydantic model outside `backend/models/src/`, and a `models/` package in an open service or package. See
  [Models library](../../../AGENT.md#models-library).
- A class outside `src/models/` with `start` or `stop`, or with `run` but no lifecycle base class.
- A node without `__call__`, or with `run`.
- A sync method declared after an async method of the same banner section of its class. See
  [File shape](../../../AGENT.md#file-shape).
- Code at module level in `src/`. See [File shape](../../../AGENT.md#file-shape).
- A `package.json` under `frontend/` whose package name is not in the `@simpleerp` scope, outside `node_modules`.
- A back-end folder below a layer that holds a file whose name does not start with the folder's entity, and a listed
  folder of `tests/conventions/helpers.py` that names no folder. See [File shape](../../../AGENT.md#file-shape).
- In `erp_models`, a file of an entity folder named with its entity's prefix: D588 supersedes D580's file-name clause
  there, so `schema/responses/agent/quality/report.py` holds `QualityReport`, and
  `schema/responses/agent/quality/quality_report.py` is reported as repeating `quality_`. The models are grouped by
  kind, then by the domains of `service/`, then by entity, a part used by one model only in a sub-folder of its whole
  and a part shared by several one level up; the files of an `exceptions/` folder keep their model's name. Checked by
  `mixed_entity_folders` of `tests/conventions/entity_folders/`
  ([D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md)).
- A back-end folder of `service/`, `storage/` or `erp_models` that mixes entities, repeats its folders' prefix in a file
  name (`service/request/request_triage.py`), or lies outside the domain areas, the domain folders being listed in
  `tests/conventions/helpers.py`. Checked by `tests/conventions/entity_folders/`, whose rules are `mixed_entity_folders`,
  `repeated_prefixes`, `flat_domain_rows`, `stale_domain_areas` and `stale_no_entity_folders`, and by
  `tests/conventions/service_entities/`, whose rules judge the entity folders of the domain groups
  ([D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)).
- A value, code or non-Python file name with an underscore where D583 asks for a hyphen: an enum value of a `StrEnum`,
  a key of `conf/catalogs/`, a message key of a translation catalogue, or the name of a YAML, JSON, template, Markdown,
  Docker or front-end file. Python names keep snake case. Checked by `tests/conventions/kebab_case/`, whose rules are
  `snake_enum_values`, `snake_catalog_entries`, `snake_message_keys` and `snake_file_names`
  ([D583](../../specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md)). See
  [Data and enums](../../../AGENT.md#data-and-enums) and [Naming](../../../AGENT.md#naming).
- A data model that does not hold together, in `docs/specs/03-technical/data-model/`: an entity page without its table,
  or with two; a row whose kind, database and parent do not fit; an `entry` or a `computed` row whose entity changes
  state; a link to a table that does not exist or of another sector, a foreign key to another database, or a link from a
  shared database that does not name the company; a table of a shared database that does not name the company of its
  rows; an `entry`, a history or an audit table that the service may change or delete; a key or an index on a column
  that does not exist; a foreign key without an index; an index that names no query. Checked by
  `tests/conventions/data_model/`
  ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
- A back-end folder named in the plural of the entity its files start with, such as `service/customers/` for
  `customer.py`. An entity folder is in the singular, as `service/customer/` holds `customer.py`
  ([D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)). Checked by
  `tests/conventions/entity_folders/`, which reports a plural folder unless `tests/conventions/helpers.py` lists it.
- A table of a service's `storage/tables/` that differs from the page of its database, or a migration of
  `storage/migrations/` that builds other than the tables create, changes its rights from the page, or changes anything
  when run again. Checked by `tests/conventions/sql_tables/`, which compares the tables, and
  `tests/conventions/sql_database/`, which migrates an empty database and compares it, against
  [the DevOps database](../../specs/03-technical/data-model/devops-database.md)
  ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
- A SQL text in a repository: `text()`, `literal_column()`, `exec_driver_sql()`, or `execute()` given a string. Checked by
  `tests/conventions/sql_queries/`, which also refuses a public method of a `SqlRepository` that returns a list of rows
  without a `limit()`, unless its `Notes:` documents `- Rows of one parent:` or `- Rows of the keys given:` with a
  `where()` call, or `- Aggregated rows:` with a `group_by()` call, and a repository that reads the tables of another
  service ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
- An endpoint of an `api/` layer that imports a repository of the `storage/` layer or calls one. Checked by
  `tests/conventions/endpoint_repositories/`, which holds the endpoint scanner.
- A file used as a database in a `storage/` or `service/` layer: an import of `sqlite3` or `aiosqlite`, a write to a
  `.jsonl`, `.sqlite` or `.db` file, or a path below `data/` in a `conf/app.yaml`. Checked by
  `tests/conventions/file_stores/`, which holds the file-store scanner. Logs are not data
  ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- A module-level name in a revision of `storage/migrations/versions/` other than `revision`, `down_revision`,
  `branch_labels`, `depends_on`, `upgrade` and `downgrade`, or a revision outside that folder. Checked by
  `tests/conventions/migration_files/`, which runs the scanner of the module-level code on the real repository.
- An `api/` layer of `backend/*/src/*/` or `backend/shared/*/src/*/` that holds anything but `app.py`, `dependencies.py`,
  `lifespan.py`, `v1/`, `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`, or an `ai/` folder that holds
  anything but `a2a/`, `mcp/`, `tool/` and `bases/` ([D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md)).
  Checked by `tests/conventions/api_layer/`. The response scanner of
  [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) leaves out `ai/` and `exception_handlers/`.
- A service package that holds a folder other than `api/`, `service/`, `storage/` and `utils/`, or a file at its top
  level. The helpers that several layers share go in `utils/`, and a closed service's models in `erp_models`
  ([D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)). Checked by
  `tests/conventions/service_packages/`, whose scanner reads every service's `src/` from its `Dockerfile`.
- A service that splits one entity across several classes or folders, such as `DevopsAgentRightsService` beside
  `DevopsAgentRunService` for the agents, or a second service class in one entity's file. Every operation on one entity
  sits in one class and one file, so an entity has one `service/<entity>/<entity>.py` and one
  `storage/<entity>/<entity>.py`
  ([D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md),
  [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)). Checked by
  `tests/conventions/service_entities/`, whose scanner reads the classes of every service with the AST.
- A file of a front-end app's `api/`, `components/`, `composables/`, `stores/`, `views/` or `locales/` folder that sits
  directly in it rather than in an entity sub-folder or `shared/`, and two files of one app's `src/` with the same name,
  but for `index.ts`. See [Front ends](../../../AGENT.md#mono-repo).
- A type written with `|` (`int | None`, `str | int`) in any Python file of the repository, the harness's included.
  See [Typing](../../../AGENT.md#typing).
- An import under the comment of another group, in a file that writes the group comments. See [Imports](../../../AGENT.md#imports).
- A module docstring in a harness file, or a class, function or method of a harness file without a docstring, the
  files of the TKT-33 backlog included. See [Harness code](../../../AGENT.md#harness-code).
- In a harness file outside the backlog, the rules above that are not about layers and lifecycles, and: code at
  module level, a command file of another shape, an import below the top or outside the standard library and `yaml`,
  `sys.argv` or `print` outside a command, a definition without a docstring, a data holder outside `models/`, imports
  without group comments. See [Harness code](../../../AGENT.md#harness-code).

The storage rules of D601 are enforced by four tests of `tests/conventions/`:

- `storage_json` fails on a JSON or JSONB column, a JSON function or a JSON write in `backend/`, in a table, a migration
  or a repository. See [Storage](../../../AGENT.md#storage).
- `storage_declarations` fails on a table, an engine or a database setting declared outside `common-storage-lib`. See
  [Storage](../../../AGENT.md#storage).
- `storage_adapters` fails on a table of `common-storage-lib` that has no adapter in `adapters/`. See
  [Storage](../../../AGENT.md#storage).
- `storage_imports` fails on an import of `common_storage_lib` outside a service's `storage/` layer and its startup job,
  or by a package that `importers.yaml` does not list. See [Layout](../../../AGENT.md#layout).

The repository rules of D602 are enforced by the four tests of `tests/conventions/repository_options/`, which run
`RepositoryOptionScanner` on the tree:

- `extra_public_methods` fails on a public method of a repository other than `create`, `read`, `update`, `delete` and
  `list`, such as `list_rights`. Another record is an option of one of them.
- `untyped_options` fails on an option that no `TypedDict` of the operation types, or on an `@overload` that takes an
  option the implementation's `TypedDict` does not have.
- `stray_option_types` fails on a `TypedDict` of options outside an `internals/` folder of `storage/`.
- `internals_imports` fails on an import of an `internals/` folder from outside its own folder, but for its `enums.py`.

The log tests of `tests/conventions/logs/` leave out the `@overload` stubs, which have no body and so no log. The
docstring completeness rule of `tests/conventions/docstrings/completeness/` judges each `@overload` stub on its own,
and reports a stub without a docstring, since ruff's `D418` is off in `pyproject.toml`. See
[Docstrings and comments](../../../AGENT.md#docstrings-and-comments) and
[the service and repository layers](service-and-repository-layers.md).

## Commands the FastAPI way replaces

What a command would have done in a package of `backend/`, `plugins/` or `sdk/` is done the FastAPI way. The rule is in [Layout](../../../AGENT.md#layout), and the table gives each replacement.

| Instead of a command that | Do |
| --- | --- |
| Serves the service | uvicorn serves the application factory |
| Exports the OpenAPI document | The application serves it at `/openapi.json`, and a script of `.github/scripts/` writes the committed copy from `app.openapi()` |
| Checks a contract or a generated file | A test in the service's `tests/`, which CI runs with the others |
| Runs a job beside the service (a consumer, a scheduler, the outbox relay) | An `AsyncRunnable` that the application's lifespan initialises at startup and closes at shutdown |
| Runs an operation a person starts (an import, a re-index) | An endpoint, behind the rights it needs, that starts the job's runnable |
| Runs a CI or release step | A script of `.github/scripts/` |

`tests/harness/docs/test_readmes.py` fails on a `README.md` of a folder that lacks the shape of the root one, its
Mermaid diagram or a fresh graphify graph. See [READMEs](../../../AGENT.md#readmes).

⬆️ [Architecture](README.md)
