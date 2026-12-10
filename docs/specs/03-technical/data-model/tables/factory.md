🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🏗️ Factory

# 🏗️ Factory: the tables of `factory`

**Status:** ✅ specified

The 22 tables of the schema `factory`, with their columns, keys and indexes. The entities they hold are on
[Factory](../services/factory.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `factory.catalogue_change`

The order of one change from the fixed-price catalogue, with the price and date frozen at the time of the order (D538). It differs from a feature request (E-F19-01 Feature request): the request starts from a description and a quote, the order from a catalogue entry and a fixed price.

- **Entities:** [E-F19-17](../../../02-functional/f19-feature-factory/data/e-f19-17-catalogue-change.md)
- **Kind:** `record`
- **Database:** factory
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
| `catalogue_entry` | `text` | no | 1 to 200 characters; an entry of the catalogue |
| `area` | `text` | no | one of `forms`, `reports`, `documents`, `rules`; one of the four |
| `target` | `text` | no | 1 to 200 characters; a form, report or template of the company |
| `price_at_order` | `numeric(19,4)` | no | the catalogue price at that time |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `committed_on` | `date` | no | the order date plus the delay |
| `ordered_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `feature_request_id` | `uuid` | no | - |
| `accepted_on` | `date` | yes | set at acceptance |
| `state` | `text` | no | one of `ordered`, `building`, `ready`, `accepted`, `refused`, `cancelled`; default `ordered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the order of one change from the fixed-price catalogue, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_request_id` | - |
| index | `company_id`, `id` | One company's catalogue change rows, the newest first, page by page |
| index | `company_id`, `feature_request_id`, `committed_on`, `id` | The catalogue change rows of one feature request, by date, and the deletion of that record |
| index | `company_id`, `catalogue_entry`, `committed_on`, `id` | The catalogue change rows filtered by catalogue entry, by date |
| index | `company_id`, `area`, `committed_on`, `id` | The catalogue change rows filtered by area, by date |
| index | `company_id`, `state`, `committed_on`, `id` | The catalogue change rows filtered by state, by date |
| index | `company_id`, `accepted_on`, `committed_on`, `id` | The catalogue change rows filtered by accepted on, by date |
| index | `company_id`, `committed_on`, `id` | The catalogue change list by date, page by page |

### `factory.code_handover`

The source of a generated feature made available to its customer, with its licence and the export of its data.

- **Entities:** [E-F19-13](../../../02-functional/f19-feature-factory/data/e-f19-13-code-handover.md)
- **Kind:** `record`
- **Database:** factory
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
| `feature_id` | `uuid` | no | - |
| `handover_version_id` | `uuid` | no | - |
| `licence` | `text` | no | 1 to 200 characters; AGPL-3.0 (D377) |
| `state` | `text` | no | one of `available`, `downloaded`; default `available` |
| `source_archive_s3_url` | `text` | no | check `source_archive_s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(source_archive_s3_url) <= 2048`; the source archive of a generated feature, and the data export of the customer, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `source_archive_file_size_bytes` | `bigint` | no | 0 or more |
| `source_archive_file_sha256` | `text` | no | check `source_archive_file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `data_export_s3_url` | `text` | no | check `data_export_s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(data_export_s3_url) <= 2048`; the source archive of a generated feature, and the data export of the customer, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `data_export_file_size_bytes` | `bigint` | no | 0 or more |
| `data_export_file_sha256` | `text` | no | check `data_export_file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `handover_version_id` | - |
| index | `company_id`, `id` | One company's code handover rows, the newest first, page by page |
| index | `company_id`, `feature_id`, `id` | The code handover rows of one feature, the newest first, and the deletion of that record |
| index | `company_id`, `handover_version_id`, `id` | The code handover rows of one handover version, the newest first, and the deletion of that record |

### `factory.delivery_commitment`

The date the factory commits to deliver a feature for try-out, and its delays.

- **Entities:** [E-F19-11](../../../02-functional/f19-feature-factory/data/e-f19-11-delivery-commitment.md)
- **Kind:** `record`
- **Database:** factory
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
| `feature_request_id` | `uuid` | no | - |
| `committed_on` | `date` | no | after the approval |
| `delivered_on` | `date` | yes | - |
| `state` | `text` | no | one of `on-time`, `delayed`, `late`, `delivered`, `cancelled`; default `on-time` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_request_id` | - |
| unique | `company_id`, `id` | One company's delivery commitment rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `feature_request_id`, `committed_on`, `id` | The delivery commitment rows of one feature request, by date, and the deletion of that record |
| index | `company_id`, `state`, `committed_on`, `id` | The delivery commitment rows filtered by state, by date |
| index | `company_id`, `committed_on`, `id` | The delivery commitment list by date, page by page |

### `factory.delivery_commitment_delay`

One new date of a delivery commitment, with its reason.

- **Entities:** [E-F19-11](../../../02-functional/f19-feature-factory/data/e-f19-11-delivery-commitment.md)
- **Kind:** `line`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `delivery_commitment_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `new_on` | `date` | no | - |
| `reason` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`factory.delivery_commitment`](#factorydelivery_commitment) (`company_id`, `id`), deleted with it | `company_id`, `delivery_commitment_id` | - |
| unique | `company_id`, `delivery_commitment_id`, `position` | The delivery commitment delay rows of one delivery commitment, in order |

### `factory.factory_posting`

The accounting entry of a factory invoice, credit note, refund or payment, sent to F8.

- **Entities:** [E-F19-15](../../../02-functional/f19-feature-factory/data/e-f19-15-factory-posting.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Filtered without an index:** period

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `document_id` | `uuid` | no | the id of [`billing.usage_invoice`](billing.md#billingusage_invoice) |
| `posted_on` | `date` | yes | an open period |
| `reconciled` | `boolean` | no | default `false`; with a bank line |
| `state` | `text` | no | one of `prepared`, `posted`, `reconciled`; default `prepared` |
| `journal_entry_id` | `uuid` | yes | the id of [`accounting.journal_entry`](accounting.md#accountingjournal_entry) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's factory posting rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `document_id`, `id` | The factory posting rows of one document, the newest first |
| index | `company_id`, `state`, `id` | The factory posting rows filtered by state, the newest first |

### `factory.factory_posting_line`

One line of a factory posting.

- **Entities:** [E-F19-15](../../../02-functional/f19-feature-factory/data/e-f19-15-factory-posting.md)
- **Kind:** `line`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `factory_posting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | no | the id of [`accounting.account`](accounting.md#accountingaccount) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`factory.factory_posting`](#factoryfactory_posting) (`company_id`, `id`), deleted with it | `company_id`, `factory_posting_id` | - |
| unique | `company_id`, `factory_posting_id`, `position` | The factory posting line rows of one factory posting, in order |

### `factory.feature_check_report`

Automatic check results.

- **Entities:** [E-F19-05](../../../02-functional/f19-feature-factory/data/e-f19-05-feature-check-report.md)
- **Kind:** `entry`
- **Database:** factory
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `version_id` | `uuid` | no | - |
| `check_name` | `text` | no | one of `tests`, `conventions`, `licences`, `vulnerabilities`, `declared-permissions`, `no-closed-code` |
| `result` | `text` | no | 1 to 200 characters; BR-F19-05; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `version_id` | - |
| index | `company_id`, `id` | One company's feature check report rows, the newest first, page by page |
| index | `company_id`, `version_id`, `id` | The feature check report rows of one version, the newest first, and the deletion of that record |

### `factory.feature_defect`

The feature defect the flow charts name with the words "defect", "defects" (FL-F19-03, FL-F19-06). A defect is a bug the administrator reports on an installed feature; a fix is generated, checked and released, and a defect not fixed within 10 business days credits the month (BR-F19-16). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F19-16](../../../02-functional/f19-feature-factory/data/e-f19-16-feature-defect.md)
- **Kind:** `record`
- **Database:** factory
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
| `title` | `text` | no | 1 to 200 characters; not empty |
| `feature_id` | `uuid` | no | - |
| `description` | `text` | no | 1 to 10,000 characters; not empty |
| `reported_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `reported_on` | `date` | no | default `current_date`; set at the report |
| `fix_limit_on` | `date` | no | the report date plus 10 business days (BR-F19-16) |
| `details_asked` | `text` | yes | 1 to 10,000 characters; set when the defect cannot be reproduced |
| `fix_version_id` | `uuid` | yes | - |
| `fixed_on` | `date` | yes | on or after the report date |
| `refund_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`, `fixed`, `credited`; default `active` |
| `feature_subscription_id` | `uuid` | yes | - |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, '') \|\| ' ' \|\| coalesce(description, ''))` and stored; computed from title, description and stored. Read through the function find_feature_defect, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `fix_version_id` | - |
| foreign key to [`factory.feature_refund`](#factoryfeature_refund) (`company_id`, `id`) | `company_id`, `refund_id` | - |
| foreign key to [`factory.feature_subscription`](#factoryfeature_subscription) (`company_id`, `id`) | `company_id`, `feature_subscription_id` | - |
| index | `company_id`, `id` | One company's feature defect rows, the newest first, page by page |
| index | `company_id`, `feature_id`, `reported_on`, `id` | The feature defect rows of one feature, by date, and the deletion of that record |
| index, where `fix_version_id is not null` | `company_id`, `fix_version_id`, `reported_on`, `id` | The feature defect rows of one fix version, by date, and the deletion of that record |
| index, where `refund_id is not null` | `company_id`, `refund_id`, `reported_on`, `id` | The feature defect rows of one refund, by date, and the deletion of that record |
| index, where `feature_subscription_id is not null` | `company_id`, `feature_subscription_id`, `reported_on`, `id` | The feature defect rows of one feature subscription, by date, and the deletion of that record |
| index | `company_id`, `state`, `reported_on`, `id` | The feature defect rows filtered by state, by date |
| index | `company_id`, `fix_limit_on`, `reported_on`, `id` | The feature defect rows filtered by fix limit on, by date |
| index | `company_id`, `title collate "und-x-icu"`, `id` | The feature defect list in the order of the title, accents and case as people expect |
| index | `company_id`, `description`, `reported_on`, `id` | The feature defect rows filtered by description, by date |
| index | `company_id`, `reported_on`, `id` | The feature defect list by date, page by page |
| index, gin | `search` | Search of the feature defect rows by the words of title, description |

### `factory.feature_promotion`

A feature offered to every hosted customer.

- **Entities:** [E-F19-07](../../../02-functional/f19-feature-factory/data/e-f19-07-feature-promotion.md)
- **Kind:** `record`
- **Database:** factory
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
| `feature_id` | `uuid` | no | - |
| `terms_accepted_on` | `date` | no | BR-F19-10 |
| `status` | `text` | no | one of `started`, `submitted`, `listed`, `refused`; default `started`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| unique | `company_id`, `id` | One company's feature promotion rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `feature_id`, `terms_accepted_on`, `id` | The feature promotion rows of one feature, by date, and the deletion of that record |
| index | `company_id`, `terms_accepted_on`, `id` | The feature promotion list by date, page by page |

### `factory.feature_refund`

A credit or a closing without charge for a feature that failed acceptance or was unusable.

- **Entities:** [E-F19-12](../../../02-functional/f19-feature-factory/data/e-f19-12-feature-refund.md)
- **Kind:** `document`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `proposed`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `feature_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `closed-without-charge`, `month-credited` |
| `period_month` | `date` | yes | check `extract(day from period_month) = 1` |
| `amount` | `numeric(19,4)` | no | default `300.00`; excluding VAT |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `credit_note_id` | `uuid` | yes | the id of [`billing.usage_invoice`](billing.md#billingusage_invoice) |
| `state` | `text` | no | one of `proposed`, `issued`, `refused`; default `proposed` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_subscription`](#factoryfeature_subscription) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| unique | `company_id`, `id` | One company's feature refund rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `feature_id`, `period_month`, `id` | The feature refund rows of one feature, by date, and the deletion of that record |
| index | `company_id`, `period_month`, `id` | The feature refund list by date, page by page |

### `factory.feature_request`

A need described to the chatbot.

- **Entities:** [E-F19-01](../../../02-functional/f19-feature-factory/data/e-f19-01-feature-request.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `description` | `text` | no | 1 to 10,000 characters; BR-F19-03 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's feature request rows, the newest first; and the foreign keys that name the company |

### `factory.feature_specification`

The agreed specification.

- **Entities:** [E-F19-02](../../../02-functional/f19-feature-factory/data/e-f19-02-feature-specification.md)
- **Kind:** `document`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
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
| `request_id` | `uuid` | no | - |
| `approved` | `boolean` | no | default `false`; BR-F19-03 |
| `state` | `text` | no | one of `draft`, `approved`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the agreed specification of a feature, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| unique | `company_id`, `id` | One company's feature specification rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `request_id`, `id` | The feature specification rows of one request, the newest first, and the deletion of that record |

### `factory.feature_specification_data_item`

One kind of data of the feature.

- **Entities:** [E-F19-02](../../../02-functional/f19-feature-factory/data/e-f19-02-feature-specification.md)
- **Kind:** `line`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `feature_specification_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`factory.feature_specification`](#factoryfeature_specification) (`company_id`, `id`), deleted with it | `company_id`, `feature_specification_id` | - |
| unique | `company_id`, `feature_specification_id`, `position` | The feature specification data item rows of one feature specification, in order |

### `factory.feature_specification_screen`

One screen of the feature.

- **Entities:** [E-F19-02](../../../02-functional/f19-feature-factory/data/e-f19-02-feature-specification.md)
- **Kind:** `line`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `feature_specification_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`factory.feature_specification`](#factoryfeature_specification) (`company_id`, `id`), deleted with it | `company_id`, `feature_specification_id` | - |
| unique | `company_id`, `feature_specification_id`, `position` | The feature specification screen rows of one feature specification, in order |

### `factory.feature_specification_use_case`

One use case of the feature.

- **Entities:** [E-F19-02](../../../02-functional/f19-feature-factory/data/e-f19-02-feature-specification.md)
- **Kind:** `line`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `feature_specification_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`factory.feature_specification`](#factoryfeature_specification) (`company_id`, `id`), deleted with it | `company_id`, `feature_specification_id` | - |
| unique | `company_id`, `feature_specification_id`, `position` | The feature specification use case rows of one feature specification, in order |

### `factory.feature_subscription`

A feature billed monthly.

- **Entities:** [E-F19-03](../../../02-functional/f19-feature-factory/data/e-f19-03-feature-subscription.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `feature_id` | `uuid` | no | - |
| `price` | `numeric(19,4)` | no | BR-F19-09 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `started_on` | `date` | no | - |
| `ended_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| unique | `company_id`, `id` | One company's feature subscription rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `feature_id`, `started_on`, `id` | The feature subscription rows of one feature, by date, and the deletion of that record |
| index | `company_id`, `started_on`, `id` | The feature subscription list by date, page by page |

### `factory.feature_withdrawal`

A feature withdrawn.

- **Entities:** [E-F19-10](../../../02-functional/f19-feature-factory/data/e-f19-10-feature-withdrawal.md)
- **Kind:** `record`
- **Database:** factory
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
| `feature_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 10,000 characters; BR-F19-13 |
| `dated_on` | `date` | no | BR-F19-13 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| index | `company_id`, `id` | One company's feature withdrawal rows, the newest first, page by page |
| index | `company_id`, `feature_id`, `dated_on`, `id` | The feature withdrawal rows of one feature, by date, and the deletion of that record |
| index | `company_id`, `dated_on`, `id` | The feature withdrawal list by date, page by page |

### `factory.funding_pledge`

One company's pledge towards a co-funded feature, with its amount and its state (D538). It differs from the feature subscription (E-F19-03 Feature subscription): a subscription is a monthly price after acceptance, a pledge is a one-off promise before the build.

- **Entities:** [E-F19-18](../../../02-functional/f19-feature-factory/data/e-f19-18-funding-pledge.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Filtered without an index:** pledger

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `feature_request_id` | `uuid` | no | - |
| `amount` | `numeric(19,4)` | no | at least the lowest pledge |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `goal_amount` | `numeric(19,4)` | no | the feature's quote |
| `deadline_on` | `date` | no | at most 90 days after the opening |
| `pledged_on` | `date` | no | not in the future |
| `charged_on` | `date` | yes | set when the goal is met |
| `invoice_id` | `uuid` | yes | the id of [`billing.usage_invoice`](billing.md#billingusage_invoice) |
| `state` | `text` | no | one of `pledged`, `charged`, `lapsed`, `withdrawn`, `refunded`; default `pledged` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_request_id` | - |
| index | `company_id`, `id` | One company's funding pledge rows, the newest first, page by page |
| index | `company_id`, `feature_request_id`, `deadline_on`, `id` | The funding pledge rows of one feature request, by date, and the deletion of that record |
| index | `company_id`, `state`, `deadline_on`, `id` | The funding pledge rows filtered by state, by date |
| index | `company_id`, `charged_on`, `deadline_on`, `id` | The funding pledge rows filtered by charged on, by date |
| index | `company_id`, `deadline_on`, `id` | The funding pledge list by date, page by page |

### `factory.maintenance_plan`

The maintenance plan of one feature, with its monthly price, what it covers and its state (D538). It differs from the feature subscription (E-F19-03 Feature subscription): the subscription is the monthly price of a feature and already includes its upkeep; the plan is for features that were paid once or whose source was taken.

- **Entities:** [E-F19-19](../../../02-functional/f19-feature-factory/data/e-f19-19-feature-maintenance-plan.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Filtered without an index:** price (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `feature_id` | `uuid` | no | - |
| `origin` | `text` | no | one of `fixed-price`, `co-funded`, `source`; one of the three |
| `price` | `numeric(19,4)` | no | from the price catalogue |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `covers` | `text[]` | no | any of `upgrades`, `security-fixes`; default `{}`; both |
| `started_on` | `date` | yes | the day after subscribing |
| `ends_on` | `date` | yes | set when cancelled: the end of the month |
| `next_upgrade_plugin_version_id` | `uuid` | yes | - |
| `next_upgrade_on` | `date` | yes | from the release plan |
| `state` | `text` | no | one of `offered`, `active`, `declined`, `ending`, `ended`; default `offered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `next_upgrade_plugin_version_id` | - |
| index | `company_id`, `id` | One company's maintenance plan rows, the newest first, page by page |
| index | `company_id`, `feature_id`, `next_upgrade_on`, `id` | The maintenance plan rows of one feature, by date, and the deletion of that record |
| index, where `next_upgrade_plugin_version_id is not null` | `company_id`, `next_upgrade_plugin_version_id`, `next_upgrade_on`, `id` | The maintenance plan rows of one next upgrade plugin version, by date, and the deletion of that record |
| index | `company_id`, `origin`, `next_upgrade_on`, `id` | The maintenance plan rows filtered by origin, by date |
| index | `company_id`, `state`, `next_upgrade_on`, `id` | The maintenance plan rows filtered by state, by date |
| index | `company_id`, `next_upgrade_on`, `id` | The maintenance plan list by date, page by page |

### `factory.plugin_version`

The generated code, tests and signature.

- **Entities:** [E-F19-04](../../../02-functional/f19-feature-factory/data/e-f19-04-generated-plugin-version.md)
- **Kind:** `document`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `generated`, `checked`, `reviewed`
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
| `feature_id` | `uuid` | no | - |
| `tests` | `text[]` | no | 200 values at most; default `{}`; BR-F19-05; proposed |
| `signature` | `text` | no | 1 to 10,000 characters; BR-F19-05 |
| `release` | `text` | no | 1 to 32 characters; the version people read, not the version of the row |
| `review` | `text` | no | one of `pending`, `approved`, `refused`; default `pending` |
| `state` | `text` | no | one of `generated`, `checked`, `reviewed`, `signed`; default `generated` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the generated plugin code, with its tests and signature, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_request`](#factoryfeature_request) (`company_id`, `id`) | `company_id`, `feature_id` | - |
| unique | `company_id`, `id` | One company's plugin version rows, the newest first; and the foreign keys that name the company |
| unique | `company_id`, `feature_id`, `release` | One plugin version by its release in one feature, and no second one with it |

### `factory.promotion_credit`

The monthly 50 % credit.

- **Entities:** [E-F19-08](../../../02-functional/f19-feature-factory/data/e-f19-08-promotion-credit.md)
- **Kind:** `document`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `starts_on` | `date` | no | BR-F19-11 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F19-11 |
| `revenue_amount` | `numeric(19,4)` | no | BR-F19-11 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `credit_amount` | `numeric(19,4)` | no | BR-F19-11 |
| `carried` | `integer` | no | BR-F19-11; proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `feature_promotion_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.feature_promotion`](#factoryfeature_promotion) (`company_id`, `id`) | `company_id`, `feature_promotion_id` | - |
| index | `company_id`, `id` | One company's promotion credit rows, the newest first, page by page |
| index, where `feature_promotion_id is not null` | `company_id`, `feature_promotion_id`, `starts_on`, `id` | The promotion credit rows of one feature promotion, by date, and the deletion of that record |
| index | `company_id`, `starts_on`, `id` | The promotion credit list by date, page by page |

### `factory.security_review`

The maintainer's review of a generated feature's security and of the personal data it handles.

- **Entities:** [E-F19-14](../../../02-functional/f19-feature-factory/data/e-f19-14-security-and-privacy-review.md)
- **Kind:** `record`
- **Database:** factory
- **Service user may:** read, add, change, delete
- **Filtered without an index:** feature, data category

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `review_version_id` | `uuid` | no | - |
| `permissions` | `text[]` | no | 1 to 200 values |
| `outside_calls` | `text[]` | no | 1 to 200 values |
| `personal_data` | `text[]` | yes | 0 to 200 values |
| `purpose` | `text` | yes | 1 to 10,000 characters |
| `retention` | `text` | yes | 1 to 200 characters |
| `impact_assessment` | `text` | no | one of `not-needed`, `needed`, `approved`; default `not-needed` |
| `decision` | `text` | no | one of `passed`, `changes`, `rejected` |
| `state` | `text` | no | one of `open`, `passed`, `changes`, `rejected`; default `open` |
| `ai_use_id` | `uuid` | yes | the id of [`legal.ai_use`](legal.md#legalai_use) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`factory.plugin_version`](#factoryplugin_version) (`company_id`, `id`) | `company_id`, `review_version_id` | - |
| index | `company_id`, `id` | One company's security review rows, the newest first, page by page |
| index | `company_id`, `review_version_id`, `id` | The security review rows of one review version, the newest first, and the deletion of that record |
| index | `company_id`, `decision`, `id` | The security review rows filtered by decision, the newest first |

---

⬅️ [Connectors](connectors.md) · ⬆️ [Up](README.md) · ➡️ [Gateway](gateway.md)
