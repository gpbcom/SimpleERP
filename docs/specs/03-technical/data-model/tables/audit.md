🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🧾 Audit

# 🧾 Audit: the tables of `audit`

**Status:** ✅ specified

The 5 tables of the schema `audit`, with their columns, keys and indexes. The entities they hold are on
[Audit](../services/audit.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `audit.ai_action_detail`

How an AI action was taken.

- **Entities:** [E-T03-02](../../t03-audit-trail/data/e-t03-02-ai-action-detail.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `audit_entry_added_at`: as its parent, so that a month leaves with it

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `audit_entry_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `ai_model_id` | `uuid` | no | the id of [`ai.ai_model`](ai.md#aiai_model); proposed |
| `tools` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `confirmed_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); proposed |
| `audit_entry_added_at` | `timestamptz` | no | the added_at of its parent, part of its key |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `audit_entry_added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`audit.audit_entry`](#auditaudit_entry) (`id`, `added_at`), deleted with it | `audit_entry_id`, `audit_entry_added_at` | - |
| unique | `audit_entry_id`, `audit_entry_added_at`, `position` | The ai action detail rows of one audit entry, in order |

### `audit.audit_entry`

One recorded action.

- **Entities:** [E-T03-01](../../t03-audit-trail/data/e-t03-01-audit-entry.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: It only grows, and holds a row for every change of every record
- **Chained:** one per company

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `actor_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); empty when the service acts by itself; proposed |
| `actor_kind` | `text` | no | one of `user`, `ai-assistant`, `service`, `outside-agent`; proposed |
| `action` | `text` | no | 1 to 64 characters; proposed |
| `record_type` | `text` | no | 1 to 64 characters; proposed |
| `record_id` | `text` | no | 1 to 128 characters; proposed |
| `request_id` | `text` | yes | 1 to 128 characters; proposed |
| `chain` | `text` | no | 1 to 64 characters; the legal sequence: one per company |
| `chain_number` | `bigint` | no | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | no | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `chain`, `chain_number`, `added_at` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `record_type`, `record_id`, `added_at` | The past of one record, in order |
| index, where `actor_id is not null` | `actor_id`, `added_at` | What one user did, by date |

### `audit.audit_entry_change`

One field that the action changed, as it was and as it is. The hash of the entry covers its rows.

- **Entities:** [E-T03-01](../../t03-audit-trail/data/e-t03-01-audit-entry.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `audit_entry_added_at`: as its parent, so that a month leaves with it
- **Check:** `before_value is distinct from after_value`, a field that did not change has no row

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `audit_entry_id` | `uuid` | no | - |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `value_kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `date-time`, `link`, `list`; proposed |
| `before_value` | `text` | yes | 1 to 20,000 characters; empty when the field was empty; proposed |
| `after_value` | `text` | yes | 1 to 20,000 characters; empty when the field is empty; proposed |
| `audit_entry_added_at` | `timestamptz` | no | the added_at of its parent, part of its key |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `audit_entry_added_at` | One row by its key |
| foreign key to [`audit.audit_entry`](#auditaudit_entry) (`id`, `added_at`), deleted with it | `audit_entry_id`, `audit_entry_added_at` | - |
| unique | `audit_entry_id`, `field`, `audit_entry_added_at` | One change of one audit entry, and no second one with the same field |
| index | `audit_entry_id`, `audit_entry_added_at`, `id` | The audit entry change rows of one audit entry, the newest first, and the deletion of that record |

### `audit.chain_checkpoint`

A verified point of a company's chain.

- **Entities:** [E-T03-03](../../t03-audit-trail/data/e-t03-03-chain-checkpoint.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `audit_entry_id` | `uuid` | no | the entry checked last, kept without a foreign key: the entry leaves with its month; proposed |
| `chain_number` | `bigint` | no | 1 or more; proposed |
| `hash` | `bytea` | no | check `octet_length(hash) = 32`; proposed |
| `checked_at` | `timestamptz` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `checked_at`, `id` | The last check of the chain |

### `audit.siem_destination`

Where the audit trail is streamed: the company's security tool.

- **Entities:** [E-F1-20](../../../02-functional/f01-administration/data/e-f01-20-siem-destination.md)
- **Kind:** `setting`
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
| `protocol` | `text` | no | one of `syslog-over-tls`, `https` |
| `status` | `text` | no | one of `off`, `on`, `failing`; default `off` |
| `last_delivered_at` | `timestamptz` | yes | - |
| `address` | `text` | no | 1 to 2,048 characters; a host and its port, or a URL |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `address` | The siem destination of one address: never two |

---

⬅️ [AI](ai.md) · ⬆️ [Up](README.md) · ➡️ [Billing](billing.md)
