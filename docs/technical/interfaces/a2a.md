# A2A

SimpleERP as an A2A agent and as a caller of outside agents: skills, discovery, trust, rights (T6). The devops agents
are served as one A2A agent of the hosted edition today; the rest of the target is not built yet.

## Today

The devops agents are one A2A agent of the hosted edition, mounted at `/a2a`, as [D412](../../specs/06-decisions/technical/d412-a2a-agents.md) sets out.

- **Discovery.** The agent card is at `/a2a/.well-known/agent-card.json`. It lists one skill per catalogued tool of
  `conf/catalogs/assistant-tools.yaml`.
- **Tasks.** `message/send` runs over JSON-RPC at `/a2a/`. Each task runs through the same tools and rules as the
  [MCP tools](mcp.md), with the caller's role and company from the request headers, never from the message. A task
  never runs across companies.
- **Confirmation.** A write answers `input-required` until it is confirmed, and runs only once the caller sends the
  confirmation.
- **Audit.** Each task is logged with its skill and its state.

The use of the assistant is set out in [BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
and [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md).

## Target design (specified in GH-2, not built yet)

**SimpleERP as an A2A agent (D412).** Agent cards published per business domain (sales, purchasing, accounting, HR,
support, what-if), each listing skills built from the specified use cases. Each A2A agent is a pod behind a Kubernetes
Service, autoscaled by KEDA, like the MCP servers. Tasks run with the caller's OAuth token and rights; long tasks are
streamed and resumable on the workflow engine.

**Calling outside agents.** Administrators allow-list outside agents per role, by their agent card; a delegated task
carries only the rights it needs, its budget (F22) and a time limit; results are untrusted content; every exchange is
audited.

**Trust.** Agent cards are signed; every call uses OAuth 2; known partner agents (an IT provider's platform, the hosted
edition's services) also use mutual TLS; no agent acts across companies.

**One set of rules.** The in-app assistant (F3), support agents (F16), the feature factory (F19), the hosted support
assistant (F20), the what-if assistant (F23) and outside agents all act through the same MCP tools and A2A skills, under
the same rights, confirmations, budgets and audit.

Decided in [D412](../../specs/06-decisions/technical/d412-a2a-agents.md).

Last reviewed: 2026-12-08 (GH-2, T1.27)
