# T1.75: One layout for the `api` layer, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md)
- [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md#choice)
- [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md#consequences)
- [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)
- [the repository layout](../../technical/architecture/repository-layout.md)
- [📜 D580: One folder per entity](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)
- [📜 D584: No kind suffix in file names, in every layer](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)
- [🏗️ Rules a test enforces](../../technical/architecture/conventions.md)
<!-- /ticket:specs -->

## Summary

T1.75 applies D600: it moves the non-`v1` classes of `backend/devops/src/erp_devops/api/` into `ai/` (a2a, bases, mcp, tool), `error_handlers/`, `middlewares/` and `exception_handlers/`, and moves the classes of `erp_context/api/` and `erp_logging/middlewares/` the same way. Class names, signatures and the HTTP contract stay as they are.

The plan has 15 tasks in four waves.

- **Wave 1, six test-writer tasks:** each moves the tests of one package so they mirror the new tree, under the shorter names, with full docstrings:
  - the devops `ai/` tests
  - the devops middleware and exception-handler tests, with the test imports that follow
  - the `erp_context` tests
  - the `erp_logging` tests
  - the import lines of the platform tests
  - the new conventions test of the `api/` layer and its scanner fixtures, with the updated response-scanner test
- **Wave 2, three implementer tasks:** they move the source of devops, `erp_context` and `erp_logging`.
- **Wave 3:**
  - an implementer task changes the import lines of platform's `app.py`
  - an implementer task writes `ApiLayerScanner`, sets the response scanner's exempt folders to `ai` and `exception_handlers`, adds the new folders to `NO_ENTITY_FOLDERS` and removes the moved files from the docstring backlog
  - two doc-writer tasks update the READMEs and graphs of devops and of the shared libraries
- **Wave 4, doc-writer tasks:** one updates the platform README; another updates `AGENT.md` and the three architecture pages and adds the conventions row.

No Compose change is planned. Several files the ticket must change are held by T1.57, so T1.75 waits for T1.57 under the start rule.

## Assumptions

- T1.75 runs after T1.53 and T1.76 are merged, per the roadmap row and D600.
- The roadmap names no use case, business rule or entity, so the acceptance criteria cite D600 and D587.
- The epic row has no own anchor, so the epic link goes to the epics table (#epics).
- No non-functional budget is touched, as the roadmap row gives none.
- No screen is touched: the ticket moves back-end and shared-library files only.
- I did not run check_ticket.py; the workflow runs it. tests-evidences/ holds a .gitkeep.
- The relayed user request, 'Plan T1.75 in parallel too', was addressed to the coordinator. This plan is the planning of T1.75 and nothing else was done for that message (TKT-19).
- T1.57 holds several files the ticket must change: `backend/devops/src/erp_devops/api/app.py`, `backend/devops/tests/api/test_lifespan_run.py`, `backend/devops/README.md` and its `.graphify/`, `backend/platform/README.md` and its `.graphify/`, `AGENT.md`, the three pages of `docs/technical/architecture/` and `tests/conventions/helpers.py`. The ticket must change them: app.py's import lines, and the documents of criterion 7. Each is given to one task only, and the start rule (TKT-16) makes T1.75 wait for T1.57. T1.76 runs after T1.57 and T1.75 after T1.76 (D600, D602), so the wait costs nothing.
- The interface of T1.76 is not known yet. T1.75 changes no file of `service/` or `storage/`, only the `api/` layer outside `v1/` and import lines. If T1.76 changes an import line of the same `api/` files, the merge is limited to import lines.
- The tests mirror the new tree with the shorter names (D600 Consequences). A class with several test files gets a folder of its name, such as `tests/api/ai/a2a/agent/` and `tests/api/middlewares/context/`, and the `test_<old prefix>_` part of each test file name is dropped.
- The devops `RequestContextErrorHandler` has no test of its own today. The failure test stays with the middleware tests in `backend/devops/tests/api/middlewares/context/test_failure.py`, and no `tests/api/error_handlers/` folder is created in devops.
- Test folders of files that do not move stay where they are: devops `tests/api/lifespan/` and `tests/api/text_guard/`, platform `tests/api/request_context/`, and erp_context `tests/api/allow_action_policy/`. D600 rule 1 governs the source `api/` layers, and the new conventions test reads only `backend/*/src/*/api` and `backend/shared/*/src/*/api`.
- `erp_logging` has no `api/` layer. Its `middlewares/` and `error_handlers/` sit at the package root, as D600's second table gives, so the `api/` layer rule does not apply to it.
- The docstring backlog only ever loses lines, so the moved test files get full Google docstrings and their old lines are removed (K11). No new path is added to the backlog.
- The new folders (`api/ai`, `api/middlewares`, `api/error_handlers`, and erp_context's `api/middlewares` and `api/exception_handlers`, with their test mirrors where they exist) are added to `NO_ENTITY_FOLDERS`. D600 refines D580: these folders are named after a kind of class, not an entity.
- Criterion 4 is checked by the existing tests, which move with their classes and keep their assertions: devops `tests/api/test_openapi.py` against `tests/api/openapi-before.json`, platform's `openapi.json`, the A2A card test and the MCP tools-list test. No new snapshot is planned.
- `tests/conventions/` holds 5 of 5 Python files, so the new conventions test goes in the new sub-folder `tests/conventions/api_layer/`.
- No Compose change: the ticket changes no Dockerfile, chart, variable, user or secret. The images start the same `AppFactory.create` factories, whose modules do not move.
- `backend/models/importers.yaml` and the container READMEs `backend/README.md` and `backend/shared/README.md` belong to no task: `ticket_tree.py integrate` redraws them (TKT-16, TKT-29).
- The old fixture paths in `tests/conventions/file_names/test_layer_name_scanner.py` (`backend/sales/...`) are synthetic trees for the D584 scanner, not real files, so they stay as they are.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06) | 6 of 6 |
| 2 | [K07](#k07), [K08](#k08), [K09](#k09) | 3 of 3 |
| 3 | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) | 4 of 4 |
| 4 | [K14](#k14), [K15](#k15) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Move the devops ai/ tests to tests/api/ai/ | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K02](#k02) Move the devops middleware and exception-handler tests and update the test imports | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K03](#k03) Move the erp_context api tests to middlewares/ and exception_handlers/ | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K04](#k04) Move the erp_logging request-context tests | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K05](#k05) Update the import lines of the platform tests | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K06](#k06) Write the conventions tests of the api/ layer and update the response-scanner test | 🧪 test-writer | none | [K11](#k11) |
| 2 | [K07](#k07) Move the devops api/ classes to ai/, middlewares/, error_handlers/ and exception_handlers/ | 🐍 implementer | [K01](#k01), [K02](#k02) | [K11](#k11), [K12](#k12) |
| 2 | [K08](#k08) Move the erp_context api/ classes to middlewares/ and exception_handlers/ | 🐍 implementer | [K03](#k03) | [K10](#k10), [K11](#k11), [K13](#k13) |
| 2 | [K09](#k09) Move the erp_logging request-context classes to middlewares/context.py and error_handlers/context.py | 🐍 implementer | [K04](#k04) | [K10](#k10), [K11](#k11), [K13](#k13) |
| 3 | [K10](#k10) Update the import lines of platform's app.py | 🐍 implementer | [K05](#k05), [K08](#k08), [K09](#k09) | [K14](#k14) |
| 3 | [K11](#k11) Write the api/ layer scanner, exempt ai/ in the response scanner, list the new folders and shrink the docstring backlog | 🐍 implementer | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09) | [K15](#k15) |
| 3 | [K12](#k12) Update the devops README and redraw its graph | 📝 doc-writer | [K07](#k07) | none |
| 3 | [K13](#k13) Update the READMEs of erp_context, erp_logging and erp_entities and redraw their graphs | 📝 doc-writer | [K08](#k08), [K09](#k09) | none |
| 4 | [K14](#k14) Update the platform README and redraw its graph | 📝 doc-writer | [K10](#k10) | none |
| 4 | [K15](#k15) Update AGENT.md and the architecture pages for D600 | 📝 doc-writer | [K11](#k11) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Move the devops ai/ tests to tests/api/ai/"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Move the devops middleware and exception-handler tests and update the test imports"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Move the erp_context api tests to middlewares/ and exception_handlers/"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Move the erp_logging request-context tests"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Update the import lines of the platform tests"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Write the conventions tests of the api/ layer and update the response-scanner test"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K07["K07 · 🐍 implementer<br/>Move the devops api/ classes to ai/, middlewares/, error_handlers/ and exception_handlers/"]:::implementer
    K08["K08 · 🐍 implementer<br/>Move the erp_context api/ classes to middlewares/ and exception_handlers/"]:::implementer
    K09["K09 · 🐍 implementer<br/>Move the erp_logging request-context classes to middlewares/context.py and error_handlers/context.py"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K10["K10 · 🐍 implementer<br/>Update the import lines of platform's app.py"]:::implementer
    K11["K11 · 🐍 implementer<br/>Write the api/ layer scanner, exempt ai/ in the response scanner, list the new folders and shrink the docstring backlog"]:::implementer
    K12["K12 · 📝 doc-writer<br/>Update the devops README and redraw its graph"]:::doc_writer
    K13["K13 · 📝 doc-writer<br/>Update the READMEs of erp_context, erp_logging and erp_entities and redraw their graphs"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K14["K14 · 📝 doc-writer<br/>Update the platform README and redraw its graph"]:::doc_writer
    K15["K15 · 📝 doc-writer<br/>Update AGENT.md and the architecture pages for D600"]:::doc_writer
  end
  K01 --> K07
  K02 --> K07
  K03 --> K08
  K04 --> K09
  K05 --> K10
  K08 --> K10
  K09 --> K10
  K06 --> K11
  K07 --> K11
  K08 --> K11
  K09 --> K11
  K07 --> K12
  K08 --> K13
  K09 --> K13
  K10 --> K14
  K11 --> K15
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Move the devops ai/ tests to tests/api/ai/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/a2a_agent/**`
- `backend/devops/tests/api/mounted_app/**`
- `backend/devops/tests/api/mcp_server/**`
- `backend/devops/tests/api/assistant_mcp_server/**`
- `backend/devops/tests/api/copy_mcp_server/**`
- `backend/devops/tests/api/tool_runner/**`
- `backend/devops/tests/api/ai/**`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/ai` fails only on imports of the pinned `erp_devops.api.ai.*` modules, and none of `backend/devops/tests/api/a2a_agent`, `mounted_app`, `mcp_server`, `assistant_mcp_server`, `copy_mcp_server` or `tool_runner` exists any more.

**Brief:**

Apply D600 to the devops tests of the AI classes. The tests mirror the new tree, with the same shorter names. Read [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) first: its first table gives each class's new module, and its Consequences say that the tests mirror the new tree. Also read [D580](docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), acceptance criteria 1, 3, 4 and 7.

Move each test file (delete the old file, write the new one) and keep every test and its assertions. Change only the import lines (`erp_devops.api.*` to the pinned modules, and `tests.api.<old>.*` to `tests.api.ai.*`) and the docstrings:
- `backend/devops/tests/api/a2a_agent/` goes to `backend/devops/tests/api/ai/a2a/agent/`: `conftest.py`, `helpers.py`, and `test_a2a_agent_card.py`, `test_a2a_agent_rights.py`, `test_a2a_agent_wiring.py`, `test_a2a_agent_messages.py` renamed `test_card.py`, `test_rights.py`, `test_wiring.py`, `test_messages.py`.
- `backend/devops/tests/api/mounted_app/` goes to `backend/devops/tests/api/ai/bases/`: `test_mounted_app.py` and `mounted_app_minimal.py`.
- `backend/devops/tests/api/mcp_server/` goes to `backend/devops/tests/api/ai/mcp/server/`: `test_server.py`, `server_echo.py`, `server_no_tool.py`.
- `backend/devops/tests/api/assistant_mcp_server/` goes to `backend/devops/tests/api/ai/mcp/assistant/`: `conftest.py`, `helpers.py`, `test_tools_list.py`, `test_wiring.py`, `test_confirmation.py`, `test_tool_calls.py`.
- `backend/devops/tests/api/copy_mcp_server/` goes to `backend/devops/tests/api/ai/mcp/copy/`: `conftest.py`, `helpers.py`, `test_copy.py`, `test_logs.py`.
- `backend/devops/tests/api/tool_runner/` goes to `backend/devops/tests/api/ai/tool/runner/`: `conftest.py`, `helpers.py`, `test_catalog.py`, `test_rights.py`, `test_schema.py`, `test_requests.py`.

The class names of the tests and of the helper classes do not change. Remove the old folders entirely, with their `__pycache__`. Do not add `__init__.py` files.

**Docstrings:** the moved files are new paths. The docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines, and task K11 removes the old paths from it. So give every class, test, fixture and helper of every file you write a Google docstring (`AGENT.md`, Tests and Docstrings). A test's docstring starts with `Check that`.

Acceptance criterion 4: the A2A card test and the MCP tools-list test keep their assertions word for word, since the card and the tools must not change. Do not touch `backend/devops/tests/api/openapi-before.json` or any other file outside this task's files.

The pinned `erp_devops.api.ai.*` modules do not exist yet, because task K07 writes them. An import error on them is the only collection error expected.

Interface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.
- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse
- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]
- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]
- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome
- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str
- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse
- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)
- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)
- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)
- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.

### <a id="k02"></a>K02: Move the devops middleware and exception-handler tests and update the test imports

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/request_context/**`
- `backend/devops/tests/api/middlewares/**`
- `backend/devops/tests/api/exception_handlers/test_operation_problem.py`
- `backend/devops/tests/api/exception_handlers/test_operation.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/test_lifespan_run.py`
- `backend/devops/tests/api/v1/copy/conftest.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/conftest.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/middlewares backend/devops/tests/api/exception_handlers backend/devops/tests/api/test_dependencies.py backend/devops/tests/api/test_lifespan_run.py backend/devops/tests/api/v1/copy backend/devops/tests/api/v1/github/vulnerability_case` fails only on imports of the pinned moved `erp_devops.api.*` modules, and `backend/devops/tests/api/request_context` no longer exists.

**Brief:**

Apply D600 to the devops tests of the middlewares and the exception handlers. Read [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md): its first table gives each class's new module, and its Consequences say that the tests mirror the new tree. Also read [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), acceptance criteria 1 to 4.

Move, keeping every test and its assertions, and changing only import lines and docstrings:
- `backend/devops/tests/api/request_context/` goes to `backend/devops/tests/api/middlewares/context/`: `conftest.py`, `helpers.py`, and `test_request_context.py`, `test_request_context_trace.py`, `test_request_context_failure.py` renamed `test_context.py`, `test_trace.py`, `test_failure.py`. The failure test checks the answer behind the middleware, so it stays beside its helpers and its `written` fixture. Do not create a `tests/api/error_handlers/` folder. `tests.api.request_context.helpers` becomes `tests.api.middlewares.context.helpers`.
- `backend/devops/tests/api/exception_handlers/test_operation_problem.py` becomes `backend/devops/tests/api/exception_handlers/test_operation.py`, importing `erp_devops.api.exception_handlers.operation` and `erp_devops.api.exception_handlers.read`.

Change only the import lines of these files, which name moved modules:
- `backend/devops/tests/api/test_dependencies.py`: `RequestContextMiddleware`
- `backend/devops/tests/api/test_lifespan_run.py`: `CopyMcpServer`
- `backend/devops/tests/api/v1/copy/conftest.py` and `backend/devops/tests/api/v1/github/vulnerability_case/conftest.py`: `RunProblemHandler`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py`: `RoleGuard`

Remove `backend/devops/tests/api/request_context/` entirely. Do not add `__init__.py` files.

**Docstrings:** the files you move are new paths. The docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines, and task K11 removes the old paths. So give every class, test, fixture and helper of each moved file a Google docstring. A test's docstring starts with `Check that`. The files whose imports alone change keep their docstrings as they are.

The pinned modules do not exist yet, because task K07 writes them. An import error on them is the only collection error expected.

Interface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.
- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse
- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]
- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]
- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome
- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str
- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse
- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)
- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)
- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)
- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.

### <a id="k03"></a>K03: Move the erp_context api tests to middlewares/ and exception_handlers/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/tests/api/company_context/**`
- `backend/shared/context/tests/api/right/**`
- `backend/shared/context/tests/api/refusal/**`
- `backend/shared/context/tests/api/problem/**`
- `backend/shared/context/tests/api/operation_not_supported/**`
- `backend/shared/context/tests/api/middlewares/**`
- `backend/shared/context/tests/api/exception_handlers/**`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/context/tests/api` fails only on imports of the pinned `erp_context.api.middlewares.*` and `erp_context.api.exception_handlers.*` modules, and none of `company_context`, `right`, `refusal`, `problem` or `operation_not_supported` remains under `backend/shared/context/tests/api`.

**Brief:**

Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to the tests of `backend/shared/context`. The tests mirror the new tree, with the same shorter names (D600 Consequences, [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3).

Move, keeping every test and its assertions, and changing only import lines and docstrings:
- `tests/api/company_context/` (`conftest.py`, `helpers.py`, `test_company_context.py`) goes to `tests/api/middlewares/company/` (`conftest.py`, `helpers.py`, `test_company.py`).
- `tests/api/right/` (`conftest.py`, `helpers.py`, `test_rights_guard.py`, `test_right_decision_parity.py`) goes to `tests/api/middlewares/rights/` (`conftest.py`, `helpers.py`, `test_rights.py`, `test_decision_parity.py`).
- `tests/api/refusal/test_refusal.py` goes to `tests/api/exception_handlers/test_refusal.py`.
- `tests/api/problem/test_problem.py` goes to `tests/api/exception_handlers/test_problem.py`.
- `tests/api/problem/test_problem_builder.py` goes to `tests/api/exception_handlers/test_builder.py`.
- `tests/api/operation_not_supported/test_operation_not_supported.py` goes to `tests/api/exception_handlers/test_operation.py`.

All the paths are under `backend/shared/context/`. Update `tests.api.<old>.*` imports to the new test paths. `tests/api/allow_action_policy/` and every `tests/service/` and `tests/storage/` folder stay where they are. Remove the old folders entirely and add no `__init__.py`.

**Docstrings:** the moved files are new paths, and the docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines (task K11 removes the old ones). Give every class, test, fixture and helper of each file you write a Google docstring. A test's docstring starts with `Check that`.

The pinned modules do not exist yet, because task K08 writes them. An import error on them is the only collection error expected.

Interface (the tests and the code meet on it): Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.
- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None
- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse
- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse
- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem
- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.

### <a id="k04"></a>K04: Move the erp_logging request-context tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/tests/middlewares/test_request_context.py`
- `backend/shared/logging/tests/middlewares/test_request_context_error.py`
- `backend/shared/logging/tests/middlewares/test_request_context_route.py`
- `backend/shared/logging/tests/middlewares/test_context.py`
- `backend/shared/logging/tests/middlewares/test_route.py`
- `backend/shared/logging/tests/middlewares/helpers.py`
- `backend/shared/logging/tests/middlewares/conftest.py`
- `backend/shared/logging/tests/error_handlers/test_context.py`
- `backend/shared/logging/tests/error_handlers/conftest.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/logging/tests/middlewares backend/shared/logging/tests/error_handlers` fails only on imports of the pinned `erp_logging.middlewares.context` and `erp_logging.error_handlers.context` modules, and none of the three `test_request_context*.py` files exists any more.

**Brief:**

Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to the tests of `backend/shared/logging`. The tests mirror the new tree, with the shorter names (D600 Consequences, [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3).

Move, keeping every test and its assertions, and changing only import lines and docstrings:
- `backend/shared/logging/tests/middlewares/test_request_context.py` goes to `backend/shared/logging/tests/middlewares/test_context.py`.
- `backend/shared/logging/tests/middlewares/test_request_context_route.py` goes to `backend/shared/logging/tests/middlewares/test_route.py`.
- `backend/shared/logging/tests/middlewares/test_request_context_error.py` goes to `backend/shared/logging/tests/error_handlers/test_context.py`. If it needs fixtures of `tests/middlewares/conftest.py`, write them in `backend/shared/logging/tests/error_handlers/conftest.py`, and import the shared helpers by full path (`tests.middlewares.helpers`).
- Update the import lines of `tests/middlewares/helpers.py` and `tests/middlewares/conftest.py` if they name a moved module.

Add no `__init__.py`.

**Docstrings:** the moved test files are new paths, and the docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines (task K11 removes the old ones). Give every class, test and fixture of each file you write a Google docstring. A test's docstring starts with `Check that`.

The pinned modules do not exist yet, because task K09 writes them. An import error on them is the only collection error expected.

Interface (the tests and the code meet on it): Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.
- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.

### <a id="k05"></a>K05: Update the import lines of the platform tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/api/test_app.py`
- `backend/platform/tests/api/request_context/test_request_context.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/api/test_app.py backend/platform/tests/api/request_context` fails only on imports of the pinned `erp_context.api.*` and `erp_logging.*` modules, and `git diff` of the two files shows import lines only.

**Brief:**

`backend/platform` follows [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) already: only the import lines that name the moved modules of `erp_context` and `erp_logging` change (D600, "The `api/` layer of `platform` already follows the rules"; ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 2 and 4).

Change only the import lines:
- In `backend/platform/tests/api/test_app.py`, `erp_context.api.operation_not_supported.operation_not_supported` becomes `erp_context.api.exception_handlers.operation`, and any other moved module becomes its new path.
- In `backend/platform/tests/api/request_context/test_request_context.py`, `erp_logging.middlewares.request_context` becomes `erp_logging.middlewares.context`.

Change no test, no assertion and no other line. The folder `backend/platform/tests/api/request_context/` stays where it is, because platform has no source file it mirrors and D600 moves none.

The pinned modules are written by tasks K08 and K09. An import error on them is the only collection error expected.

Interface (the tests and the code meet on it): Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.
- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem
- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse
- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.

### <a id="k06"></a>K06: Write the conventions tests of the api/ layer and update the response-scanner test

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `tests/conventions/api_layer/test_api_layer_scanner.py`
- `tests/conventions/api_layer/test_api_layers.py`
- `tests/conventions/responses/test_response_scanner.py`

**Done when:** `uv run pytest --collect-only -q tests/conventions/api_layer tests/conventions/responses` fails only on the import of the pinned `tests.conventions.api_layer.api_layer_scanner`.

**Brief:**

Write the tests of the conventions rule of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) (Choice, rule 1, and Consequences): a test fails on any other file or folder directly in an `api/` layer, or directly in its `ai/` folder. Also update the response scanner of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) to leave out `ai/` and `exception_handlers/`. These are the ticket's acceptance criteria 5 and 6 ([T1.75](docs/tickets/T1.75/TICKET.md)), and [the conventions page](docs/technical/architecture/conventions.md) lists the rules a test enforces. `tests/conventions/` is at the 5-file limit, so the new tests go in the new sub-folder `tests/conventions/api_layer/`.

1. `tests/conventions/api_layer/test_api_layer_scanner.py`, class `TestApiLayerScanner`: fixture trees built with `write_tree(tmp_path, files)` of `tests.conventions.helpers`, one behaviour per test, `pytest.mark.parametrize` for the cases of one behaviour.
   - A tree that keeps D600 (`backend/devops/src/erp_devops/api/` with `__init__.py`, `app.py`, `dependencies.py`, `lifespan.py`, `v1/x.py`, `exception_handlers/x.py`, `error_handlers/x.py`, `middlewares/x.py`, `ai/__init__.py`, `ai/a2a/x.py`, `ai/mcp/x.py`, `ai/tool/x.py`, `ai/bases/x.py`) gives `[]`.
   - Another file directly in `api/` (`role_guard.py`) is reported as `backend/devops/src/erp_devops/api/role_guard.py: not allowed in api/`.
   - Another folder directly in `api/` (`request_context/`) is reported as `backend/devops/src/erp_devops/api/request_context: not allowed in api/`.
   - Another file or folder directly in `ai/` (`ai/agents/`, `ai/runner.py`) is reported as `<path>: not allowed in ai/`.
   - A file named like an allowed folder, or a folder named like an allowed file, is reported.
   - `__pycache__` and names starting with `.` are left out.
   - A shared library's layer (`backend/shared/context/src/erp_context/api/`) is read too, and `api_layers()` lists it.
   - The texts are sorted.
2. `tests/conventions/api_layer/test_api_layers.py`, class `TestApiLayers`, runs on the repository root:
   - `ApiLayerScanner(root).stray_entries() == []`
   - `api_layers()` includes the `api/` folders of `backend/devops`, `backend/platform` and `backend/shared/context`
3. `tests/conventions/responses/test_response_scanner.py`: the exempt test that writes `a2a_agent/card.py` now writes `ai/a2a/card.py`. Add a parametrized case that an endpoint returning a dictionary under `ai/mcp/` and under `ai/tool/` is exempt. Add a test that `ResponseScanner.EXEMPT_FOLDERS == frozenset({"ai", "exception_handlers"})`, and one that a file under the old `a2a_agent/` folder is no longer exempt. Keep every other test.

Follow `AGENT.md` Tests: one class per file, test names as sentences, a docstring starting with `Check that` on every test, no `__init__.py` and no `unittest.mock`.

The scanner `tests/conventions/api_layer/api_layer_scanner.py` is written by task K11. An import error on it is the only collection error expected.

Interface (the tests and the code meet on it): tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.
- API_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "app.py", "dependencies.py", "lifespan.py"})
- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"v1", "exception_handlers", "error_handlers", "middlewares", "ai"})
- AI_FOLDER: ClassVar[str] = "ai"
- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py"})
- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"a2a", "mcp", "tool", "bases"})
- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/*/src/*/api", "backend/shared/*/src/*/api")
- IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"}); every entry whose name starts with "." is left out too
- root: Path
- def __init__(self, root: Path) -> None
- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted
- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: "&lt;posix path relative to root>: not allowed in api/". For each entry directly in &lt;api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: "&lt;posix path relative to root>: not allowed in ai/". It raises nothing.
tests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"ai", "exception_handlers"}); nothing else in ResponseScanner changes.
tests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, "backend/devops/src/erp_devops/api/ai", "backend/devops/tests/api/ai", "backend/devops/src/erp_devops/api/middlewares", "backend/devops/tests/api/middlewares", "backend/devops/src/erp_devops/api/error_handlers", "backend/shared/context/src/erp_context/api/middlewares", "backend/shared/context/tests/api/middlewares", "backend/shared/context/src/erp_context/api/exception_handlers" and "backend/shared/context/tests/api/exception_handlers".

### <a id="k07"></a>K07: Move the devops api/ classes to ai/, middlewares/, error_handlers/ and exception_handlers/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02) | [K11](#k11), [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/a2a_agent/__init__.py`
- `backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py`
- `backend/devops/src/erp_devops/api/mounted_app/__init__.py`
- `backend/devops/src/erp_devops/api/mounted_app/mounted_app.py`
- `backend/devops/src/erp_devops/api/mcp_server/__init__.py`
- `backend/devops/src/erp_devops/api/mcp_server/mcp_server.py`
- `backend/devops/src/erp_devops/api/assistant_mcp_server/__init__.py`
- `backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py`
- `backend/devops/src/erp_devops/api/copy_mcp_server/__init__.py`
- `backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py`
- `backend/devops/src/erp_devops/api/tool_runner/__init__.py`
- `backend/devops/src/erp_devops/api/tool_runner/tool_runner.py`
- `backend/devops/src/erp_devops/api/request_context/__init__.py`
- `backend/devops/src/erp_devops/api/request_context/request_context.py`
- `backend/devops/src/erp_devops/api/request_context/request_context_error.py`
- `backend/devops/src/erp_devops/api/role_guard.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem.py`
- `backend/devops/src/erp_devops/api/exception_handlers/read_problem.py`
- `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation.py`
- `backend/devops/src/erp_devops/api/exception_handlers/read.py`
- `backend/devops/src/erp_devops/api/exception_handlers/run.py`
- `backend/devops/src/erp_devops/api/ai/__init__.py`
- `backend/devops/src/erp_devops/api/ai/a2a/__init__.py`
- `backend/devops/src/erp_devops/api/ai/a2a/agent.py`
- `backend/devops/src/erp_devops/api/ai/bases/__init__.py`
- `backend/devops/src/erp_devops/api/ai/bases/mounted_app.py`
- `backend/devops/src/erp_devops/api/ai/mcp/__init__.py`
- `backend/devops/src/erp_devops/api/ai/mcp/server.py`
- `backend/devops/src/erp_devops/api/ai/mcp/assistant.py`
- `backend/devops/src/erp_devops/api/ai/mcp/copy.py`
- `backend/devops/src/erp_devops/api/ai/tool/__init__.py`
- `backend/devops/src/erp_devops/api/ai/tool/runner.py`
- `backend/devops/src/erp_devops/api/error_handlers/__init__.py`
- `backend/devops/src/erp_devops/api/error_handlers/context.py`
- `backend/devops/src/erp_devops/api/middlewares/__init__.py`
- `backend/devops/src/erp_devops/api/middlewares/context.py`
- `backend/devops/src/erp_devops/api/middlewares/role.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/src/erp_devops/api/lifespan.py`
- `backend/devops/src/erp_devops/api/v1/agent/quality.py`
- `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`
- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`
- `backend/devops/src/erp_devops/api/v1/spend/budget.py`
- `backend/devops/src/erp_devops/api/v1/spend/cost.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes, `uv run mypy backend/devops/src` passes, `uv run ruff check backend/devops` passes, `git diff` of `app.py`, `lifespan.py` and the six `v1/` modules shows import lines only, and none of the old modules exists.

**Brief:**

Apply the first table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/devops/src/erp_devops/api/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 to 4; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and [the repository layout](docs/technical/architecture/repository-layout.md).

Move each class to the module the interface pins. Copy each file's content unchanged but for its import lines: class names, bases, ClassVars, docstrings, logs and bodies stay as they are. Then delete the old file and its now-empty folder with its `__init__.py`. The moves:
- `a2a_agent/a2a_agent.py` to `ai/a2a/agent.py`
- `mounted_app/mounted_app.py` to `ai/bases/mounted_app.py`
- `mcp_server/mcp_server.py` to `ai/mcp/server.py`
- `assistant_mcp_server/assistant_mcp_server.py` to `ai/mcp/assistant.py`
- `copy_mcp_server/copy_mcp_server.py` to `ai/mcp/copy.py`
- `tool_runner/tool_runner.py` to `ai/tool/runner.py`
- `request_context/request_context_error.py` to `error_handlers/context.py`
- `request_context/request_context.py` to `middlewares/context.py`
- `role_guard.py` to `middlewares/role.py`
- `exception_handlers/operation_problem.py` to `exception_handlers/operation.py`
- `exception_handlers/read_problem.py` to `exception_handlers/read.py`
- `exception_handlers/run_problem.py` to `exception_handlers/run.py`

`exception_handlers/problem.py` does not move. Each new package gets an `__init__.py` holding only `from __future__ import annotations`, as the existing ones do.

Rule 3 of D600: in `app.py`, `lifespan.py` and the six `v1/` modules that import `RoleGuard` (`v1/agent/quality.py`, `v1/github/vulnerability_case.py`, `v1/request/status.py`, `v1/request/vote.py`, `v1/spend/budget.py`, `v1/spend/cost.py`), change only the import lines that name a moved module. Keep the import groups and their comments (`AGENT.md`, Imports), and run `uv run ruff check --fix` then `uv run ruff format` on the files you edited only. Leave no module and no re-export at an old path.

The HTTP contract must not change: paths, methods, roles, status codes, bodies, tags, the OpenAPI document (`backend/devops/tests/api/test_openapi.py` against `tests/api/openapi-before.json`), the A2A card and the MCP tools.

`app.py` is held by T1.57, which the start rule makes T1.75 wait for. Change nothing in it but import lines. Do not touch any test: tasks K01 and K02 wrote them.

Interface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.
- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse
- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]
- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]
- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult
- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome
- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str
- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse
- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)
- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)
- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)
- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.

### <a id="k08"></a>K08: Move the erp_context api/ classes to middlewares/ and exception_handlers/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K10](#k10), [K11](#k11), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/src/erp_context/api/company_context/__init__.py`
- `backend/shared/context/src/erp_context/api/company_context/company_context.py`
- `backend/shared/context/src/erp_context/api/rights/__init__.py`
- `backend/shared/context/src/erp_context/api/rights/rights_guard.py`
- `backend/shared/context/src/erp_context/api/operation_not_supported/__init__.py`
- `backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py`
- `backend/shared/context/src/erp_context/api/refusal/__init__.py`
- `backend/shared/context/src/erp_context/api/refusal/refusal.py`
- `backend/shared/context/src/erp_context/api/problem/__init__.py`
- `backend/shared/context/src/erp_context/api/problem/problem.py`
- `backend/shared/context/src/erp_context/api/problem/problem_builder.py`
- `backend/shared/context/src/erp_context/api/middlewares/__init__.py`
- `backend/shared/context/src/erp_context/api/middlewares/company.py`
- `backend/shared/context/src/erp_context/api/middlewares/rights.py`
- `backend/shared/context/src/erp_context/api/exception_handlers/__init__.py`
- `backend/shared/context/src/erp_context/api/exception_handlers/operation.py`
- `backend/shared/context/src/erp_context/api/exception_handlers/refusal.py`
- `backend/shared/context/src/erp_context/api/exception_handlers/problem.py`
- `backend/shared/context/src/erp_context/api/exception_handlers/builder.py`

**Done when:** `uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, `uv run mypy backend/shared/context/src` passes, `uv run ruff check backend/shared/context` passes, and `backend/shared/context/src/erp_context/api/` holds only `__init__.py`, `middlewares/` and `exception_handlers/`.

**Brief:**

Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/shared/context/src/erp_context/api/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).

Move each class to the module the interface pins. Copy each file's content unchanged but for its import lines (the moved modules import one another: `ProblemResponse` and `ProblemBuilder`). Then delete the old file and its now-empty folder with its `__init__.py`. The moves:
- `company_context/company_context.py` to `middlewares/company.py`
- `rights/rights_guard.py` to `middlewares/rights.py`
- `operation_not_supported/operation_not_supported.py` to `exception_handlers/operation.py`
- `refusal/refusal.py` to `exception_handlers/refusal.py`
- `problem/problem.py` to `exception_handlers/problem.py`
- `problem/problem_builder.py` to `exception_handlers/builder.py`

The new `__init__.py` files hold only `from __future__ import annotations`. `erp_context/api/` then holds only `__init__.py`, `middlewares/` and `exception_handlers/`. Keep the import groups and their comments (`AGENT.md`, Imports), and format only the files you edited.

`backend/platform` imports three of these modules. Task K10 changes its import lines, so do not touch `backend/platform`. Do not touch any test: task K03 wrote them.

Interface (the tests and the code meet on it): Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.
- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None
- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse
- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse
- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem
- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.

### <a id="k09"></a>K09: Move the erp_logging request-context classes to middlewares/context.py and error_handlers/context.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K10](#k10), [K11](#k11), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/src/erp_logging/middlewares/request_context.py`
- `backend/shared/logging/src/erp_logging/middlewares/request_context_error.py`
- `backend/shared/logging/src/erp_logging/middlewares/context.py`
- `backend/shared/logging/src/erp_logging/error_handlers/__init__.py`
- `backend/shared/logging/src/erp_logging/error_handlers/context.py`

**Done when:** `uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes, `uv run mypy backend/shared/logging/src` passes, `uv run ruff check backend/shared/logging` passes, and neither `middlewares/request_context.py` nor `middlewares/request_context_error.py` exists any more.

**Brief:**

Apply the last two rows of the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/shared/logging/src/erp_logging/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).

Move:
- `middlewares/request_context.py` to `middlewares/context.py`
- `middlewares/request_context_error.py` to `error_handlers/context.py`, in the new package `erp_logging/error_handlers/`, whose `__init__.py` holds only `from __future__ import annotations` (the existing `middlewares/__init__.py` is empty)

Copy each file's content unchanged but for its import lines: `RequestContextErrorHandler` imports `erp_logging.middlewares.context`. Delete the old files. Keep the import groups and their comments, and format only the files you edited.

`backend/platform` imports both modules. Task K10 changes its import lines, so do not touch `backend/platform`. Do not touch any test: task K04 wrote them.

Interface (the tests and the code meet on it): Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.
- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.

### <a id="k10"></a>K10: Update the import lines of platform's app.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K08](#k08), [K09](#k09) | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/api/app.py`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` passes, `uv run mypy backend/platform/src` passes, `git diff backend/platform/src/erp_platform/api/app.py` shows import lines only, and `backend/platform/openapi.json` is unchanged.

**Brief:**

`backend/platform` already follows [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md): "Only the imports of its `app.py` change" (D600, Choice; ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 2 and 4).

In `backend/platform/src/erp_platform/api/app.py`, change only the import lines that name a module of `erp_context` or `erp_logging` that tasks K08 and K09 moved:
- `erp_context.api.company_context.company_context` becomes `erp_context.api.middlewares.company`.
- `erp_context.api.operation_not_supported.operation_not_supported` becomes `erp_context.api.exception_handlers.operation`.
- `erp_context.api.problem.problem_builder` becomes `erp_context.api.exception_handlers.builder`.
- `erp_logging.middlewares.request_context` becomes `erp_logging.middlewares.context`.
- `erp_logging.middlewares.request_context_error` becomes `erp_logging.error_handlers.context`.

Keep the import groups and their comments, and format only this file. The OpenAPI document `backend/platform/openapi.json` must stay identical. Do not touch the tests: task K05 updated them.

Interface (the tests and the code meet on it): Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.
- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem
- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse
- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response
- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.

### <a id="k11"></a>K11: Write the api/ layer scanner, exempt ai/ in the response scanner, list the new folders and shrink the docstring backlog

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/conventions/api_layer/api_layer_scanner.py`
- `tests/conventions/responses/response_scanner.py`
- `tests/conventions/helpers.py`
- `tests/conventions/docstrings/backlog/backlog.txt`

**Done when:** `uv run pytest tests/conventions -n 2` passes, including `tests/conventions/api_layer`, `tests/conventions/responses`, `tests/conventions/entity_folders` and `tests/conventions/docstrings`, and `uv run ruff check tests/conventions` passes.

**Brief:**

Implement the conventions rule of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) (rule 1 and Consequences) and the response-scanner change of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). These are the ticket's acceptance criteria 5 and 6 ([T1.75](docs/tickets/T1.75/TICKET.md)); [D580](docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) says how the folders of no entity are listed. Task K06 wrote the tests in `tests/conventions/api_layer/` and `tests/conventions/responses/test_response_scanner.py`.

1. Write `tests/conventions/api_layer/api_layer_scanner.py` with the class `ApiLayerScanner` exactly as the interface pins it. Model it on `tests/conventions/api_mirror/api_mirror_scanner.py`: ClassVars above `__init__`, Google docstrings with `Attributes:`, private helpers first under the "Internal Helpers Methods" banner, then the public methods. It raises nothing and returns sorted texts.
2. In `tests/conventions/responses/response_scanner.py`, set `EXEMPT_FOLDERS` to `frozenset({"ai", "exception_handlers"})`. Nothing else changes.
3. In `tests/conventions/helpers.py`, add to `NO_ENTITY_FOLDERS` the nine paths the interface lists, each with a one-sentence reason in the style of the existing `exception_handlers` entries (for example `The middlewares run for every entity.`). Every listed path must name a folder that exists, since the entity-folder scanner fails on one that does not. This file is held by T1.57, which merges before T1.75 starts. Change nothing else in it.
4. In `tests/conventions/docstrings/backlog/backlog.txt`, remove each line whose file no longer exists after tasks K01 to K04: the old test paths under `backend/devops/tests/api/a2a_agent`, `mounted_app`, `mcp_server`, `assistant_mcp_server`, `tool_runner`, `request_context` and `exception_handlers/test_operation_problem.py`; under `backend/shared/context/tests/api/company_context`, `operation_not_supported`, `problem`, `refusal` and `right`; and the three `backend/shared/logging/tests/middlewares/test_request_context*.py`. The file's header says a line is only ever removed, so add none. If a moved file still fails the docstring test, report it in `blocked_by` for its test-writer task rather than listing it again.

Interface (the tests and the code meet on it): tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.
- API_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "app.py", "dependencies.py", "lifespan.py"})
- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"v1", "exception_handlers", "error_handlers", "middlewares", "ai"})
- AI_FOLDER: ClassVar[str] = "ai"
- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py"})
- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"a2a", "mcp", "tool", "bases"})
- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/*/src/*/api", "backend/shared/*/src/*/api")
- IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"}); every entry whose name starts with "." is left out too
- root: Path
- def __init__(self, root: Path) -> None
- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted
- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: "&lt;posix path relative to root>: not allowed in api/". For each entry directly in &lt;api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: "&lt;posix path relative to root>: not allowed in ai/". It raises nothing.
tests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"ai", "exception_handlers"}); nothing else in ResponseScanner changes.
tests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, "backend/devops/src/erp_devops/api/ai", "backend/devops/tests/api/ai", "backend/devops/src/erp_devops/api/middlewares", "backend/devops/tests/api/middlewares", "backend/devops/src/erp_devops/api/error_handlers", "backend/shared/context/src/erp_context/api/middlewares", "backend/shared/context/tests/api/middlewares", "backend/shared/context/src/erp_context/api/exception_handlers" and "backend/shared/context/tests/api/exception_handlers".

### <a id="k12"></a>K12: Update the devops README and redraw its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K07](#k07) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing, and `grep -nE "a2a_agent/|mounted_app/|mcp_server/|tool_runner/|request_context/request_context|role_guard\.py|(operation|read|run)_problem\.py" backend/devops/README.md` prints nothing.

**Brief:**

Update `backend/devops/README.md` for the new `api/` layer of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md), as TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill (`.claude/skills/readme/`) require. This is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)); [the repository layout](docs/technical/architecture/repository-layout.md) gives the shape.

Replace every old path of the `api/` layer the README names with its new path, following D600's first table. For example, `api/a2a_agent/a2a_agent.py` becomes `api/ai/a2a/agent.py` and `api/role_guard.py` becomes `api/middlewares/role.py`. The class names stay. Where the README shows the layer's tree or its Mermaid diagram, show `app.py`, `dependencies.py`, `lifespan.py`, `v1/`, `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (`a2a/`, `mcp/`, `tool/`, `bases/`), and say in one sentence that D600 groups the layer by kind of class.

Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. These files are held by T1.57, which merges before T1.75 starts. Touch no other README: `backend/README.md` is a container README that `ticket_tree.py integrate` redraws.

### <a id="k13"></a>K13: Update the READMEs of erp_context, erp_logging and erp_entities and redraw their graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K08](#k08), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/**`
- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/**`
- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context`, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` print nothing, and `grep -nE "company_context/company_context|rights/rights_guard|operation_not_supported/operation_not_supported|refusal/refusal|problem/problem|middlewares/request_context" backend/shared/context/README.md backend/shared/logging/README.md backend/shared/entities/README.md` prints nothing.

**Brief:**

Update the READMEs of the shared libraries whose classes the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) moved, as TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill (`.claude/skills/readme/`) require. This is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)).
- `backend/shared/context/README.md`: replace each old path (`api/company_context/company_context.py`, `api/rights/rights_guard.py`, `api/operation_not_supported/operation_not_supported.py`, `api/refusal/refusal.py`, `api/problem/problem.py`, `api/problem/problem_builder.py`) with its new path under `api/middlewares/` or `api/exception_handlers/`, in prose, tables, links and the Mermaid diagram. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`.
- `backend/shared/logging/README.md`: `middlewares/request_context.py` becomes `middlewares/context.py`, and `middlewares/request_context_error.py` becomes `error_handlers/context.py`. Redraw with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.
- `backend/shared/entities/README.md`: its link to `../context/src/erp_context/api/operation_not_supported/operation_not_supported.py` becomes `../context/src/erp_context/api/exception_handlers/operation.py`. Its code is unchanged, so redraw its graph only if `readmes.py check` asks for it.

The class names stay. Touch no container README: `backend/README.md` and `backend/shared/README.md` are redrawn by `ticket_tree.py integrate`.

### <a id="k14"></a>K14: Update the platform README and redraw its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing, and `grep -nE "company_context/company_context|operation_not_supported/operation_not_supported|problem/problem_builder|middlewares/request_context" backend/platform/README.md` prints nothing.

**Brief:**

`backend/platform/README.md` names modules of `erp_context` and `erp_logging` that [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) moved (second table). Update every such path to its new one, in prose, tables, links and the Mermaid diagram:
- `erp_context/api/company_context/company_context.py` becomes `erp_context/api/middlewares/company.py`.
- `erp_context/api/operation_not_supported/operation_not_supported.py` becomes `erp_context/api/exception_handlers/operation.py`.
- `erp_context/api/problem/problem_builder.py` becomes `erp_context/api/exception_handlers/builder.py`.
- `erp_logging/middlewares/request_context.py` becomes `erp_logging/middlewares/context.py`.
- `erp_logging/middlewares/request_context_error.py` becomes `erp_logging/error_handlers/context.py`.

Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`. Follow TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill; this is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)). These files are held by T1.57, which merges before T1.75 starts. Touch no other file.

### <a id="k15"></a>K15: Update AGENT.md and the architecture pages for D600

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K11](#k11) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/operations/observability.md`

**Done when:** `grep -nE "a2a_agent/|mounted_app/|mcp_server/|tool_runner/|request_context/request_context|role_guard\.py|(operation|read|run)_problem\.py|company_context/company_context|rights/rights_guard|operation_not_supported/operation_not_supported|problem/problem_builder|middlewares/request_context" AGENT.md docs/technical/architecture/repository-layout.md docs/technical/architecture/service-and-repository-layers.md` prints nothing, and `docs/technical/architecture/conventions.md` names `tests/conventions/api_layer/` and D600.

**Brief:**

Write [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) into the documents that describe the `api/` layer (ticket [T1.75](docs/tickets/T1.75/TICKET.md), criterion 7). No document may name an old path as the present one. The specifications under `docs/specs/` are read-only.
- `AGENT.md`, Layout table, row `src/<service_pkg>/api/`: say that beside `app.py`, `dependencies.py`, `lifespan.py` and `v1/`, the layer holds only `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (`a2a/`, `mcp/`, `tool/`, `bases/`), grouped by kind of class, linking D600. In the File shape section on [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), `RunProblemHandler` is in `api/exception_handlers/run.py`, not `run_problem.py`. Change nothing else.
- `docs/technical/architecture/repository-layout.md`: the page already specifies the D600 layout ("specified, not built yet"). Mark it as built, and replace each old path it names (`a2a_agent/`, `mcp_server/`, `tool_runner/`, `mounted_app/`, `request_context/`, `role_guard.py`, `*_problem.py`, `erp_context/api/company_context/`, `rights/`, `problem/`, `refusal/`, `operation_not_supported/`, `erp_logging/middlewares/request_context*.py`) with its new path.
- `docs/technical/architecture/service-and-repository-layers.md`: replace each old path it names with its new path.
- `docs/technical/architecture/conventions.md`: add the rule that `tests/conventions/api_layer/` enforces. Every `api/` layer of `backend/*/src/*/` and `backend/shared/*/src/*/` holds only `app.py`, `dependencies.py`, `lifespan.py`, `v1/`, `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`, and `ai/` only `a2a/`, `mcp/`, `tool/` and `bases/` (D600). Also note that the response scanner of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) leaves out `ai/` and `exception_handlers/`.

All four files are held by T1.57, which merges before T1.75 starts. Write in plain British English with no em dashes, in the shape of each page.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Move the devops ai/ tests to tests/api/ai/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/a2a_agent/**",
      "backend/devops/tests/api/mounted_app/**",
      "backend/devops/tests/api/mcp_server/**",
      "backend/devops/tests/api/assistant_mcp_server/**",
      "backend/devops/tests/api/copy_mcp_server/**",
      "backend/devops/tests/api/tool_runner/**",
      "backend/devops/tests/api/ai/**"
    ],
    "brief": "Apply D600 to the devops tests of the AI classes. The tests mirror the new tree, with the same shorter names. Read [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) first: its first table gives each class's new module, and its Consequences say that the tests mirror the new tree. Also read [D580](docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), acceptance criteria 1, 3, 4 and 7.\n\nMove each test file (delete the old file, write the new one) and keep every test and its assertions. Change only the import lines (`erp_devops.api.*` to the pinned modules, and `tests.api.<old>.*` to `tests.api.ai.*`) and the docstrings:\n- `backend/devops/tests/api/a2a_agent/` goes to `backend/devops/tests/api/ai/a2a/agent/`: `conftest.py`, `helpers.py`, and `test_a2a_agent_card.py`, `test_a2a_agent_rights.py`, `test_a2a_agent_wiring.py`, `test_a2a_agent_messages.py` renamed `test_card.py`, `test_rights.py`, `test_wiring.py`, `test_messages.py`.\n- `backend/devops/tests/api/mounted_app/` goes to `backend/devops/tests/api/ai/bases/`: `test_mounted_app.py` and `mounted_app_minimal.py`.\n- `backend/devops/tests/api/mcp_server/` goes to `backend/devops/tests/api/ai/mcp/server/`: `test_server.py`, `server_echo.py`, `server_no_tool.py`.\n- `backend/devops/tests/api/assistant_mcp_server/` goes to `backend/devops/tests/api/ai/mcp/assistant/`: `conftest.py`, `helpers.py`, `test_tools_list.py`, `test_wiring.py`, `test_confirmation.py`, `test_tool_calls.py`.\n- `backend/devops/tests/api/copy_mcp_server/` goes to `backend/devops/tests/api/ai/mcp/copy/`: `conftest.py`, `helpers.py`, `test_copy.py`, `test_logs.py`.\n- `backend/devops/tests/api/tool_runner/` goes to `backend/devops/tests/api/ai/tool/runner/`: `conftest.py`, `helpers.py`, `test_catalog.py`, `test_rights.py`, `test_schema.py`, `test_requests.py`.\n\nThe class names of the tests and of the helper classes do not change. Remove the old folders entirely, with their `__pycache__`. Do not add `__init__.py` files.\n\n**Docstrings:** the moved files are new paths. The docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines, and task K11 removes the old paths from it. So give every class, test, fixture and helper of every file you write a Google docstring (`AGENT.md`, Tests and Docstrings). A test's docstring starts with `Check that`.\n\nAcceptance criterion 4: the A2A card test and the MCP tools-list test keep their assertions word for word, since the card and the tools must not change. Do not touch `backend/devops/tests/api/openapi-before.json` or any other file outside this task's files.\n\nThe pinned `erp_devops.api.ai.*` modules do not exist yet, because task K07 writes them. An import error on them is the only collection error expected.\n\nInterface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/ai` fails only on imports of the pinned `erp_devops.api.ai.*` modules, and none of `backend/devops/tests/api/a2a_agent`, `mounted_app`, `mcp_server`, `assistant_mcp_server`, `copy_mcp_server` or `tool_runner` exists any more.",
    "interface": "Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Move the devops middleware and exception-handler tests and update the test imports",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/request_context/**",
      "backend/devops/tests/api/middlewares/**",
      "backend/devops/tests/api/exception_handlers/test_operation_problem.py",
      "backend/devops/tests/api/exception_handlers/test_operation.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/test_lifespan_run.py",
      "backend/devops/tests/api/v1/copy/conftest.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/conftest.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py"
    ],
    "brief": "Apply D600 to the devops tests of the middlewares and the exception handlers. Read [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md): its first table gives each class's new module, and its Consequences say that the tests mirror the new tree. Also read [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), acceptance criteria 1 to 4.\n\nMove, keeping every test and its assertions, and changing only import lines and docstrings:\n- `backend/devops/tests/api/request_context/` goes to `backend/devops/tests/api/middlewares/context/`: `conftest.py`, `helpers.py`, and `test_request_context.py`, `test_request_context_trace.py`, `test_request_context_failure.py` renamed `test_context.py`, `test_trace.py`, `test_failure.py`. The failure test checks the answer behind the middleware, so it stays beside its helpers and its `written` fixture. Do not create a `tests/api/error_handlers/` folder. `tests.api.request_context.helpers` becomes `tests.api.middlewares.context.helpers`.\n- `backend/devops/tests/api/exception_handlers/test_operation_problem.py` becomes `backend/devops/tests/api/exception_handlers/test_operation.py`, importing `erp_devops.api.exception_handlers.operation` and `erp_devops.api.exception_handlers.read`.\n\nChange only the import lines of these files, which name moved modules:\n- `backend/devops/tests/api/test_dependencies.py`: `RequestContextMiddleware`\n- `backend/devops/tests/api/test_lifespan_run.py`: `CopyMcpServer`\n- `backend/devops/tests/api/v1/copy/conftest.py` and `backend/devops/tests/api/v1/github/vulnerability_case/conftest.py`: `RunProblemHandler`\n- `backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py`: `RoleGuard`\n\nRemove `backend/devops/tests/api/request_context/` entirely. Do not add `__init__.py` files.\n\n**Docstrings:** the files you move are new paths. The docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines, and task K11 removes the old paths. So give every class, test, fixture and helper of each moved file a Google docstring. A test's docstring starts with `Check that`. The files whose imports alone change keep their docstrings as they are.\n\nThe pinned modules do not exist yet, because task K07 writes them. An import error on them is the only collection error expected.\n\nInterface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/middlewares backend/devops/tests/api/exception_handlers backend/devops/tests/api/test_dependencies.py backend/devops/tests/api/test_lifespan_run.py backend/devops/tests/api/v1/copy backend/devops/tests/api/v1/github/vulnerability_case` fails only on imports of the pinned moved `erp_devops.api.*` modules, and `backend/devops/tests/api/request_context` no longer exists.",
    "interface": "Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Move the erp_context api tests to middlewares/ and exception_handlers/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/context/tests/api/company_context/**",
      "backend/shared/context/tests/api/right/**",
      "backend/shared/context/tests/api/refusal/**",
      "backend/shared/context/tests/api/problem/**",
      "backend/shared/context/tests/api/operation_not_supported/**",
      "backend/shared/context/tests/api/middlewares/**",
      "backend/shared/context/tests/api/exception_handlers/**"
    ],
    "brief": "Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to the tests of `backend/shared/context`. The tests mirror the new tree, with the same shorter names (D600 Consequences, [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3).\n\nMove, keeping every test and its assertions, and changing only import lines and docstrings:\n- `tests/api/company_context/` (`conftest.py`, `helpers.py`, `test_company_context.py`) goes to `tests/api/middlewares/company/` (`conftest.py`, `helpers.py`, `test_company.py`).\n- `tests/api/right/` (`conftest.py`, `helpers.py`, `test_rights_guard.py`, `test_right_decision_parity.py`) goes to `tests/api/middlewares/rights/` (`conftest.py`, `helpers.py`, `test_rights.py`, `test_decision_parity.py`).\n- `tests/api/refusal/test_refusal.py` goes to `tests/api/exception_handlers/test_refusal.py`.\n- `tests/api/problem/test_problem.py` goes to `tests/api/exception_handlers/test_problem.py`.\n- `tests/api/problem/test_problem_builder.py` goes to `tests/api/exception_handlers/test_builder.py`.\n- `tests/api/operation_not_supported/test_operation_not_supported.py` goes to `tests/api/exception_handlers/test_operation.py`.\n\nAll the paths are under `backend/shared/context/`. Update `tests.api.<old>.*` imports to the new test paths. `tests/api/allow_action_policy/` and every `tests/service/` and `tests/storage/` folder stay where they are. Remove the old folders entirely and add no `__init__.py`.\n\n**Docstrings:** the moved files are new paths, and the docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines (task K11 removes the old ones). Give every class, test, fixture and helper of each file you write a Google docstring. A test's docstring starts with `Check that`.\n\nThe pinned modules do not exist yet, because task K08 writes them. An import error on them is the only collection error expected.\n\nInterface (the tests and the code meet on it): Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/context/tests/api` fails only on imports of the pinned `erp_context.api.middlewares.*` and `erp_context.api.exception_handlers.*` modules, and none of `company_context`, `right`, `refusal`, `problem` or `operation_not_supported` remains under `backend/shared/context/tests/api`.",
    "interface": "Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Move the erp_logging request-context tests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/logging/tests/middlewares/test_request_context.py",
      "backend/shared/logging/tests/middlewares/test_request_context_error.py",
      "backend/shared/logging/tests/middlewares/test_request_context_route.py",
      "backend/shared/logging/tests/middlewares/test_context.py",
      "backend/shared/logging/tests/middlewares/test_route.py",
      "backend/shared/logging/tests/middlewares/helpers.py",
      "backend/shared/logging/tests/middlewares/conftest.py",
      "backend/shared/logging/tests/error_handlers/test_context.py",
      "backend/shared/logging/tests/error_handlers/conftest.py"
    ],
    "brief": "Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to the tests of `backend/shared/logging`. The tests mirror the new tree, with the shorter names (D600 Consequences, [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), and the ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3).\n\nMove, keeping every test and its assertions, and changing only import lines and docstrings:\n- `backend/shared/logging/tests/middlewares/test_request_context.py` goes to `backend/shared/logging/tests/middlewares/test_context.py`.\n- `backend/shared/logging/tests/middlewares/test_request_context_route.py` goes to `backend/shared/logging/tests/middlewares/test_route.py`.\n- `backend/shared/logging/tests/middlewares/test_request_context_error.py` goes to `backend/shared/logging/tests/error_handlers/test_context.py`. If it needs fixtures of `tests/middlewares/conftest.py`, write them in `backend/shared/logging/tests/error_handlers/conftest.py`, and import the shared helpers by full path (`tests.middlewares.helpers`).\n- Update the import lines of `tests/middlewares/helpers.py` and `tests/middlewares/conftest.py` if they name a moved module.\n\nAdd no `__init__.py`.\n\n**Docstrings:** the moved test files are new paths, and the docstring backlog `tests/conventions/docstrings/backlog/backlog.txt` only ever loses lines (task K11 removes the old ones). Give every class, test and fixture of each file you write a Google docstring. A test's docstring starts with `Check that`.\n\nThe pinned modules do not exist yet, because task K09 writes them. An import error on them is the only collection error expected.\n\nInterface (the tests and the code meet on it): Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/logging/tests/middlewares backend/shared/logging/tests/error_handlers` fails only on imports of the pinned `erp_logging.middlewares.context` and `erp_logging.error_handlers.context` modules, and none of the three `test_request_context*.py` files exists any more.",
    "interface": "Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Update the import lines of the platform tests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/api/test_app.py",
      "backend/platform/tests/api/request_context/test_request_context.py"
    ],
    "brief": "`backend/platform` follows [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) already: only the import lines that name the moved modules of `erp_context` and `erp_logging` change (D600, \"The `api/` layer of `platform` already follows the rules\"; ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 2 and 4).\n\nChange only the import lines:\n- In `backend/platform/tests/api/test_app.py`, `erp_context.api.operation_not_supported.operation_not_supported` becomes `erp_context.api.exception_handlers.operation`, and any other moved module becomes its new path.\n- In `backend/platform/tests/api/request_context/test_request_context.py`, `erp_logging.middlewares.request_context` becomes `erp_logging.middlewares.context`.\n\nChange no test, no assertion and no other line. The folder `backend/platform/tests/api/request_context/` stays where it is, because platform has no source file it mirrors and D600 moves none.\n\nThe pinned modules are written by tasks K08 and K09. An import error on them is the only collection error expected.\n\nInterface (the tests and the code meet on it): Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/api/test_app.py backend/platform/tests/api/request_context` fails only on imports of the pinned `erp_context.api.*` and `erp_logging.*` modules, and `git diff` of the two files shows import lines only.",
    "interface": "Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Write the conventions tests of the api/ layer and update the response-scanner test",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/api_layer/test_api_layer_scanner.py",
      "tests/conventions/api_layer/test_api_layers.py",
      "tests/conventions/responses/test_response_scanner.py"
    ],
    "brief": "Write the tests of the conventions rule of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) (Choice, rule 1, and Consequences): a test fails on any other file or folder directly in an `api/` layer, or directly in its `ai/` folder. Also update the response scanner of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) to leave out `ai/` and `exception_handlers/`. These are the ticket's acceptance criteria 5 and 6 ([T1.75](docs/tickets/T1.75/TICKET.md)), and [the conventions page](docs/technical/architecture/conventions.md) lists the rules a test enforces. `tests/conventions/` is at the 5-file limit, so the new tests go in the new sub-folder `tests/conventions/api_layer/`.\n\n1. `tests/conventions/api_layer/test_api_layer_scanner.py`, class `TestApiLayerScanner`: fixture trees built with `write_tree(tmp_path, files)` of `tests.conventions.helpers`, one behaviour per test, `pytest.mark.parametrize` for the cases of one behaviour.\n   - A tree that keeps D600 (`backend/devops/src/erp_devops/api/` with `__init__.py`, `app.py`, `dependencies.py`, `lifespan.py`, `v1/x.py`, `exception_handlers/x.py`, `error_handlers/x.py`, `middlewares/x.py`, `ai/__init__.py`, `ai/a2a/x.py`, `ai/mcp/x.py`, `ai/tool/x.py`, `ai/bases/x.py`) gives `[]`.\n   - Another file directly in `api/` (`role_guard.py`) is reported as `backend/devops/src/erp_devops/api/role_guard.py: not allowed in api/`.\n   - Another folder directly in `api/` (`request_context/`) is reported as `backend/devops/src/erp_devops/api/request_context: not allowed in api/`.\n   - Another file or folder directly in `ai/` (`ai/agents/`, `ai/runner.py`) is reported as `<path>: not allowed in ai/`.\n   - A file named like an allowed folder, or a folder named like an allowed file, is reported.\n   - `__pycache__` and names starting with `.` are left out.\n   - A shared library's layer (`backend/shared/context/src/erp_context/api/`) is read too, and `api_layers()` lists it.\n   - The texts are sorted.\n2. `tests/conventions/api_layer/test_api_layers.py`, class `TestApiLayers`, runs on the repository root:\n   - `ApiLayerScanner(root).stray_entries() == []`\n   - `api_layers()` includes the `api/` folders of `backend/devops`, `backend/platform` and `backend/shared/context`\n3. `tests/conventions/responses/test_response_scanner.py`: the exempt test that writes `a2a_agent/card.py` now writes `ai/a2a/card.py`. Add a parametrized case that an endpoint returning a dictionary under `ai/mcp/` and under `ai/tool/` is exempt. Add a test that `ResponseScanner.EXEMPT_FOLDERS == frozenset({\"ai\", \"exception_handlers\"})`, and one that a file under the old `a2a_agent/` folder is no longer exempt. Keep every other test.\n\nFollow `AGENT.md` Tests: one class per file, test names as sentences, a docstring starting with `Check that` on every test, no `__init__.py` and no `unittest.mock`.\n\nThe scanner `tests/conventions/api_layer/api_layer_scanner.py` is written by task K11. An import error on it is the only collection error expected.\n\nInterface (the tests and the code meet on it): tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.\n- API_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\", \"app.py\", \"dependencies.py\", \"lifespan.py\"})\n- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"v1\", \"exception_handlers\", \"error_handlers\", \"middlewares\", \"ai\"})\n- AI_FOLDER: ClassVar[str] = \"ai\"\n- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\"})\n- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a\", \"mcp\", \"tool\", \"bases\"})\n- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/*/src/*/api\", \"backend/shared/*/src/*/api\")\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"}); every entry whose name starts with \".\" is left out too\n- root: Path\n- def __init__(self, root: Path) -> None\n- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted\n- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: \"<posix path relative to root>: not allowed in api/\". For each entry directly in <api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: \"<posix path relative to root>: not allowed in ai/\". It raises nothing.\ntests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"ai\", \"exception_handlers\"}); nothing else in ResponseScanner changes.\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, \"backend/devops/src/erp_devops/api/ai\", \"backend/devops/tests/api/ai\", \"backend/devops/src/erp_devops/api/middlewares\", \"backend/devops/tests/api/middlewares\", \"backend/devops/src/erp_devops/api/error_handlers\", \"backend/shared/context/src/erp_context/api/middlewares\", \"backend/shared/context/tests/api/middlewares\", \"backend/shared/context/src/erp_context/api/exception_handlers\" and \"backend/shared/context/tests/api/exception_handlers\".",
    "done_when": "`uv run pytest --collect-only -q tests/conventions/api_layer tests/conventions/responses` fails only on the import of the pinned `tests.conventions.api_layer.api_layer_scanner`.",
    "interface": "tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.\n- API_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\", \"app.py\", \"dependencies.py\", \"lifespan.py\"})\n- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"v1\", \"exception_handlers\", \"error_handlers\", \"middlewares\", \"ai\"})\n- AI_FOLDER: ClassVar[str] = \"ai\"\n- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\"})\n- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a\", \"mcp\", \"tool\", \"bases\"})\n- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/*/src/*/api\", \"backend/shared/*/src/*/api\")\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"}); every entry whose name starts with \".\" is left out too\n- root: Path\n- def __init__(self, root: Path) -> None\n- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted\n- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: \"<posix path relative to root>: not allowed in api/\". For each entry directly in <api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: \"<posix path relative to root>: not allowed in ai/\". It raises nothing.\ntests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"ai\", \"exception_handlers\"}); nothing else in ResponseScanner changes.\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, \"backend/devops/src/erp_devops/api/ai\", \"backend/devops/tests/api/ai\", \"backend/devops/src/erp_devops/api/middlewares\", \"backend/devops/tests/api/middlewares\", \"backend/devops/src/erp_devops/api/error_handlers\", \"backend/shared/context/src/erp_context/api/middlewares\", \"backend/shared/context/tests/api/middlewares\", \"backend/shared/context/src/erp_context/api/exception_handlers\" and \"backend/shared/context/tests/api/exception_handlers\".",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Move the devops api/ classes to ai/, middlewares/, error_handlers/ and exception_handlers/",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/a2a_agent/__init__.py",
      "backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py",
      "backend/devops/src/erp_devops/api/mounted_app/__init__.py",
      "backend/devops/src/erp_devops/api/mounted_app/mounted_app.py",
      "backend/devops/src/erp_devops/api/mcp_server/__init__.py",
      "backend/devops/src/erp_devops/api/mcp_server/mcp_server.py",
      "backend/devops/src/erp_devops/api/assistant_mcp_server/__init__.py",
      "backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py",
      "backend/devops/src/erp_devops/api/copy_mcp_server/__init__.py",
      "backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py",
      "backend/devops/src/erp_devops/api/tool_runner/__init__.py",
      "backend/devops/src/erp_devops/api/tool_runner/tool_runner.py",
      "backend/devops/src/erp_devops/api/request_context/__init__.py",
      "backend/devops/src/erp_devops/api/request_context/request_context.py",
      "backend/devops/src/erp_devops/api/request_context/request_context_error.py",
      "backend/devops/src/erp_devops/api/role_guard.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem.py",
      "backend/devops/src/erp_devops/api/exception_handlers/read_problem.py",
      "backend/devops/src/erp_devops/api/exception_handlers/run_problem.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation.py",
      "backend/devops/src/erp_devops/api/exception_handlers/read.py",
      "backend/devops/src/erp_devops/api/exception_handlers/run.py",
      "backend/devops/src/erp_devops/api/ai/__init__.py",
      "backend/devops/src/erp_devops/api/ai/a2a/__init__.py",
      "backend/devops/src/erp_devops/api/ai/a2a/agent.py",
      "backend/devops/src/erp_devops/api/ai/bases/__init__.py",
      "backend/devops/src/erp_devops/api/ai/bases/mounted_app.py",
      "backend/devops/src/erp_devops/api/ai/mcp/__init__.py",
      "backend/devops/src/erp_devops/api/ai/mcp/server.py",
      "backend/devops/src/erp_devops/api/ai/mcp/assistant.py",
      "backend/devops/src/erp_devops/api/ai/mcp/copy.py",
      "backend/devops/src/erp_devops/api/ai/tool/__init__.py",
      "backend/devops/src/erp_devops/api/ai/tool/runner.py",
      "backend/devops/src/erp_devops/api/error_handlers/__init__.py",
      "backend/devops/src/erp_devops/api/error_handlers/context.py",
      "backend/devops/src/erp_devops/api/middlewares/__init__.py",
      "backend/devops/src/erp_devops/api/middlewares/context.py",
      "backend/devops/src/erp_devops/api/middlewares/role.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/src/erp_devops/api/lifespan.py",
      "backend/devops/src/erp_devops/api/v1/agent/quality.py",
      "backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py",
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py",
      "backend/devops/src/erp_devops/api/v1/spend/budget.py",
      "backend/devops/src/erp_devops/api/v1/spend/cost.py"
    ],
    "brief": "Apply the first table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/devops/src/erp_devops/api/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 to 4; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and [the repository layout](docs/technical/architecture/repository-layout.md).\n\nMove each class to the module the interface pins. Copy each file's content unchanged but for its import lines: class names, bases, ClassVars, docstrings, logs and bodies stay as they are. Then delete the old file and its now-empty folder with its `__init__.py`. The moves:\n- `a2a_agent/a2a_agent.py` to `ai/a2a/agent.py`\n- `mounted_app/mounted_app.py` to `ai/bases/mounted_app.py`\n- `mcp_server/mcp_server.py` to `ai/mcp/server.py`\n- `assistant_mcp_server/assistant_mcp_server.py` to `ai/mcp/assistant.py`\n- `copy_mcp_server/copy_mcp_server.py` to `ai/mcp/copy.py`\n- `tool_runner/tool_runner.py` to `ai/tool/runner.py`\n- `request_context/request_context_error.py` to `error_handlers/context.py`\n- `request_context/request_context.py` to `middlewares/context.py`\n- `role_guard.py` to `middlewares/role.py`\n- `exception_handlers/operation_problem.py` to `exception_handlers/operation.py`\n- `exception_handlers/read_problem.py` to `exception_handlers/read.py`\n- `exception_handlers/run_problem.py` to `exception_handlers/run.py`\n\n`exception_handlers/problem.py` does not move. Each new package gets an `__init__.py` holding only `from __future__ import annotations`, as the existing ones do.\n\nRule 3 of D600: in `app.py`, `lifespan.py` and the six `v1/` modules that import `RoleGuard` (`v1/agent/quality.py`, `v1/github/vulnerability_case.py`, `v1/request/status.py`, `v1/request/vote.py`, `v1/spend/budget.py`, `v1/spend/cost.py`), change only the import lines that name a moved module. Keep the import groups and their comments (`AGENT.md`, Imports), and run `uv run ruff check --fix` then `uv run ruff format` on the files you edited only. Leave no module and no re-export at an old path.\n\nThe HTTP contract must not change: paths, methods, roles, status codes, bodies, tags, the OpenAPI document (`backend/devops/tests/api/test_openapi.py` against `tests/api/openapi-before.json`), the A2A card and the MCP tools.\n\n`app.py` is held by T1.57, which the start rule makes T1.75 wait for. Change nothing in it but import lines. Do not touch any test: tasks K01 and K02 wrote them.\n\nInterface (the tests and the code meet on it): Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes, `uv run mypy backend/devops/src` passes, `uv run ruff check backend/devops` passes, `git diff` of `app.py`, `lifespan.py` and the six `v1/` modules shows import lines only, and none of the old modules exists.",
    "interface": "Moves of backend/devops/src/erp_devops/api/ (D600). Class names, bases and signatures are unchanged. Each old module is removed, and no module or re-export is left at an old path. No new exception.\n- erp_devops.api.ai.a2a.agent (was erp_devops.api.a2a_agent.a2a_agent): class A2aAgent(MountedApp); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def card(self, url: str) -> A2aAgentCard; def asgi_app(self) -> ASGIApp; async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse\n- erp_devops.api.ai.bases.mounted_app (was erp_devops.api.mounted_app.mounted_app): class MountedApp(ABC); def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]\n- erp_devops.api.ai.mcp.server (was erp_devops.api.mcp_server.mcp_server): class McpServer(MountedApp); async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]\n- erp_devops.api.ai.mcp.assistant (was erp_devops.api.assistant_mcp_server.assistant_mcp_server): class AssistantMcpServer(McpServer); def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.mcp.copy (was erp_devops.api.copy_mcp_server.copy_mcp_server): class CopyMcpServer(McpServer); def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None; def asgi_app(self) -> ASGIApp; def lifespan(self) -> AbstractAsyncContextManager[None]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; async def copy_status(self, company_id: CompanyId, context: Context) -> str; async def copy_logs(self, company_id: CompanyId, context: Context) -> str; async def copy_events(self, company_id: CompanyId, context: Context) -> str; async def copy_metrics(self, company_id: CompanyId, context: Context) -> str; async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult\n- erp_devops.api.ai.tool.runner (was erp_devops.api.tool_runner.tool_runner): class ToolRunner; def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger] = None) -> None; def description(self, tool: AssistantTool) -> str; def input_schema(self, tool: AssistantTool) -> ToolInputSchema; async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome\n- erp_devops.api.error_handlers.context (was erp_devops.api.request_context.request_context_error): class RequestContextErrorHandler; def __init__(self, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_devops.api.middlewares.context (was erp_devops.api.request_context.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_devops.api.middlewares.role (was erp_devops.api.role_guard): class RoleGuard; def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request) -> str\n- erp_devops.api.exception_handlers.problem (path unchanged): class ProblemHandler; def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None; def register(self, app: FastAPI) -> None; async def handle_service(self, request: Request, error: Exception) -> JSONResponse; async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse\n- erp_devops.api.exception_handlers.read (was erp_devops.api.exception_handlers.read_problem): class ReadProblemHandler(ProblemHandler)\n- erp_devops.api.exception_handlers.operation (was erp_devops.api.exception_handlers.operation_problem): class OperationProblemHandler(ReadProblemHandler)\n- erp_devops.api.exception_handlers.run (was erp_devops.api.exception_handlers.run_problem): class RunProblemHandler(OperationProblemHandler)\n- Unchanged modules, whose import lines alone change: erp_devops.api.app (class AppFactory, @classmethod def create(cls) -> FastAPI), erp_devops.api.dependencies, erp_devops.api.lifespan (class AppLifespan), and every module of erp_devops.api.v1.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "Move the erp_context api/ classes to middlewares/ and exception_handlers/",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/shared/context/src/erp_context/api/company_context/__init__.py",
      "backend/shared/context/src/erp_context/api/company_context/company_context.py",
      "backend/shared/context/src/erp_context/api/rights/__init__.py",
      "backend/shared/context/src/erp_context/api/rights/rights_guard.py",
      "backend/shared/context/src/erp_context/api/operation_not_supported/__init__.py",
      "backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py",
      "backend/shared/context/src/erp_context/api/refusal/__init__.py",
      "backend/shared/context/src/erp_context/api/refusal/refusal.py",
      "backend/shared/context/src/erp_context/api/problem/__init__.py",
      "backend/shared/context/src/erp_context/api/problem/problem.py",
      "backend/shared/context/src/erp_context/api/problem/problem_builder.py",
      "backend/shared/context/src/erp_context/api/middlewares/__init__.py",
      "backend/shared/context/src/erp_context/api/middlewares/company.py",
      "backend/shared/context/src/erp_context/api/middlewares/rights.py",
      "backend/shared/context/src/erp_context/api/exception_handlers/__init__.py",
      "backend/shared/context/src/erp_context/api/exception_handlers/operation.py",
      "backend/shared/context/src/erp_context/api/exception_handlers/refusal.py",
      "backend/shared/context/src/erp_context/api/exception_handlers/problem.py",
      "backend/shared/context/src/erp_context/api/exception_handlers/builder.py"
    ],
    "brief": "Apply the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/shared/context/src/erp_context/api/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).\n\nMove each class to the module the interface pins. Copy each file's content unchanged but for its import lines (the moved modules import one another: `ProblemResponse` and `ProblemBuilder`). Then delete the old file and its now-empty folder with its `__init__.py`. The moves:\n- `company_context/company_context.py` to `middlewares/company.py`\n- `rights/rights_guard.py` to `middlewares/rights.py`\n- `operation_not_supported/operation_not_supported.py` to `exception_handlers/operation.py`\n- `refusal/refusal.py` to `exception_handlers/refusal.py`\n- `problem/problem.py` to `exception_handlers/problem.py`\n- `problem/problem_builder.py` to `exception_handlers/builder.py`\n\nThe new `__init__.py` files hold only `from __future__ import annotations`. `erp_context/api/` then holds only `__init__.py`, `middlewares/` and `exception_handlers/`. Keep the import groups and their comments (`AGENT.md`, Imports), and format only the files you edited.\n\n`backend/platform` imports three of these modules. Task K10 changes its import lines, so do not touch `backend/platform`. Do not touch any test: task K03 wrote them.\n\nInterface (the tests and the code meet on it): Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.",
    "done_when": "`uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, `uv run mypy backend/shared/context/src` passes, `uv run ruff check backend/shared/context` passes, and `backend/shared/context/src/erp_context/api/` holds only `__init__.py`, `middlewares/` and `exception_handlers/`.",
    "interface": "Moves of backend/shared/context/src/erp_context/api/ (D600, second table). Class names, bases and signatures are unchanged. Each old module and folder is removed, with no re-export at an old path. No new exception.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; WEBSOCKET_POLICY_VIOLATION: ClassVar[int]; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.middlewares.rights (was erp_context.api.rights.rights_guard): class RightsGuard; def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger] = None) -> None; def check(self, action: str, record: RecordRef) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.refusal (was erp_context.api.refusal.refusal): class RefusalHandler; def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.service.*, erp_context.storage.* and erp_context.api/__init__.py are unchanged.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Move the erp_logging request-context classes to middlewares/context.py and error_handlers/context.py",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/shared/logging/src/erp_logging/middlewares/request_context.py",
      "backend/shared/logging/src/erp_logging/middlewares/request_context_error.py",
      "backend/shared/logging/src/erp_logging/middlewares/context.py",
      "backend/shared/logging/src/erp_logging/error_handlers/__init__.py",
      "backend/shared/logging/src/erp_logging/error_handlers/context.py"
    ],
    "brief": "Apply the last two rows of the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) to `backend/shared/logging/src/erp_logging/`. Ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 1 and 3; also [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).\n\nMove:\n- `middlewares/request_context.py` to `middlewares/context.py`\n- `middlewares/request_context_error.py` to `error_handlers/context.py`, in the new package `erp_logging/error_handlers/`, whose `__init__.py` holds only `from __future__ import annotations` (the existing `middlewares/__init__.py` is empty)\n\nCopy each file's content unchanged but for its import lines: `RequestContextErrorHandler` imports `erp_logging.middlewares.context`. Delete the old files. Keep the import groups and their comments, and format only the files you edited.\n\n`backend/platform` imports both modules. Task K10 changes its import lines, so do not touch `backend/platform`. Do not touch any test: task K04 wrote them.\n\nInterface (the tests and the code meet on it): Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.",
    "done_when": "`uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes, `uv run mypy backend/shared/logging/src` passes, `uv run ruff check backend/shared/logging` passes, and neither `middlewares/request_context.py` nor `middlewares/request_context_error.py` exists any more.",
    "interface": "Moves of backend/shared/logging/src/erp_logging/ (D600, second table). Class names and signatures are unchanged. Each old module is removed, with no re-export at an old path. No new exception.\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error), in the new package erp_logging.error_handlers: class RequestContextErrorHandler; DEFAULT_BODY: ClassVar[str]; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_logging.context, erp_logging.filters, erp_logging.formatters and erp_logging.setup are unchanged.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Update the import lines of platform's app.py",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K08",
      "K09"
    ],
    "files": [
      "backend/platform/src/erp_platform/api/app.py"
    ],
    "brief": "`backend/platform` already follows [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md): \"Only the imports of its `app.py` change\" (D600, Choice; ticket [T1.75](docs/tickets/T1.75/TICKET.md), criteria 2 and 4).\n\nIn `backend/platform/src/erp_platform/api/app.py`, change only the import lines that name a module of `erp_context` or `erp_logging` that tasks K08 and K09 moved:\n- `erp_context.api.company_context.company_context` becomes `erp_context.api.middlewares.company`.\n- `erp_context.api.operation_not_supported.operation_not_supported` becomes `erp_context.api.exception_handlers.operation`.\n- `erp_context.api.problem.problem_builder` becomes `erp_context.api.exception_handlers.builder`.\n- `erp_logging.middlewares.request_context` becomes `erp_logging.middlewares.context`.\n- `erp_logging.middlewares.request_context_error` becomes `erp_logging.error_handlers.context`.\n\nKeep the import groups and their comments, and format only this file. The OpenAPI document `backend/platform/openapi.json` must stay identical. Do not touch the tests: task K05 updated them.\n\nInterface (the tests and the code meet on it): Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` passes, `uv run mypy backend/platform/src` passes, `git diff backend/platform/src/erp_platform/api/app.py` shows import lines only, and `backend/platform/openapi.json` is unchanged.",
    "interface": "Modules that backend/platform imports after D600. Class names and signatures are unchanged, and the old paths are removed.\n- erp_context.api.middlewares.company (was erp_context.api.company_context.company_context): class CompanyContextMiddleware; def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_context.api.exception_handlers.operation (was erp_context.api.operation_not_supported.operation_not_supported): class OperationNotSupportedHandler; def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n- erp_context.api.exception_handlers.builder (was erp_context.api.problem.problem_builder): class ProblemBuilder; def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger] = None) -> None; def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem\n- erp_context.api.exception_handlers.problem (was erp_context.api.problem.problem): class ProblemResponse(JSONResponse); @classmethod def of(cls, problem: Problem) -> ProblemResponse\n- erp_logging.middlewares.context (was erp_logging.middlewares.request_context): class RequestContextMiddleware; def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None; async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n- erp_logging.error_handlers.context (was erp_logging.middlewares.request_context_error): class RequestContextErrorHandler; def __init__(self, handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None, logger: Optional[Logger] = None) -> None; async def __call__(self, request: Request, error: Exception) -> Response\n- erp_platform.api.app: class AppFactory, unchanged but for its import lines; @classmethod def create(cls) -> FastAPI.",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "Write the api/ layer scanner, exempt ai/ in the response scanner, list the new folders and shrink the docstring backlog",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      "tests/conventions/api_layer/api_layer_scanner.py",
      "tests/conventions/responses/response_scanner.py",
      "tests/conventions/helpers.py",
      "tests/conventions/docstrings/backlog/backlog.txt"
    ],
    "brief": "Implement the conventions rule of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) (rule 1 and Consequences) and the response-scanner change of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). These are the ticket's acceptance criteria 5 and 6 ([T1.75](docs/tickets/T1.75/TICKET.md)); [D580](docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) says how the folders of no entity are listed. Task K06 wrote the tests in `tests/conventions/api_layer/` and `tests/conventions/responses/test_response_scanner.py`.\n\n1. Write `tests/conventions/api_layer/api_layer_scanner.py` with the class `ApiLayerScanner` exactly as the interface pins it. Model it on `tests/conventions/api_mirror/api_mirror_scanner.py`: ClassVars above `__init__`, Google docstrings with `Attributes:`, private helpers first under the \"Internal Helpers Methods\" banner, then the public methods. It raises nothing and returns sorted texts.\n2. In `tests/conventions/responses/response_scanner.py`, set `EXEMPT_FOLDERS` to `frozenset({\"ai\", \"exception_handlers\"})`. Nothing else changes.\n3. In `tests/conventions/helpers.py`, add to `NO_ENTITY_FOLDERS` the nine paths the interface lists, each with a one-sentence reason in the style of the existing `exception_handlers` entries (for example `The middlewares run for every entity.`). Every listed path must name a folder that exists, since the entity-folder scanner fails on one that does not. This file is held by T1.57, which merges before T1.75 starts. Change nothing else in it.\n4. In `tests/conventions/docstrings/backlog/backlog.txt`, remove each line whose file no longer exists after tasks K01 to K04: the old test paths under `backend/devops/tests/api/a2a_agent`, `mounted_app`, `mcp_server`, `assistant_mcp_server`, `tool_runner`, `request_context` and `exception_handlers/test_operation_problem.py`; under `backend/shared/context/tests/api/company_context`, `operation_not_supported`, `problem`, `refusal` and `right`; and the three `backend/shared/logging/tests/middlewares/test_request_context*.py`. The file's header says a line is only ever removed, so add none. If a moved file still fails the docstring test, report it in `blocked_by` for its test-writer task rather than listing it again.\n\nInterface (the tests and the code meet on it): tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.\n- API_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\", \"app.py\", \"dependencies.py\", \"lifespan.py\"})\n- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"v1\", \"exception_handlers\", \"error_handlers\", \"middlewares\", \"ai\"})\n- AI_FOLDER: ClassVar[str] = \"ai\"\n- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\"})\n- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a\", \"mcp\", \"tool\", \"bases\"})\n- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/*/src/*/api\", \"backend/shared/*/src/*/api\")\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"}); every entry whose name starts with \".\" is left out too\n- root: Path\n- def __init__(self, root: Path) -> None\n- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted\n- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: \"<posix path relative to root>: not allowed in api/\". For each entry directly in <api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: \"<posix path relative to root>: not allowed in ai/\". It raises nothing.\ntests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"ai\", \"exception_handlers\"}); nothing else in ResponseScanner changes.\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, \"backend/devops/src/erp_devops/api/ai\", \"backend/devops/tests/api/ai\", \"backend/devops/src/erp_devops/api/middlewares\", \"backend/devops/tests/api/middlewares\", \"backend/devops/src/erp_devops/api/error_handlers\", \"backend/shared/context/src/erp_context/api/middlewares\", \"backend/shared/context/tests/api/middlewares\", \"backend/shared/context/src/erp_context/api/exception_handlers\" and \"backend/shared/context/tests/api/exception_handlers\".",
    "done_when": "`uv run pytest tests/conventions -n 2` passes, including `tests/conventions/api_layer`, `tests/conventions/responses`, `tests/conventions/entity_folders` and `tests/conventions/docstrings`, and `uv run ruff check tests/conventions` passes.",
    "interface": "tests/conventions/api_layer/api_layer_scanner.py: class ApiLayerScanner (no base class), the rule 1 of D600 read from a tree.\n- API_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\", \"app.py\", \"dependencies.py\", \"lifespan.py\"})\n- API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"v1\", \"exception_handlers\", \"error_handlers\", \"middlewares\", \"ai\"})\n- AI_FOLDER: ClassVar[str] = \"ai\"\n- AI_FILES: ClassVar[FrozenSet[str]] = frozenset({\"__init__.py\"})\n- AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a\", \"mcp\", \"tool\", \"bases\"})\n- LAYER_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/*/src/*/api\", \"backend/shared/*/src/*/api\")\n- IGNORED: ClassVar[FrozenSet[str]] = frozenset({\"__pycache__\"}); every entry whose name starts with \".\" is left out too\n- root: Path\n- def __init__(self, root: Path) -> None\n- def api_layers(self) -> List[Path]: every directory under root matching one of LAYER_GLOBS, sorted\n- def stray_entries(self) -> List[str]: sorted texts. For each entry directly in an api layer that is not a file named in API_FILES or a folder named in API_FOLDERS: \"<posix path relative to root>: not allowed in api/\". For each entry directly in <api>/ai/ that is not a file named in AI_FILES or a folder named in AI_FOLDERS: \"<posix path relative to root>: not allowed in ai/\". It raises nothing.\ntests/conventions/responses/response_scanner.py: ResponseScanner.EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"ai\", \"exception_handlers\"}); nothing else in ResponseScanner changes.\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS gains, each with a one-sentence reason, \"backend/devops/src/erp_devops/api/ai\", \"backend/devops/tests/api/ai\", \"backend/devops/src/erp_devops/api/middlewares\", \"backend/devops/tests/api/middlewares\", \"backend/devops/src/erp_devops/api/error_handlers\", \"backend/shared/context/src/erp_context/api/middlewares\", \"backend/shared/context/tests/api/middlewares\", \"backend/shared/context/src/erp_context/api/exception_handlers\" and \"backend/shared/context/tests/api/exception_handlers\".",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Update the devops README and redraw its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/**"
    ],
    "brief": "Update `backend/devops/README.md` for the new `api/` layer of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md), as TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill (`.claude/skills/readme/`) require. This is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)); [the repository layout](docs/technical/architecture/repository-layout.md) gives the shape.\n\nReplace every old path of the `api/` layer the README names with its new path, following D600's first table. For example, `api/a2a_agent/a2a_agent.py` becomes `api/ai/a2a/agent.py` and `api/role_guard.py` becomes `api/middlewares/role.py`. The class names stay. Where the README shows the layer's tree or its Mermaid diagram, show `app.py`, `dependencies.py`, `lifespan.py`, `v1/`, `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (`a2a/`, `mcp/`, `tool/`, `bases/`), and say in one sentence that D600 groups the layer by kind of class.\n\nThen redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. These files are held by T1.57, which merges before T1.75 starts. Touch no other README: `backend/README.md` is a container README that `ticket_tree.py integrate` redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing, and `grep -nE \"a2a_agent/|mounted_app/|mcp_server/|tool_runner/|request_context/request_context|role_guard\\.py|(operation|read|run)_problem\\.py\" backend/devops/README.md` prints nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Update the READMEs of erp_context, erp_logging and erp_entities and redraw their graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/**",
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/**",
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/**"
    ],
    "brief": "Update the READMEs of the shared libraries whose classes the second table of [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) moved, as TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill (`.claude/skills/readme/`) require. This is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)).\n- `backend/shared/context/README.md`: replace each old path (`api/company_context/company_context.py`, `api/rights/rights_guard.py`, `api/operation_not_supported/operation_not_supported.py`, `api/refusal/refusal.py`, `api/problem/problem.py`, `api/problem/problem_builder.py`) with its new path under `api/middlewares/` or `api/exception_handlers/`, in prose, tables, links and the Mermaid diagram. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`.\n- `backend/shared/logging/README.md`: `middlewares/request_context.py` becomes `middlewares/context.py`, and `middlewares/request_context_error.py` becomes `error_handlers/context.py`. Redraw with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.\n- `backend/shared/entities/README.md`: its link to `../context/src/erp_context/api/operation_not_supported/operation_not_supported.py` becomes `../context/src/erp_context/api/exception_handlers/operation.py`. Its code is unchanged, so redraw its graph only if `readmes.py check` asks for it.\n\nThe class names stay. Touch no container README: `backend/README.md` and `backend/shared/README.md` are redrawn by `ticket_tree.py integrate`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context`, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` print nothing, and `grep -nE \"company_context/company_context|rights/rights_guard|operation_not_supported/operation_not_supported|refusal/refusal|problem/problem|middlewares/request_context\" backend/shared/context/README.md backend/shared/logging/README.md backend/shared/entities/README.md` prints nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Update the platform README and redraw its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K10"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/**"
    ],
    "brief": "`backend/platform/README.md` names modules of `erp_context` and `erp_logging` that [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) moved (second table). Update every such path to its new one, in prose, tables, links and the Mermaid diagram:\n- `erp_context/api/company_context/company_context.py` becomes `erp_context/api/middlewares/company.py`.\n- `erp_context/api/operation_not_supported/operation_not_supported.py` becomes `erp_context/api/exception_handlers/operation.py`.\n- `erp_context/api/problem/problem_builder.py` becomes `erp_context/api/exception_handlers/builder.py`.\n- `erp_logging/middlewares/request_context.py` becomes `erp_logging/middlewares/context.py`.\n- `erp_logging/middlewares/request_context_error.py` becomes `erp_logging/error_handlers/context.py`.\n\nThen redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`. Follow TKT-29 (`docs/harness/rules/tkt-29.md`) and the `readme` skill; this is the ticket's acceptance criterion 7 ([T1.75](docs/tickets/T1.75/TICKET.md)). These files are held by T1.57, which merges before T1.75 starts. Touch no other file.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing, and `grep -nE \"company_context/company_context|operation_not_supported/operation_not_supported|problem/problem_builder|middlewares/request_context\" backend/platform/README.md` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K15",
    "title": "Update AGENT.md and the architecture pages for D600",
    "agent": "doc-writer",
    "depends_on": [
      "K11"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/operations/observability.md"
    ],
    "brief": "Write [D600](docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) into the documents that describe the `api/` layer (ticket [T1.75](docs/tickets/T1.75/TICKET.md), criterion 7). No document may name an old path as the present one. The specifications under `docs/specs/` are read-only.\n- `AGENT.md`, Layout table, row `src/<service_pkg>/api/`: say that beside `app.py`, `dependencies.py`, `lifespan.py` and `v1/`, the layer holds only `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (`a2a/`, `mcp/`, `tool/`, `bases/`), grouped by kind of class, linking D600. In the File shape section on [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md), `RunProblemHandler` is in `api/exception_handlers/run.py`, not `run_problem.py`. Change nothing else.\n- `docs/technical/architecture/repository-layout.md`: the page already specifies the D600 layout (\"specified, not built yet\"). Mark it as built, and replace each old path it names (`a2a_agent/`, `mcp_server/`, `tool_runner/`, `mounted_app/`, `request_context/`, `role_guard.py`, `*_problem.py`, `erp_context/api/company_context/`, `rights/`, `problem/`, `refusal/`, `operation_not_supported/`, `erp_logging/middlewares/request_context*.py`) with its new path.\n- `docs/technical/architecture/service-and-repository-layers.md`: replace each old path it names with its new path.\n- `docs/technical/architecture/conventions.md`: add the rule that `tests/conventions/api_layer/` enforces. Every `api/` layer of `backend/*/src/*/` and `backend/shared/*/src/*/` holds only `app.py`, `dependencies.py`, `lifespan.py`, `v1/`, `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`, and `ai/` only `a2a/`, `mcp/`, `tool/` and `bases/` (D600). Also note that the response scanner of [D587](docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) leaves out `ai/` and `exception_handlers/`.\n\nAll four files are held by T1.57, which merges before T1.75 starts. Write in plain British English with no em dashes, in the shape of each page.",
    "done_when": "`grep -nE \"a2a_agent/|mounted_app/|mcp_server/|tool_runner/|request_context/request_context|role_guard\\.py|(operation|read|run)_problem\\.py|company_context/company_context|rights/rights_guard|operation_not_supported/operation_not_supported|problem/problem_builder|middlewares/request_context\" AGENT.md docs/technical/architecture/repository-layout.md docs/technical/architecture/service-and-repository-layers.md` prints nothing, and `docs/technical/architecture/conventions.md` names `tests/conventions/api_layer/` and D600.",
    "interface": "",
    "wave": 4
  }
]
```

</details>
