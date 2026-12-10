🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔄 Integrations

# 🔄 Integrations: the tables of `integrations`

**Status:** ✅ specified

The 13 tables of the schema `integrations`, with their columns, keys and indexes. The entities they hold are on
[Integrations](../services/integrations.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `integrations.einvoicing_registration`

The company's registration on its e-invoicing platform and its go-live state.

- **Entities:** [E-F24-14](../../../02-functional/f24-integrations-hub/data/e-f24-14-e-invoicing-registration.md)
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
| `platform` | `text` | no | one of `super-pdp`, `b2brouter`, `afnor-adapter` |
| `test_invoice_id` | `uuid` | no | the id of [`sales.invoice`](sales.md#salesinvoice) |
| `state` | `text` | no | one of `registering`, `testing`, `live`, `failed`; default `registering` |
| `siren` | `text` | no | check `siren ~ '^[0-9]{9}$'` |
| `routing_addresses` | `text[]` | no | 1 to 200 values |
| `tool_connection_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.tool_connection`](#integrationstool_connection) (`id`) | `tool_connection_id` | - |
| index, where `tool_connection_id is not null` | `tool_connection_id`, `id` | The einvoicing registration rows of one tool connection, the newest first, and the deletion of that record |
| index | `platform`, `id` | The einvoicing registration rows filtered by platform, the newest first |
| index | `state`, `id` | The einvoicing registration rows filtered by state, the newest first |

### `integrations.export_pipeline`

A standing export of chosen records to a warehouse or file store the company owns: its fields, its masking, its destination and its schedule (D543). It differs from a sync job (E-F24-06 Sync job): the pipeline is the standing definition, and each of its runs is recorded as a sync job.

- **Entities:** [E-F24-18](../../../02-functional/f24-integrations-hub/data/e-f24-18-export-pipeline.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** records, destination, last run

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 80 characters |
| `records` | `text[]` | no | 200 values at most; default `{}`; types the owner may read |
| `schedule` | `text` | no | one of `hourly`, `daily`, `weekly`; default `daily`; a value of the list |
| `last_run_at` | `timestamptz` | yes | after the activation |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `failed`, `retired`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `credential_id` | `uuid` | yes | the id of [`connectors.credential`](connectors.md#connectorscredential) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The export pipeline list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The export pipeline rows filtered by state, the newest first |

### `integrations.export_pipeline_field_choice`

How one field leaves the company.

- **Entities:** [E-F24-18](../../../02-functional/f24-integrations-hub/data/e-f24-18-export-pipeline.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `export_pipeline_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |
| `export_as` | `text` | no | one of `clear`, `masked`, `left-out` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`integrations.export_pipeline`](#integrationsexport_pipeline) (`id`), deleted with it | `export_pipeline_id` | - |
| unique | `export_pipeline_id`, `position` | The export pipeline field choice rows of one export pipeline, in order |

### `integrations.field_mapping`

A field map with owners.

- **Entities:** [E-F24-07](../../../02-functional/f24-integrations-hub/data/e-f24-07-field-mapping.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `tool_connection_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `outside_field` | `text` | no | 1 to 200 characters |
| `erp_record_type_id` | `uuid` | yes | the id of [`config.record_type`](config.md#configrecord_type) |
| `erp_field` | `text` | no | 1 to 200 characters |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `connector_draft_id` | `uuid` | yes | the id of [`connectors.connector_draft`](connectors.md#connectorsconnector_draft) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.tool_connection`](#integrationstool_connection) (`id`), deleted with it | `tool_connection_id` | - |
| unique | `tool_connection_id`, `position` | The field mapping rows of one tool connection, in order |

### `integrations.firm_sync`

The link between the company's books and an accountant's software: the connection, the master of each period and the changes held for review (D543). It differs from a sync job (E-F24-06 Sync job): the firm sync is the standing arrangement, and each run is a sync job.

- **Entities:** [E-F24-19](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** firm, period master

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `firm_connection_id` | `uuid` | no | - |
| `last_run_at` | `timestamptz` | yes | after the set-up |
| `state` | `text` | no | one of `set-up`, `active`, `conflict`, `suspended`, `ended`; default `set-up` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.tool_connection`](#integrationstool_connection) (`id`) | `firm_connection_id` | - |
| index | `firm_connection_id`, `id` | The firm sync rows of one firm connection, the newest first, and the deletion of that record |
| index | `state`, `id` | The firm sync rows filtered by state, the newest first |

### `integrations.firm_sync_held_change`

One change made on the non-master side, held.

- **Entities:** [E-F24-19](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `firm_sync_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `journal_entry_id` | `uuid` | no | the id of [`accounting.journal_entry`](accounting.md#accountingjournal_entry) |
| `change` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`integrations.firm_sync`](#integrationsfirm_sync) (`id`), deleted with it | `firm_sync_id` | - |
| unique | `firm_sync_id`, `position` | The firm sync held change rows of one firm sync, in order |

### `integrations.firm_sync_period_master`

Who keeps the books of one period.

- **Entities:** [E-F24-19](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `firm_sync_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `master` | `text` | no | one of `company`, `firm` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`integrations.firm_sync`](#integrationsfirm_sync) (`id`), deleted with it | `firm_sync_id` | - |
| unique | `firm_sync_id`, `position` | The firm sync period master rows of one firm sync, in order |

### `integrations.firm_sync_set_by`

The set by of one firm sync, one row each.

- **Entities:** [E-F24-19](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `firm_sync_id` | `uuid` | no | - |
| `set_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `firm_sync_id`, `set_by_id` | The set by rows of one firm sync, each once |
| foreign key to [`integrations.firm_sync`](#integrationsfirm_sync) (`id`), deleted with it | `firm_sync_id` | - |
| index | `set_by_id`, `firm_sync_id` | The firm sync rows of one set by: the same link, read from the other side |

### `integrations.linked_document`

An ERP document stored in a suite.

- **Entities:** [E-F24-04](../../../02-functional/f24-integrations-hub/data/e-f24-04-linked-document.md)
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
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `record_id` | `uuid` | no | - |
| `suite_path` | `text` | no | 1 to 200 characters |
| `suite_version` | `integer` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `integrations.suite_component`

A connected component of an office suite.

- **Entities:** [E-F24-03](../../../02-functional/f24-integrations-hub/data/e-f24-03-suite-component.md)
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
| `connection_id` | `uuid` | no | - |
| `component` | `text` | no | 1 to 200 characters |
| `access` | `text` | no | one of `read`, `read-and-write`; default `read` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.tool_connection`](#integrationstool_connection) (`id`) | `connection_id` | - |
| index | `connection_id`, `id` | The suite component rows of one connection, the newest first, and the deletion of that record |

### `integrations.sync_job`

A sync or import run.

- **Entities:** [E-F24-06](../../../02-functional/f24-integrations-hub/data/e-f24-06-sync-job.md)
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
| `connection_id` | `uuid` | no | - |
| `kind` | `text` | no | 1 to 200 characters; BR-F24-07; proposed |
| `records` | `integer` | no | BR-F24-07; proposed |
| `errors` | `integer` | no | BR-F24-07; proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `export_pipeline_id` | `uuid` | yes | - |
| `firm_sync_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.tool_connection`](#integrationstool_connection) (`id`) | `connection_id` | - |
| foreign key to [`integrations.export_pipeline`](#integrationsexport_pipeline) (`id`) | `export_pipeline_id` | - |
| foreign key to [`integrations.firm_sync`](#integrationsfirm_sync) (`id`) | `firm_sync_id` | - |
| index | `connection_id`, `id` | The sync job rows of one connection, the newest first, and the deletion of that record |
| index, where `export_pipeline_id is not null` | `export_pipeline_id`, `id` | The sync job rows of one export pipeline, the newest first, and the deletion of that record |
| index, where `firm_sync_id is not null` | `firm_sync_id`, `id` | The sync job rows of one firm sync, the newest first, and the deletion of that record |

### `integrations.sync_log_entry`

One synced change or error.

- **Entities:** [E-F24-08](../../../02-functional/f24-integrations-hub/data/e-f24-08-sync-log-entry.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: It only grows, one row per record exchanged

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `job_id` | `uuid` | no | personal data |
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type); personal data |
| `record_id` | `uuid` | no | personal data |
| `change` | `text` | no | 1 to 200 characters; personal data |
| `result` | `text` | no | 1 to 200 characters; BR-F24-09; personal data; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`integrations.sync_job`](#integrationssync_job) (`id`) | `job_id` | - |
| index | `job_id`, `id` | The sync log entry rows of one job, the newest first, and the deletion of that record |

### `integrations.tool_connection`

A tool connected for a company.

- **Entities:** [E-F24-02](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md)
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
| `connector_id` | `uuid` | no | the id of [`connectors.connector`](connectors.md#connectorsconnector) |
| `scopes` | `text[]` | no | 200 values at most; default `{}`; BR-F24-02, BR-F24-10; proposed |
| `state` | `text` | no | one of `proposed`, `active`, `revoked`; default `proposed`; proposed |
| `kind` | `text` | no | 1 to 200 characters; proposed |
| `account` | `text` | no | 1 to 200 characters |
| `linked_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `provider_account_id` | `text` | no | 1 to 200 characters; as Unipile returns it |
| `linkedin_sending` | `text` | yes | one of `prepared`, `automatic`; default `prepared`; automatic only when the administrator turns it on and accepts the risk; a change applies only to the sequences started after it (D570) |
| `linkedin_search` | `text` | yes | one of `the-account-own-search`, `sales-navigator`, `recruiter`; default `the-account-own-search`; as Unipile reports it for the account (D571) |
| `daily_cap` | `integer` | yes | more than 0 |
| `weekly_cap` | `integer` | yes | more than 0 |
| `credential_id` | `uuid` | yes | the id of [`connectors.credential`](connectors.md#connectorscredential) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Identity](identity.md) · ⬆️ [Up](README.md) · ➡️ [Legal](legal.md)
