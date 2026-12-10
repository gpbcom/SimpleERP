🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🕸️ Connectors

# 🕸️ Connectors: the tables of `connectors`

**Status:** ✅ specified

The 15 tables of the schema `connectors`, with their columns, keys and indexes. The entities they hold are on
[Connectors](../services/connectors.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `connectors.connector_draft`

A connector drafted by the AI assistant for a tool outside the catalogue: its documentation, sign-in, mapping, tests and approval (D543). It differs from the catalogue connector (E-F24-01 Connector): a draft belongs to one company and becomes a connection of that company, not an entry of the catalogue unless it passes the catalogue review.

- **Entities:** [E-F24-17](../../../02-functional/f24-integrations-hub/data/e-f24-17-connector-draft.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** author

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `tool_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |
| `documentation_url` | `text` | yes | 1 to 200 characters |
| `draft_version` | `integer` | no | default `1`; next in the series |
| `sign_in` | `text` | no | one of `api-key`, `oauth`, `basic`; a value of the list |
| `direction` | `text` | no | one of `read`, `write`, `two-way`; default `read`; a value of the list |
| `built_by` | `text` | no | one of `ai-assistant`, `user`; default `ai-assistant`; the AI assistant or a user |
| `state` | `text` | no | one of `drafted`, `testing`, `failed`, `approved`, `live`, `withdrawn`; default `drafted` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; connector documentation (a file) and the draft export file, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `tool_id`, `id` | The connector draft rows of one tool, the newest first |
| index | `state`, `id` | The connector draft rows filtered by state, the newest first |

### `connectors.connector_draft_test_result`

The test results of one connector draft, in order.

- **Entities:** [E-F24-17](../../../02-functional/f24-integrations-hub/data/e-f24-17-connector-draft.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `connector_draft_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `test` | `text` | yes | 1 to 200 characters |
| `result` | `text` | yes | 1 to 200 characters |
| `detail` | `text` | yes | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`connectors.connector_draft`](#connectorsconnector_draft) (`id`), deleted with it | `connector_draft_id` | - |
| unique | `connector_draft_id`, `position` | The connector draft test result rows of one connector draft, in order |

### `connectors.connector_request`

The connector request the flow charts name with the words "Requests" (FL-F24-05). A request is an owner asking for a tool the catalogue does not connect yet; the connector factory or the maintainers build it and the owner is told when it is ready, or the request is refused with its reason. The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F24-16](../../../02-functional/f24-integrations-hub/data/e-f24-16-connector-request.md)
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
| `title` | `text` | no | 1 to 200 characters; not empty |
| `tool` | `text` | no | 1 to 200 characters; not empty |
| `need` | `text` | no | 1 to 200 characters; not empty |
| `requested_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `requested_on` | `date` | no | default `current_date`; set at the request |
| `built_by` | `text` | yes | one of `connector-factory`, `maintainers` |
| `connector_id` | `uuid` | yes | the id of [`connectors.connector`](#connectorsconnector) |
| `refusal_reason` | `text` | yes | 1 to 10,000 characters; not empty |
| `state` | `text` | no | one of `active`, `ready`, `refused`; default `active` |
| `feature_request_id` | `uuid` | yes | the id of [`factory.feature_request`](factory.md#factoryfeature_request) |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_connector_request, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `tool`, `id` | The connector request rows filtered by tool, the newest first |
| index | `requested_by_id`, `id` | The connector request rows of one requested by, the newest first |
| index | `state`, `id` | The connector request rows filtered by state, the newest first |
| index | `title collate "und-x-icu"`, `id` | The connector request list in the order of the title, accents and case as people expect |
| index, gin | `search` | Search of the connector request rows by the words of title |

### `connectors.connector_run`

One execution of a connector action (REQ-T12-10).

- **Entities:** [E-T12-04](../../t12-connectors-and-scrapers/data/e-t12-04-connector-run.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: Runs are kept 13 months
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `action` | `text` | no | 1 to 200 characters |
| `driver` | `text` | no | one of `workflow`, `agent`, `mcp-client`, `api` |
| `request_type` | `text` | yes | 1 to 64 characters |
| `request_id` | `uuid` | yes | check `(request_type is null) = (request_id is null)` |
| `mode` | `text` | no | one of `dry-run`, `live` |
| `outcome` | `text` | no | one of `done`, `refused`, `failed` |
| `evidence` | `text` | no | one of `log`, `screenshot`; secrets redacted; may hold personal data |
| `connector_action_id` | `uuid` | yes | the id of [`connectors.connector_action`](#connectorsconnector_action) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; evidence of a run: log or screenshot, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `connectors.credential`

The metadata of a secret held in the vault; the secret itself never leaves the vault (REQ-T12-08).

- **Entities:** [E-T12-02](../../t12-connectors-and-scrapers/data/e-t12-02-credential.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `handle` | `text` | no | 1 to 200 characters; unique per company |
| `kind` | `text` | no | one of `password`, `api-key`, `oauth-token`, `totp-seed`, `certificate` |
| `last_four` | `text` | yes | 1 to 200 characters |
| `connector_id` | `uuid` | no | the id of [`connectors.connector`](#connectorsconnector) |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `rotate_by_on` | `date` | yes | - |
| `key` | `text` | no | one of `customer-managed`, `platform`; default `platform` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `handle` | One credential by its handle, and no second one with it |

### `connectors.generated_connector`

A connector or scraper produced by the factory, with its evidence (REQ-T12-06).

- **Entities:** [E-T12-03](../../t12-connectors-and-scrapers/data/e-t12-03-generated-connector.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `target` | `text` | no | one of `url`, `tool` |
| `attempts` | `integer` | no | within the run's limit |
| `cost` | `numeric(19,4)` | no | within the run's budget |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `review` | `text` | no | one of `pending`, `approved`, `refused`; default `pending` |
| `target_address` | `text` | no | 1 to 2,048 characters; the URL, or the name of the tool |
| `state` | `text` | no | one of `new`, `available`; default `new` |
| `connector_id` | `uuid` | yes | the id of [`connectors.connector`](#connectorsconnector) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `connectors.generated_connector_test`

One test of the generated connector.

- **Entities:** [E-T12-03](../../t12-connectors-and-scrapers/data/e-t12-03-generated-connector.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `generated_connector_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `sandbox`, `live-probe` |
| `passed` | `boolean` | no | - |
| `evidence` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`connectors.generated_connector`](#connectorsgenerated_connector) (`id`), deleted with it | `generated_connector_id` | - |
| unique | `generated_connector_id`, `position` | The generated connector test rows of one generated connector, in order |

### `connectors.sync_state`

Where a sync stands, and its conflicts.

- **Entities:** [E-T12-06](../../t12-connectors-and-scrapers/data/e-t12-06-sync-state.md)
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
| `connection_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |
| `cursor` | `text` | no | 1 to 200 characters |
| `conflicts` | `integer` | no | default `0` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `connectors.connector`

A connection to one outside system (REQ-T12-01, REQ-T12-04).

- **Entities:** [E-T12-01](../../t12-connectors-and-scrapers/data/e-t12-01-connector.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** company

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `name` | `text` | no | 1 to 200 characters; unique |
| `category_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `api`, `browser`, `scraper`, `mail`, `voice`, `file` |
| `actions` | `text[]` | no | 200 values at most; default `{}`; REQ-T12-04 |
| `origin` | `text` | no | one of `shipped`, `plugin`, `generated` |
| `connector_version` | `text` | no | 1 to 200 characters |
| `health` | `text` | no | one of `ok`, `degraded`, `failing`, `paused`; default `ok` |
| `state` | `text` | no | one of `new`, `available`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`connectors.connector_category`](#connectorsconnector_category) (`id`) | `category_id` | - |
| unique | `name` | One connector by its name, and no second one with it |
| index | `category_id`, `id` | The connector rows of one category, the newest first, and the deletion of that record |

### `connectors.connector_action`

An action exposed as an AI assistant tool.

- **Entities:** [E-F24-09](../../../02-functional/f24-integrations-hub/data/e-f24-09-connector-action.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `connector_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `action` | `text` | no | 1 to 10,000 characters; BR-F24-04 |
| `writes` | `boolean` | no | default `false`; BR-F24-04 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`connectors.connector`](#connectorsconnector) (`id`), deleted with it | `connector_id` | - |
| unique | `connector_id`, `position` | The connector action rows of one connector, in order |

### `connectors.connector_catalogue_review`

The connector catalogue review the flow charts name with the words "Yearly review" (FL-F24-05). A review compares the default list of 50 connectors with market presence in Europe and France once a year, proposes what to keep or replace, checks the icons and publishes the list (BR-F24-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F24-15](../../../02-functional/f24-integrations-hub/data/e-f24-15-connector-catalogue-review.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `title` | `text` | no | 1 to 200 characters; not empty |
| `year` | `smallint` | no | 1,900 to 2,200; one review per year (BR-F24-06) |
| `market_data` | `text` | no | 1 to 200 characters; market presence in Europe and France |
| `icons_checked` | `boolean` | no | default `false`; yes before publishing (UC-F24-27) |
| `reviewed_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `published_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`, `published`; default `active` |
| `integration_icon_id` | `uuid` | yes | - |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_connector_catalogue_review, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`connectors.integration_icon`](#connectorsintegration_icon) (`id`) | `integration_icon_id` | - |
| index, where `integration_icon_id is not null` | `integration_icon_id`, `id` | The connector catalogue review rows of one integration icon, the newest first, and the deletion of that record |
| index | `year`, `id` | The connector catalogue review rows filtered by year, the newest first |
| index | `state`, `id` | The connector catalogue review rows filtered by state, the newest first |
| index | `title collate "und-x-icu"`, `id` | The connector catalogue review list in the order of the title, accents and case as people expect |
| index, gin | `search` | Search of the connector catalogue review rows by the words of title |

### `connectors.connector_catalogue_review_change`

The changes of one connector catalogue review, in order.

- **Entities:** [E-F24-15](../../../02-functional/f24-integrations-hub/data/e-f24-15-connector-catalogue-review.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `connector_catalogue_review_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `connector_id` | `uuid` | yes | - |
| `change` | `text` | yes | 1 to 200 characters |
| `reason` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`connectors.connector_catalogue_review`](#connectorsconnector_catalogue_review) (`id`), deleted with it | `connector_catalogue_review_id` | - |
| foreign key to [`connectors.connector`](#connectorsconnector) (`id`) | `connector_id` | - |
| unique | `connector_catalogue_review_id`, `position` | The connector catalogue review change rows of one connector catalogue review, in order |
| index, where `connector_id is not null` | `connector_id`, `id` | The connector catalogue review change rows of one connector, the newest first, and the deletion of that record |

### `connectors.connector_category`

A category of the catalogue with its fallback icon.

- **Entities:** [E-F24-11](../../../02-functional/f24-integrations-hub/data/e-f24-11-connector-category.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters; unique |
| `fallback_icon` | `text` | no | 1 to 200 characters; a Lucide icon name (D45) |
| `order` | `integer` | no | - |
| `state` | `text` | no | one of `active`, `retired`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One connector category by its name, and no second one with it |

### `connectors.connector_incident`

An outside API change or failure.

- **Entities:** [E-F24-10](../../../02-functional/f24-integrations-hub/data/e-f24-10-connector-incident.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `connector_id` | `uuid` | no | - |
| `cause` | `text` | no | 1 to 10,000 characters; BR-F24-09 |
| `state` | `text` | no | one of `flagged`, `paused`, `repaired`, `failed`; default `flagged`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`connectors.connector`](#connectorsconnector) (`id`) | `connector_id` | - |
| index | `connector_id`, `id` | The connector incident rows of one connector, the newest first, and the deletion of that record |

### `connectors.integration_icon`

The logo shown for an integration, with its variants and the terms that allow it.

- **Entities:** [E-F24-12](../../../02-functional/f24-integrations-hub/data/e-f24-12-integration-icon.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read
- **Filtered without an index:** no logo, no dark variant

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `connector_id` | `uuid` | no | - |
| `brand_terms_url` | `text` | no | 1 to 200 characters |
| `checked_on` | `date` | no | - |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; logo of an integration, with its dark variant, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `dark_variant_s3_url` | `text` | no | check `dark_variant_s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(dark_variant_s3_url) <= 2048`; logo of an integration, with its dark variant, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link |
| `dark_variant_file_size_bytes` | `bigint` | no | 0 or more |
| `dark_variant_file_sha256` | `text` | no | check `dark_variant_file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `state` | `text` | no | one of `proposed`, `approved`, `replaced`, `withdrawn`; default `proposed` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`connectors.connector`](#connectorsconnector) (`id`) | `connector_id` | - |
| index | `connector_id` | The integration icon rows of one connector, and the deletion of that record |

---

⬅️ [Configuration](config.md) · ⬆️ [Up](README.md) · ➡️ [Factory](factory.md)
