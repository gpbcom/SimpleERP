# AGENT.md

How code is written in SimpleERP. See `README.md` for what it does and how to use it.

## Commands

```bash
uv sync
uv run ruff check backend plugins sdk tests
uv run ruff format <the files you edited>
uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src
uv run --package <service> pytest backend/<service>/tests -n 2
uv run pytest tests/<folder> -n 2
pnpm install
pnpm --filter ./frontend/<app> run lint
pnpm --filter ./frontend/<app> run typecheck
```

- `.github/workflows/ci.yml` runs on every push and pull request; all its checks must pass.
- Format only the files you edited, never a whole folder.

## Layout

Each back-end service holds these layers, under its own package, in `backend/<service>/`:

| Path | Holds |
| --- | --- |
| `src/<service_pkg>/api/` | The FastAPI application: its routers, their dependencies, middlewares and exception handlers, and its application (`api/app.py`, `AppFactory`). They call `service` and hold no business rules. Every endpoint is an `async def` (D576) |
| `src/<service_pkg>/service/` | The business rules, one `<Entity>Service` per entity |
| `src/<service_pkg>/storage/` | Reading and writing data, and nothing else: one `<Entity>Repository` per entity |
| `src/<service_pkg>/utils/` | The code several layers share, every file in a folder named after one entity or one purpose (`utils/entities/`). An entity folder of `service/` or `storage/` may hold its own `utils/` for a helper that is not a service class |
| `conf/app.yaml` | The configuration, with every default written out |
| `conf/logger.yaml` | The logging: coloured console and coloured rotating file, written to `logs/` |
| `conf/catalogs/` | Data that would otherwise be hard-coded |
| `tests/` | Mirrors `src/<service_pkg>/` folder by folder |
| `Dockerfile`, `pyproject.toml` | The service's image and its uv package |

The public contracts several packages use (API resources, events, plugin and connector contracts, enums and their
`SE` exceptions) are not in a service: they are the shared models of `backend/models/src/erp_models/`, defined once,
by kind, with the same rules as a `models` layer. See [Models library](#models-library).

A service package holds only `api`, `service`, `storage` and `utils`. Each layer only calls the one below it: `api`
imports `service`, and `service` imports `storage`. Each of the three may import `utils`, which imports only `utils`
and `erp_models`. `api` never imports `storage`, and no layer imports one above it. Any layer may import `erp_models`,
which imports no service and no library of `backend/shared/`.

**One service and one repository per entity**, on `BaseService` and `BaseRepository` of `erp_entities`: see
[the service and repository layers](docs/technical/architecture/service-and-repository-layers.md) (D576, D578). Every
service and repository is built the way the `devops` service's are, as that page lists.

- **Every operation on one entity is in one class and one file.** The entity's main record keeps the CRUD methods, and
  its other records and operations are named public methods of that same class.
- **No service outside the service layer.** A service builds its own repositories, and the services it needs, from its
  configuration, as optional constructor arguments. `api/` builds the services, and never a repository.

**Every service is a regular FastAPI application, and no package has a command line.**

- A service's `api/` layer is its FastAPI application: the routers of `api/v1/`, their `Depends` providers, the
  middlewares and the exception handlers, and `api/app.py`. `AppFactory.create()`, a `@classmethod` that
  takes no argument, reads `conf/app.yaml` in the working folder, configures logging from `conf/logger.yaml` and
  returns the `FastAPI` application.
- **Every endpoint follows the FastAPI standard and returns a Pydantic model**
  ([D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md),
  [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)), as
  `api/v1/agent/devops_agent.py`: a module-level `APIRouter`, decorated `async def` endpoints, `Depends` providers of
  `api/dependencies.py`, one kebab-case tag each, and a return annotation naming a model of `erp_models` or a `List`
  of one, never a dictionary or a `Response`. `api/v1/<domain>/<entity>.py` serves `service/<domain>/<entity>.py`
  (D586). The exceptions are in [the rules a test enforces](docs/technical/architecture/conventions.md).
- uvicorn serves it, in the image and on a laptop:
  `uvicorn --factory <service_pkg>.api.app:AppFactory.create --host <host> --port <port>`. The address and the
  port are uvicorn's options, never the service's configuration.
- **NEVER a `cli` module or package** (`cli.py`, `cli/`, `<name>_cli.py`, `cli_<name>.py`), a `__main__.py`, a console
  script (`[project.scripts]` or any other) in a `pyproject.toml`, an argument parser (`argparse`, `click`, `typer`) or
  a read of `sys.argv`, in any package of `backend/`, `plugins/` or `sdk/`. Only the harness (`.claude/`) and CI
  (`.github/`) keep command lines.
- What a command would have done is done the FastAPI way:

  | Instead of a command that | Do |
  | --- | --- |
  | Serves the service | uvicorn serves the application factory |
  | Exports the OpenAPI document | The application serves it at `/openapi.json`, and a script of `.github/scripts/` writes the committed copy from `app.openapi()` |
  | Checks a contract or a generated file | A test in the service's `tests/`, which CI runs with the others |
  | Runs a job beside the service (a consumer, a scheduler, the outbox relay) | An `AsyncRunnable` that the application's lifespan initialises at startup and closes at shutdown |
  | Runs an operation a person starts (an import, a re-index) | An endpoint, behind the rights it needs, that starts the job's runnable |
  | Runs a CI or release step | A script of `.github/scripts/` |

In this file, `src/` means every Python source folder (`backend/<service>/src/<service_pkg>/`,
`backend/shared/<lib>/src/<lib_pkg>/`, `backend/models/src/erp_models/`, `plugins/<plugin>/src/`, `sdk/src/`),
`src/models/` means `erp_models`, and `tests/` means the tests folder of the package concerned.

## Models library

`backend/models/src/erp_models/` is the one models library of the open product. Every Pydantic model, enum and model
exception is defined there once, by kind, and never by the package that uses it. The kinds are `base`, `exceptions` (with `errors/`), `ids`, `money`, `times`, `idempotency`, `paging`, `events`,
`catalogs/<domain>`, `configuration`, `context`, and `schema/requests|responses/<domain>`, `outputs/<domain>`,
`records/<domain>` and `testing/<domain>`.

A new kind comes with a decision (D576, D388, D438), and its design is in
[the repository layout](docs/technical/architecture/repository-layout.md).

- Each folder's enums are in one `enums.py`, and a model's exceptions in `exceptions/<model>_exceptions.py`.
- `backend/models/importers.yaml` maps each module to the packages that import it. It is generated by
  `python3 .github/scripts/models/importers.py write`, never edited by hand, and checked by
  `tests/ci/models/test_model_importers.py`.
- A service holds the layers `api`, `service` and `storage`, and no `models/` package: its models, the closed devops
  service's included, are in `erp_models`.

## Mono-repo

SimpleERP is a mono-repo with the back end and the front end apart
([D438](docs/specs/06-decisions/technical/d438-repository-layout.md)), each service and front end with its own Docker image.

| Path | Holds |
| --- | --- |
| `pyproject.toml`, `uv.lock` | The uv workspace root (Python 3.13), with one lock for every Python package |
| `package.json`, `pnpm-workspace.yaml`, `pnpm-lock.yaml` | The pnpm workspace of the front ends, with one lock |
| `backend/models/` | `erp_models`: the shared Pydantic models of every public contract, imported by the services, `plugins/` and `sdk/` |
| `backend/shared/<lib>/` | The libraries the services share, with no business rules (`erp_entities` holds the service and storage bases) |
| `backend/<service>/` | One back-end service, recognised by its `Dockerfile`: its `pyproject.toml`, `conf/`, `src/<service_pkg>/` (`erp_<service>`, or `erp_<service>_service`), `tests/` |
| `frontend/backoffice/` | The back-office web app |
| `frontend/portals/<portal>/` | The customer and supplier portals |
| `frontend/mobile/` | The offline-first mobile app, a progressive web app |
| `frontend/packages/<pkg>/` | The shared TypeScript packages |
| `plugins/<plugin>/` | The first-party plugins, built on `backend/models/` |
| `sdk/` | The plugin SDK ([D425](docs/specs/06-decisions/technical/d425-plugin-sdk-and-cli.md)), built on `backend/models/` |
| `infra/` | The Compose profiles, the Helm charts and the Terraform modules |
| `packs/` | The country and sector packs, as data |
| `qa/` | The QA personas, in their own uv project |
| `tests/` | The repository-level tests: `tests/harness/`, `tests/ci/`, and `tests/conventions/`, the [rules a test enforces](#rules-a-test-enforces), run against every Python package |
| `compose.e2e.yaml` | Starts the real images for Playwright |
| `.github/workflows/` | The CI/CD pipeline |

**Services**

- The layers of [Layout](#layout) sit under `backend/<service>/src/<service_pkg>/`.
- NEVER add a top-level `api`, `service`, `storage` or `models` package to a service: services share one uv environment.
- A service never imports another service: shared code goes in `backend/shared/` (no business rules), shared contracts
  in `backend/models/`.
- Services call each other through their HTTP API, and publish events through their outbox.
- `plugins/` and `sdk/` import `erp_models`, never a service: a plugin reaches SimpleERP only through the public API.

**Docker images:** each service and front end has one multi-stage `Dockerfile`, built from the root; a service's image runs uvicorn on `0.0.0.0`.

**Front ends**

- Vue 3 with TypeScript and Vite, Pinia for state, and `frontend/packages/` components built on the design tokens ([D407](docs/specs/06-decisions/technical/d407-front-end.md)).
- **Every npm package uses the `@simpleerp` scope** (`@simpleerp/backoffice`, `@simpleerp/ui`...), never `@simple-erp`.
- Each screen follows its page and mock-ups in `docs/specs/`.
- Playwright tests live in the app's `e2e/` folder and run against the real images started by `compose.e2e.yaml`,
  never a development server.
- In an app's `api/`, `components/`, `composables/`, `stores/`, `views/` and `locales/`, each file sits in an entity
  sub-folder or `shared/`, and no two files of one app's `src/` share a name, but for `index.ts` (D580).

**CI/CD**

Each step must pass before the next starts: (1) detect what changed, and run only those jobs (a change in
`backend/models/`, `backend/shared/`, `frontend/packages/`, `uv.lock` or `pnpm-lock.yaml` runs all); (2) lint,
type-check and test; (3) build each changed image; (4) run Playwright against them when a front end or an
`openapi.json` changed (TKT-6); (5) publish the images tagged with the commit SHA, from `develop` or `master` only.

## Rules a test enforces

`tests/conventions/` and the other tests fail on the rules listed in
[the rules a test enforces](docs/technical/architecture/conventions.md), with its test and links for each.

## File shape

**NEVER more than one class in one file, whatever the kind of class**, but for the two groups below. This covers
Pydantic models, `TypedDict`, helpers and test classes, in `src/` and in `tests/`. Each class has its own file, named
after the entity or action it is about, never after its layer or kind: `CustomerService` in
`service/customers/customer.py`.

- **Enums:** a folder's `StrEnum`s share its `enums.py`, sorted by name, and no folder is named `enums`:
  `CustomerStatus` and `CustomerKind` are in `customers/enums.py`.
- **Exceptions:** a model's exceptions share `exceptions/<model>_exceptions.py`, its base `SEInvalid<Model>Exception`
  first, and an error family, `SE<Domain>Error` and its subclasses, shares `exceptions/<domain>_errors.py`.

**Classes of one layer that share a public method name share a base class.** `TaskNode` has `__call__`, and
`YamlCatalog` has `load`. If two methods only happen to share a name and mean different things, rename one instead.

**NEVER more than five Python files in one folder.** When a folder would go past five, create sub-folders and dispatch
its files by entity type: `storage/customers/repositories/` for the repositories, `models/customers/exceptions/` for the
exceptions. This applies to `src/` and `tests/`, including `exceptions/` folders. `__init__.py` and `conftest.py` do not
count towards the five. A folder's `enums.py` counts as one file.

**One folder per entity** ([D580](docs/specs/06-decisions/technical/d580-one-folder-per-entity.md)): below each layer, a
folder is named after one entity and holds only its files, named with its prefix but in `erp_models`, which drops it
([D588](docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md)). A domain that mixes entities is split
into sibling folders. The folders about no entity are listed in `tests/conventions/helpers.py`. Entity folders are
named in the singular.

**Folders grouped by domain** ([D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md)): the folders
of `service/`, `storage/` and the `erp_models` kinds `records/`, `schema/requests/`, `schema/responses/`,
`configuration/` and `catalogs/` are grouped by domain. A domain folder groups related entities and may hold
sub-domain folders and entity files, as `service/github/user/ticket/ticket.py` and `service/github/user/feature.py`.
A file is named after its entity without repeating its folders' prefix: `service/request/triage.py`, not
`service/request/request_triage.py`. The folders that are not grouped by domain are the entity folders of the first
rule and the folders about no entity.

**No kind suffix in a file name** ([D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)): no
Python file of `backend/`, `plugins/` or `sdk/`, in `src/` or `tests/`, ends in `_service`, `_repository`, `_store`,
`_response`, `_request`, `_router`, `_handler`, `_middleware`, `_lifespan` or `_factory`, when that word names the layer
or the kind of class it holds. The folder names the layer and the kind. A router mirrors its service: it is
`api/v1/<domain>/<entity>.py` for `service/<domain>/<entity>.py` (D586, and D582 for the domain folders), as
`api/v1/spend/budget.py` serves `service/spend/budget.py`. It holds its `router = APIRouter(...)` and the endpoints it
decorates, and no class (a `ResourceRouter` subclass is only in `api/v1/routers/`, D585). The application is
`api/app.py`, holding `AppFactory`. A class keeps its own name and its suffix: `RunProblemHandler` is in
`api/exception_handlers/run_problem.py`.

An `exceptions/` package's `__init__.py` re-exports its grouped files, so callers import from the package, and an enum
from its `enums` module (`from models.customers.enums import CustomerStatus`). Other code is imported by its full path:
`from service.customers.customer import CustomerService`.

Nothing else sits at module level, so there are no module constants, helper functions, module-level loggers or
module-level applications. The only exceptions are `__all__` and a service's `api/`: a router module holds its
`router = APIRouter(...)` and the endpoints it decorates, and `api/dependencies.py` the `get_<x>` providers. Constants
become `ClassVar` attributes in `UPPER_CASE`, above the constructor.

Inside a class, the order is: constants and fields, `__init__`, validators, then these two banners. Leave out a banner
whose section would be empty.

`@property` and `@classmethod` constructors such as `load` are public, so they go under the second banner.

Every method under the "Internal Helpers Methods" banner starts with an underscore, as `_unsupported` does. A method
whose name is public goes under "Publicly Exposed Methods".

**Async methods MUST always be declared after the sync methods**, within each banner section: the sync helpers, then
the async helpers under "Internal Helpers Methods"; the sync public methods, then the async public methods under
"Publicly Exposed Methods". A class with no banner, such as a test class, is one section.

A task graph node subclasses `TaskNode`, and its work is in `async def __call__(self, state)`, never a `run` method. The
graph adds the instance itself, and `__call__` goes under the second banner.

## Lifecycle and factories

Every runnable class except the nodes subclasses `Runnable` or `AsyncRunnable`, and has exactly these methods:

| Method | Does |
| --- | --- |
| `initialize()` | Acquires what the work needs. A service is already serving when it returns |
| `run()` | Does the work. A service blocks here until it is closed, and a job returns when it is done |
| `close()` | Releases everything, and must be safe after a failed or partial `initialize` |

- `execute()` on the base class calls all three, and closes whatever happens. Use it unless something runs alongside.
- They take no arguments: inputs go to the constructor, results are read from attributes, as `ImportJob.imported_count`.
- Runnables are created by an abstract factory in their layer's `factories/` package, with concrete ones in its
  sub-folders: `JobFactory` in `service/factories/`, and `ImportJobFactory` in `service/factories/imports/`. Do not
  call a runnable's constructor in `src/` outside a factory.

## Imports

`from __future__ import annotations` comes first in every non-empty file, after the module docstring if there is one.
Then come up to three groups, each under its own comment:

```python
from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# Third-party imports
import yaml

# First-party imports
from models.customers.exceptions import SECustomerCatalogUnreadable
```

- **Every import sits under the comment of its own group.** Standard library: Python itself. Third-party: a package
  index module (`pydantic`, `fastapi`). First-party: any module of this repository (`erp_models`, `tests`, `backend`),
  even imported from another package.
- ruff sorts the imports (`known-first-party = ["tests", "backend", "erp_*"]` in `pyproject.toml`) but moves a
  comment with the import below it: after `ruff check --fix`, check that each comment still heads its own group.
- Imports are absolute, at the top of the file, never inside a function.
- Import exceptions from their package (`models.customers.exceptions`), not from the file that defines them.
- Test files, `__init__.py` files and most exception files have no group comments.

## Typing

- Annotate every signature, including `-> None`.
- Use `Optional`, `List`, `Dict`, `Tuple`, `Set` and `Union` from `typing`, not `X | None` or `list[str]`.
- **Never write a union with `|`**, in a signature, a variable, a string annotation, a docstring or an `isinstance`:
  `Union[JsonValue, CompanyId]`, `Optional[str]`, `isinstance(value, (int, str))`. This holds in every Python file of
  the repository, `.claude/` and `.github/` included. A `|` between sets, dictionaries or numbers is no type and stays.
- **Never write `Any` or `object` in a type annotation** (D577), in any Python file, the harness's included. Use
  `JsonValue`, a precise model, a generic, a `Protocol` or a `Union`. The harness uses `JsonTypes.Value` and
  `JsonTypes.Object`. Forced signatures are listed in `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`, only.
- **No JSON dictionary in a public signature** ([D590](docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md),
  which completes [D577](docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)). No public
  method of a class and no endpoint, in `backend/`, `plugins/` or `sdk/`, takes or returns `Dict[str, JsonValue]`, a
  `Mapping` or an alias of either, alone or nested, and no generic base class is typed with one. Use a model of `erp_models`, or a named
  `RootModel` for a free-form document ([Pydantic models](#pydantic-models)). Checked by `tests/conventions/signatures/`.

## Naming

- Exceptions start with `SE` (see [Exceptions](#exceptions)). Other classes write acronyms in title case: `HttpClient`,
  `SqlConfig`.
- Durations and sizes carry their unit: `start_timeout_s`, `poll_interval_ms`, `page_width_px`.
- Bounds on a field are `ClassVar`s named `<FIELD>_MIN` and `<FIELD>_MAX`.
- A field ending in `_key` names a secret store entry and never holds a secret.
- Use `error` for a caught exception and `value` for a validator's input.
- Values, codes and non-Python file names are kebab case (D583): `right-changed`, `error-codes.yaml`. Python names keep
  snake case.
- An identifier of a company, a record, a user or a request is a `CompanyId`, `RecordId`, `UserId` or `RequestId` of
  `erp_models/ids/`, never a `str`
  ([D591](docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
  The ids of other systems and the request numbers keep their own names and types. The raw text of a path or a query is
  read only in `api/dependencies.py`.

## Docstrings and comments

Every class and method in `src/` has a Google-style docstring, private ones included. Types go in parentheses.

- A docstring's summary line is followed only by Google sections: `Attributes:`, `Args:`, `Returns:`, `Yields:`,
  `Raises:` and `Notes:`. Every other detail goes under `Notes:`, after the other sections. Use bullets for several
  points, and bold the ones that would cause harm if missed.
- A class summary says what the class is. A method summary starts with a verb: `Create one customer.`
- List every attribute under `Attributes:`, constants included.
- `Args:` lists every parameter but `self` and `cls`. `Returns:` (or `Yields:`) goes with every function that returns a
  value, and `Raises:` with every one whose body raises. This holds for `backend/`, `plugins/`, `sdk/` and the harness,
  and is checked by `tests/conventions/docstrings/completeness/`; the tests follow it too ([Tests](#tests)).
- An endpoint's docstring is its OpenAPI description, then a line holding only `\f`, then its Google sections. No other
  docstring holds `\f`.
- Write ``` ``double_backticks`` ``` around code.
- Avoid inline comments: `src/` has almost none. A reason belongs in `Notes:`.

## Exceptions

Exceptions share their grouped file (see [File shape](#file-shape)), re-exported by `exceptions/__init__.py` through a
sorted `__all__`.

| Kind | Name | Docstring |
| --- | --- | --- |
| Family base | `SE<Domain>Error` | `Base class for every error raised while storing a customer.` |
| Family | `SE<Domain><Problem>Error` | `Raised when a customer cannot be found.` |
| Model base | `SEInvalid<Model>Exception` | `Exception raised when an invalid DatabaseConfig is provided.` |
| Model field | `SE<Model>Invalid<Field>` | `Exception raised when an invalid ``port`` is provided.` |
| Model, other | `SE<Model><Problem>` | `SECustomerCatalogUnreadable`, `SEDatabaseConfigNoHost` |

- `SEInvalidDatabaseConfigException` opens `database_config_exceptions.py`, the model's other exceptions after it,
  sorted by name. `SEStorageError` and its subclasses share `storage_errors.py`, one family per file.
- Keep the cause: `raise SECustomerCatalogUnreadable(...) from error`.
- Outside `models`, log at `ERROR` just before raising.
- Catch specific types. A broad `except Exception` exists only where any failure must be reported rather than end the
  process.

## Messages

**Use the `exception-and-log-messages` skill for every `raise` and log call.** A message with two or more
sentences has one sentence per source line, with no comma between them, and the first line ends with `# noqa: E501`:

```python
raise SEDatabaseConfigInvalidPort(
    f"Invalid port: {value}. "  # noqa: E501
    f"Must be in [{cls.PORT_MIN}, {cls.PORT_MAX}]."
)
```

- A field error reads `Invalid <field>: {value!r}.` then `Must be ...`
- Write full sentences ending with a full stop, and no semicolons.

## Logging

Classes outside `models` that log take `logger: Optional[Logger] = None` as last constructor argument, and set
`self.logger = logger if logger else getLogger(__name__)`.

- Use lazy arguments, never an f-string: `self.logger.info("Created customer %s in %d ms.", name, duration_ms)`.
- Levels: `DEBUG` for decisions and small steps, `INFO` for what was done, `WARNING` for a degraded result the code
  recovers from, `ERROR` for a failure just before raising.
- **The first statement of every endpoint, of every public method of a `<Entity>Service` and of every public method of a
  `<Entity>Repository` is one `INFO` log, `Start <operation> ...`, with lazy arguments and non-secret ids.** A2A and
  MCP endpoints included. Properties, abstract methods and constructors are left out. An unsupported operation logs
  that line, then raises.
- **Every `case` of a `match` holds one `INFO` log naming its branch**, or `DEBUG` in code marked
  `- Runs for every event`. The `INFO` line of what was done stays at the end of the function.
- **Each service mounts the request-context middleware of `erp_logging`**, and its `conf/logger.yaml` writes the
  JSON-lines file with the context filter. The company is in the context tag, never in a message
  ([D589](docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)).
- **Every other function and method of `backend/`, `plugins/`, `sdk/` and the harness logs, at each level that applies,**
  through its class's logger. Every failure path has its `WARNING` or `ERROR`.
- **The exempt kinds stay silent:** the Pydantic models and `models/` packages, `tests/`, one-line getters and
  predicates, constructors, abstract methods, data holders (dataclasses, `NamedTuple`, `TypedDict`, `Protocol`, enums,
  exceptions), and code that runs for every event, marked `- Runs for every event: <where its outcome is logged>.`
- **Never log a secret or a typed value.** If an error might quote one, log `type(error).__name__`.
- `models` never logs. It raises.
- Nothing in `src/` uses `print`: a service answers through its HTTP API and reports through its logs.

## Pydantic models

Models live in `backend/models/src/erp_models/` ([Models library](#models-library)).

Every field has a `Field(description=...)` and a `@field_validator` raising its own exception.

- Validators are named `validate_<field>`, use `mode="before"` and take `JsonValue` for raw input. Do not add
  `@classmethod`: ruff is configured for `field_validator`.
- `None` becomes the default, if the field has one.
- Reject `bool` where a number is expected, because Python treats it as an `int`.
- Strip strings, and reject empty ones.
- Check rules across fields in `@model_validator(mode="after")`.
- Use `extra="forbid"`. Configuration sections add `validate_default=True`. Models that must not change use
  `frozen=True`.
- **An endpoint takes its body as a model** (D590): `payload: Annotated[<Model>, Body(...)]`, and the checks the endpoint
  made by hand are the model's validators, which FastAPI runs before the endpoint.
- **A repository's record is a model of `records/<domain>/`** (D590), never a dictionary.
- **A free-form JSON document is a named `RootModel`** (D590), whose `root` is the dictionary, with a `root`
  description and a validator, and without `extra="forbid"`, which Pydantic refuses on a `RootModel`.

## Data and enums

- Do not hard-code data in Python. It goes in `conf/catalogs/*.yaml`, loaded by a model that subclasses `YamlCatalog`,
  which provides `load(path)` and raises the model's `UNREADABLE` exception.
- A string that selects behaviour is a `StrEnum` with `@unique`, in its folder's `enums.py` (see
  [File shape](#file-shape)), with its members listed under `Attributes:`.
- Enum values, string codes, `conf/catalogs/` keys and translation keys are kebab case (`RIGHT_CHANGED = "right-changed"`),
  and non-Python file names too (`error-codes.yaml`). Member names stay `UPPER_CASE`; Python names, configuration keys
  and JSON field names keep snake case
  ([D583](docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md)).
- Use `match`/`case` to branch on an enum. Open files with `encoding="utf-8"`. Secrets live in a secret store only.

## Tests

- Name files `test_<subject>.py`, in the folder that mirrors the source. There are no `__init__.py` files.
- Each `enums.py` is mirrored by a `test_enums.py` with one `TestEnums` class.
- Put each file's tests in one `Test<Subject>` class. A helper class gets its own file.
- When a source file needs several test classes, give it a folder of its name (`tests/service/customers/customer/`),
  whose `helpers.py` and `conftest.py` are imported by full path.
- Scripts that tests run as child processes load their helpers by path, so keep them in place.
- Name tests as sentences: `test_a_customer_without_a_name_is_refused`. No banners or import comments.
- **Every class, function and method of a test file has its docstring**, tests, fixtures and helpers alike, under the
  rules of [Docstrings and comments](#docstrings-and-comments): a test's summary says what it checks (`Check that ...`),
  with its `Args:`. The older files wait in `tests/conventions/docstrings/backlog/backlog.txt`, which only shrinks: a
  documented, renamed or deleted file loses its line, and no file is added.
- Assert the specific exception with `pytest.raises`, and use `pytest.mark.parametrize` for cases of one behaviour.
- Async tests need no marker, because `asyncio_mode` is `auto`.
- Prefer real things to mocks: `unittest.mock` is not used.
- Every model gets a `Test<Model>` class with the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys` and `test_round_trip`.

## READMEs

Every `README.md` of a folder is as professional as the root one, for every service, library, front end, package,
infra module, pack, `plugins/`, `sdk/` and container folder. A new package gets its README in its creating ticket, and
a ticket that changes a folder's code updates its README and graph (TKT-29). The `readme` skill
(`.claude/skills/readme/`) gives the shape. The graph is `.graphify/graph.svg`, drawn by
`python3 .claude/scripts/docs/readmes.py graph --folder <folder>`; an empty one is `> No code graph: <why>`.
`readmes.py check` lists the gaps.

## Harness code

The harness's Python (`.claude/scripts/`, `.claude/hooks/`, `.claude/skills/*/scripts/`, `.github/scripts/`)
follows this file, with these differences (TKT-33):

- **Its classes live in packages**: `erp_harness` in `.claude/scripts/erp_harness/` and `erp_ci` in
  `.github/scripts/erp_ci/`, one sub-package per concern (`specs`, `tickets`, `plans`, `github`...), with its command
  classes in `commands/`, its data holders in `models/` and its exceptions in `models/exceptions/`.
- **No module docstring, and a Google docstring on every class, function and method**, in every harness file, backlog
  files included. Prose goes under `Notes:`: a command's usage under its `<Name>Command` class, or, in a backlog file,
  under its `main` docstring. A text a command prints stays in its argparse description or its `USAGE` constant.
- **A command file keeps its path**, since workflows, skills, hooks and agents call it. It holds no docstring, only
  `from __future__ import annotations`, `import sys` and `from pathlib import Path` under their comment (after its
  shebang, when executable), and this block, the only module-level code and the only import below the file's top:

  ```python
  if __name__ == "__main__":
      sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
      from erp_harness.specs.commands.spec_ids_command import SpecIdsCommand

      sys.exit(SpecIdsCommand().main(sys.argv[1:]))
  ```

- Every command subclasses `HarnessCommand` (`erp_harness/commands/harness_command.py`) and writes its work in
  `handle(argv)`. `main(argv)` sends logs to stderr at `ERP_HARNESS_LOG_LEVEL` (`WARNING` by default), so stdout,
  which tests, hooks and workflows parse, never changes. A refusal the command prints itself is logged at `INFO`.
  Commands print and read `sys.argv` only through `main`; other classes return values.
- **Standard library only**, and `yaml`: no Pydantic. Data holders are `@dataclass(frozen=True)` or `NamedTuple`.
- Tests import the classes and run a command file as a child process.
- **Unconverted files are listed in `[tool.ruff.lint.per-file-ignores]` of `pyproject.toml`, and nothing else.**
  Converting a file removes its line; a new harness file is never listed.

## Formatting and prose

- Ruff formats, with lines up to 120 characters and double quotes.
- Write in plain British English (`Initialise`, `normalised`). Identifiers use `catalog`. No em dashes.
