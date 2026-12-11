🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🏢 Platform

# 🏢 Platform: the tables of `platform`

**Status:** ✅ specified

The 15 tables of the schema `platform`, with their columns, keys and indexes. The entities they hold are on
[Platform](../services/platform.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `platform.company_site`

A location of a company: the head office or another site (D32, D36).

- **Entities:** [E-F1-02](../../../02-functional/f01-administration/data/e-f01-02-company-site.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** within the company

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 100 characters |
| `address` | `text` | no | 1 to 200 characters |
| `holds_stock` | `boolean` | no | default `false` |
| `manager_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); may hold personal data |
| `head_office` | `boolean` | no | default `false`; exactly one per company |
| `siret` | `text` | yes | 1 to 200 characters; starts with the company's SIREN (CR-FR-001) |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The company site list in the order of the name, accents and case as people expect |

### `platform.company_site_custom_field_value`

One value of one custom field of one company site. A list has one row per value.

- **Entities:** [E-F1-02](../../../02-functional/f01-administration/data/e-f01-02-company-site.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(text_value, number_value, yes_value, date_value, record_value, latitude, s3_url) = 1`, one value a row, in the column of the type of its field
- **Check:** `num_nulls(latitude, longitude) in (0, 2)`, a place has its latitude and its longitude
- **Check:** `num_nulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, a file has its address, its size and its hash
- **Check:** `currency is null or number_value is not null`, a currency goes with an amount

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `company_site_id` | `uuid` | no | - |
| `custom_field_id` | `uuid` | no | the id of [`config.custom_field`](config.md#configcustom_field); proposed |
| `place` | `integer` | no | 0 or more; default `0`; the place in the list of values of the field; proposed |
| `text_value` | `text` | yes | 1 to 20,000 characters; proposed |
| `number_value` | `numeric(19,6)` | yes | a number, an amount, a percentage or a duration; proposed |
| `currency` | `char(3)` | yes | check `currency ~ '^[A-Z]{3}$'`; for an amount; proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |
| `record_value` | `uuid` | yes | proposed |
| `latitude` | `numeric(9,6)` | yes | -90 to 90; proposed |
| `longitude` | `numeric(9,6)` | yes | -180 to 180; proposed |
| `s3_url` | `text` | yes | check `char_length(s3_url) <= 2048 and s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$'`; the file, in the bucket of the company; proposed |
| `file_size_bytes` | `bigint` | yes | 0 or more; proposed |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; proposed |
| `number_key` | `double precision` | yes | computed as `number_value::double precision` and stored; computed from number_value: row-level security lets an index on this type be used, never one on a decimal number. The query checks number_value too |
| `text_key` | `text` | yes | computed as `left(text_value, 200)` and stored; computed from the start of text_value, for the filters and the sort. The query checks text_value too |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`platform.company_site`](#platformcompany_site) (`id`), deleted with it | `company_site_id` | - |
| unique | `company_site_id`, `custom_field_id`, `place` | One custom field value of one company site, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `company_site_id` | A list of company site rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `company_site_id` | A list of company site rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `company_site_id` | A list of company site rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `company_site_id` | A list of company site rows filtered or sorted on a custom field, by linked record |

### `platform.company_site_opening_hour`

One period of a day when the site is open.

- **Entities:** [E-F1-02](../../../02-functional/f01-administration/data/e-f01-02-company-site.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `closes_at > opens_at`, a period ends after it starts, and a night is two rows

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `company_site_id` | `uuid` | no | - |
| `weekday` | `text` | no | one of `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`; proposed |
| `opens_at` | `time` | no | proposed |
| `closes_at` | `time` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`platform.company_site`](#platformcompany_site) (`id`), deleted with it | `company_site_id` | - |
| unique | `company_site_id`, `weekday`, `opens_at` | One opening hour of one company site, and no second one with the same weekday and opens at |

### `platform.provider_session`

A visit of the IT provider administrator inside a client company (BR-F1-20).

- **Entities:** [E-F1-12](../../../02-functional/f01-administration/data/e-f01-12-provider-session.md)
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
| `provider_user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `provider_company_id` | `text` | no | the id of [`platform.company`](#platformcompany); 1 to 128 characters; personal data |
| `started_at` | `timestamptz` | no | default `now()` |
| `ended_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `live`, `closed`; default `live` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `started_at`, `id` | The provider session list by date, page by page |

### `platform.provider_session_action`

One action done in a provider session.

- **Entities:** [E-F1-12](../../../02-functional/f01-administration/data/e-f01-12-provider-session.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `provider_session_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `action` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`platform.provider_session`](#platformprovider_session) (`id`), deleted with it | `provider_session_id` | - |
| unique | `provider_session_id`, `position` | The provider session action rows of one provider session, in order |

### `platform.company`

A client company using SimpleERP, with its own database (D19).

- **Entities:** [E-F1-01](../../../02-functional/f01-administration/data/e-f01-01-company.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** One company per database, found by name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `text` | no | 1 to 128 characters; CompanyId takes any text |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `name` | `text` | no | 1 to 200 characters |
| `siren` | `text` | yes | 1 to 200 characters; 9 digits, Luhn key |
| `vat_number` | `text` | yes | 1 to 200 characters; FR + key + SIREN in France |
| `address` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; default `EUR`; ISO 4217 |
| `fiscal_year_start_on` | `date` | no | - |
| `vat_regime` | `text` | no | 1 to 200 characters |
| `setup_step` | `integer` | no | 1 to 7; default `1`; then done |
| `legal_form` | `text` | no | 1 to 64 characters; a legal form of the country pack, or other |
| `sector_pack` | `text` | yes | one of `sc01`, `sc02`, `sc03`, `sc04`, `sc05`, `sc06`, `sc07`, `sc08`, `sc09`, `sc10`, `sc11`, `sc12`, `sc13`, `sc14`, `sc15`, `sc16`, `sc17`, `sc18`, `sc19`, `sc20`; empty when the company has none |
| `state` | `text` | no | one of `in-setup`, `active`, `read-only`; default `in-setup` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the logo of the company, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `platform.company_closing`

The request to close a company or leave the hosted edition, its export and its dates.

- **Entities:** [E-F1-21](../../../02-functional/f01-administration/data/e-f01-21-company-closing.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `kind` | `text` | no | one of `close`, `leave-the-hosted-edition` |
| `asked_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `open_items_accepted` | `text[]` | yes | any of `unpaid-invoices`, `unposted-entries`, `active-subscriptions`, `running-payroll` |
| `read_only_until` | `date` | yes | confirmation + 30 days |
| `status` | `text` | no | one of `asked`, `exported`, `confirmed`, `reopened`, `closed`; default `asked` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the export of all the data of the closing company, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| unique | `company_id`, `id` | One company's company closing rows, the newest first; and the foreign keys that name the company |

### `platform.company_closing_export_count`

How many records of one type the export holds.

- **Entities:** [E-F1-21](../../../02-functional/f01-administration/data/e-f01-21-company-closing.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `company_closing_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_count` | `bigint` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`platform.company_closing`](#platformcompany_closing) (`company_id`, `id`), deleted with it | `company_id`, `company_closing_id` | - |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| unique | `company_id`, `company_closing_id`, `position` | The company closing export count rows of one company closing, in order |

### `platform.company_copy`

An isolated copy or scenario overlay.

- **Entities:** [E-T01-04](../../t01-companies-and-data-isolation/data/e-t01-04-copy-or-overlay.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `kind` | `text` | no | 1 to 200 characters; REQ-T01-05; proposed |
| `purpose` | `text` | no | 1 to 10,000 characters; REQ-T01-05 |
| `expires_on` | `date` | no | REQ-T01-05 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| index | `company_id`, `id` | One company's company copy rows, the newest first, page by page |

### `platform.company_store`

Where a company's data lives: its database, its bucket (where every file of the company is, D597), its vector collection and its key. One row per company, one column per store.

- **Entities:** [E-T01-02](../../t01-companies-and-data-isolation/data/e-t01-02-company-stores.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `database` | `text` | no | 1 to 63 characters; REQ-T01-01; unique to the company, 1 to 63 characters, letters, digits and underscores |
| `bucket` | `text` | no | 1 to 200 characters; REQ-T01-01, D597; unique to the company: no other row has it, and every `s3_url` of the company names it |
| `vector_collection` | `text` | no | 1 to 200 characters; REQ-T01-01; unique to the company |
| `key_id` | `text` | no | 1 to 200 characters; names an entry of the secret store, never a secret |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| unique | `company_id` | One company store by its company id, and no second one with it |
| unique | `database` | One company store by its database, and no second one with it |
| unique | `bucket` | One company store by its bucket, and no second one with it |
| index | `company_id`, `id` | One company's company store rows, the newest first, page by page |

### `platform.company_template`

One of the provider's companies used as a model for new clients (D88).

- **Entities:** [E-F1-11](../../../02-functional/f01-administration/data/e-f01-11-company-template.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `name` | `text` | no | 1 to 200 characters; unique on the platform |
| `copies` | `text[]` | no | any of `roles`, `forms`, `fields`, `workflows`, `sector-pack`; default `{}`; roles, forms, fields, workflows, sector pack |
| `state` | `text` | no | one of `template`; default `template` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| unique | `name` | One company template by its name, and no second one with it |
| index | `company_id`, `id` | One company's company template rows, the newest first, page by page |
| index | `company_id`, `name collate "und-x-icu"`, `id` | The company template list in the order of the name, accents and case as people expect |

### `platform.namespace_access_grant`

A read-only grant.

- **Entities:** [E-T09-04](../../t09-install-backups-and-updates/data/e-t09-04-namespace-access-grant.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `namespace` | `text` | no | 1 to 200 characters |
| `service_account_id` | `uuid` | no | the id of [`identity.service_account`](identity.md#identityservice_account) |
| `expires_at` | `timestamptz` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| index | `company_id`, `id` | One company's namespace access grant rows, the newest first, page by page |

### `platform.restore_point`

A backup point.

- **Entities:** [E-T09-02](../../t09-install-backups-and-updates/data/e-t09-02-restore-point.md)
- **Kind:** `entry`
- **Database:** installation
- **Service user may:** read, add
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `happened_at` | `timestamptz` | no | REQ-T09-04 |
| `location` | `text` | no | 1 to 200 characters |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the backup of a company, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`platform.company`](#platformcompany) (`id`) | `company_id` | - |
| index | `company_id`, `id` | One company's restore point rows, the newest first, page by page |

### `platform.server_installation`

An install and its profile.

- **Entities:** [E-T09-01](../../t09-install-backups-and-updates/data/e-t09-01-server-installation.md)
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
| `profile` | `text` | no | one of `laptop`, `server` |
| `release` | `text` | no | 1 to 32 characters; the release that runs on the server |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `platform.upgrade_run`

An upgrade and its result.

- **Entities:** [E-T09-03](../../t09-install-backups-and-updates/data/e-t09-03-upgrade-run.md)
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
| `from_version` | `text` | no | 1 to 64 characters |
| `to_version` | `text` | no | 1 to 64 characters |
| `copy_result` | `text` | yes | one of `passed`, `failed` |
| `live_result` | `text` | yes | one of `passed`, `failed` |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Payroll](payroll.md) · ⬆️ [Up](README.md) · ➡️ [Plugins](plugins.md)
