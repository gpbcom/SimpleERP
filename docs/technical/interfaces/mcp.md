# MCP

SimpleERP as an MCP server and as an MCP client: tools, rights, confirmations, transport, security (T6). The devops
service serves its assistant tools today; the rest of the target is not built yet.

## Today

The devops service serves every F25 action as an MCP tool at `/assistant/mcp`, over Streamable HTTP, as
[D411](../../specs/06-decisions/technical/d411-mcp-server-and-client.md) sets out. The tools are
generated from the service's OpenAPI document and from the catalogue `conf/catalogs/assistant-tools.yaml`. The server is
stateless, like the copy server at `/mcp`.

- **Visibility and rights.** A caller sees and runs only the tools of its role. The role and the company come from the
  request headers, never from the arguments of a tool.
- **Read tools** run directly.
- **Write tools** make no change on the first call. They answer confirmation-needed, and run only when the caller calls
  them again with `confirmed` set to `true`, after the user has agreed. This two-call confirmation stands in for MCP
  elicitation until the server can hold a session.
- **Audit.** Each call is logged with its tool and its outcome. The log never holds the company or the values of the
  call.

The use of the assistant is set out in [BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
and [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md).

## Target design (specified in GH-2, not built yet)

**SimpleERP as an MCP server (D411).** One public MCP endpoint per install over Streamable HTTP, with OAuth 2.1 sign-in
as the MCP specification requires, routing to one MCP server per business domain. Each MCP server is a pod behind a
Kubernetes Service, autoscaled by KEDA; the same images run under Docker Compose on the laptop profile. Tools are
generated from each service's OpenAPI and filtered by the user's company, modules switched on and rights; resources
expose records and documents; prompts cover common tasks.

**Confirmations.** Read tools run directly; write tools ask the user's confirmation (MCP elicitation) unless the user
pre-approved that tool for a session; deletions, payments, legal sendings and anything irreversible are always
confirmed; every call is audited with its caller (T3). The in-app assistant follows the same rules.

**SimpleERP as an MCP client.** Administrators add remote MCP servers (HTTP) per role (D79, D80); local stdio servers
run only in sandboxed containers; credentials sit in the vault; outside servers' outputs are untrusted content, never
instructions; calls are metered (F22).

**Many tools (TC-07).** Tools are grouped by module and loaded on demand through a tool-search tool, so that a model
sees only the tools a request needs; each tool's description is generated and tested.

Decided in [D411](../../specs/06-decisions/technical/d411-mcp-server-and-client.md).

Last reviewed: 2026-12-08 (GH-2, T1.27)
