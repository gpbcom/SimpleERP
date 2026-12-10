🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🏬 Plugin store

# 🏬 Plugin store: the tables of `store`

**Status:** ✅ specified

The 30 tables of the schema `store`, with their columns, keys and indexes. The entities they hold are on
[Plugin store](../services/store.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `store.end_of_life_notice`

The announcement that a plugin stops being maintained, with its end date, the export and the alternatives.

- **Entities:** [E-F14-15](../../../02-functional/f14-plugin-store/data/e-f14-15-end-of-life-notice.md)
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
| `plugin_id` | `uuid` | no | - |
| `announced_on` | `date` | no | end at least the minimum notice after (BR-F14-17) |
| `ends_on` | `date` | no | end at least the minimum notice after (BR-F14-17) |
| `reason` | `text` | no | 1 to 10,000 characters |
| `status` | `text` | no | one of `announced`, `ended`, `taken-over`; default `announced` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `plugin_id`, `ends_on`, `id` | The end of life notice rows of one plugin, by date, and the deletion of that record |
| index | `status`, `ends_on`, `id` | The end of life notice rows filtered by status, by date |
| index | `ends_on`, `id` | The end of life notice list by date, page by page |

### `store.end_of_life_notice_alternative`

One alternative listing of an end-of-life notice.

- **Entities:** [E-F14-15](../../../02-functional/f14-plugin-store/data/e-f14-15-end-of-life-notice.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `end_of_life_notice_id` | `uuid` | no | - |
| `store_listing_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `end_of_life_notice_id`, `store_listing_id` | The store listing rows of one end of life notice, each once |
| foreign key to [`store.end_of_life_notice`](#storeend_of_life_notice) (`id`), deleted with it | `end_of_life_notice_id` | - |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `store_listing_id` | - |
| index | `store_listing_id`, `end_of_life_notice_id` | The end of life notice rows of one store listing: the same link, read from the other side |

### `store.listing_translation`

A listing's or a plugin's texts in one language, with how they were translated.

- **Entities:** [E-F14-18](../../../02-functional/f14-plugin-store/data/e-f14-18-listing-translation.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** listing

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `store_listing_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a language of T10 |
| `source` | `text` | no | one of `human`, `machine`; default `human` |
| `name` | `text` | no | 1 to 200 characters |
| `summary` | `text` | no | 1 to 500 characters |
| `description` | `text` | no | 1 to 20,000 characters |
| `release_notes` | `text` | yes | 1 to 20,000 characters |
| `state` | `text` | no | one of `draft`, `published`, `outdated`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`), deleted with it | `store_listing_id` | - |
| unique | `store_listing_id`, `position` | The listing translation rows of one store listing, in order |
| index | `language`, `id` | The listing translation rows filtered by language, the newest first |

### `store.maintainer_transfer`

The move of a plugin from its publisher to a new one, with the review and each installer's consent.

- **Entities:** [E-F14-16](../../../02-functional/f14-plugin-store/data/e-f14-16-maintainer-transfer.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** publisher

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `plugin_id` | `uuid` | no | - |
| `from_publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `to_publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `review_id` | `uuid` | no | - |
| `status` | `text` | no | one of `asked`, `approved`, `refused`, `done`; default `asked` |
| `plugin_version_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| foreign key to [`store.plugin_security_review`](#storeplugin_security_review) (`id`) | `review_id` | - |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`) | `plugin_version_id` | - |
| index | `plugin_id`, `id` | The maintainer transfer rows of one plugin, the newest first, and the deletion of that record |
| index | `review_id`, `id` | The maintainer transfer rows of one review, the newest first, and the deletion of that record |
| index, where `plugin_version_id is not null` | `plugin_version_id`, `id` | The maintainer transfer rows of one plugin version, the newest first, and the deletion of that record |

### `store.maintainer_transfer_consent`

The consent of one installing company to a maintainer transfer.

- **Entities:** [E-F14-16](../../../02-functional/f14-plugin-store/data/e-f14-16-maintainer-transfer.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `maintainer_transfer_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `consented` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`store.maintainer_transfer`](#storemaintainer_transfer) (`id`), deleted with it | `maintainer_transfer_id` | - |
| unique | `maintainer_transfer_id`, `position` | The maintainer transfer consent rows of one maintainer transfer, in order |

### `store.partner_listing`

A partner's listing in the directory: coverage, services, evidence and rank (D533).

- **Entities:** [E-F14-24](../../../02-functional/f14-plugin-store/data/e-f14-24-partner-listing.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Read by every company** when `true`
- **Filtered without an index:** country, language, sector, service

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `partner_id` | `uuid` | no | the id of [`sales.partner`](sales.md#salespartner) |
| `services` | `text[]` | no | any of `implementation`, `training`, `migration`, `custom-plugin`; default `{}`; implementation, training, migration, custom plugin |
| `projects_delivered` | `integer` | yes | 0 or more; default `0` |
| `rating` | `numeric(19,6)` | yes | 1 to 5 |
| `certified` | `boolean` | no | default `false`; needs evidence |
| `score` | `integer` | no | 0 to 100; default `0`; computed |
| `state` | `text` | no | one of `applied`, `listed`, `declined`, `suspended`, `withdrawn`; default `applied` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `sectors` | `text[]` | no | 1 to 200 values |
| `countries` | `text[]` | no | 1 to 250 values; ISO 3166-1 alpha-2 |
| `languages` | `text[]` | no | 1 to 200 values; BCP 47 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's partner listing rows, the newest first, page by page |
| index | `company_id`, `score`, `id` | The partner listing rows filtered by score, the newest first |
| index | `company_id`, `state`, `id` | The partner listing rows filtered by state, the newest first |

### `store.payout`

A payment to a publisher.

- **Entities:** [E-F14-08](../../../02-functional/f14-plugin-store/data/e-f14-08-payout.md)
- **Kind:** `document`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `starts_on` | `date` | no | BR-F14-13 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F14-13 |
| `gross_amount` | `numeric(19,4)` | no | BR-F14-13 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `net_amount` | `numeric(19,4)` | no | BR-F14-13 |
| `commission_amount` | `numeric(19,4)` | no | 0 or more |
| `state` | `text` | no | one of `sent`, `paid`, `reconciled`, `held`; default `sent` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the statement of a payment to a publisher, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's payout rows, the newest first, page by page |
| index | `company_id`, `starts_on`, `id` | The payout list by date, page by page |

### `store.plugin_check_report`

Automated check results.

- **Entities:** [E-F14-07](../../../02-functional/f14-plugin-store/data/e-f14-07-plugin-check-report.md)
- **Kind:** `entry`
- **Database:** installation
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `version_id` | `uuid` | no | - |
| `check_name` | `text` | no | one of `tests`, `conventions`, `licence-scan`, `dependency-scan`, `vulnerability-scan` |
| `result` | `text` | no | 1 to 200 characters; BR-F14-06; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`) | `version_id` | - |
| index | `version_id`, `id` | The plugin check report rows of one version, the newest first, and the deletion of that record |

### `store.plugin_licence`

A licence of a paid plugin.

- **Entities:** [E-F14-05](../../../02-functional/f14-plugin-store/data/e-f14-05-plugin-licence.md)
- **Kind:** `record`
- **Database:** installation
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
| `plan_id` | `uuid` | no | - |
| `valid_to` | `date` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_price_plan`](#storeplugin_price_plan) (`id`) | `plan_id` | - |
| unique | `company_id`, `id` | One company's plugin licence rows, the newest first; and the foreign keys that name the company |
| index | `plan_id`, `id` | The plugin licence rows of one plan, the newest first, and the deletion of that record |

### `store.plugin_price_plan`

A price plan of a plugin.

- **Entities:** [E-F14-04](../../../02-functional/f14-plugin-store/data/e-f14-04-plugin-price-plan.md)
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
| `plugin_id` | `uuid` | no | - |
| `plan` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | - |
| `billing_period` | `text` | no | one of `month`, `year`; default `month` |
| `state` | `text` | no | one of `published`, `paid`; default `published` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `plugin_id`, `id` | The plugin price plan rows of one plugin, the newest first, and the deletion of that record |

### `store.plugin_review`

A rating and review.

- **Entities:** [E-F14-06](../../../02-functional/f14-plugin-store/data/e-f14-06-plugin-review.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Read by every company** when `true`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `plugin_id` | `uuid` | no | - |
| `rating` | `integer` | no | BR-F14-10; proposed |
| `text` | `text` | no | 1 to 10,000 characters; BR-F14-10 |
| `state` | `text` | no | one of `new`, `checked`, `published`, `refused`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `company_id`, `id` | One company's plugin review rows, the newest first, page by page |
| index | `plugin_id`, `id` | The plugin review rows of one plugin, the newest first, and the deletion of that record |

### `store.plugin_security_review`

The plugin security review the flow charts name with the words "Security review" (FL-F14-03, FL-F14-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F14-21](../../../02-functional/f14-plugin-store/data/e-f14-21-plugin-security-review.md)
- **Kind:** `document`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `active`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** plugin

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `title` | `text` | no | 1 to 200 characters |
| `review_version_id` | `uuid` | no | - |
| `check_report_id` | `uuid` | no | - |
| `outside_calls_declared` | `boolean` | no | default `false`; an undeclared outside call rejects the version |
| `no_secrets_in_the_package` | `boolean` | no | default `false` |
| `sandbox_test` | `text` | yes | 1 to 200 characters; the result of the test in a sandbox company |
| `reviewer_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `comments` | `text` | yes | 1 to 200 characters; sent to the publisher |
| `signed_at` | `timestamptz` | yes | set by the signature (BR-F14-07) |
| `state` | `text` | no | one of `active`, `approved`, `changes-asked`, `rejected`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the signed security review of a plugin version, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`) | `review_version_id` | - |
| foreign key to [`store.plugin_check_report`](#storeplugin_check_report) (`id`) | `check_report_id` | - |
| index | `review_version_id`, `id` | The plugin security review rows of one review version, the newest first, and the deletion of that record |
| index | `check_report_id`, `id` | The plugin security review rows of one check report, the newest first, and the deletion of that record |
| index | `reviewer_id`, `id` | The plugin security review rows of one reviewer, the newest first |
| index | `state`, `id` | The plugin security review rows filtered by state, the newest first |

### `store.plugin_security_review_bill_of_material`

The bill of materials of one plugin security review, one row each.

- **Entities:** [E-F14-21](../../../02-functional/f14-plugin-store/data/e-f14-21-plugin-security-review.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `plugin_security_review_id` | `uuid` | no | - |
| `bill_of_material_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `plugin_security_review_id`, `bill_of_material_id` | The bill of material rows of one plugin security review, each once |
| foreign key to [`store.plugin_security_review`](#storeplugin_security_review) (`id`), deleted with it | `plugin_security_review_id` | - |
| foreign key to [`store.software_bom`](#storesoftware_bom) (`id`) | `bill_of_material_id` | - |
| index | `bill_of_material_id`, `plugin_security_review_id` | The plugin security review rows of one bill of material: the same link, read from the other side |

### `store.plugin_version`

A submitted version.

- **Entities:** [E-F14-03](../../../02-functional/f14-plugin-store/data/e-f14-03-plugin-version.md)
- **Kind:** `document`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `new`, `submitted`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `plugin_id` | `uuid` | no | - |
| `compatibility` | `text` | no | 1 to 200 characters |
| `signature` | `text` | yes | 1 to 200 characters |
| `release` | `text` | no | 1 to 32 characters; the version people read, not the version of the row |
| `review` | `text` | no | one of `pending`, `approved`, `refused`; default `pending` |
| `check_result` | `text` | no | one of `pending`, `passed`, `failed`; default `pending`; the result of the check reports |
| `state` | `text` | no | one of `new`, `submitted`, `approved`, `signed`, `published`, `running`; default `new` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the signed plugin package of a submitted version, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| unique | `plugin_id`, `release` | One plugin version by its release in one plugin, and no second one with it |

### `store.plugin_withdrawal`

A plugin withdrawn.

- **Entities:** [E-F14-11](../../../02-functional/f14-plugin-store/data/e-f14-11-plugin-withdrawal.md)
- **Kind:** `entry`
- **Database:** installation
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `plugin_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 10,000 characters; BR-F14-12 |
| `dated_on` | `date` | no | BR-F14-12 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `plugin_id`, `dated_on`, `id` | The plugin withdrawal rows of one plugin, by date, and the deletion of that record |
| index | `dated_on`, `id` | The plugin withdrawal list by date, page by page |

### `store.private_store`

An IT provider's store.

- **Entities:** [E-F14-10](../../../02-functional/f14-plugin-store/data/e-f14-10-private-store.md)
- **Kind:** `record`
- **Database:** installation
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
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's private store rows, the newest first; and the foreign keys that name the company |

### `store.private_store_client`

One company that uses the private store.

- **Entities:** [E-F14-10](../../../02-functional/f14-plugin-store/data/e-f14-10-private-store.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `private_store_id` | `uuid` | no | - |
| `client_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `private_store_id`, `client_company_id` | The client company rows of one private store, each once |
| foreign key to [`store.private_store`](#storeprivate_store) (`company_id`, `id`), deleted with it | `company_id`, `private_store_id` | - |
| index | `company_id`, `client_company_id`, `private_store_id` | The private store rows of one client company: the same link, read from the other side |
| index | `company_id`, `private_store_id` | The private store client rows of one private store, the newest first, and the deletion of that record |

### `store.private_store_plugin`

The plugins of one private store, one row each.

- **Entities:** [E-F14-10](../../../02-functional/f14-plugin-store/data/e-f14-10-private-store.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `private_store_id` | `uuid` | no | - |
| `plugin_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `private_store_id`, `plugin_id` | The plugin rows of one private store, each once |
| foreign key to [`store.private_store`](#storeprivate_store) (`company_id`, `id`), deleted with it | `company_id`, `private_store_id` | - |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `company_id`, `plugin_id`, `private_store_id` | The private store rows of one plugin: the same link, read from the other side |
| index | `company_id`, `private_store_id` | The private store plugin rows of one private store, the newest first, and the deletion of that record |
| index | `plugin_id` | The private store plugin rows of one plugin, the newest first, and the deletion of that record |

### `store.refund`

A refund or dispute.

- **Entities:** [E-F14-12](../../../02-functional/f14-plugin-store/data/e-f14-12-refund.md)
- **Kind:** `document`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `requested`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `purchase_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 10,000 characters |
| `decision` | `text` | no | one of `refunded`, `partly-refunded`, `refused` |
| `state` | `text` | no | one of `requested`, `refunded`, `partly-refunded`, `refused`; default `requested` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_licence`](#storeplugin_licence) (`company_id`, `id`) | `company_id`, `purchase_id` | - |
| index | `company_id`, `id` | One company's refund rows, the newest first, page by page |
| index | `company_id`, `purchase_id`, `id` | The refund rows of one purchase, the newest first, and the deletion of that record |

### `store.rollout`

A release's progress through the beta channel and the stages of its general rollout.

- **Entities:** [E-F14-17](../../../02-functional/f14-plugin-store/data/e-f14-17-rollout.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** plugin

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `rollout_version_id` | `uuid` | no | - |
| `channel` | `text` | no | one of `beta`, `stable`; default `beta` |
| `current_stage_percent` | `numeric(19,6)` | no | one of the stages |
| `failure_rate` | `numeric(19,6)` | no | default `0`; computed from install reports |
| `status` | `text` | no | one of `beta`, `running`, `paused`, `done`, `stopped`; default `running` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`) | `rollout_version_id` | - |
| index | `rollout_version_id`, `id` | The rollout rows of one rollout version, the newest first, and the deletion of that record |
| index | `status`, `id` | The rollout rows filtered by status, the newest first |

### `store.rollout_stage`

One stage of a rollout.

- **Entities:** [E-F14-17](../../../02-functional/f14-plugin-store/data/e-f14-17-rollout.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `rollout_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `percent` | `integer` | no | 1 to 100 |
| `done_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`store.rollout`](#storerollout) (`id`), deleted with it | `rollout_id` | - |
| unique | `rollout_id`, `position` | The rollout stage rows of one rollout, in order |

### `store.seller_report`

A yearly report of sellers.

- **Entities:** [E-F14-09](../../../02-functional/f14-plugin-store/data/e-f14-09-seller-report.md)
- **Kind:** `document`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `prepared`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `year` | `smallint` | no | 1,900 to 2,200; BR-F14-14 |
| `sellers` | `integer` | no | BR-F14-14; proposed |
| `state` | `text` | no | one of `prepared`, `sent`, `filed`; default `prepared` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the yearly report of sellers sent to the tax office, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `store.software_bom`

The list of a plugin version's dependencies with their versions, licences and known vulnerabilities.

- **Entities:** [E-F14-14](../../../02-functional/f14-plugin-store/data/e-f14-14-software-bill-of-materials.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** plugin, version, component across all plugins

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `plugin_version_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `component` | `text` | no | 1 to 200 characters; name and version |
| `licence` | `text` | no | 1 to 200 characters; an SPDX identifier |
| `compatible` | `boolean` | no | default `false`; AGPL-3.0 compatibility (BR-F14-16). Still moves after the document is frozen |
| `vulnerabilities` | `text[]` | yes | 0 to 200 values; still moves after the document is frozen |
| `format` | `text` | no | one of `cyclonedx`, `spdx`; default `cyclonedx` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the software bill of materials of a plugin version, in CycloneDX or SPDX, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists. Filled once after the document is frozen, then never changed |
| `file_size_bytes` | `bigint` | yes | 0 or more; filled once after the document is frozen, then never changed |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `generated`, `checked`, `published`, `rescanned`; default `generated`; Still moves after the document is frozen |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`), deleted with it | `plugin_version_id` | - |
| unique | `plugin_version_id` | The software bom of one plugin version, once |

### `store.store_listing`

A plugin or sector pack in the store.

- **Entities:** [E-F14-01](../../../02-functional/f14-plugin-store/data/e-f14-01-store-listing.md)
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
| `name` | `text` | no | 1 to 200 characters; BR-F14-09; proposed |
| `publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `category` | `text` | no | 1 to 200 characters; BR-F14-09; proposed |
| `rating` | `numeric(19,6)` | yes | - |
| `installs` | `integer` | yes | - |
| `state` | `text` | no | one of `new`, `paid`, `complete`, `refused`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `store.support_terms`

The support a paid plan includes and the publisher's measured record.

- **Entities:** [E-F14-19](../../../02-functional/f14-plugin-store/data/e-f14-19-support-terms.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** plan, publisher

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `plugin_price_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `channels` | `text[]` | no | any of `email`, `chat`, `phone`; default `{}`; email, chat, phone |
| `languages` | `text[]` | no | 1 to 200 values |
| `hours` | `text` | no | 1 to 200 characters |
| `record_percent` | `numeric(19,6)` | yes | computed |
| `first_response_count` | `integer` | no | more than 0 |
| `first_response_unit` | `text` | no | one of `business-hour`, `business-day` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_price_plan`](#storeplugin_price_plan) (`id`), deleted with it | `plugin_price_plan_id` | - |
| unique | `plugin_price_plan_id` | The support terms of one plugin price plan, once |

### `store.test_instance`

A test instance: a short-lived SimpleERP company with demo data on which a publisher tries a plugin (D533).

- **Entities:** [E-F14-22](../../../02-functional/f14-plugin-store/data/e-f14-22-test-instance.md)
- **Kind:** `record`
- **Database:** installation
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
| `publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `plugin_id` | `uuid` | no | - |
| `build_id` | `uuid` | no | - |
| `platform_version` | `text` | no | 1 to 200 characters; a supported version or its preview |
| `demo_dataset` | `text` | no | 1 to 200 characters |
| `address` | `text` | yes | 1 to 1,000 characters |
| `ends_on` | `date` | no | within 30 days of the start |
| `extended` | `boolean` | no | default `false`; at most once |
| `state` | `text` | no | one of `requested`, `running`, `expired`, `removed`; default `requested` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| foreign key to [`store.plugin_version`](#storeplugin_version) (`id`) | `build_id` | - |
| index | `company_id`, `id` | One company's test instance rows, the newest first, page by page |
| index | `plugin_id`, `ends_on`, `id` | The test instance rows of one plugin, by date, and the deletion of that record |
| index | `build_id`, `ends_on`, `id` | The test instance rows of one build, by date, and the deletion of that record |
| index | `company_id`, `publisher_id`, `ends_on`, `id` | The test instance rows of one publisher, by date |
| index | `company_id`, `state`, `ends_on`, `id` | The test instance rows filtered by state, by date |
| index | `company_id`, `ends_on`, `id` | The test instance list by date, page by page |

### `store.theme`

A website theme: its tokens, its price, its accessibility result and its state in the store (D533).

- **Entities:** [E-F14-25](../../../02-functional/f14-plugin-store/data/e-f14-25-theme.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete
- **Filtered without an index:** sector, result

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `name` | `text` | no | 1 to 200 characters; unique per publisher |
| `publisher_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `theme_version` | `text` | no | 1 to 200 characters; a released version |
| `sectors` | `text[]` | no | 200 values at most; default `{}` |
| `accessibility_result` | `text` | no | one of `passed`, `failed`, `needs-a-new-check`; default `needs-a-new-check`; computed |
| `checked_on` | `date` | yes | after each version |
| `price_plan_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `submitted`, `checked`, `published`, `rejected`, `withdrawn`; default `submitted` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `store_listing_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.plugin_price_plan`](#storeplugin_price_plan) (`id`) | `price_plan_id` | - |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `store_listing_id` | - |
| unique | `publisher_id`, `name` | One theme by its name in one publisher, and no second one with it |
| index, where `price_plan_id is not null` | `price_plan_id`, `id` | The theme rows of one price plan, the newest first, and the deletion of that record |
| index, where `store_listing_id is not null` | `store_listing_id`, `id` | The theme rows of one store listing, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The theme list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The theme rows filtered by state, the newest first |

### `store.theme_token`

One colour or font of the theme.

- **Entities:** [E-F14-25](../../../02-functional/f14-plugin-store/data/e-f14-25-theme.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `theme_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `colour`, `font` |
| `name` | `text` | no | 1 to 200 characters |
| `value` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`store.theme`](#storetheme) (`id`), deleted with it | `theme_id` | - |
| unique | `theme_id`, `position` | The theme token rows of one theme, in order |

### `store.trial`

A free trial of a paid plugin by a company: its dates, its state and how it ended (D533).

- **Entities:** [E-F14-23](../../../02-functional/f14-plugin-store/data/e-f14-23-trial.md)
- **Kind:** `record`
- **Database:** installation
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
| `plugin_id` | `uuid` | no | - |
| `started_on` | `date` | no | default `current_date`; today at the start |
| `ends_on` | `date` | no | after the start |
| `extended` | `boolean` | no | default `false`; at most once if the plan allows |
| `grace_ends_on` | `date` | yes | 30 days after the end |
| `outcome` | `text` | no | one of `purchased`, `removed`, `none-yet`; default `none-yet`; one of the three |
| `state` | `text` | no | one of `active`, `converted`, `ended`, `removed`; default `active` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `plugin_price_plan_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| foreign key to [`store.plugin_price_plan`](#storeplugin_price_plan) (`id`) | `plugin_price_plan_id` | - |
| index | `company_id`, `id` | One company's trial rows, the newest first, page by page |
| index | `plugin_id`, `ends_on`, `id` | The trial rows of one plugin, by date, and the deletion of that record |
| index, where `plugin_price_plan_id is not null` | `plugin_price_plan_id`, `ends_on`, `id` | The trial rows of one plugin price plan, by date, and the deletion of that record |
| index | `company_id`, `state`, `ends_on`, `id` | The trial rows filtered by state, by date |
| index | `company_id`, `ends_on`, `id` | The trial list by date, page by page |

### `store.usage_metric`

Installs and activity.

- **Entities:** [E-F14-13](../../../02-functional/f14-plugin-store/data/e-f14-13-usage-metric.md)
- **Kind:** `computed`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `plugin_id` | `uuid` | no | - |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `installs` | `integer` | no | proposed |
| `active` | `integer` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`store.store_listing`](#storestore_listing) (`id`) | `plugin_id` | - |
| index | `plugin_id`, `starts_on`, `id` | The usage metric rows of one plugin, by date, and the deletion of that record |
| index | `starts_on`, `id` | The usage metric list by date, page by page |

---

⬅️ [Stock](stock.md) · ⬆️ [Up](README.md) · ➡️ [Support](support.md)
