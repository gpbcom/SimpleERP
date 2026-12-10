🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D600 One layout for the `api` layer

# 📜 D600 One layout for the `api` layer

**Status:** ✅ decided

## Context

[D585](d585-endpoints-follow-the-fastapi-standard.md) and [D586](d586-kebab-case-tags-and-api-mirrors-service.md) gave
`api/v1/` its shape. Nothing says where the rest of an `api/` layer goes. On 10 December 2026:

- **`devops` has one folder per class beside `v1/`**: `a2a_agent/`, `assistant_mcp_server/`, `copy_mcp_server/`,
  `mcp_server/`, `mounted_app/`, `request_context/` and `tool_runner/`, most of them with one file that repeats the name
  of its folder, and `role_guard.py` at the root of the layer.
- **A middleware and an error handler share a folder**: `request_context/` holds `RequestContextMiddleware` and
  `RequestContextErrorHandler`.
- **The shared libraries have a third layout**: `erp_context/api/` has one folder per class, and `erp_logging` keeps its
  error handler in `middlewares/`.

## Options

- **Keep one folder per class.** Nothing moves, but each new service invents its own tree.
- **Group by kind of class.** A reader finds a middleware, a handler or an MCP server at the same place in every
  service, and the file names get shorter.

## Choice

**Group by kind of class, in every service with an `api/` layer:**

- **Rule 1, what `api/` holds.** The files `app.py`, `dependencies.py` and `lifespan.py`, and the folders `v1/`,
  `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`, and nothing else. A service creates a folder only
  when it has a file to put in it.

  | Folder | Holds |
  | --- | --- |
  | `exception_handlers/` | The handlers that turn a known exception into its answer |
  | `error_handlers/` | The handler of an unexpected failure |
  | `middlewares/` | What runs before an endpoint: the request's context, the company, the caller's role and rights |
  | `ai/a2a/` | The agents that other agents call through A2A |
  | `ai/mcp/` | The MCP servers and their base class |
  | `ai/tool/` | What runs a tool for both A2A and MCP |
  | `ai/bases/` | The base class that A2A and MCP share |

- **Rule 2, the names.** A file name loses its prefix and the words its folder already says: `request_context.py`
  becomes `context.py`. The class names do not change.
- **Rule 3, what does not move.** `app.py`, `dependencies.py`, `lifespan.py` and `v1/` change only in the import lines
  that name a moved module.

The moves, in `backend/devops/src/erp_devops/api/`:

| Before D600 | After D600 | Class |
| --- | --- | --- |
| `a2a_agent/a2a_agent.py` | `ai/a2a/agent.py` | `A2aAgent` |
| `mounted_app/mounted_app.py` | `ai/bases/mounted_app.py` | `MountedApp` |
| `mcp_server/mcp_server.py` | `ai/mcp/server.py` | `McpServer` |
| `assistant_mcp_server/assistant_mcp_server.py` | `ai/mcp/assistant.py` | `AssistantMcpServer` |
| `copy_mcp_server/copy_mcp_server.py` | `ai/mcp/copy.py` | `CopyMcpServer` |
| `tool_runner/tool_runner.py` | `ai/tool/runner.py` | `ToolRunner` |
| `request_context/request_context_error.py` | `error_handlers/context.py` | `RequestContextErrorHandler` |
| `exception_handlers/problem.py` | unchanged | `ProblemHandler` |
| `exception_handlers/operation_problem.py` | `exception_handlers/operation.py` | `OperationProblemHandler` |
| `exception_handlers/read_problem.py` | `exception_handlers/read.py` | `ReadProblemHandler` |
| `exception_handlers/run_problem.py` | `exception_handlers/run.py` | `RunProblemHandler` |
| `request_context/request_context.py` | `middlewares/context.py` | `RequestContextMiddleware` |
| `role_guard.py` | `middlewares/role.py` | `RoleGuard` |

In the shared libraries, `backend/shared/context/src/erp_context/` and `backend/shared/logging/src/erp_logging/`:

| Before D600 | After D600 | Class |
| --- | --- | --- |
| `erp_context/api/company_context/company_context.py` | `erp_context/api/middlewares/company.py` | `CompanyContextMiddleware` |
| `erp_context/api/rights/rights_guard.py` | `erp_context/api/middlewares/rights.py` | `RightsGuard` |
| `erp_context/api/operation_not_supported/operation_not_supported.py` | `erp_context/api/exception_handlers/operation.py` | `OperationNotSupportedHandler` |
| `erp_context/api/refusal/refusal.py` | `erp_context/api/exception_handlers/refusal.py` | `RefusalHandler` |
| `erp_context/api/problem/problem.py` | `erp_context/api/exception_handlers/problem.py` | `ProblemResponse` |
| `erp_context/api/problem/problem_builder.py` | `erp_context/api/exception_handlers/builder.py` | `ProblemBuilder` |
| `erp_logging/middlewares/request_context.py` | `erp_logging/middlewares/context.py` | `RequestContextMiddleware` |
| `erp_logging/middlewares/request_context_error.py` | `erp_logging/error_handlers/context.py` | `RequestContextErrorHandler` |

The `api/` layer of `platform` already follows the rules. Only the imports of its `app.py` change.

## Decided by

The owner, on 10 December 2026, during phase P1, who asked to regroup the `api` modules of every microservice in
`exception_handlers`, `middlewares`, `error_handlers` and `ai`, with `a2a` and `mcp` below it, to remove the prefixes of
the file names, and to leave `app.py`, `dependencies.py`, `lifespan.py` and `v1` alone. The owner approved the tree
above the same day, the shared libraries included, before any file moved.

The rules are applied by [T1.75](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-75).

## Consequences

- **Refines [D580](d580-one-folder-per-entity.md)**: the classes of `api/` outside `v1/` serve every entity, so their
  folders are named after a kind of class and not after an entity.
- **Refines [D584](d584-no-kind-suffix-in-file-names.md)**: `RunProblemHandler` is in `exception_handlers/run.py`.
- **The HTTP contract does not change**: every path, method, role, status code, body and tag, and the OpenAPI documents,
  stay as they are. So do the A2A card and the MCP tools.
- **A test of `tests/conventions/`** fails on any other file or folder directly in an `api/` layer, or directly in its
  `ai/` folder. The scanner of the endpoints' answers ([D587](d587-endpoints-return-pydantic-models.md)) leaves out
  `ai/` and `exception_handlers/` in place of the old MCP and A2A folders.
- **The tests mirror the new tree**, with the same shorter names.
- **T1.75 runs after T1.53**, which changes the same files, after T1.76
  ([D602](d602-repositories-have-five-operations-only.md)), and before T1.55, T1.29, T1.30 and T1.31.
- **`AGENT.md` and the documents** that name a moved file are updated with T1.75, and the READMEs and graphs of the
  folders changed are redrawn (TKT-29).
- Rules out: a folder named after one class in an `api/` layer, and a class at its root beside the three files.

## Related

- [D580 One folder per entity](d580-one-folder-per-entity.md): the folders of `api/` about no entity, which D600 names.
- [D584 No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md): the names of the handlers.
- [D586 Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md): the
  tree of `api/v1/`, which D600 keeps.
- [D592 The caller comes from a verified token, never from a header](d592-caller-from-a-verified-token-never-a-header.md):
  `RoleGuard`, which D600 moves.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D598 Every table with its columns, keys and indexes](d598-every-table-with-its-columns-keys-and-indexes.md) · ⬆️ [Up](README.md) ·
➡️ [D601 One storage library, `common-storage-lib`, and no JSON in PostgreSQL](d601-common-storage-lib-and-no-json-in-postgresql.md)
