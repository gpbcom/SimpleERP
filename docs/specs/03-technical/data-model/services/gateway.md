🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔗 Gateway

# 🔗 Gateway

**Status:** ✅ specified

API clients, webhooks and the calls of outside agents. Schema `gateway`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-08 Agent connection](../../../02-functional/f01-administration/data/e-f01-08-agent-connection.md) | `outside_connection` | record | company | - | - | Owns the table over [E-T06-03](../../t06-mcp-and-a2a-gateway/data/e-t06-03-outside-connection.md) (fuller fields); MCP and A2A are gateway subjects |
| [E-F24-13 Webhook subscription](../../../02-functional/f24-integrations-hub/data/e-f24-13-webhook-subscription.md) | `webhook_subscription` | record | company | - | `integrations.tool_connection` | Owns the table over [E-T05-02](../../t05-api-and-webhooks/data/e-t05-02-webhook-subscription.md) (fuller fields) |
| [E-T05-01 API client](../../t05-api-and-webhooks/data/e-t05-01-api-client.md) | `api_client` | record | company | - | - | - |
| [E-T05-02 Webhook subscription](../../t05-api-and-webhooks/data/e-t05-02-webhook-subscription.md) | `gateway.webhook_subscription` | same | company | - | - | Same item by D517 |
| [E-T05-03 Webhook delivery](../../t05-api-and-webhooks/data/e-t05-03-webhook-delivery.md) | `webhook_delivery` | entry | company | - | `webhook_subscription` | - |
| [E-T05-04 Idempotency key](../../t05-api-and-webhooks/data/e-t05-04-idempotency-key.md) | `idempotency_key` | entry | company | - | `api_client` | - |
| [E-T06-01 Tool](../../t06-mcp-and-a2a-gateway/data/e-t06-01-tool.md) | `tool` | reference | installation | - | `plugins.module` | Tools shipped by modules and connectors |
| [E-T06-02 Agent card](../../t06-mcp-and-a2a-gateway/data/e-t06-02-agent-card.md) | `agent_card` | reference | installation | - | - | Published and signed by the product |
| [E-T06-03 Outside connection](../../t06-mcp-and-a2a-gateway/data/e-t06-03-outside-connection.md) | `gateway.outside_connection` | same | company | - | - | Same outside MCP server or agent |
| [E-T06-04 Tool call record](../../t06-mcp-and-a2a-gateway/data/e-t06-04-tool-call-record.md) | `tool_call` | entry | company | - | `gateway.tool` | - |

---

⬅️ [Factory](factory.md) · ⬆️ [Up](README.md) · ➡️ [HR](hr.md)
