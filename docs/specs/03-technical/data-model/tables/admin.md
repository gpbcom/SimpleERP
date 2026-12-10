🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🛠️ Administration

# 🛠️ Administration: the tables of `admin`

**Status:** ✅ specified

The 9 tables of the schema `admin`, with their columns, keys and indexes. The entities they hold are on
[Administration](../services/admin.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `admin.access_review_campaign`

A dated review of users' rights by their managers, with one line per right.

- **Entities:** [E-F1-16](../../../02-functional/f01-administration/data/e-f01-16-access-review-campaign.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** quarter, report per campaign

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `scope` | `text` | no | one of `all`, `site`, `role`; default `all` |
| `deadline_on` | `date` | no | after launch |
| `status` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `status`, `id` | The access review campaign rows filtered by status, the newest first |

### `admin.access_review_campaign_line`

One right of one user, kept or removed by its reviewer.

- **Entities:** [E-F1-16](../../../02-functional/f01-administration/data/e-f01-16-access-review-campaign.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `access_review_campaign_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `right_name` | `text` | no | 1 to 200 characters |
| `reviewer_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `decision` | `text` | yes | one of `kept`, `removed` |
| `comment` | `text` | yes | 1 to 1,000 characters |
| `decided_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`admin.access_review_campaign`](#adminaccess_review_campaign) (`id`), deleted with it | `access_review_campaign_id` | - |
| unique | `access_review_campaign_id`, `position` | The access review campaign line rows of one access review campaign, in order |

### `admin.approval_delegation`

A manager's approvals handed to a deputy for dated period.

- **Entities:** [E-F1-13](../../../02-functional/f01-administration/data/e-f01-13-approval-delegation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** shown on My team

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `delegator_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `deputy_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `approvals` | `text[]` | no | any of `leave`, `purchases`, `expenses`, `all`; default `{}`; leave, purchases, expenses, all |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | after start |
| `status` | `text` | no | one of `planned`, `active`, `ended`, `cancelled`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `delegator_id`, `starts_on`, `id` | The approval delegation rows of one delegator, by date |
| index | `deputy_id`, `starts_on`, `id` | The approval delegation rows of one deputy, by date |
| index | `starts_on`, `id` | The approval delegation list by date, page by page |

### `admin.processing_activity`

The record of processing activities the flow charts name with the words "GDPR register" (FL-F1-09). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F1-22](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md)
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
| `activity` | `text` | no | 1 to 200 characters |
| `capability` | `text` | yes | 1 to 200 characters; one drafted activity per capability in use |
| `people_concerned` | `text` | no | 1 to 200 characters |
| `data_kept` | `text` | no | 1 to 200 characters |
| `retention` | `text` | no | 1 to 200 characters |
| `transfers` | `text[]` | no | 200 values at most; default `{}`; CR-FR-049 |
| `purposes` | `text` | no | 1 to 200 characters; approved by the administrator |
| `legal_basis` | `text` | no | 1 to 200 characters; approved by the administrator |
| `controller_contact` | `text` | no | 1 to 200 characters; personal data |
| `last_export_on` | `date` | yes | each export is kept |
| `state` | `text` | no | one of `active`, `to-review`; default `active` |
| `other_company_id` | `text` | yes | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `retention_policy_id` | `uuid` | yes | - |
| `ai_feature_setting_id` | `uuid` | yes | the id of [`ai.ai_feature_setting`](ai.md#aiai_feature_setting) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`admin.retention_policy`](#adminretention_policy) (`id`) | `retention_policy_id` | - |
| index, where `retention_policy_id is not null` | `retention_policy_id`, `id` | The processing activity rows of one retention policy, the newest first, and the deletion of that record |
| index | `activity`, `id` | The processing activity rows filtered by activity, the newest first |
| index | `capability`, `id` | The processing activity rows filtered by capability, the newest first |
| index | `state`, `id` | The processing activity rows filtered by state, the newest first |

### `admin.processing_activity_export`

One file of GDPR register export, PDF or spreadsheet.

- **Entities:** [E-F1-22](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** activity, capability, state

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `processing_activity_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; GDPR register export, PDF or spreadsheet, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`admin.processing_activity`](#adminprocessing_activity) (`id`), deleted with it | `processing_activity_id` | - |
| unique | `processing_activity_id`, `position` | The processing activity export rows of one processing activity, in order |

### `admin.processing_activity_recipient`

One recipient of the data.

- **Entities:** [E-F1-22](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `processing_activity_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `connection`, `ai-provider`, `processor` |
| `name` | `text` | no | 1 to 200 characters |
| `connection_id` | `uuid` | yes | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`admin.processing_activity`](#adminprocessing_activity) (`id`), deleted with it | `processing_activity_id` | - |
| unique | `processing_activity_id`, `position` | The processing activity recipient rows of one processing activity, in order |

### `admin.retention_policy`

How long one kind of record is kept, what happens at the end and what the law requires (D520).

- **Entities:** [E-F1-24](../../../02-functional/f01-administration/data/e-f01-24-retention-policy.md)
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
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `start_event` | `text` | no | one of `creation`, `last-activity`, `end-of-contract`, `closing`; default `last-activity` |
| `period_number` | `integer` | no | not under the legal minimum; proposed |
| `period_unit` | `text` | no | 1 to 200 characters; not under the legal minimum; proposed |
| `action` | `text` | no | one of `delete`, `anonymise`, `keep`; default `anonymise`; keep only where the law requires it |
| `fields_anonymised` | `text[]` | no | 200 values at most; default `{}` |
| `mode` | `text` | no | one of `preview`, `live`; default `preview` |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `retired`; default `draft` |
| `last_run_at` | `timestamptz` | yes | - |
| `next_run_at` | `timestamptz` | yes | - |
| `legal_minimum_number` | `integer` | yes | more than 0 |
| `legal_minimum_unit` | `text` | yes | one of `days`, `months`, `years` |
| `legal_minimum_source` | `text` | yes | 1 to 1,000 characters |
| `last_run_purged` | `integer` | yes | 0 or more |
| `last_run_kept` | `integer` | yes | 0 or more |
| `last_run_failed` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `record_type_id` | The retention policy of one record type: never two |

### `admin.sharing_rule`

What one company shares with the others of its group: which record type, which fields, with whom and how (D520).

- **Entities:** [E-F1-25](../../../02-functional/f01-administration/data/e-f01-25-sharing-rule.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(approved_by_id is null) = (approved_at is null)`, the person and the moment come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `owner_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `shared_with_all` | `boolean` | no | default `false` |
| `mode` | `text` | no | one of `read-only`, `use-and-propose`; default `read-only` |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `ended`; default `draft` |
| `records_shared` | `integer` | yes | - |
| `proposals_waiting` | `integer` | yes | default `0` |
| `fields_shared` | `text[]` | no | 1 to 200 values |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `approved_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `owner_company_id`, `record_type_id` | The sharing rule of one owner company and record type: never two |

### `admin.sharing_rule_shared_with`

One company the rule is shared with.

- **Entities:** [E-F1-25](../../../02-functional/f01-administration/data/e-f01-25-sharing-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `sharing_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `other_company_id` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`admin.sharing_rule`](#adminsharing_rule) (`id`), deleted with it | `sharing_rule_id` | - |
| unique | `sharing_rule_id`, `position` | The sharing rule shared with rows of one sharing rule, in order |

---

⬅️ [Accounting](accounting.md) · ⬆️ [Up](README.md) · ➡️ [AI](ai.md)
