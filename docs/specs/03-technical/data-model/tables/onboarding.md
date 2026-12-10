🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🚀 Onboarding

# 🚀 Onboarding: the tables of `onboarding`

**Status:** ✅ specified

The 26 tables of the schema `onboarding`, with their columns, keys and indexes. The entities they hold are on
[Onboarding](../services/onboarding.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `onboarding.company_profile`

Sector, size, country, sites.

- **Entities:** [E-F21-02](../../../02-functional/f21-onboarding-and-modules/data/e-f21-02-company-profile.md)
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
| `sector` | `text` | no | one of `sc01`, `sc02`, `sc03`, `sc04`, `sc05`, `sc06`, `sc07`, `sc08`, `sc09`, `sc10`, `sc11`, `sc12`, `sc13`, `sc14`, `sc15`, `sc16`, `sc17`, `sc18`, `sc19`, `sc20` |
| `size` | `integer` | no | BR-F21-01; proposed |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; BR-F21-01 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One company profile for the whole company |

### `onboarding.cutover_plan`

The cutover plan of a company: the go-live date, the checklist with owners and sign-offs, the rollback point and the result (D540). It differs from the onboarding progress (E-F21-01 Onboarding progress), which follows the first-run guide: the cutover plan is the last, dated step of it. Its rollback point restores the company's data, unlike the rollback of one plugin version (E-F14-20 Rollback point).

- **Entities:** [E-F21-20](../../../02-functional/f21-onboarding-and-modules/data/e-f21-20-cutover-plan.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** step owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `go_live_at` | `timestamptz` | no | in the future while Draft |
| `old_tool_id` | `uuid` | yes | - |
| `rollback_point_at` | `timestamptz` | yes | set at go-live |
| `went_live_at` | `timestamptz` | yes | set at go-live |
| `signed_off_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `draft`, `ready`, `live`, `rolled-back`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `onboarding_progress_id` | `uuid` | yes | - |
| `opening_balance_check_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.migration_source`](#onboardingmigration_source) (`id`) | `old_tool_id` | - |
| foreign key to [`onboarding.onboarding_progress`](#onboardingonboarding_progress) (`id`) | `onboarding_progress_id` | - |
| foreign key to [`onboarding.opening_balance_check`](#onboardingopening_balance_check) (`id`) | `opening_balance_check_id` | - |
| index, where `old_tool_id is not null` | `old_tool_id`, `go_live_at`, `id` | The cutover plan rows of one old tool, by date, and the deletion of that record |
| index, where `onboarding_progress_id is not null` | `onboarding_progress_id`, `go_live_at`, `id` | The cutover plan rows of one onboarding progress, by date, and the deletion of that record |
| index, where `opening_balance_check_id is not null` | `opening_balance_check_id`, `go_live_at`, `id` | The cutover plan rows of one opening balance check, by date, and the deletion of that record |
| index | `state`, `go_live_at`, `id` | The cutover plan rows filtered by state, by date |
| index | `go_live_at`, `id` | The cutover plan list by date, page by page |

### `onboarding.cutover_plan_module`

The modules of one cutover plan, one row each.

- **Entities:** [E-F21-20](../../../02-functional/f21-onboarding-and-modules/data/e-f21-20-cutover-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cutover_plan_id` | `uuid` | no | - |
| `module_id` | `uuid` | no | the id of [`plugins.module`](plugins.md#pluginsmodule) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `cutover_plan_id`, `module_id` | The module rows of one cutover plan, each once |
| foreign key to [`onboarding.cutover_plan`](#onboardingcutover_plan) (`id`), deleted with it | `cutover_plan_id` | - |
| index | `module_id`, `cutover_plan_id` | The cutover plan rows of one module: the same link, read from the other side |

### `onboarding.cutover_plan_step`

One step of the switch, in order.

- **Entities:** [E-F21-20](../../../02-functional/f21-onboarding-and-modules/data/e-f21-20-cutover-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cutover_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `owner_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `due_on` | `date` | yes | - |
| `required` | `boolean` | no | default `false` |
| `done` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.cutover_plan`](#onboardingcutover_plan) (`id`), deleted with it | `cutover_plan_id` | - |
| unique | `cutover_plan_id`, `position` | The cutover plan step rows of one cutover plan, in order |

### `onboarding.demo_data_set`

Demo records and their mark.

- **Entities:** [E-F21-09](../../../02-functional/f21-onboarding-and-modules/data/e-f21-09-demo-data-set.md)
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
| `loaded_on` | `date` | no | BR-F21-08 |
| `cleared_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `loaded_on`, `id` | The demo data set list by date, page by page |

### `onboarding.expert_session`

One session with an implementation expert, from its quote to its summary (D540). It differs from the onboarding progress (E-F21-01 Onboarding progress), which follows the company's own steps: the session is one piece of human help inside them.

- **Entities:** [E-F21-19](../../../02-functional/f21-onboarding-and-modules/data/e-f21-19-expert-session.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** price (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `topic` | `text` | no | one of `set-up`, `import`, `migration`, `training`, `go-live`; one of the five |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a language the expert covers |
| `scope` | `text` | no | 1 to 500 characters; at most 500 characters |
| `length_minutes` | `integer` | no | 30 to 240; default `60` |
| `price` | `numeric(19,4)` | no | 0 when included |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `quote_valid_until` | `date` | yes | 14 days after the quote |
| `slot_at` | `timestamptz` | yes | an expert's free time |
| `summary` | `text` | yes | 1 to 10,000 characters; required to become Held |
| `state` | `text` | no | one of `quoted`, `booked`, `declined`, `held`, `cancelled`; default `quoted` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `expert` | `text` | no | 1 to 200 characters; a person of the team or of a partner |
| `onboarding_progress_id` | `uuid` | yes | - |
| `partner_listing_id` | `uuid` | yes | the id of [`store.partner_listing`](store.md#storepartner_listing) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.onboarding_progress`](#onboardingonboarding_progress) (`id`) | `onboarding_progress_id` | - |
| index, where `onboarding_progress_id is not null` | `onboarding_progress_id`, `slot_at`, `id` | The expert session rows of one onboarding progress, by date, and the deletion of that record |
| index | `topic`, `slot_at`, `id` | The expert session rows filtered by topic, by date |
| index | `expert`, `slot_at`, `id` | The expert session rows filtered by expert, by date |
| index | `state`, `slot_at`, `id` | The expert session rows filtered by state, by date |
| index | `slot_at`, `id` | The expert session list by date, page by page |

### `onboarding.import_job`

An import and its checks.

- **Entities:** [E-F21-07](../../../02-functional/f21-onboarding-and-modules/data/e-f21-07-import-job.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | 1 to 200 characters; proposed |
| `rows` | `integer` | no | proposed |
| `errors` | `integer` | no | proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `migration_source_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; uploaded import file (customers.csv), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.migration_source`](#onboardingmigration_source) (`id`) | `migration_source_id` | - |
| index, where `migration_source_id is not null` | `migration_source_id`, `id` | The import job rows of one migration source, the newest first, and the deletion of that record |

### `onboarding.language_setting`

The company's default language and each user's interface language.

- **Entities:** [E-F21-16](../../../02-functional/f21-onboarding-and-modules/data/e-f21-16-language-setting.md)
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
| `scope` | `text` | no | one of `company`, `user` |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; languages of T10 |
| `state` | `text` | no | one of `set`, `changed`; default `set` |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique nulls not distinct | `scope`, `user_id` | The language setting of one scope and user: never two |

### `onboarding.legal_check_item`

A country-pack set-up item.

- **Entities:** [E-F21-11](../../../02-functional/f21-onboarding-and-modules/data/e-f21-11-legal-check-item.md)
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
| `rule_id` | `uuid` | no | the id of [`legal.country_rule`](legal.md#legalcountry_rule) |
| `state` | `text` | no | one of `missing`, `completed`; default `missing`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `onboarding.migration_source`

The old tool a company comes from, the files exported from it and the mapping used.

- **Entities:** [E-F21-14](../../../02-functional/f21-onboarding-and-modules/data/e-f21-14-migration-source.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `tool_id` | `uuid` | no | the id of [`onboarding.migration_guide`](#onboardingmigration_guide) |
| `source_version` | `text` | yes | 1 to 200 characters |
| `mapping` | `text` | no | one of `ready`, `edited`; default `ready` |
| `rows` | `integer` | no | - |
| `errors` | `integer` | no | default `0` |
| `state` | `text` | no | one of `uploaded`, `mapped`, `imported`, `errors`; default `uploaded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `tool_id`, `id` | The migration source rows of one tool, the newest first |

### `onboarding.migration_source_file`

One file exported from the old tool.

- **Entities:** [E-F21-14](../../../02-functional/f21-onboarding-and-modules/data/e-f21-14-migration-source.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `migration_source_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; files exported from the old tool (csv, FEC), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.migration_source`](#onboardingmigration_source) (`id`), deleted with it | `migration_source_id` | - |
| unique | `migration_source_id`, `position` | The migration source file rows of one migration source, in order |

### `onboarding.module_guide`

The module guide the flow charts name with the words "Module guide" (FL-F21-02). A guide is the short set of questions the administrator answers once a module is on, required steps first, so that the module is ready (BR-F21-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F21-18](../../../02-functional/f21-onboarding-and-modules/data/e-f21-18-module-guide.md)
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
| `module_id` | `uuid` | no | the id of [`plugins.plugin_installation`](plugins.md#pluginsplugin_installation) |
| `state` | `text` | no | one of `active`, `done`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_module_guide, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `module_id`, `id` | The module guide rows of one module, the newest first |
| index | `state`, `id` | The module guide rows filtered by state, the newest first |
| index | `title collate "und-x-icu"`, `id` | The module guide list in the order of the title, accents and case as people expect |
| index, gin | `search` | Search of the module guide rows by the words of title |

### `onboarding.module_guide_step`

One question of the guide, in order.

- **Entities:** [E-F21-18](../../../02-functional/f21-onboarding-and-modules/data/e-f21-18-module-guide.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `module_guide_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `question` | `text` | no | 1 to 1,000 characters |
| `why_it_matters` | `text` | no | 1 to 1,000 characters |
| `example` | `text` | no | 1 to 1,000 characters; for the sector of the company |
| `required` | `boolean` | no | default `false`; true when the law needs the step, which cannot be skipped |
| `done_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.module_guide`](#onboardingmodule_guide) (`id`), deleted with it | `module_guide_id` | - |
| unique | `module_guide_id`, `position` | The module guide step rows of one module guide, in order |

### `onboarding.onboarding_figure`

Time to first invoice and drop-offs.

- **Entities:** [E-F21-13](../../../02-functional/f21-onboarding-and-modules/data/e-f21-13-onboarding-figure.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `sector` | `text` | no | one of `sc01`, `sc02`, `sc03`, `sc04`, `sc05`, `sc06`, `sc07`, `sc08`, `sc09`, `sc10`, `sc11`, `sc12`, `sc13`, `sc14`, `sc15`, `sc16`, `sc17`, `sc18`, `sc19`, `sc20` |
| `step` | `text` | no | 1 to 200 characters |
| `companies` | `integer` | no | BR-F21-11; proposed |
| `median_time_hours` | `numeric(19,6)` | no | BR-F21-11 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `onboarding.onboarding_progress`

Each step's state.

- **Entities:** [E-F21-01](../../../02-functional/f21-onboarding-and-modules/data/e-f21-01-onboarding-progress.md)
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
| `step` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `to-do`, `done`, `closed`; default `to-do`; proposed |
| `answered_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `module_guide_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.module_guide`](#onboardingmodule_guide) (`id`) | `module_guide_id` | - |
| index, where `module_guide_id is not null` | `module_guide_id`, `id` | The onboarding progress rows of one module guide, the newest first, and the deletion of that record |

### `onboarding.opening_balance_check`

The comparison of the opening balances with the previous year's FEC.

- **Entities:** [E-F21-15](../../../02-functional/f21-onboarding-and-modules/data/e-f21-15-opening-balance-check.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** year

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `accounts_compared` | `integer` | no | - |
| `state` | `text` | no | one of `compared`, `equal`, `differences`, `explained` |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; previous year's FEC file, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `onboarding.opening_balance_check_difference`

One difference with the previous year's FEC.

- **Entities:** [E-F21-15](../../../02-functional/f21-onboarding-and-modules/data/e-f21-15-opening-balance-check.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `opening_balance_check_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | no | the id of [`accounting.account`](accounting.md#accountingaccount) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount_difference` | `numeric(19,4)` | no | - |
| `reason` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.opening_balance_check`](#onboardingopening_balance_check) (`id`), deleted with it | `opening_balance_check_id` | - |
| unique | `opening_balance_check_id`, `position` | The opening balance check difference rows of one opening balance check, in order |

### `onboarding.parallel_run`

A period in which the old tool and SimpleERP are run side by side on the same transactions, with the figures compared and the differences explained (D540). It differs from the opening balance check (E-F21-15 Opening balance check), which compares balances at one date: a parallel run compares a whole period of activity.

- **Entities:** [E-F21-21](../../../02-functional/f21-onboarding-and-modules/data/e-f21-21-parallel-run.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** number of differences

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `area` | `text` | no | one of `accounting`, `payroll`, `sales`; one of the three |
| `period_month` | `date` | no | check `extract(day from period_month) = 1`; a closed month |
| `old_tool_id` | `uuid` | no | - |
| `tolerance_amount` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `differences` | `integer` | yes | default `0`; computed |
| `explained` | `integer` | yes | default `0`; 0 to the differences |
| `old_tool_stopped_on` | `date` | yes | set when explained |
| `state` | `text` | no | one of `planned`, `running`, `compared`, `explained`, `closed`, `abandoned`; default `planned` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `opening_balance_check_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.migration_source`](#onboardingmigration_source) (`id`) | `old_tool_id` | - |
| foreign key to [`onboarding.opening_balance_check`](#onboardingopening_balance_check) (`id`) | `opening_balance_check_id` | - |
| index | `old_tool_id`, `period_month`, `id` | The parallel run rows of one old tool, by date, and the deletion of that record |
| index, where `opening_balance_check_id is not null` | `opening_balance_check_id`, `period_month`, `id` | The parallel run rows of one opening balance check, by date, and the deletion of that record |
| index | `area`, `period_month`, `id` | The parallel run rows filtered by area, by date |
| index | `state`, `period_month`, `id` | The parallel run rows filtered by state, by date |
| index | `period_month`, `id` | The parallel run list by date, page by page |

### `onboarding.parallel_run_measure`

One figure of the old tool and of SimpleERP.

- **Entities:** [E-F21-21](../../../02-functional/f21-onboarding-and-modules/data/e-f21-21-parallel-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `parallel_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `measure` | `text` | no | 1 to 200 characters |
| `old_figure` | `numeric(19,6)` | no | - |
| `new_figure` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.parallel_run`](#onboardingparallel_run) (`id`), deleted with it | `parallel_run_id` | - |
| unique | `parallel_run_id`, `position` | The parallel run measure rows of one parallel run, in order |

### `onboarding.migration_guide`

The migration guide the flow charts name with the words "guide" (FL-F21-05). A guide shows, for one tool a company used before, how to export each file from it, so that SimpleERP reads them with the tool's ready mapping (BR-F21-12). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F21-17](../../../02-functional/f21-onboarding-and-modules/data/e-f21-17-migration-guide.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `title` | `text` | no | 1 to 200 characters; not empty |
| `tool` | `text` | no | 1 to 200 characters |
| `supported_versions` | `text` | yes | 1 to 200 characters |
| `data_covered` | `text[]` | no | any of `customers`, `suppliers`, `products`, `open-invoices`, `balances` |
| `state` | `text` | no | one of `active`; default `active`; Active |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `title`, `pack_version` | One migration guide by its pack version, and no second one with it |

### `onboarding.migration_guide_file`

One file to export from the tool.

- **Entities:** [E-F21-17](../../../02-functional/f21-onboarding-and-modules/data/e-f21-17-migration-guide.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `migration_guide_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `how_to_export` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.migration_guide`](#onboardingmigration_guide) (`id`), deleted with it | `migration_guide_id` | - |
| unique | `migration_guide_id`, `position` | The migration guide file rows of one migration guide, in order |

### `onboarding.provider_setup`

An IT provider's reusable set-up.

- **Entities:** [E-F21-12](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md)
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
| `provider` | `text` | no | 1 to 200 characters |
| `template_id` | `uuid` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`onboarding.setup_template`](#onboardingsetup_template) (`id`) | `template_id` | - |
| unique | `company_id`, `id` | One company's provider setup rows, the newest first; and the foreign keys that name the company |
| index | `template_id`, `id` | The provider setup rows of one template, the newest first, and the deletion of that record |

### `onboarding.provider_setup_client`

One company set up by the provider.

- **Entities:** [E-F21-12](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `provider_setup_id` | `uuid` | no | - |
| `client_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `provider_setup_id`, `client_company_id` | The client company rows of one provider setup, each once |
| foreign key to [`onboarding.provider_setup`](#onboardingprovider_setup) (`company_id`, `id`), deleted with it | `company_id`, `provider_setup_id` | - |
| index | `company_id`, `client_company_id`, `provider_setup_id` | The provider setup rows of one client company: the same link, read from the other side |
| index | `company_id`, `provider_setup_id` | The provider setup client rows of one provider setup, the newest first, and the deletion of that record |

### `onboarding.setup_template`

A sector or provider template.

- **Entities:** [E-F21-03](../../../02-functional/f21-onboarding-and-modules/data/e-f21-03-set-up-template.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters; proposed |
| `modules` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `settings` | `text[]` | no | 200 values at most; default `{}`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name`, `pack_version` | One setup template by its pack version, and no second one with it |

### `onboarding.tour`

An interactive tour.

- **Entities:** [E-F21-10](../../../02-functional/f21-onboarding-and-modules/data/e-f21-10-tour.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `screen` | `text` | no | 1 to 200 characters |
| `step_count` | `integer` | no | - |
| `tour_version` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `onboarding.tour_step`

One step of the tour, in order.

- **Entities:** [E-F21-10](../../../02-functional/f21-onboarding-and-modules/data/e-f21-10-tour.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `tour_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 2,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`onboarding.tour`](#onboardingtour) (`id`), deleted with it | `tour_id` | - |
| unique | `tour_id`, `position` | The tour step rows of one tour, in order |

---

⬅️ [Notifications](notifications.md) · ⬆️ [Up](README.md) · ➡️ [Payroll](payroll.md)
