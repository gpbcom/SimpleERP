🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔗 Gateway

# 🔗 Gateway: the tables of `gateway`

**Status:** ✅ specified

The 10 tables of the schema `gateway`, with their columns, keys and indexes. The entities they hold are on
[Gateway](../services/gateway.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `gateway.api_client`

An app that calls the API.

- **Entities:** [E-T05-01](../../t05-api-and-webhooks/data/e-t05-01-api-client.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `app` | `text` | no | 1 to 200 characters |
| `scopes` | `text[]` | no | 1 to 200 values |
| `limit_requests_per_minute` | `integer` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `gateway.idempotency_key`

A write's key and result.

- **Entities:** [E-T05-04](../../t05-api-and-webhooks/data/e-t05-04-idempotency-key.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `key` | `text` | no | 1 to 255 characters; proposed |
| `api_client_id` | `uuid` | no | proposed |
| `request_hash` | `bytea` | no | check `octet_length(request_hash) = 32`; the same key with another request is refused; proposed |
| `response_status` | `smallint` | no | proposed |
| `expires_at` | `timestamptz` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`gateway.api_client`](#gatewayapi_client) (`id`) | `api_client_id` | - |
| unique | `api_client_id`, `key` | The answer already given to a request sent twice |
| index | `expires_at` | The deletion of the expired keys |

### `gateway.idempotency_key_response_value`

One value of the response of one idempotency key, so that the document is built back exactly.

- **Entities:** [E-T05-04](../../t05-api-and-webhooks/data/e-t05-04-idempotency-key.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `idempotency_key_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`gateway.idempotency_key`](#gatewayidempotency_key) (`id`), deleted with it | `idempotency_key_id` | - |
| unique | `idempotency_key_id`, `path` | One response value of one idempotency key, and no second one with the same path |

### `gateway.outside_connection`

An outside MCP server or A2A agent the company's AI assistants may use (D6, D79).

- **Entities:** [E-F1-08](../../../02-functional/f01-administration/data/e-f01-08-agent-connection.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique |
| `kind` | `text` | no | one of `mcp-server`, `a2a-agent`, `outside-api` |
| `address` | `text` | no | 1 to 2,048 characters; HTTPS outside the local network |
| `credentials_key` | `text` | yes | 1 to 256 characters; the name of the entry in the vault, never the secret. stored encrypted, never shown again |
| `changes` | `text[]` | no | any of `always-ask`, `trusted`; default `{}`; always ask, trusted |
| `status` | `text` | no | one of `on`, `off`; default `off` |
| `data_categories` | `text[]` | no | any of `none`, `business-data`, `personal-data` |
| `monthly_call_cap` | `integer` | yes | per connection, and per user (D172) |
| `personal_accounts` | `boolean` | no | default `false`; users may connect their own account (D171) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One outside connection by its name, and no second one with it |
| index | `kind`, `id` | The outside connection rows filtered by kind, the newest first |

### `gateway.outside_connection_tool`

The tools of one outside connection, one row each.

- **Entities:** [E-F1-08](../../../02-functional/f01-administration/data/e-f01-08-agent-connection.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `outside_connection_id` | `uuid` | no | - |
| `tool_id` | `uuid` | no | the id of [`gateway.tool`](#gatewaytool) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `outside_connection_id`, `tool_id` | The tool rows of one outside connection, each once |
| foreign key to [`gateway.outside_connection`](#gatewayoutside_connection) (`id`), deleted with it | `outside_connection_id` | - |
| index | `tool_id`, `outside_connection_id` | The outside connection rows of one tool: the same link, read from the other side |

### `gateway.tool_call`

One tool call.

- **Entities:** [E-T06-04](../../t06-mcp-and-a2a-gateway/data/e-t06-04-tool-call-record.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: It only grows, one row per call of an agent

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `tool_id` | `uuid` | no | the id of [`gateway.tool`](#gatewaytool); personal data |
| `caller` | `text` | no | 1 to 200 characters; personal data |
| `confirmed` | `boolean` | no | personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row; personal data |
| `cost` | `numeric(19,4)` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `gateway.webhook_delivery`

One delivery attempt.

- **Entities:** [E-T05-03](../../t05-api-and-webhooks/data/e-t05-03-webhook-delivery.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: It only grows, one row per attempt

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `subscription_id` | `uuid` | no | - |
| `event_id` | `uuid` | no | - |
| `attempt` | `integer` | no | - |
| `result_status` | `integer` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`gateway.webhook_subscription`](#gatewaywebhook_subscription) (`id`) | `subscription_id` | - |
| index | `subscription_id`, `id` | The webhook delivery rows of one subscription, the newest first, and the deletion of that record |

### `gateway.webhook_subscription`

An outside endpoint that receives SimpleERP events, signed with a secret.

- **Entities:** [E-F24-13](../../../02-functional/f24-integrations-hub/data/e-f24-13-webhook-subscription.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** event

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `connection_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |
| `events` | `text[]` | no | 1 to 200 values |
| `endpoint_url` | `text` | no | 1 to 2,048 characters; https only |
| `secret_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. never shown |
| `state` | `text` | no | one of `active`, `paused`, `deleted`; default `active` |
| `failures` | `integer` | no | default `0` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `connection_id`, `id` | The webhook subscription rows of one connection, the newest first |

### `gateway.agent_card`

An A2A agent's published card.

- **Entities:** [E-T06-02](../../t06-mcp-and-a2a-gateway/data/e-t06-02-agent-card.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `domain` | `text` | no | 1 to 200 characters |
| `skills` | `text[]` | no | 1 to 200 values |
| `signature` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `gateway.tool`

An action exposed to models.

- **Entities:** [E-T06-01](../../t06-mcp-and-a2a-gateway/data/e-t06-01-tool.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `module_id` | `uuid` | no | the id of [`plugins.module`](plugins.md#pluginsmodule) |
| `name` | `text` | no | 1 to 200 characters |
| `writes` | `boolean` | no | - |
| `confirmation` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name`, `pack_version` | One tool by its pack version, and no second one with it |

---

⬅️ [Factory](factory.md) · ⬆️ [Up](README.md) · ➡️ [HR](hr.md)
