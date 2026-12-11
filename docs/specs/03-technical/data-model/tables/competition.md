🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔭 Competition

# 🔭 Competition: the tables of `competition`

**Status:** ✅ specified

The 32 tables of the schema `competition`, with their columns, keys and indexes. The entities they hold are on
[Competition](../services/competition.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `competition.ad_record`

One ad of a competitor as the public ad library shows it, with its dates and its source (D536). It differs from a mention (E-F17-08 Mention): an ad is paid and comes from a library, a mention is an article or post.

- **Entities:** [E-F17-21](../../../02-functional/f17-competitive-analysis/data/e-f17-21-ad-record.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** country, words of the headline

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `competitor_id` | `uuid` | no | - |
| `library` | `text` | no | 1 to 200 characters; an allowed public ad library |
| `channel` | `text` | no | one of `search`, `social`, `display`, `video`; one of the four |
| `headline` | `text` | yes | 1 to 200 characters; at most 200 characters |
| `text` | `text` | yes | 1 to 10,000 characters; as published |
| `landing_address` | `text` | yes | 1 to 200 characters; a web address; proposed |
| `countries` | `text[]` | no | 200 values at most; default `{}`; ISO countries |
| `first_seen_on` | `date` | no | not in the future |
| `last_seen_on` | `date` | no | on or after the first date |
| `source_address` | `text` | no | 1 to 200 characters; the library's page for the ad; proposed |
| `state` | `text` | no | one of `active`, `ended`, `withdrawn`; default `active` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `collection_rule_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| foreign key to [`competition.collection_rule`](#competitioncollection_rule) (`id`) | `collection_rule_id` | - |
| index | `competitor_id`, `first_seen_on`, `id` | The ad record rows of one competitor, by date, and the deletion of that record |
| index, where `collection_rule_id is not null` | `collection_rule_id`, `first_seen_on`, `id` | The ad record rows of one collection rule, by date, and the deletion of that record |
| index | `channel`, `first_seen_on`, `id` | The ad record rows filtered by channel, by date |
| index | `state`, `first_seen_on`, `id` | The ad record rows filtered by state, by date |
| index | `text`, `first_seen_on`, `id` | The ad record rows filtered by text, by date |
| index | `first_seen_on`, `id` | The ad record list by date, page by page |

### `competition.alert`

A change above a threshold.

- **Entities:** [E-F17-13](../../../02-functional/f17-competitive-analysis/data/e-f17-13-alert.md)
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
| `competitor_id` | `uuid` | no | - |
| `change_percent` | `numeric(19,6)` | no | BR-F17-10 |
| `threshold_percent` | `numeric(19,6)` | no | BR-F17-10 |
| `sent` | `boolean` | no | default `false`; BR-F17-10 |
| `state` | `text` | no | one of `sent`, `received`; default `sent` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `id` | The alert rows of one competitor, the newest first, and the deletion of that record |

### `competition.analysis`

A comparison, SWOT or positioning.

- **Entities:** [E-F17-10](../../../02-functional/f17-competitive-analysis/data/e-f17-10-analysis.md)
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
| `kind` | `text` | no | 1 to 200 characters; BR-F17-07, BR-F17-09; proposed |
| `text` | `text` | no | 1 to 10,000 characters; BR-F17-07, BR-F17-09 |
| `readers` | `text[]` | no | 200 values at most; default `{}`; BR-F17-07, BR-F17-09; proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; analysis text (comparison, SWOT, positioning), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `competition.analysis_citation`

One source that the analysis cites.

- **Entities:** [E-F17-10](../../../02-functional/f17-competitive-analysis/data/e-f17-10-analysis.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `analysis_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `address` | `text` | no | 1 to 2,000 characters |
| `read_on` | `date` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.analysis`](#competitionanalysis) (`id`), deleted with it | `analysis_id` | - |
| unique | `analysis_id`, `position` | The analysis citation rows of one analysis, in order |

### `competition.analysis_competitor`

The competitors of one analysis, one row each.

- **Entities:** [E-F17-10](../../../02-functional/f17-competitive-analysis/data/e-f17-10-analysis.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `analysis_id` | `uuid` | no | - |
| `competitor_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `analysis_id`, `competitor_id` | The competitor rows of one analysis, each once |
| foreign key to [`competition.analysis`](#competitionanalysis) (`id`), deleted with it | `analysis_id` | - |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `analysis_id` | The analysis rows of one competitor: the same link, read from the other side |

### `competition.battle_card`

A sales card per competitor.

- **Entities:** [E-F17-11](../../../02-functional/f17-competitive-analysis/data/e-f17-11-battle-card.md)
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
| `competitor_id` | `uuid` | no | - |
| `strengths` | `text[]` | no | 200 values at most; default `{}`; BR-F17-07; proposed |
| `traps` | `text[]` | no | 200 values at most; default `{}`; BR-F17-07; proposed |
| `answers` | `text[]` | no | 200 values at most; default `{}`; BR-F17-07; proposed |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `id` | The battle card rows of one competitor, the newest first, and the deletion of that record |

### `competition.call_topic_signal`

A theme from F4's call topics that names a competitor, counted per period, without people.

- **Entities:** [E-F17-20](../../../02-functional/f17-competitive-analysis/data/e-f17-20-call-topic-signal.md)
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
| `competitor_id` | `uuid` | no | - |
| `theme_id` | `uuid` | no | the id of [`meetings.call_topic`](meetings.md#meetingscall_topic) |
| `count` | `integer` | no | - |
| `period_month` | `date` | no | check `extract(day from period_month) = 1` |
| `state` | `text` | no | one of `counted`, `used`, `dismissed`; default `counted` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `period_month`, `id` | The call topic signal rows of one competitor, by date, and the deletion of that record |
| index | `theme_id`, `period_month`, `id` | The call topic signal rows of one theme, by date |
| index | `period_month`, `id` | The call topic signal list by date, page by page |

### `competition.collection_rule`

What may be read, how often, how long.

- **Entities:** [E-F17-15](../../../02-functional/f17-competitive-analysis/data/e-f17-15-collection-rule.md)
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
| `source` | `text` | no | 1 to 200 characters; BR-F17-03, BR-F17-11; proposed |
| `allowed` | `boolean` | no | default `false`; BR-F17-03, BR-F17-11 |
| `rate` | `text` | no | one of `daily`, `weekly` |
| `retention_years` | `integer` | no | BR-F17-03, BR-F17-11 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `source` | The collection rule of one source: never two |

### `competition.company_fact`

A sourced fact from a register or filing.

- **Entities:** [E-F17-02](../../../02-functional/f17-competitive-analysis/data/e-f17-02-company-fact.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `fact` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `source` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `read_on` | `date` | no | BR-F17-02 |
| `fact_value` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `read_on`, `id` | The company fact rows of one competitor, by date, and the deletion of that record |
| index | `read_on`, `id` | The company fact list by date, page by page |

### `competition.competitor`

A company the customer follows.

- **Entities:** [E-F17-01](../../../02-functional/f17-competitive-analysis/data/e-f17-01-competitor.md)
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
| `name` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `website` | `text` | no | 1 to 1,000 characters |
| `identifiers` | `text` | yes | 1 to 200 characters |
| `followed_signals` | `text[]` | no | any of `prices`, `jobs`, `tenders`, `filings`, `reviews`, `news`, `events` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `competition.competitor_custom_field_value`

One value of one custom field of one competitor. A list has one row per value.

- **Entities:** [E-F17-01](../../../02-functional/f17-competitive-analysis/data/e-f17-01-competitor.md)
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
| `competitor_id` | `uuid` | no | - |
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
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`), deleted with it | `competitor_id` | - |
| unique | `competitor_id`, `custom_field_id`, `place` | One custom field value of one competitor, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `competitor_id` | A list of competitor rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `competitor_id` | A list of competitor rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `competitor_id` | A list of competitor rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `competitor_id` | A list of competitor rows filtered or sorted on a custom field, by linked record |

### `competition.data_cost_line`

The spend on a paid data provider for a period, counted against its F22 budget.

- **Entities:** [E-F17-19](../../../02-functional/f17-competitive-analysis/data/e-f17-19-data-cost-line.md)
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
| `provider_id` | `uuid` | no | - |
| `period_month` | `date` | no | check `extract(day from period_month) = 1` |
| `calls` | `integer` | no | - |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `budget` | `numeric(19,4)` | no | from F22 |
| `state` | `text` | no | one of `within`, `warned`, `stopped`; default `within` |
| `cost_budget_id` | `uuid` | yes | the id of [`billing.cost_budget`](billing.md#billingcost_budget) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.data_provider`](#competitiondata_provider) (`id`) | `provider_id` | - |
| index | `provider_id`, `period_month`, `id` | The data cost line rows of one provider, by date, and the deletion of that record |
| index | `period_month`, `id` | The data cost line list by date, page by page |

### `competition.data_provider`

A paid source and its licence.

- **Entities:** [E-F17-09](../../../02-functional/f17-competitive-analysis/data/e-f17-09-data-provider.md)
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
| `provider` | `text` | no | 1 to 200 characters; BR-F17-06; proposed |
| `vault_key_name` | `text` | no | 1 to 200 characters; BR-F17-06; proposed |
| `licence_limits` | `text` | yes | 1 to 1,000 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `competition.ip_filing`

A patent, trademark or design.

- **Entities:** [E-F17-06](../../../02-functional/f17-competitive-analysis/data/e-f17-06-ip-filing.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `kind` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `title` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `dated_on` | `date` | no | BR-F17-02 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `dated_on`, `id` | The ip filing rows of one competitor, by date, and the deletion of that record |
| index | `dated_on`, `id` | The ip filing list by date, page by page |

### `competition.job_signal`

Job offers counted by role and place.

- **Entities:** [E-F17-04](../../../02-functional/f17-competitive-analysis/data/e-f17-04-job-signal.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `role` | `text` | no | 1 to 200 characters; BR-F17-04; proposed |
| `place` | `text` | no | 1 to 200 characters; BR-F17-04; proposed |
| `count` | `integer` | no | BR-F17-04; proposed |
| `starts_on` | `date` | no | BR-F17-04 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F17-04 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `starts_on`, `id` | The job signal rows of one competitor, by date, and the deletion of that record |
| index | `starts_on`, `id` | The job signal list by date, page by page |

### `competition.keyword`

A search term the company follows, with the position of each followed site on it, read from a named provider on a date (D536). It differs from the search basics of the company's own site (E-F18-18), which are settings, not figures.

- **Entities:** [E-F17-23](../../../02-functional/f17-competitive-analysis/data/e-f17-23-keyword.md)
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
| `keyword` | `text` | no | 1 to 100 characters; at most 100 characters |
| `volume` | `numeric(19,6)` | yes | 0 or more |
| `provider_id` | `uuid` | no | - |
| `read_on` | `date` | no | not in the future |
| `pursue` | `boolean` | no | default `false`; one of the two |
| `state` | `text` | no | one of `proposed`, `followed`, `pursued`, `dropped`; default `proposed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; ISO 3166-1 |
| `language` | `text` | no | 1 to 16 characters; BCP 47 |
| `competitor_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.data_provider`](#competitiondata_provider) (`id`) | `provider_id` | - |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `provider_id`, `read_on`, `id` | The keyword rows of one provider, by date, and the deletion of that record |
| index, where `competitor_id is not null` | `competitor_id`, `read_on`, `id` | The keyword rows of one competitor, by date, and the deletion of that record |
| index | `keyword`, `read_on`, `id` | The keyword rows filtered by keyword, by date |
| index | `country`, `read_on`, `id` | The keyword rows filtered by country, by date |
| index | `language`, `read_on`, `id` | The keyword rows filtered by language, by date |
| index | `state`, `read_on`, `id` | The keyword rows filtered by state, by date |
| index | `read_on`, `id` | The keyword list by date, page by page |

### `competition.keyword_earlier_position`

The earlier positions of one keyword, in order.

- **Entities:** [E-F17-23](../../../02-functional/f17-competitive-analysis/data/e-f17-23-keyword.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `keyword_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `dated_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.keyword`](#competitionkeyword) (`id`), deleted with it | `keyword_id` | - |
| unique | `keyword_id`, `position` | The keyword earlier position rows of one keyword, in order |

### `competition.keyword_position`

The positions of one keyword, in order.

- **Entities:** [E-F17-23](../../../02-functional/f17-competitive-analysis/data/e-f17-23-keyword.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `keyword_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `site` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.keyword`](#competitionkeyword) (`id`), deleted with it | `keyword_id` | - |
| unique | `keyword_id`, `position` | The keyword position rows of one keyword, in order |

### `competition.market_estimate`

A market share estimate.

- **Entities:** [E-F17-14](../../../02-functional/f17-competitive-analysis/data/e-f17-14-market-estimate.md)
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
| `market` | `text` | no | 1 to 200 characters; BR-F17-08; proposed |
| `year` | `smallint` | no | 1,900 to 2,200; BR-F17-08 |
| `method` | `text[]` | no | any of `filings`, `tenders`, `estimates` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `competition.market_estimate_share`

The estimated share of one competitor, or of the company itself when none is named.

- **Entities:** [E-F17-14](../../../02-functional/f17-competitive-analysis/data/e-f17-14-market-estimate.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `market_estimate_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `competitor_id` | `uuid` | yes | - |
| `share_percent` | `numeric(19,6)` | no | 0 to 100 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.market_estimate`](#competitionmarket_estimate) (`id`), deleted with it | `market_estimate_id` | - |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| unique | `market_estimate_id`, `position` | The market estimate share rows of one market estimate, in order |
| index, where `competitor_id is not null` | `competitor_id`, `id` | The market estimate share rows of one competitor, the newest first, and the deletion of that record |

### `competition.mention`

A news, social or corporate event.

- **Entities:** [E-F17-08](../../../02-functional/f17-competitive-analysis/data/e-f17-08-mention.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `kind` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `summary` | `text` | no | 1 to 10,000 characters; BR-F17-02 |
| `link` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `dated_on` | `date` | no | BR-F17-02 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `dated_on`, `id` | The mention rows of one competitor, by date, and the deletion of that record |
| index | `dated_on`, `id` | The mention list by date, page by page |

### `competition.price_index`

The level of competitors' like-for-like prices against the company's own, per product family and date.

- **Entities:** [E-F17-17](../../../02-functional/f17-competitive-analysis/data/e-f17-17-price-index.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** trend over 24 months

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `family` | `text` | no | 1 to 200 characters; a product family of F6 |
| `dated_on` | `date` | no | - |
| `index` | `integer` | no | 100 means the same price |
| `points` | `integer` | no | 3 or more; at least 3 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `family`, `dated_on`, `id` | The price index rows filtered by family, by date |
| index | `dated_on`, `id` | The price index list by date, page by page |

### `competition.price_index_pair`

One like-for-like pair of the basket of a price index.

- **Entities:** [E-F17-17](../../../02-functional/f17-competitive-analysis/data/e-f17-17-price-index.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `price_index_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `own_item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `price_point_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.price_index`](#competitionprice_index) (`id`), deleted with it | `price_index_id` | - |
| foreign key to [`competition.price_point`](#competitionprice_point) (`id`) | `price_point_id` | - |
| unique | `price_index_id`, `position` | The price index pair rows of one price index, in order |
| index | `price_point_id`, `id` | The price index pair rows of one price point, the newest first, and the deletion of that record |

### `competition.price_point`

A price read for a product.

- **Entities:** [E-F17-03](../../../02-functional/f17-competitive-analysis/data/e-f17-03-price-point.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `product` | `text` | no | 1 to 200 characters |
| `own_item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `price` | `numeric(19,4)` | no | BR-F17-02 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `dated_on` | `date` | no | BR-F17-02 |
| `competitor_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index, where `competitor_id is not null` | `competitor_id`, `dated_on`, `id` | The price point rows of one competitor, by date, and the deletion of that record |
| index | `dated_on`, `id` | The price point list by date, page by page |

### `competition.price_suggestion`

A proposed change of a price in an F6 price list, drawn from the price index, waiting for approval.

- **Entities:** [E-F17-18](../../../02-functional/f17-competitive-analysis/data/e-f17-18-price-suggestion.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `current` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `proposed_amount` | `numeric(19,4)` | no | - |
| `starts_on` | `date` | no | in the future |
| `evidence_id` | `uuid` | no | - |
| `status` | `text` | no | one of `proposed`, `approved`, `refused`, `applied`; default `proposed` |
| `price_list_id` | `uuid` | yes | the id of [`sales.price_list`](sales.md#salesprice_list) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.price_point`](#competitionprice_point) (`id`) | `evidence_id` | - |
| index | `evidence_id`, `starts_on`, `id` | The price suggestion rows of one evidence, by date, and the deletion of that record |
| index | `product_id`, `starts_on`, `id` | The price suggestion rows of one product, by date |
| index | `status`, `starts_on`, `id` | The price suggestion rows filtered by status, by date |
| index | `starts_on`, `id` | The price suggestion list by date, page by page |

### `competition.review_digest`

Reviews grouped by theme.

- **Entities:** [E-F17-07](../../../02-functional/f17-competitive-analysis/data/e-f17-07-review-digest.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `platform` | `text` | no | 1 to 200 characters; BR-F17-04; proposed |
| `rating` | `numeric(19,6)` | no | - |
| `themes` | `text[]` | no | 200 values at most; default `{}`; BR-F17-04; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `id` | The review digest rows of one competitor, the newest first, and the deletion of that record |

### `competition.technology_record`

A technology found on a competitor's or prospect's public site, with the evidence and how sure the detection is (D536). It differs from a company fact (E-F17-02 Company fact): a fact comes from a register or filing, a technology record from the site's own public pages.

- **Entities:** [E-F17-24](../../../02-functional/f17-competitive-analysis/data/e-f17-24-technology-record.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(competitor_id, customer_id) = 1`, competitor or prospect: one of 2 kinds of records
- **Filtered without an index:** last seen

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `site` | `text` | no | 1 to 200 characters; a public web address; proposed |
| `competitor_id` | `uuid` | yes | - |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `category` | `text` | no | 1 to 200 characters; from the technology list |
| `technology` | `text` | no | 1 to 200 characters; from the technology list or typed |
| `confidence` | `text` | no | one of `sure`, `probable`, `possible`, `stated`; one of the four |
| `evidence_page` | `text` | yes | 1 to 200 characters; a page read; proposed |
| `evidence_mark` | `text` | yes | 1 to 200 characters; the mark found |
| `first_seen_on` | `date` | no | not in the future |
| `last_seen_on` | `date` | no | on or after the first date |
| `state` | `text` | no | one of `seen`, `confirmed`, `rejected`, `gone`; default `seen` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index, where `competitor_id is not null` | `competitor_id`, `id` | The technology record rows of one competitor, the newest first, and the deletion of that record |
| index | `site`, `id` | The technology record rows filtered by site, the newest first |
| index | `category`, `id` | The technology record rows filtered by category, the newest first |
| index | `technology`, `id` | The technology record rows filtered by technology, the newest first |
| index | `confidence`, `id` | The technology record rows filtered by confidence, the newest first |
| index | `state`, `id` | The technology record rows filtered by state, the newest first |

### `competition.tender_award`

A public contract won.

- **Entities:** [E-F17-05](../../../02-functional/f17-competitive-analysis/data/e-f17-05-tender-award.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `competitor_id` | `uuid` | no | - |
| `buyer` | `text` | no | 1 to 200 characters; BR-F17-02; proposed |
| `amount` | `numeric(19,4)` | no | BR-F17-02 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `dated_on` | `date` | no | BR-F17-02 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `dated_on`, `id` | The tender award rows of one competitor, by date, and the deletion of that record |
| index | `dated_on`, `id` | The tender award list by date, page by page |

### `competition.tender_opportunity`

A public tender notice matched to the company, with the decision to answer it or not.

- **Entities:** [E-F17-16](../../../02-functional/f17-competitive-analysis/data/e-f17-16-tender-opportunity.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** code, amount

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters |
| `buyer` | `text` | no | 1 to 200 characters |
| `codes` | `text[]` | no | 200 values at most; default `{}`; activity codes; proposed |
| `estimated_amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `deadline_at` | `timestamptz` | no | - |
| `source` | `text` | no | 1 to 200 characters; official notice; proposed |
| `decision` | `text` | yes | one of `answer`, `skip` |
| `reason` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `new`, `answering`, `skipped`, `missed`, `awarded`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `buyer`, `deadline_at`, `id` | The tender opportunity rows filtered by buyer, by date |
| index | `decision`, `deadline_at`, `id` | The tender opportunity rows filtered by decision, by date |
| index | `deadline_at`, `id` | The tender opportunity list by date, page by page |

### `competition.watched_page`

A public page of a competitor that SimpleERP checks at a set rhythm and keeps the changes of (D536). It differs from a price point (E-F17-03 Price point): a price point is one price, a watched page is any text that may change.

- **Entities:** [E-F17-22](../../../02-functional/f17-competitive-analysis/data/e-f17-22-watched-page.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** last change, words of the snapshots

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `competitor_id` | `uuid` | no | - |
| `address` | `text` | no | 1 to 200 characters; a public web address; proposed |
| `rhythm` | `text` | no | one of `daily`, `weekly`; default `weekly`; one of the two |
| `rules_read` | `text` | no | one of `allowed`, `forbidden`; read from the site's robots rules |
| `read_interval_s` | `integer` | no | 10 or more; default `10` |
| `last_check_at` | `timestamptz` | yes | - |
| `last_change_at` | `timestamptz` | yes | - |
| `note` | `text` | yes | 1 to 1,000 characters; at most 1,000 characters |
| `state` | `text` | no | one of `watching`, `changed`, `blocked`, `removed`; default `watching` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `collection_rule_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| foreign key to [`competition.collection_rule`](#competitioncollection_rule) (`id`) | `collection_rule_id` | - |
| index | `competitor_id`, `id` | The watched page rows of one competitor, the newest first, and the deletion of that record |
| index, where `collection_rule_id is not null` | `collection_rule_id`, `id` | The watched page rows of one collection rule, the newest first, and the deletion of that record |
| index | `state`, `id` | The watched page rows filtered by state, the newest first |
| index | `rhythm`, `id` | The watched page rows filtered by rhythm, the newest first |

### `competition.watched_page_snapshot`

One short extract of the page, never the whole site.

- **Entities:** [E-F17-22](../../../02-functional/f17-competitive-analysis/data/e-f17-22-watched-page.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `watched_page_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `extract` | `text` | no | 1 to 4,000 characters |
| `taken_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`competition.watched_page`](#competitionwatched_page) (`id`), deleted with it | `watched_page_id` | - |
| unique | `watched_page_id`, `position` | The watched page snapshot rows of one watched page, in order |

### `competition.win_loss`

A deal won or lost against a competitor.

- **Entities:** [E-F17-12](../../../02-functional/f17-competitive-analysis/data/e-f17-12-win-loss-record.md)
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
| `deal_id` | `uuid` | no | the id of [`sales.opportunity`](sales.md#salesopportunity) |
| `competitor_id` | `uuid` | no | - |
| `outcome` | `text` | no | one of `won`, `lost` |
| `reason` | `text` | no | 1 to 10,000 characters; BR-F17-12 |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`competition.competitor`](#competitioncompetitor) (`id`) | `competitor_id` | - |
| index | `competitor_id`, `id` | The win loss rows of one competitor, the newest first, and the deletion of that record |

---

⬅️ [Billing](billing.md) · ⬆️ [Up](README.md) · ➡️ [Configuration](config.md)
