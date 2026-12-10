🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔌 Plugins

# 🔌 Plugins: the tables of `plugins`

**Status:** ✅ specified

The 5 tables of the schema `plugins`, with their columns, keys and indexes. The entities they hold are on
[Plugins](../services/plugins.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `plugins.plugin_installation`

A plugin installed in a company.

- **Entities:** [E-F14-02](../../../02-functional/f14-plugin-store/data/e-f14-02-plugin-installation.md)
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
| `plugin_id` | `uuid` | no | the id of [`store.store_listing`](store.md#storestore_listing) |
| `permissions_accepted` | `text[]` | no | 1 to 200 values |
| `state` | `text` | no | one of `active`; default `active` |
| `other_company_id` | `text` | yes | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `plugin_version_id` | `uuid` | yes | the id of [`store.plugin_version`](store.md#storeplugin_version) |
| `rollout_id` | `uuid` | yes | the id of [`store.rollout`](store.md#storerollout) |
| `trial_id` | `uuid` | yes | the id of [`store.trial`](store.md#storetrial) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `plugins.plugin_limit`

Resources a plugin may use.

- **Entities:** [E-T04-04](../../t04-plugin-runtime/data/e-t04-04-plugin-limits.md)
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
| `plugin_id` | `uuid` | no | the id of [`store.store_listing`](store.md#storestore_listing) |
| `cpu` | `numeric(19,6)` | no | REQ-T04-07; proposed |
| `memory_mb` | `integer` | no | - |
| `calls_per_minute` | `integer` | no | REQ-T04-07; proposed |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `plugin_id` | The plugin limit of one plugin: never two |

### `plugins.rollback_point`

The previous version and the data snapshot of a plugin kept before an update, for a rollback.

- **Entities:** [E-F14-20](../../../02-functional/f14-plugin-store/data/e-f14-20-rollback-point.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** installation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `plugin_installation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `point_version` | `text` | no | 1 to 200 characters; the version before the update |
| `taken_on` | `date` | no | expires 30 days after |
| `expires_on` | `date` | no | expires 30 days after |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the data snapshot of a plugin taken before an update, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `restored_at` | `timestamptz` | yes | empty until the point is restored |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`plugins.plugin_installation`](#pluginsplugin_installation) (`id`), deleted with it | `plugin_installation_id` | - |
| unique | `plugin_installation_id`, `position` | The rollback point rows of one plugin installation, in order |

### `plugins.module`

A functional module.

- **Entities:** [E-T04-01](../../t04-plugin-runtime/data/e-t04-01-module.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `code` | `text` | no | 1 to 200 characters; REQ-T04-03; proposed |
| `name` | `text` | no | 1 to 200 characters; REQ-T04-03; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code`, `pack_version` | One module by its pack version, and no second one with it |

### `plugins.module_dependency`

What a module needs.

- **Entities:** [E-F21-05](../../../02-functional/f21-onboarding-and-modules/data/e-f21-05-module-dependency.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `module_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `needs_module_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`plugins.module`](#pluginsmodule) (`id`), deleted with it | `module_id` | - |
| foreign key to [`plugins.module`](#pluginsmodule) (`id`) | `needs_module_id` | - |
| unique | `module_id`, `position` | The module dependency rows of one module, in order |
| index | `needs_module_id`, `id` | The module dependency rows of one needs module, the newest first, and the deletion of that record |

---

⬅️ [Platform](platform.md) · ⬆️ [Up](README.md) · ➡️ [Till](pos.md)
