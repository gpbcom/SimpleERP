🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔎 RAG

# 🔎 RAG: the tables of `rag`

**Status:** ✅ specified

The 1 tables of the schema `rag`, with their columns, keys and indexes. The entities they hold are on
[RAG](../services/rag.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `rag.index_job`

An indexing or rebuild run.

- **Entities:** [E-T08-03](../../t08-rag-platform/data/e-t08-03-index-job.md)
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
| `kind` | `text` | no | 1 to 200 characters; REQ-T08-05; proposed |
| `state` | `text` | no | one of `waiting`, `running`, `done`, `failed`; default `waiting`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Purchasing](purchasing.md) · ⬆️ [Up](README.md) · ➡️ [Sales](sales.md)
