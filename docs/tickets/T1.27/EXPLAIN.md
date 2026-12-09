# T1.27: Requests through MCP and A2A

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Every action of the devops service is an MCP tool, served at `/assistant/mcp`, and only for the roles the tool allows.
- The same actions are the skills of one A2A agent at `/a2a`, which answers `message/send` with the caller's rights.
- A tool that changes something makes no change on its first call and asks for confirmation. It runs on a second call that confirms.
- Another company's request looks like an unknown one, so nothing leaks.

## ⚙️ How it works

1. **The catalogue:** [`assistant-tools.yaml`](../../../backend/devops/conf/catalogs/assistant-tools.yaml) lists each operation with its tool name, method, path, roles and effect (read, write, irreversible). Two operations are left under `excluded` at [`assistant-tools.yaml:209-211`](../../../backend/devops/conf/catalogs/assistant-tools.yaml#L209-L211): the health probe and GitHub's webhook.
2. **The models:** the catalogue is loaded by [`AssistantToolCatalog`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py#L20). `tool(name)` is at [`tool_catalog.py:126`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py#L126) and `tools_for(role)` at [`tool_catalog.py:137`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py#L137). Each entry is an [`AssistantTool`](../../../backend/models/src/erp_models/catalogs/assistant/tool/tool.py#L22). A call is an [`AssistantToolCall`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py#L20) and its answer an [`AssistantToolOutcome`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/assistant_tool_outcome.py#L21) with one of five statuses in [`enums.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/enums.py).
3. **Mounting:** [`AppFactory`](../../../backend/devops/src/erp_devops/api/app.py#L235-L242) loads the catalogue, builds one `ToolRunner`, then the MCP server and the A2A agent, and mounts them at `/assistant/mcp` and `/a2a`. [`AppLifespan`](../../../backend/devops/src/erp_devops/api/lifespan.py#L94) enters each mounted application's lifespan.
4. **Description and schema:** [`ToolRunner.description`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L301) and [`input_schema`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L318) build a tool's text and input schema from the application's own OpenAPI document.
5. **Listing:** [`AssistantMcpServer.list_tools`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L108) reads the role from the request headers and lists only the tools of that role. The A2A [`card`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L173) lists one skill per tool.
6. **The call arrives:** the MCP side goes through [`serve`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L157), which keeps the headers in a context variable ([`:49`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L49)) and calls [`call_tool`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L130). The A2A side goes through [`serve_rpc`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L228), which only accepts `message/send` and builds the call from a data part ([`_call_of`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L139)). Both give the call to the runner.
7. **Checks:** [`ToolRunner.invoke`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L354) refuses an unknown tool ([`:363`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L363)). [`_problem`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L217) refuses a role that is not the tool's and checks the arguments against the schema.
8. **Confirmation:** a tool that is not a read answers confirmation-needed unless the call has `confirmed` true, at [`tool_runner.py:370-378`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L370-L378).
9. **The in-process call:** the runner calls the endpoint with `httpx.ASGITransport` on the application itself ([`:382`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L382)), with the role and company headers. [`_answer`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L268) turns 401, 403 and 404 into one refusal.
10. **The answer:** MCP returns the outcome as JSON text, or a `ToolError` for a refusal, an invalid call or a failure. A2A maps the status to a task state ([`STATES`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L55)) and always answers HTTP 200 with a JSON-RPC result.

The two servers share [`MountedApp`](../../../backend/devops/src/erp_devops/api/mounted_app/mounted_app.py#L11) and [`McpServer`](../../../backend/devops/src/erp_devops/api/mcp_server/mcp_server.py#L15) as bases, and the copy server now extends `McpServer`.

```mermaid
sequenceDiagram
    participant C as MCP or A2A client
    participant S as AssistantMcpServer or A2aAgent
    participant R as ToolRunner
    participant A as Devops application
    C->>S: tools/call or message/send, with role and company headers
    S->>R: invoke(AssistantToolCall)
    R->>R: catalogue, role, schema, confirmation
    R->>A: in-process request with the role headers
    A-->>R: response
    R-->>S: AssistantToolOutcome
    S-->>C: result, or an error with the outcome
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`backend/devops/README.md`](../../../backend/devops/README.md) | Modified | [647-709](../../../backend/devops/README.md#L647), [790](../../../backend/devops/README.md#L790), [797-798](../../../backend/devops/README.md#L797), [800-802](../../../backend/devops/README.md#L800), [1035-1039](../../../backend/devops/README.md#L1035) | +74 | −1 |
| [`backend/devops/conf/catalogs/assistant-tools.yaml`](../../../backend/devops/conf/catalogs/assistant-tools.yaml) | Added | [1-211](../../../backend/devops/conf/catalogs/assistant-tools.yaml#L1) | +211 | −0 |
| [`backend/devops/src/erp_devops/api/a2a_agent/__init__.py`](../../../backend/devops/src/erp_devops/api/a2a_agent/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py) | Added | [1-275](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L1) | +275 | −0 |
| [`backend/devops/src/erp_devops/api/app.py`](../../../backend/devops/src/erp_devops/api/app.py) | Modified | [14-15](../../../backend/devops/src/erp_devops/api/app.py#L14), [19](../../../backend/devops/src/erp_devops/api/app.py#L19), [51](../../../backend/devops/src/erp_devops/api/app.py#L51), [64-66](../../../backend/devops/src/erp_devops/api/app.py#L64), [81-83](../../../backend/devops/src/erp_devops/api/app.py#L81), [96-98](../../../backend/devops/src/erp_devops/api/app.py#L96), [235-239](../../../backend/devops/src/erp_devops/api/app.py#L235), [241-247](../../../backend/devops/src/erp_devops/api/app.py#L241), [removed after 200](../../../backend/devops/src/erp_devops/api/app.py#L200) | +25 | −3 |
| [`backend/devops/src/erp_devops/api/assistant_mcp_server/__init__.py`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py) | Added | [1-186](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py#L1) | +186 | −0 |
| [`backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py`](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py) | Modified | [7](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py#L7), [14-15](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py#L14), [19](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py#L19), [25](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py#L25), [163-182](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py#L163) | +25 | −3 |
| [`backend/devops/src/erp_devops/api/lifespan.py`](../../../backend/devops/src/erp_devops/api/lifespan.py) | Modified | [13](../../../backend/devops/src/erp_devops/api/lifespan.py#L13), [21](../../../backend/devops/src/erp_devops/api/lifespan.py#L21), [24-25](../../../backend/devops/src/erp_devops/api/lifespan.py#L24), [31-32](../../../backend/devops/src/erp_devops/api/lifespan.py#L31), [39](../../../backend/devops/src/erp_devops/api/lifespan.py#L39), [41](../../../backend/devops/src/erp_devops/api/lifespan.py#L41), [47](../../../backend/devops/src/erp_devops/api/lifespan.py#L47), [49](../../../backend/devops/src/erp_devops/api/lifespan.py#L49), [54](../../../backend/devops/src/erp_devops/api/lifespan.py#L54), [94-96](../../../backend/devops/src/erp_devops/api/lifespan.py#L94) | +14 | −4 |
| [`backend/devops/src/erp_devops/api/mcp_server/__init__.py`](../../../backend/devops/src/erp_devops/api/mcp_server/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/devops/src/erp_devops/api/mcp_server/mcp_server.py`](../../../backend/devops/src/erp_devops/api/mcp_server/mcp_server.py) | Added | [1-36](../../../backend/devops/src/erp_devops/api/mcp_server/mcp_server.py#L1) | +36 | −0 |
| [`backend/devops/src/erp_devops/api/mounted_app/__init__.py`](../../../backend/devops/src/erp_devops/api/mounted_app/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/devops/src/erp_devops/api/mounted_app/mounted_app.py`](../../../backend/devops/src/erp_devops/api/mounted_app/mounted_app.py) | Added | [1-37](../../../backend/devops/src/erp_devops/api/mounted_app/mounted_app.py#L1) | +37 | −0 |
| [`backend/devops/src/erp_devops/api/tool_runner/__init__.py`](../../../backend/devops/src/erp_devops/api/tool_runner/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/devops/src/erp_devops/api/tool_runner/tool_runner.py`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py) | Added | [1-395](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L1) | +395 | −0 |
| [`backend/devops/tests/api/a2a_agent/conftest.py`](../../../backend/devops/tests/api/a2a_agent/conftest.py) | Added | [1-33](../../../backend/devops/tests/api/a2a_agent/conftest.py#L1) | +33 | −0 |
| [`backend/devops/tests/api/a2a_agent/helpers.py`](../../../backend/devops/tests/api/a2a_agent/helpers.py) | Added | [1-129](../../../backend/devops/tests/api/a2a_agent/helpers.py#L1) | +129 | −0 |
| [`backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py`](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py) | Added | [1-40](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py#L1) | +40 | −0 |
| [`backend/devops/tests/api/a2a_agent/test_a2a_agent_messages.py`](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_messages.py) | Added | [1-83](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_messages.py#L1) | +83 | −0 |
| [`backend/devops/tests/api/a2a_agent/test_a2a_agent_rights.py`](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_rights.py) | Added | [1-46](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_rights.py#L1) | +46 | −0 |
| [`backend/devops/tests/api/a2a_agent/test_a2a_agent_wiring.py`](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_wiring.py) | Added | [1-28](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_wiring.py#L1) | +28 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/conftest.py`](../../../backend/devops/tests/api/assistant_mcp_server/conftest.py) | Added | [1-27](../../../backend/devops/tests/api/assistant_mcp_server/conftest.py#L1) | +27 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/helpers.py`](../../../backend/devops/tests/api/assistant_mcp_server/helpers.py) | Added | [1-127](../../../backend/devops/tests/api/assistant_mcp_server/helpers.py#L1) | +127 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_confirmation.py`](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_confirmation.py) | Added | [1-44](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_confirmation.py#L1) | +44 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tool_calls.py`](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tool_calls.py) | Added | [1-52](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tool_calls.py#L1) | +52 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py`](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py) | Added | [1-63](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py#L1) | +63 | −0 |
| [`backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_wiring.py`](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_wiring.py) | Added | [1-30](../../../backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_wiring.py#L1) | +30 | −0 |
| [`backend/devops/tests/api/mcp_server/mcp_server_no_tool.py`](../../../backend/devops/tests/api/mcp_server/mcp_server_no_tool.py) | Added | [1-11](../../../backend/devops/tests/api/mcp_server/mcp_server_no_tool.py#L1) | +11 | −0 |
| [`backend/devops/tests/api/mcp_server/test_mcp_server.py`](../../../backend/devops/tests/api/mcp_server/test_mcp_server.py) | Added | [1-20](../../../backend/devops/tests/api/mcp_server/test_mcp_server.py#L1) | +20 | −0 |
| [`backend/devops/tests/api/mounted_app/mounted_app_minimal.py`](../../../backend/devops/tests/api/mounted_app/mounted_app_minimal.py) | Added | [1-11](../../../backend/devops/tests/api/mounted_app/mounted_app_minimal.py#L1) | +11 | −0 |
| [`backend/devops/tests/api/mounted_app/test_mounted_app.py`](../../../backend/devops/tests/api/mounted_app/test_mounted_app.py) | Added | [1-21](../../../backend/devops/tests/api/mounted_app/test_mounted_app.py#L1) | +21 | −0 |
| [`backend/devops/tests/api/tool_runner/helpers.py`](../../../backend/devops/tests/api/tool_runner/helpers.py) | Added | [1-100](../../../backend/devops/tests/api/tool_runner/helpers.py#L1) | +100 | −0 |
| [`backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py) | Added | [1-84](../../../backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py#L1) | +84 | −0 |
| [`backend/devops/tests/api/tool_runner/test_tool_runner_requests.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_requests.py) | Added | [1-67](../../../backend/devops/tests/api/tool_runner/test_tool_runner_requests.py#L1) | +67 | −0 |
| [`backend/devops/tests/api/tool_runner/test_tool_runner_rights.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_rights.py) | Added | [1-79](../../../backend/devops/tests/api/tool_runner/test_tool_runner_rights.py#L1) | +79 | −0 |
| [`backend/devops/tests/api/tool_runner/test_tool_runner_schema.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_schema.py) | Added | [1-48](../../../backend/devops/tests/api/tool_runner/test_tool_runner_schema.py#L1) | +48 | −0 |
| [`backend/models/README.md`](../../../backend/models/README.md) | Modified | [72](../../../backend/models/README.md#L72), [78-79](../../../backend/models/README.md#L78), [128-136](../../../backend/models/README.md#L128), [159-162](../../../backend/models/README.md#L159), [331](../../../backend/models/README.md#L331), [340](../../../backend/models/README.md#L340), [344](../../../backend/models/README.md#L344) | +19 | −6 |
| [`backend/models/src/erp_models/catalogs/assistant/__init__.py`](../../../backend/models/src/erp_models/catalogs/assistant/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool/__init__.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool/enums.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool/enums.py) | Added | [1-19](../../../backend/models/src/erp_models/catalogs/assistant/tool/enums.py#L1) | +19 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool/exceptions/__init__.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool/exceptions/__init__.py) | Added | [1-19](../../../backend/models/src/erp_models/catalogs/assistant/tool/exceptions/__init__.py#L1) | +19 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool/exceptions/assistant_tool_exceptions.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool/exceptions/assistant_tool_exceptions.py) | Added | [1-30](../../../backend/models/src/erp_models/catalogs/assistant/tool/exceptions/assistant_tool_exceptions.py#L1) | +30 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool/tool.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool/tool.py) | Added | [1-176](../../../backend/models/src/erp_models/catalogs/assistant/tool/tool.py#L1) | +176 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool_catalog/__init__.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/__init__.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/__init__.py) | Added | [1-15](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/__init__.py#L1) | +15 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/assistant_tool_catalog_exceptions.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/assistant_tool_catalog_exceptions.py) | Added | [1-22](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/exceptions/assistant_tool_catalog_exceptions.py#L1) | +22 | −0 |
| [`backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py) | Added | [1-148](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py#L1) | +148 | −0 |
| [`backend/models/src/erp_models/outputs/assistant_tool_outcome/__init__.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/outputs/assistant_tool_outcome/assistant_tool_outcome.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/assistant_tool_outcome.py) | Added | [1-178](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/assistant_tool_outcome.py#L1) | +178 | −0 |
| [`backend/models/src/erp_models/outputs/assistant_tool_outcome/enums.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/enums.py) | Added | [1-23](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/enums.py#L1) | +23 | −0 |
| [`backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/__init__.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/__init__.py) | Added | [1-19](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/__init__.py#L1) | +19 | −0 |
| [`backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/assistant_tool_outcome_exceptions.py`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/assistant_tool_outcome_exceptions.py) | Added | [1-30](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/exceptions/assistant_tool_outcome_exceptions.py#L1) | +30 | −0 |
| [`backend/models/src/erp_models/schema/requests/assistant/__init__.py`](../../../backend/models/src/erp_models/schema/requests/assistant/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/schema/requests/assistant/tool_call/__init__.py`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/__init__.py`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/__init__.py) | Added | [1-19](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/__init__.py#L1) | +19 | −0 |
| [`backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/assistant_tool_call_exceptions.py`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/assistant_tool_call_exceptions.py) | Added | [1-30](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/exceptions/assistant_tool_call_exceptions.py#L1) | +30 | −0 |
| [`backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py) | Added | [1-147](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py#L1) | +147 | −0 |
| [`backend/models/tests/catalogs/assistant/tool/test_enums.py`](../../../backend/models/tests/catalogs/assistant/tool/test_enums.py) | Added | [1-32](../../../backend/models/tests/catalogs/assistant/tool/test_enums.py#L1) | +32 | −0 |
| [`backend/models/tests/catalogs/assistant/tool/test_tool.py`](../../../backend/models/tests/catalogs/assistant/tool/test_tool.py) | Added | [1-144](../../../backend/models/tests/catalogs/assistant/tool/test_tool.py#L1) | +144 | −0 |
| [`backend/models/tests/catalogs/assistant/tool_catalog/test_tool_catalog.py`](../../../backend/models/tests/catalogs/assistant/tool_catalog/test_tool_catalog.py) | Added | [1-174](../../../backend/models/tests/catalogs/assistant/tool_catalog/test_tool_catalog.py#L1) | +174 | −0 |
| [`backend/models/tests/outputs/assistant_tool_outcome/test_assistant_tool_outcome.py`](../../../backend/models/tests/outputs/assistant_tool_outcome/test_assistant_tool_outcome.py) | Added | [1-113](../../../backend/models/tests/outputs/assistant_tool_outcome/test_assistant_tool_outcome.py#L1) | +113 | −0 |
| [`backend/models/tests/outputs/assistant_tool_outcome/test_enums.py`](../../../backend/models/tests/outputs/assistant_tool_outcome/test_enums.py) | Added | [1-26](../../../backend/models/tests/outputs/assistant_tool_outcome/test_enums.py#L1) | +26 | −0 |
| [`backend/models/tests/schema/requests/assistant/tool_call/test_tool_call.py`](../../../backend/models/tests/schema/requests/assistant/tool_call/test_tool_call.py) | Added | [1-91](../../../backend/models/tests/schema/requests/assistant/tool_call/test_tool_call.py#L1) | +91 | −0 |
| [`docs/technical/interfaces/a2a.md`](../../../docs/technical/interfaces/a2a.md) | Modified | [3-4](../../../docs/technical/interfaces/a2a.md#L3), [8-20](../../../docs/technical/interfaces/a2a.md#L8), [42](../../../docs/technical/interfaces/a2a.md#L42) | +16 | −4 |
| [`docs/technical/interfaces/mcp.md`](../../../docs/technical/interfaces/mcp.md) | Modified | [3-4](../../../docs/technical/interfaces/mcp.md#L3), [8-23](../../../docs/technical/interfaces/mcp.md#L8), [46](../../../docs/technical/interfaces/mcp.md#L46) | +19 | −4 |
| [`tests/conventions/helpers.py`](../../../tests/conventions/helpers.py) | Modified | [146](../../../tests/conventions/helpers.py#L146), [171](../../../tests/conventions/helpers.py#L171) | +2 | −2 |
| **66 files** | | | **+3932** | **−27** |
<!-- /changes -->

- [`backend/models/src/erp_models/catalogs/assistant/`](../../../backend/models/src/erp_models/catalogs/assistant/) and its tests: `AssistantTool` with `ToolEffect` ([`tool.py:22`](../../../backend/models/src/erp_models/catalogs/assistant/tool/tool.py#L22)) and `AssistantToolCatalog` ([`tool_catalog.py:20`](../../../backend/models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py#L20)): the data the tools are built from.
- [`backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py`](../../../backend/models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py) and [`outputs/assistant_tool_outcome/`](../../../backend/models/src/erp_models/outputs/assistant_tool_outcome/): the call and its outcome, shared by both doors.
- [`backend/devops/conf/catalogs/assistant-tools.yaml`](../../../backend/devops/conf/catalogs/assistant-tools.yaml): 41 tool names (`name:` entries) and the two excluded operations.
- [`backend/devops/src/erp_devops/api/tool_runner/tool_runner.py`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py): the one place that checks, confirms and calls.
- [`assistant_mcp_server.py`](../../../backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py), [`a2a_agent.py`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py), [`mcp_server.py`](../../../backend/devops/src/erp_devops/api/mcp_server/mcp_server.py), [`mounted_app.py`](../../../backend/devops/src/erp_devops/api/mounted_app/mounted_app.py): the two doors and their bases.
- [`copy_mcp_server.py`](../../../backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py), [`app.py`](../../../backend/devops/src/erp_devops/api/app.py), [`lifespan.py`](../../../backend/devops/src/erp_devops/api/lifespan.py): the copy server moves onto `McpServer` and gains `call_tool`, and the new mounts are wired.
- [`backend/devops/tests/api/`](../../../backend/devops/tests/api/) (`a2a_agent`, `assistant_mcp_server`, `mcp_server`, `mounted_app`, `tool_runner`) and [`backend/models/tests/`](../../../backend/models/tests/): tests written first.
- [`tests/conventions/helpers.py`](../../../tests/conventions/helpers.py): the `assistant` folder joins the domain folders the conventions know.
- [`backend/devops/README.md`](../../../backend/devops/README.md) (lines [649-708](../../../backend/devops/README.md#L649-L708) and the layout tree from [790](../../../backend/devops/README.md#L790)) and [`backend/models/README.md`](../../../backend/models/README.md) (lines [72](../../../backend/models/README.md#L72), [78-79](../../../backend/models/README.md#L78-L79), [128](../../../backend/models/README.md#L128) and [340](../../../backend/models/README.md#L340)): the new folders and the mechanism.
- [`docs/technical/interfaces/mcp.md`](../../../docs/technical/interfaces/mcp.md) and [`a2a.md`](../../../docs/technical/interfaces/a2a.md): the "Today" sections say what is built.

## 🧪 How to test it

```bash
uv run --package erp-devops pytest backend/devops/tests/api -n 2
uv run --package erp-models pytest backend/models/tests/catalogs/assistant backend/models/tests/outputs/assistant_tool_outcome backend/models/tests/schema/requests/assistant -n 2
uv run pytest tests/conventions -n 2
```

## 🔗 Evidence

- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): all checks passed.
- [mypy](tests-evidences/mypy.txt): no issues found in 905 source files.
- [pytest devops](tests-evidences/pytest-backend-devops.txt): 1981 passed. [pytest models](tests-evidences/pytest-backend-models.txt): 5211 passed. [repository tests](tests-evidences/pytest.txt): 6505 passed.
- [Playwright devops](tests-evidences/playwright-frontend-devops.txt): 1888 passed, 2 skipped.
- [READMEs check](tests-evidences/readmes.txt): from before the README fixes of round 2.
- [Ticket references](tests-evidences/ticket-refs.txt), [onto develop](tests-evidences/onto-develop.txt), [Docker build](tests-evidences/docker-build-backend-devops.txt), [Trivy](tests-evidences/trivy-backend-devops.txt).

## 📝 Assumptions accepted

None.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`tool_runner.py`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L370) and [`test_tool_runner_rights.py`](../../../backend/devops/tests/api/tool_runner/test_tool_runner_rights.py) | `invoke` runs a write as soon as the call carries `confirmed: true`. That flag can arrive on the first call, so the model or client can confirm for the user and no confirmation-needed step happens. The approved plan chose this two-call design, so it does not block this ticket. Before the in-app assistant uses it (F3, P3), make the confirmation-needed outcome return a signed, single-use, short-lived token bound to the tool, its arguments, the role and the company, and require it on the second call. Add a test showing a first call with `confirmed: true` still answers confirmation-needed. Irreversible tools such as `request-vote-withdraw` should be finished by the user's own click (BR-F3-34). |
| [`tool_runner.py`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py), [`mcp.md`](../../../docs/technical/interfaces/mcp.md) and [`a2a.md`](../../../docs/technical/interfaces/a2a.md) | Tool calls and A2A tasks only go to the application log, without the caller. Record each call in the service's audit trail with its role and company, or have the design pages say "logged" and not "audited". |
| [`a2a_agent.py`](../../../backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py#L213) and [`test_a2a_agent_card.py`](../../../backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py) | `serve_card` lists every catalogued skill, the maintainer-only ones included, to any caller, even one without a role. Calls are still refused, but the card shows the maintainer tool names. Filter the skills by the caller's role, as `list_tools` does, or list only the customer skills on the public card. |
| [`test_copy_mcp_server.py`](../../../backend/devops/tests/api/copy_mcp_server/test_copy_mcp_server.py) | The new `CopyMcpServer.call_tool` has no test, including its branch that raises `ToolError` for a result that is not a `CallToolResult`. Add tests for a served tool and a refused tool. |
| [`tool_runner.py`](../../../backend/devops/src/erp_devops/api/tool_runner/tool_runner.py#L217) | `_problem` rebuilds the whole input schema, with the `$ref` rewrite and the `$defs` walk, on every call, and `tools/list` does it for every tool on every listing. Cache the schema and the description per tool name, since the OpenAPI document does not change once the application is built. |
| [`readmes.txt`](tests-evidences/readmes.txt) | It was not re-run after the README fixes, so it shows the check from before them. The fix changed only prose, so the graphs need no redraw. Re-run `readmes.py check` at finish. |
