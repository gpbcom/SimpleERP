🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🧩 Configuration

# 🧩 Configuration: the tables of `config`

**Status:** ✅ specified

The 93 tables of the schema `config`, with their columns, keys and indexes. The entities they hold are on
[Configuration](../services/config.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `config.approval_chain`

The levels, approvers, conditions and time limits of a record type's approvals.

- **Entities:** [E-F2-24](../../../02-functional/f02-no-code-configuration/data/e-f02-24-approval-chain.md)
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
| `record_type_id` | `uuid` | no | - |
| `time_limit_hours` | `numeric(19,6)` | yes | - |
| `escalation` | `text` | yes | one of `next-level`, `approver-manager`; default `next-level` |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `record_type_id` | The approval chain of one record type: never two |

### `config.approval_chain_level`

One level of the chain, in order.

- **Entities:** [E-F2-24](../../../02-functional/f02-no-code-configuration/data/e-f02-24-approval-chain.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(approver_id, approver_role_id) = 1`, an approver is a user or a role

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approval_chain_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `approver_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `approver_role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `all_must_approve` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.approval_chain`](#configapproval_chain) (`id`), deleted with it | `approval_chain_id` | - |
| unique | `approval_chain_id`, `position` | The approval chain level rows of one approval chain, in order |

### `config.approval_chain_level_condition`

One condition under which the level must approve.

- **Entities:** [E-F2-24](../../../02-functional/f02-no-code-configuration/data/e-f02-24-approval-chain.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approval_chain_level_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.approval_chain_level`](#configapproval_chain_level) (`id`), deleted with it | `approval_chain_level_id` | - |
| unique | `approval_chain_level_id`, `position` | The approval chain level condition rows of one approval chain level, in order |

### `config.automation_rule`

A "when, if, then" rule and its rule account (D125 to D127).

- **Entities:** [E-F2-08](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** record type

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `draft`, `published`, `paused`; default `draft` |
| `trigger_kind` | `text` | no | one of `record`, `date`, `schedule`, `outside-event` |
| `trigger_record_type_id` | `uuid` | yes | the record type watched, for a record or a date; proposed |
| `trigger_field` | `text` | yes | 1 to 200 characters; the field changed, or the date field reached; proposed |
| `trigger_status_id` | `uuid` | yes | the status reached, when the trigger is a status; proposed |
| `trigger_days` | `integer` | yes | -3,650 to 3,650; the days after the date, negative before it; proposed |
| `trigger_every` | `text` | yes | one of `day`, `week`, `month`; for a schedule; proposed |
| `trigger_day` | `smallint` | yes | 1 to 31; the day of the week or of the month; proposed |
| `trigger_time` | `time` | yes | proposed |
| `trigger_outside_event` | `text` | yes | one of `webhook`, `email`, `file`; for an outside event; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `trigger_record_type_id` | - |
| foreign key to [`config.record_status`](#configrecord_status) (`id`) | `trigger_status_id` | - |
| unique | `name` | One automation rule by its name, and no second one with it |
| index, where `trigger_record_type_id is not null` | `trigger_record_type_id`, `id` | The automation rule rows of one trigger record type, the newest first, and the deletion of that record |
| index, where `trigger_status_id is not null` | `trigger_status_id`, `id` | The automation rule rows of one trigger status, the newest first, and the deletion of that record |
| index | `status`, `id` | The automation rule rows filtered by status, the newest first |

### `config.automation_rule_action`

One action of the rule.

- **Entities:** [E-F2-08](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `automation_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `notify-and-assign`, `change-the-record`, `ask-for-approval`, `call-outside` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`), deleted with it | `automation_rule_id` | - |
| unique | `automation_rule_id`, `position` | The automation rule action rows of one automation rule, in order |

### `config.automation_rule_action_setting`

One value of the settings of one automation rule action, so that the document is built back exactly.

- **Entities:** [E-F2-08](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `automation_rule_action_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.automation_rule_action`](#configautomation_rule_action) (`id`), deleted with it | `automation_rule_action_id` | - |
| unique | `automation_rule_action_id`, `path` | One setting of one automation rule action, and no second one with the same path |

### `config.automation_rule_condition`

One condition of the rule.

- **Entities:** [E-F2-08](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `automation_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |
| `operator` | `text` | no | 1 to 200 characters |
| `value` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`), deleted with it | `automation_rule_id` | - |
| unique | `automation_rule_id`, `position` | The automation rule condition rows of one automation rule, in order |

### `config.automation_rule_right`

What the rule's account may do on one record type.

- **Entities:** [E-F2-08](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `automation_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type_id` | `uuid` | no | - |
| `may_see` | `boolean` | no | default `false` |
| `may_create` | `boolean` | no | default `false` |
| `may_change` | `boolean` | no | default `false` |
| `may_delete` | `boolean` | no | default `false` |
| `may_approve` | `boolean` | no | default `false` |
| `may_export` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`), deleted with it | `automation_rule_id` | - |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `automation_rule_id`, `position` | The automation rule right rows of one automation rule, in order |
| index | `record_type_id`, `id` | The automation rule right rows of one record type, the newest first, and the deletion of that record |

### `config.bookable_resource_setting`

What makes a record type bookable: hours, slots, capacity, buffer and booking rules.

- **Entities:** [E-F2-17](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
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
| `record_type_id` | `uuid` | no | - |
| `slot` | `text` | no | one of `minutes`, `nights`; over 0 |
| `capacity` | `integer` | no | 1 or more; default `1` |
| `buffer_minutes` | `integer` | yes | default `0` |
| `lead_time_days` | `integer` | no | 0 or more |
| `cancel_limit_hours` | `integer` | no | 0 or more |
| `longest_minutes` | `integer` | yes | more than 0 |
| `booking_role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole); everyone when empty |
| `needs_approval` | `boolean` | no | default `false` |
| `slot_length` | `integer` | no | more than 0; minutes or nights, as the slot says |
| `state` | `text` | no | one of `draft`, `published`, `archived`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `record_type_id` | The bookable resource setting of one record type: never two |

### `config.bookable_resource_setting_opening_hour`

One period of a day when the resource can be booked.

- **Entities:** [E-F2-17](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `closes_at > opens_at`, a period ends after it starts, and a night is two rows

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bookable_resource_setting_id` | `uuid` | no | - |
| `weekday` | `text` | no | one of `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`; proposed |
| `opens_at` | `time` | no | proposed |
| `closes_at` | `time` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.bookable_resource_setting`](#configbookable_resource_setting) (`id`), deleted with it | `bookable_resource_setting_id` | - |
| unique | `bookable_resource_setting_id`, `weekday`, `opens_at` | One opening hour of one bookable resource setting, and no second one with the same weekday and opens at |

### `config.bulk_operation`

One change or mass action applied to many records, with its preview, its result and its undo (D521).

- **Entities:** [E-F2-31](../../../02-functional/f02-no-code-configuration/data/e-f02-31-bulk-operation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** user

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `record_type_id` | `uuid` | no | - |
| `selection` | `text` | no | one of `filter`, `list-of-records` |
| `records_selected` | `integer` | no | - |
| `to_change` | `integer` | no | - |
| `skipped` | `integer` | no | - |
| `undo_until` | `date` | no | at most 30 days |
| `state` | `text` | no | one of `previewed`, `applying`, `applied`, `undone`, `partly-undone`, `failed`, `expired`; default `previewed` |
| `mass_action` | `text` | yes | 1 to 200 characters; instead of new values |
| `run_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `run_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| index | `record_type_id`, `undo_until`, `id` | The bulk operation rows of one record type, by date, and the deletion of that record |
| index | `state`, `undo_until`, `id` | The bulk operation rows filtered by state, by date |
| index | `undo_until`, `id` | The bulk operation list by date, page by page |

### `config.bulk_operation_change`

One field and its new value.

- **Entities:** [E-F2-31](../../../02-functional/f02-no-code-configuration/data/e-f02-31-bulk-operation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bulk_operation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |
| `new_value` | `text` | yes | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.bulk_operation`](#configbulk_operation) (`id`), deleted with it | `bulk_operation_id` | - |
| unique | `bulk_operation_id`, `position` | The bulk operation change rows of one bulk operation, in order |

### `config.bulk_operation_old_value`

One value before the change, kept until the undo window ends.

- **Entities:** [E-F2-31](../../../02-functional/f02-no-code-configuration/data/e-f02-31-bulk-operation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bulk_operation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_id` | `uuid` | no | - |
| `field` | `text` | no | 1 to 200 characters |
| `old_value` | `text` | yes | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.bulk_operation`](#configbulk_operation) (`id`), deleted with it | `bulk_operation_id` | - |
| unique | `bulk_operation_id`, `position` | The bulk operation old value rows of one bulk operation, in order |

### `config.bulk_operation_skipped_reason`

Why records were left out, and how many.

- **Entities:** [E-F2-31](../../../02-functional/f02-no-code-configuration/data/e-f02-31-bulk-operation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bulk_operation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `reason` | `text` | no | 1 to 200 characters |
| `record_count` | `integer` | no | more than 0 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.bulk_operation`](#configbulk_operation) (`id`), deleted with it | `bulk_operation_id` | - |
| unique | `bulk_operation_id`, `position` | The bulk operation skipped reason rows of one bulk operation, in order |

### `config.cleaning_rule`

A rule that finds duplicates or stale records of one record type and proposes merges or archivals (D521).

- **Entities:** [E-F2-34](../../../02-functional/f02-no-code-configuration/data/e-f02-34-cleaning-rule.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** last scan

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique |
| `record_type_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `duplicates`, `stale` |
| `similarity_needed_percent` | `numeric(19,6)` | yes | 50 to 100; default `90` |
| `inactive_for_months` | `integer` | yes | 1 to 120; default `24` |
| `action` | `text` | no | one of `propose-merge`, `propose-archive`, `merge-by-itself`; merge by itself only for exact matches |
| `schedule` | `text` | no | one of `daily`, `weekly`, `monthly`; default `weekly` |
| `state` | `text` | no | one of `draft`, `active`, `paused`; default `draft` |
| `last_scan_on` | `date` | yes | - |
| `open_proposal_count` | `integer` | no | 0 or more; default `0` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `name` | One cleaning rule by its name, and no second one with it |
| index | `record_type_id`, `id` | The cleaning rule rows of one record type, the newest first, and the deletion of that record |
| index | `kind`, `id` | The cleaning rule rows filtered by kind, the newest first |
| index | `state`, `id` | The cleaning rule rows filtered by state, the newest first |

### `config.cleaning_rule_matching_field`

One field compared to find duplicates.

- **Entities:** [E-F2-34](../../../02-functional/f02-no-code-configuration/data/e-f02-34-cleaning-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cleaning_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.cleaning_rule`](#configcleaning_rule) (`id`), deleted with it | `cleaning_rule_id` | - |
| unique | `cleaning_rule_id`, `position` | The cleaning rule matching field rows of one cleaning rule, in order |

### `config.cleaning_rule_not_duplicate`

Two records that a person said are not the same.

- **Entities:** [E-F2-34](../../../02-functional/f02-no-code-configuration/data/e-f02-34-cleaning-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cleaning_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `first_record_id` | `uuid` | no | - |
| `second_record_id` | `uuid` | no | check `first_record_id < second_record_id` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.cleaning_rule`](#configcleaning_rule) (`id`), deleted with it | `cleaning_rule_id` | - |
| unique | `cleaning_rule_id`, `position` | The cleaning rule not duplicate rows of one cleaning rule, in order |

### `config.configuration_draft`

The configuration draft the flow charts name with the words "Draft", "change", "draft" (FL-F2-01, FL-F2-05, FL-F2-06, FL-F2-10). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F2-26](../../../02-functional/f02-no-code-configuration/data/e-f02-26-configuration-draft.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** area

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
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `origin` | `text` | no | one of `change`, `pack-import`; default `change` |
| `problems` | `text[]` | yes | 0 to 200 values |
| `published_as_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `open`, `published`, `discarded`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.configuration_version`](#configconfiguration_version) (`id`) | `published_as_id` | - |
| index, where `published_as_id is not null` | `published_as_id`, `id` | The configuration draft rows of one published as, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The configuration draft list in the order of the title, accents and case as people expect |
| index | `author_id`, `id` | The configuration draft rows of one author, the newest first |
| index | `state`, `id` | The configuration draft rows filtered by state, the newest first |

### `config.configuration_draft_area`

One record type or configuration item that the draft changes.

- **Entities:** [E-F2-26](../../../02-functional/f02-no-code-configuration/data/e-f02-26-configuration-draft.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `configuration_draft_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `record-type`, `configuration-item` |
| `name` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.configuration_draft`](#configconfiguration_draft) (`id`), deleted with it | `configuration_draft_id` | - |
| unique | `configuration_draft_id`, `position` | The configuration draft area rows of one configuration draft, in order |

### `config.configuration_draft_change`

One change of the draft, in plain words.

- **Entities:** [E-F2-26](../../../02-functional/f02-no-code-configuration/data/e-f02-26-configuration-draft.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `configuration_draft_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.configuration_draft`](#configconfiguration_draft) (`id`), deleted with it | `configuration_draft_id` | - |
| unique | `configuration_draft_id`, `position` | The configuration draft change rows of one configuration draft, in order |

### `config.configuration_draft_impact`

One thing that uses a changed item.

- **Entities:** [E-F2-26](../../../02-functional/f02-no-code-configuration/data/e-f02-26-configuration-draft.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `configuration_draft_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `used_by` | `text` | no | 1 to 200 characters |
| `changed_item` | `text` | no | 1 to 200 characters |
| `effect` | `text` | no | one of `renamed`, `broken` |
| `settled` | `boolean` | no | default `false`; fixed or accepted |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.configuration_draft`](#configconfiguration_draft) (`id`), deleted with it | `configuration_draft_id` | - |
| unique | `configuration_draft_id`, `position` | The configuration draft impact rows of one configuration draft, in order |

### `config.configuration_pack`

A shareable bundle of configuration (D134, D135); sector packs are packs.

- **Entities:** [E-F2-11](../../../02-functional/f02-no-code-configuration/data/e-f02-11-configuration-pack.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** in the store

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters |
| `simpleerp_version` | `text` | no | 1 to 200 characters |
| `content` | `text` | no | one of `record-types`, `templates`, `automations`, `roles`; no data, users or secrets (BR-F2-15) |
| `plugins_needed` | `text[]` | yes | 0 to 200 values |
| `sector` | `text` | yes | one of `sc01`, `sc02`, `sc03`, `sc04`, `sc05`, `sc06`, `sc07`, `sc08`, `sc09`, `sc10`, `sc11`, `sc12`, `sc13`, `sc14`, `sc15`, `sc16`, `sc17`, `sc18`, `sc19`, `sc20` |
| `state` | `text` | no | one of `published`; default `published` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; exported configuration pack (a bundle file, sector packs included), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The configuration pack list in the order of the name, accents and case as people expect |
| index | `sector`, `id` | The configuration pack rows filtered by sector, the newest first |

### `config.configuration_version`

A published state of the whole configuration (D97, D131, D132).

- **Entities:** [E-F2-10](../../../02-functional/f02-no-code-configuration/data/e-f02-10-configuration-version.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `number` | `integer` | no | increasing |
| `published_at` | `timestamptz` | no | default `now()` |
| `published_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `rolled_back_from` | `integer` | yes | more than 0; the number of the version put back |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `number`, `published_at`, `id` | The configuration version rows filtered by number, by date |
| index | `published_at`, `id` | The configuration version list by date, page by page |

### `config.configuration_version_change`

One change of the version, in plain words.

- **Entities:** [E-F2-10](../../../02-functional/f02-no-code-configuration/data/e-f02-10-configuration-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `configuration_version_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.configuration_version`](#configconfiguration_version) (`id`), deleted with it | `configuration_version_id` | - |
| unique | `configuration_version_id`, `position` | The configuration version change rows of one configuration version, in order |

### `config.custom_field`

A field a company adds to a record type (D94, D101).

- **Entities:** [E-F2-01](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Text, list, link fields can be

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters; open to custom fields (D103) |
| `name` | `text` | no | 1 to 200 characters; unique on the record type |
| `type` | `text` | no | one of `text`, `string`, `number`, `date`, `yes-no`, `list`, `money`, `percentage`, `duration`, `link-to-a-record`, `files-and-images`, `computed`, `location`, `phone-number` |
| `formula` | `text` | yes | 1 to 200 characters; valid, no loop |
| `status` | `text` | no | one of `draft`, `live`, `archived`; default `draft` |
| `required` | `boolean` | no | default `false` |
| `default_value` | `text` | yes | 1 to 1,000 characters |
| `minimum` | `numeric(19,6)` | yes | - |
| `maximum` | `numeric(19,6)` | yes | - |
| `unique_value` | `boolean` | no | default `false` |
| `format` | `text` | yes | 1 to 200 characters |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_custom_field, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`), deleted with it | `record_type_id` | - |
| unique | `record_type_id`, `name` | One custom field by its name in one record type, and no second one with it |
| unique | `record_type_id`, `position` | The custom field rows of one record type, in order |
| index, gin | `search` | Search of the custom field rows by the words of name |

### `config.custom_field_role`

One role that sees the field, and may change it or not.

- **Entities:** [E-F2-01](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `custom_field_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |
| `may_change` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.custom_field`](#configcustom_field) (`id`), deleted with it | `custom_field_id` | - |
| unique | `custom_field_id`, `position` | The custom field role rows of one custom field, in order |

### `config.custom_field_translation`

The texts of one custom field in one language.

- **Entities:** [E-F2-01](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `custom_field_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `labels` | `text` | yes | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.custom_field`](#configcustom_field) (`id`), deleted with it | `custom_field_id` | - |
| unique | `custom_field_id`, `language` | One translation of one custom field, and no second one with the same language |

### `config.document_folder`

A folder of the documents workspace: a real object with a name, a parent and its own access rights, that holds E-F2-13 Documents and other folders.

- **Entities:** [E-F2-35](../../../02-functional/f02-no-code-configuration/data/e-f02-35-document-folder.md)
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
| `name` | `text` | no | 1 to 100 characters; trimmed, no slash; unique among the folders of the same parent |
| `parent_id` | `uuid` | yes | - |
| `inherit_rights` | `boolean` | no | default `true`; when yes, the parent's rights apply too |
| `state` | `text` | no | one of `active`, `archived`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.document_folder`](#configdocument_folder) (`id`) | `parent_id` | - |
| unique | `name` | One document folder by its name, and no second one with it |
| index, where `parent_id is not null` | `parent_id`, `id` | The document folder rows of one parent, the newest first, and the deletion of that record |
| index | `state`, `id` | The document folder rows filtered by state, the newest first |

### `config.document_folder_access`

One right on the folder.

- **Entities:** [E-F2-35](../../../02-functional/f02-no-code-configuration/data/e-f02-35-document-folder.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(role_id, user_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `document_folder_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `level` | `text` | no | one of `read`, `add`, `manage`; default `read` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.document_folder`](#configdocument_folder) (`id`), deleted with it | `document_folder_id` | - |
| unique | `document_folder_id`, `position` | The document folder access rows of one document folder, in order |

### `config.document_template`

How one document type looks, in one language (D117, D118).

- **Entities:** [E-F2-06](../../../02-functional/f02-no-code-configuration/data/e-f02-06-document-template.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** type

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `document_type` | `text` | no | 1 to 200 characters |
| `name` | `text` | no | 1 to 200 characters; unique per type |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a language of the company |
| `applies_to` | `text` | yes | one of `per-document`, `per-customer` |
| `layout` | `text` | no | one of `blocks`, `html-and-css`; default `blocks` |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `document_type`, `name`, `language` | One document template by its language in one document type, and no second one with it |
| index | `language`, `id` | The document template rows filtered by language, the newest first |

### `config.email_template`

The subject and body of one outgoing email, per language (D119).

- **Entities:** [E-F2-07](../../../02-functional/f02-no-code-configuration/data/e-f02-07-email-template.md)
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
| `email` | `text` | no | 1 to 200 characters |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a language of the company |
| `subject` | `text` | no | 1 to 200 characters; required fields present |
| `body` | `text` | no | 1 to 10,000 characters; required fields present |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `email`, `id` | The email template rows filtered by email, the newest first |
| index | `language`, `id` | The email template rows filtered by language, the newest first |

### `config.field_rule`

A field's rights per role and its validation.

- **Entities:** [E-F2-22](../../../02-functional/f02-no-code-configuration/data/e-f02-22-field-rule.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(custom_field_id, core_field) = 1`, a custom field or a core field

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `validation` | `text` | yes | one of `format`, `range`, `required-when`, `unique` |
| `core_field` | `text` | yes | 1 to 255 characters |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |
| `custom_field_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.custom_field`](#configcustom_field) (`id`) | `custom_field_id` | - |
| unique | `custom_field_id` | One field rule by its custom field id, and no second one with it |
| unique | `core_field` | One field rule by its core field, and no second one with it |

### `config.field_rule_right`

What one role may do with the field.

- **Entities:** [E-F2-22](../../../02-functional/f02-no-code-configuration/data/e-f02-22-field-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `field_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |
| `right_kind` | `text` | no | one of `hidden`, `masked`, `read`, `change` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.field_rule`](#configfield_rule) (`id`), deleted with it | `field_rule_id` | - |
| unique | `field_rule_id`, `position` | The field rule right rows of one field rule, in order |

### `config.field_rule_translation`

The texts of one field rule in one language.

- **Entities:** [E-F2-22](../../../02-functional/f02-no-code-configuration/data/e-f02-22-field-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `field_rule_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `message` | `text` | yes | 1 to 500 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.field_rule`](#configfield_rule) (`id`), deleted with it | `field_rule_id` | - |
| unique | `field_rule_id`, `language` | One translation of one field rule, and no second one with the same language |

### `config.file_setting`

The company's limits on files and its virus scan: the largest document, the largest media file and whether files are scanned (D597). There is one per company, created with it. It is also the page of the storage the company uses.

- **Entities:** [E-F2-36](../../../02-functional/f02-no-code-configuration/data/e-f02-36-file-setting.md)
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
| `virus_scan` | `boolean` | no | default `true`; `off` only on the laptop profile |
| `document_limit_mb` | `integer` | no | 1 to 100; default `100` |
| `media_limit_gb` | `integer` | no | 1 to 5; default `5` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One file setting for the whole company |

### `config.form_layout`

How a record type's form is arranged for a role, on desktop and phone (D108, D110).

- **Entities:** [E-F2-03](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `read_only_from_field` | `text` | yes | 1 to 200 characters; a status of the record type; proposed |
| `read_only_from_status` | `text` | yes | 1 to 200 characters; a status of the record type; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`), deleted with it | `record_type_id` | - |
| unique | `record_type_id`, `position` | The form layout rows of one record type, in order |
| index | `record_type`, `id` | The form layout rows filtered by record type, the newest first |
| index, where `role_id is not null` | `role_id`, `id` | The form layout rows of one role, the newest first |

### `config.form_layout_condition`

A field shown only when another field has a value.

- **Entities:** [E-F2-03](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `form_layout_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |
| `when_field` | `text` | no | 1 to 200 characters |
| `when_value` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.form_layout`](#configform_layout) (`id`), deleted with it | `form_layout_id` | - |
| unique | `form_layout_id`, `position` | The form layout condition rows of one form layout, in order |

### `config.form_layout_phone_field`

One field of the phone layout, in order.

- **Entities:** [E-F2-03](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `form_layout_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.form_layout`](#configform_layout) (`id`), deleted with it | `form_layout_id` | - |
| unique | `form_layout_id`, `position` | The form layout phone field rows of one form layout, in order |

### `config.form_layout_section`

One section of the form, with its fields in order.

- **Entities:** [E-F2-03](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `form_layout_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `fields` | `text[]` | no | 1 to 200 values |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.form_layout`](#configform_layout) (`id`), deleted with it | `form_layout_id` | - |
| unique | `form_layout_id`, `position` | The form layout section rows of one form layout, in order |

### `config.list_view`

A saved arrangement of a list, shared per role or personal (D109); on a record type that has a place, the list can also be shown as a map, for the roles that hold the map right (D501, D502).

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `layout <> 'map' or map_place_field is not null`, a map needs the field of the place

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters |
| `record_type_id` | `uuid` | no | - |
| `layout` | `text` | no | one of `table`, `map`; default `table`; map only on a record type with a place field, for roles with the map right (BR-F1-32) |
| `owner_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `map_place_field` | `text` | yes | 1 to 255 characters |
| `map_colour_field` | `text` | yes | 1 to 255 characters |
| `map_label_field` | `text` | yes | 1 to 255 characters |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| index | `record_type_id`, `id` | The list view rows of one record type, the newest first, and the deletion of that record |
| index, where `owner_id is not null` | `owner_id`, `id` | The list view rows of one owner, the newest first |

### `config.list_view_column`

One column of the list, in order.

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `list_view_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.list_view`](#configlist_view) (`id`), deleted with it | `list_view_id` | - |
| unique | `list_view_id`, `field` | One column of one list view, and no second one with the same field |
| unique | `list_view_id`, `position` | The list view column rows of one list view, in order |

### `config.list_view_filter`

One filter of the list.

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `list_view_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.list_view`](#configlist_view) (`id`), deleted with it | `list_view_id` | - |
| unique | `list_view_id`, `position` | The list view filter rows of one list view, in order |

### `config.list_view_group`

One field that groups the rows of the list, in order.

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `list_view_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.list_view`](#configlist_view) (`id`), deleted with it | `list_view_id` | - |
| unique | `list_view_id`, `field` | One group of one list view, and no second one with the same field |
| unique | `list_view_id`, `position` | The list view group rows of one list view, in order |

### `config.list_view_shared_with`

The shared with of one list view, one row each.

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `list_view_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `list_view_id`, `shared_with_id` | The shared with rows of one list view, each once |
| foreign key to [`config.list_view`](#configlist_view) (`id`), deleted with it | `list_view_id` | - |
| index | `shared_with_id`, `list_view_id` | The list view rows of one shared with: the same link, read from the other side |

### `config.list_view_sort`

One field that sorts the list, in order.

- **Entities:** [E-F2-04](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `list_view_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `direction` | `text` | no | one of `ascending`, `descending`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.list_view`](#configlist_view) (`id`), deleted with it | `list_view_id` | - |
| unique | `list_view_id`, `field` | One sort of one list view, and no second one with the same field |
| unique | `list_view_id`, `position` | The list view sort rows of one list view, in order |

### `config.offline_change_queue`

The offline change queue the flow charts name with the words "Queued changes" (FL-F2-09). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F2-28](../../../02-functional/f02-no-code-configuration/data/e-f02-28-offline-change-queue.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** changes by record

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
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `phone` | `text` | no | 1 to 200 characters |
| `change_status` | `text` | no | one of `waiting`, `sent`, `refused`, `to-choose`; default `waiting`; the record type's conflict rule, BR-F2-21 |
| `waiting` | `integer` | no | default `0` |
| `last_sync_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |
| `offline_form_setting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.offline_form_setting`](#configoffline_form_setting) (`id`) | `offline_form_setting_id` | - |
| index, where `offline_form_setting_id is not null` | `offline_form_setting_id`, `id` | The offline change queue rows of one offline form setting, the newest first, and the deletion of that record |
| index | `user_id`, `id` | The offline change queue rows of one user, the newest first |
| index | `phone`, `id` | The offline change queue rows filtered by phone, the newest first |
| index | `state`, `id` | The offline change queue rows filtered by state, the newest first |

### `config.offline_change_queue_change`

One change made without a connection, in the order it was made.

- **Entities:** [E-F2-28](../../../02-functional/f02-no-code-configuration/data/e-f02-28-offline-change-queue.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `offline_change_queue_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_id` | `uuid` | no | - |
| `form` | `text` | no | 1 to 200 characters |
| `made_at` | `timestamptz` | no | - |
| `status` | `text` | no | one of `waiting`, `sent`, `refused`, `to-choose`; default `waiting` |
| `reason` | `text` | yes | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.offline_change_queue`](#configoffline_change_queue) (`id`), deleted with it | `offline_change_queue_id` | - |
| unique | `offline_change_queue_id`, `position` | The offline change queue change rows of one offline change queue, in order |

### `config.offline_form_setting`

What a phone keeps of a record type offline, and how it syncs.

- **Entities:** [E-F2-20](../../../02-functional/f02-no-code-configuration/data/e-f02-20-offline-form-setting.md)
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
| `record_type_id` | `uuid` | no | - |
| `conflict_rule` | `text` | no | one of `last-change`, `merge`, `ask`; default `merge` |
| `state` | `text` | no | one of `draft`, `published`, `archived`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `record_type_id` | The offline form setting of one record type: never two |

### `config.offline_form_setting_filter`

One filter of the records kept on the phone.

- **Entities:** [E-F2-20](../../../02-functional/f02-no-code-configuration/data/e-f02-20-offline-form-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `offline_form_setting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.offline_form_setting`](#configoffline_form_setting) (`id`), deleted with it | `offline_form_setting_id` | - |
| unique | `offline_form_setting_id`, `position` | The offline form setting filter rows of one offline form setting, in order |

### `config.offline_form_setting_role`

The roles of one offline form setting, one row each.

- **Entities:** [E-F2-20](../../../02-functional/f02-no-code-configuration/data/e-f02-20-offline-form-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `offline_form_setting_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `offline_form_setting_id`, `role_id` | The role rows of one offline form setting, each once |
| foreign key to [`config.offline_form_setting`](#configoffline_form_setting) (`id`), deleted with it | `offline_form_setting_id` | - |
| index | `role_id`, `offline_form_setting_id` | The offline form setting rows of one role: the same link, read from the other side |

### `config.portal_exposure`

How a record type shows on a portal: audience, fields, related lists and actions.

- **Entities:** [E-F2-19](../../../02-functional/f02-no-code-configuration/data/e-f02-19-portal-exposure.md)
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
| `record_type_id` | `uuid` | no | - |
| `audience` | `text` | no | 1 to 200 characters |
| `actions` | `text[]` | no | any of `comment`, `upload`, `confirm`, `pay`; default `{}`; comment, upload, confirm, pay |
| `state` | `text` | no | one of `draft`, `published`, `archived`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `record_type_id`, `audience` | The portal exposure of one record type and audience: never two |

### `config.portal_exposure_field`

One field shown on the portal.

- **Entities:** [E-F2-19](../../../02-functional/f02-no-code-configuration/data/e-f02-19-portal-exposure.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `portal_exposure_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.portal_exposure`](#configportal_exposure) (`id`), deleted with it | `portal_exposure_id` | - |
| unique | `portal_exposure_id`, `position` | The portal exposure field rows of one portal exposure, in order |

### `config.record_status`

The statuses of a record type and the moves allowed between them (D105).

- **Entities:** [E-F2-02](../../../02-functional/f02-no-code-configuration/data/e-f02-02-status-and-transition.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** status

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `order` | `integer` | no | - |
| `core` | `boolean` | no | default `false`; set by SimpleERP (BR-F2-05) |
| `colour` | `text` | yes | 1 to 200 characters |
| `icon` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`), deleted with it | `record_type_id` | - |
| unique | `record_type_id`, `position` | The record status rows of one record type, in order |

### `config.record_status_transition`

One change of status allowed from this one.

- **Entities:** [E-F2-02](../../../02-functional/f02-no-code-configuration/data/e-f02-02-status-and-transition.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_status_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `to_status_id` | `uuid` | no | - |
| `needed_role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `needed_fields` | `text[]` | no | 0 to 200 values; default `{}` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.record_status`](#configrecord_status) (`id`), deleted with it | `record_status_id` | - |
| foreign key to [`config.record_status`](#configrecord_status) (`id`) | `to_status_id` | - |
| unique | `record_status_id`, `position` | The record status transition rows of one record status, in order |
| index | `to_status_id`, `id` | The record status transition rows of one to status, the newest first, and the deletion of that record |

### `config.record_status_translation`

The texts of one record status in one language.

- **Entities:** [E-F2-02](../../../02-functional/f02-no-code-configuration/data/e-f02-02-status-and-transition.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_status_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `status_label` | `text` | no | 1 to 200 characters; unique on the record type; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.record_status`](#configrecord_status) (`id`), deleted with it | `record_status_id` | - |
| unique | `record_status_id`, `language` | One translation of one record status, and no second one with the same language |
| unique | `status_label` | One record status translation by its status label, and no second one with it |

### `config.record_type`

A kind of record: core, from a plugin, or created in F2 (D94, D111).

- **Entities:** [E-F2-05](../../../02-functional/f02-no-code-configuration/data/e-f02-05-record-type.md)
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
| `icon` | `text` | no | 1 to 200 characters; default `box` |
| `source` | `text` | no | one of `core`, `plugin`, `f2`; default `f2` |
| `open_to_custom_fields` | `boolean` | no | default `true`; set by its plugin for plugin types (D103) |
| `model` | `text` | yes | 1 to 200 characters |
| `status` | `text` | no | one of `draft`, `live`, `archived`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `config.record_type_translation`

The texts of one record type in one language.

- **Entities:** [E-F2-05](../../../02-functional/f02-no-code-configuration/data/e-f02-05-record-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `record_type_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `name` | `text` | no | 1 to 200 characters; unique; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.record_type`](#configrecord_type) (`id`), deleted with it | `record_type_id` | - |
| unique | `record_type_id`, `language` | One translation of one record type, and no second one with the same language |
| unique | `name` | One record type translation by its name, and no second one with it |

### `config.request_type`

The kind of work a customer may ask for, and how it is scheduled: the employees' attributes that count, each required or preferred with a weight, the default duration, the weights of the scheduling objectives, and whether automatic mode is allowed. A configurator sets it up; the planner may add or relax one attribute on a single request, logged (decided by the owner on 2026-11-13, VD-28 and VD-29).

- **Entities:** [E-F2-25](../../../02-functional/f02-no-code-configuration/data/e-f02-25-request-type.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** required qualification

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique in the company |
| `kind` | `text` | no | one of `service-or-intervention`, `order-to-fulfil-and-deliver`, `project-or-engagement`, `booking-or-appointment` |
| `default_duration_minutes` | `integer` | no | more than 0; default `60` |
| `automatic_mode_allowed` | `boolean` | no | default `false` |
| `place_needed` | `boolean` | no | default `true` |
| `status` | `text` | no | one of `draft`, `published`, `retired`; default `draft` |
| `qualification_type_id` | `uuid` | yes | the id of [`hr.qualification_type`](hr.md#hrqualification_type) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One request type by its name, and no second one with it |
| index | `kind`, `id` | The request type rows filtered by kind, the newest first |
| index | `status`, `id` | The request type rows filtered by status, the newest first |

### `config.request_type_attribute`

One thing the work needs of the person.

- **Entities:** [E-F2-25](../../../02-functional/f02-no-code-configuration/data/e-f02-25-request-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `required = (weight is null)`, a preferred attribute has a weight, a required one has none
- **Check:** `not legal or required`, a legal attribute is required

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `request_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `family` | `text` | no | one of `degree-or-qualification`, `skill-or-language`, `place-or-travel`, `person-or-contract` |
| `attribute` | `text` | no | 1 to 200 characters |
| `required` | `boolean` | no | default `false` |
| `weight` | `smallint` | yes | 1 to 5; for a preferred attribute |
| `level_or_value` | `text` | yes | 1 to 200 characters |
| `legal` | `boolean` | no | default `false`; set by a country pack: then required and locked |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.request_type`](#configrequest_type) (`id`), deleted with it | `request_type_id` | - |
| unique | `request_type_id`, `position` | The request type attribute rows of one request type, in order |

### `config.request_type_linked_record_type`

One record type linked to the request type.

- **Entities:** [E-F2-25](../../../02-functional/f02-no-code-configuration/data/e-f02-25-request-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `request_type_id` | `uuid` | no | - |
| `record_type_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `request_type_id`, `record_type_id` | The record type rows of one request type, each once |
| foreign key to [`config.request_type`](#configrequest_type) (`id`), deleted with it | `request_type_id` | - |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| index | `record_type_id`, `request_type_id` | The request type rows of one record type: the same link, read from the other side |

### `config.request_type_objective_weight`

The weight of one objective.

- **Entities:** [E-F2-25](../../../02-functional/f02-no-code-configuration/data/e-f02-25-request-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `request_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `objective` | `text` | no | one of `lateness`, `travel`, `customer-preferences`, `fair-workload`, `cost-and-margin` |
| `weight` | `smallint` | no | 0 to 100 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.request_type`](#configrequest_type) (`id`), deleted with it | `request_type_id` | - |
| unique | `request_type_id`, `position` | The request type objective weight rows of one request type, in order |

### `config.resource_booking`

One booking of one or more resources for a time, by someone, linked to a record.

- **Entities:** [E-F2-18](../../../02-functional/f02-no-code-configuration/data/e-f02-18-resource-booking.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(booked_for_user_id, booked_for_contact_id) = 1`, a booking is for a user or for a contact
- **Filtered without an index:** resource, booker, booking calendar

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `starts_at` | `timestamptz` | no | within the rules |
| `ends_at` | `timestamptz` | no | within the rules |
| `booked_for_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `booked_for_contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact); personal data |
| `linked_record_type` | `text` | yes | 1 to 64 characters |
| `linked_record_id` | `uuid` | yes | check `(linked_record_type is null) = (linked_record_id is null)` |
| `status` | `text` | no | one of `requested`, `confirmed`, `cancelled`, `done`, `no-show`; default `confirmed` |
| `bookable_resource_setting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.bookable_resource_setting`](#configbookable_resource_setting) (`id`) | `bookable_resource_setting_id` | - |
| index, where `bookable_resource_setting_id is not null` | `bookable_resource_setting_id`, `starts_at`, `id` | The resource booking rows of one bookable resource setting, by date, and the deletion of that record |
| index | `status`, `starts_at`, `id` | The resource booking rows filtered by status, by date |
| index | `starts_at`, `id` | The resource booking list by date, page by page |

### `config.resource_booking_resource`

One resource booked.

- **Entities:** [E-F2-18](../../../02-functional/f02-no-code-configuration/data/e-f02-18-resource-booking.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `resource_booking_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type_id` | `uuid` | no | - |
| `record_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.resource_booking`](#configresource_booking) (`id`), deleted with it | `resource_booking_id` | - |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `resource_booking_id`, `position` | The resource booking resource rows of one resource booking, in order |
| index | `record_type_id`, `id` | The resource booking resource rows of one record type, the newest first, and the deletion of that record |

### `config.scheduled_trigger`

The time part of a rule: an offset from a date field or a recurring schedule, with its window and its runs (D521).

- **Entities:** [E-F2-32](../../../02-functional/f02-no-code-configuration/data/e-f02-32-scheduled-trigger.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `offset_count is null or offset_count <= case offset_unit when 'days' then 365 else 72 end`, 365 days or 72 hours at most
- **Filtered without an index:** rule, runs by date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `automation_rule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `offset`, `schedule` |
| `date_field` | `text` | yes | 1 to 200 characters |
| `time_zone` | `text` | no | 1 to 200 characters |
| `window_hours` | `numeric(19,6)` | no | 1 to 168; default `24` |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `retired`; default `draft` |
| `last_run_at` | `timestamptz` | yes | - |
| `next_run_at` | `timestamptz` | yes | - |
| `days` | `text[]` | no | 1 to 200 values; the days of the week or of the month |
| `run_time` | `time` | no | - |
| `offset_count` | `integer` | yes | 1 or more |
| `offset_unit` | `text` | yes | one of `days`, `hours` |
| `offset_side` | `text` | yes | one of `before`, `after` |
| `last_run_due` | `integer` | yes | 0 or more |
| `last_run_handled` | `integer` | yes | 0 or more |
| `last_run_skipped` | `integer` | yes | 0 or more |
| `last_run_failed` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`), deleted with it | `automation_rule_id` | - |
| unique | `automation_rule_id`, `position` | The scheduled trigger rows of one automation rule, in order |
| index | `state`, `next_run_at`, `id` | The scheduled trigger rows filtered by state, by date |

### `config.script_step`

A short script of a rule or workflow step: its source, inputs, outputs, limits and its runs (D521).

- **Entities:** [E-F2-30](../../../02-functional/f02-no-code-configuration/data/e-f02-30-script-step.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(workflow_id, automation_rule_id) = 1`, workflow or rule: one of 2 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique in the workflow |
| `workflow_id` | `uuid` | yes | - |
| `automation_rule_id` | `uuid` | yes | - |
| `source` | `text` | no | 1 to 200 characters; up to 200 lines, language version fixed per step |
| `time_limit_seconds` | `integer` | no | default `2`; within the platform maximum |
| `memory_limit` | `integer` | no | default `64`; within the platform maximum |
| `step_version` | `integer` | no | default `1` |
| `state` | `text` | no | one of `draft`, `tested`, `published`, `failed`, `retired`; default `draft` |
| `runs` | `integer` | yes | default `0` |
| `failures` | `integer` | yes | - |
| `over_limit` | `integer` | yes | - |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `last_test_ms` | `integer` | yes | 0 or more |
| `last_test_memory_mb` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.workflow`](#configworkflow) (`id`) | `workflow_id` | - |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`) | `automation_rule_id` | - |
| unique | `workflow_id`, `name` | One script step by its name in one workflow, and no second one with it |
| index, where `automation_rule_id is not null` | `automation_rule_id`, `id` | The script step rows of one automation rule, the newest first, and the deletion of that record |
| index | `state`, `id` | The script step rows filtered by state, the newest first |
| index | `author_id`, `id` | The script step rows of one author, the newest first |

### `config.script_step_input`

The inputs of one script step, in order.

- **Entities:** [E-F2-30](../../../02-functional/f02-no-code-configuration/data/e-f02-30-script-step.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `script_step_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | yes | 1 to 200 characters |
| `type` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.script_step`](#configscript_step) (`id`), deleted with it | `script_step_id` | - |
| unique | `script_step_id`, `position` | The script step input rows of one script step, in order |

### `config.script_step_output`

The outputs of one script step, in order.

- **Entities:** [E-F2-30](../../../02-functional/f02-no-code-configuration/data/e-f02-30-script-step.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `script_step_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `type` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.script_step`](#configscript_step) (`id`), deleted with it | `script_step_id` | - |
| unique | `script_step_id`, `position` | The script step output rows of one script step, in order |

### `config.script_step_test_output`

One output of the last test.

- **Entities:** [E-F2-30](../../../02-functional/f02-no-code-configuration/data/e-f02-30-script-step.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `script_step_id` | `uuid` | no | - |
| `name` | `text` | no | 1 to 200 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.script_step`](#configscript_step) (`id`), deleted with it | `script_step_id` | - |
| unique | `script_step_id`, `name` | One test output of one script step, and no second one with the same name |

### `config.signature_request`

A document sent for signature.

- **Entities:** [E-F2-14](../../../02-functional/f02-no-code-configuration/data/e-f02-14-signature-request.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `level` | `text` | no | one of `simple`, `advanced`, `qualified`; default `simple`; CR-FR-020 |
| `state` | `text` | no | one of `sent`, `signed`, `refused`, `expired`; default `sent` |
| `stored_document_id` | `uuid` | yes | - |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; document sent for signature, then the signed PDF, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.stored_document`](#configstored_document) (`id`) | `stored_document_id` | - |
| index, where `stored_document_id is not null` | `stored_document_id`, `id` | The signature request rows of one stored document, the newest first, and the deletion of that record |

### `config.signature_request_signer`

One signer, in the order of the signatures.

- **Entities:** [E-F2-14](../../../02-functional/f02-no-code-configuration/data/e-f02-14-signature-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(contact_id, role_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `signature_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact) |
| `role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `signed_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.signature_request`](#configsignature_request) (`id`), deleted with it | `signature_request_id` | - |
| unique | `signature_request_id`, `position` | The signature request signer rows of one signature request, in order |

### `config.spreadsheet`

A spreadsheet or dashboard fed live by ERP data.

- **Entities:** [E-F2-12](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md)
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
| `name` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The spreadsheet list in the order of the name, accents and case as people expect |

### `config.spreadsheet_shared_role`

One role that may open the spreadsheet.

- **Entities:** [E-F2-12](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `spreadsheet_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `spreadsheet_id`, `role_id` | The role rows of one spreadsheet, each once |
| foreign key to [`config.spreadsheet`](#configspreadsheet) (`id`), deleted with it | `spreadsheet_id` | - |
| index | `role_id`, `spreadsheet_id` | The spreadsheet rows of one role: the same link, read from the other side |

### `config.spreadsheet_shared_with`

The shared with of one spreadsheet, one row each.

- **Entities:** [E-F2-12](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `spreadsheet_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `spreadsheet_id`, `shared_with_id` | The shared with rows of one spreadsheet, each once |
| foreign key to [`config.spreadsheet`](#configspreadsheet) (`id`), deleted with it | `spreadsheet_id` | - |
| index | `shared_with_id`, `spreadsheet_id` | The spreadsheet rows of one shared with: the same link, read from the other side |

### `config.spreadsheet_source`

One query on the records that fills the spreadsheet.

- **Entities:** [E-F2-12](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `spreadsheet_id` | `uuid` | no | - |
| `name` | `text` | no | 1 to 200 characters; proposed |
| `record_type_id` | `uuid` | no | proposed |
| `fields` | `text[]` | no | 1 to 200 values; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.spreadsheet`](#configspreadsheet) (`id`), deleted with it | `spreadsheet_id` | - |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `spreadsheet_id`, `name` | One source of one spreadsheet, and no second one with the same name |
| index | `record_type_id`, `id` | The spreadsheet source rows of one record type, the newest first, and the deletion of that record |

### `config.spreadsheet_source_filter`

One filter of the source.

- **Entities:** [E-F2-12](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `spreadsheet_source_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.spreadsheet_source`](#configspreadsheet_source) (`id`), deleted with it | `spreadsheet_source_id` | - |
| unique | `spreadsheet_source_id`, `position` | The spreadsheet source filter rows of one spreadsheet source, in order |

### `config.stored_document`

A file in the documents workspace, with its place, its state and its scan. The file itself is in the object-storage bucket of the company, and this row is the only description of it (D597). A deleted document is the same row with "deleted at" filled: the bin is not a second entity.

- **Entities:** [E-F2-13](../../../02-functional/f02-no-code-configuration/data/e-f02-13-document.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** date, tags, bin by deleted at, file's text is

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 255 characters; trimmed, no slash |
| `folder_id` | `uuid` | no | - |
| `tags` | `text[]` | no | 200 values at most; default `{}`; each 1 to 40 characters |
| `linked_record_type` | `text` | yes | 1 to 64 characters; a record the person may see |
| `linked_record_id` | `uuid` | yes | check `(linked_record_type is null) = (linked_record_id is null)`; a record the person may see |
| `state` | `text` | no | one of `to-sort`, `to-validate`, `done`; default `to-sort` |
| `scan_result` | `text` | no | one of `none`, `queued`, `scanning`, `clean`, `infected`, `failed`, `skipped`; default `none`; `none` until the file is received; `skipped` only when the scan is off |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `kept_until` | `date` | yes | set by the record that needs the file (an issued invoice, a payslip); empty when no legal period applies |
| `deleted_at` | `timestamptz` | yes | empty while the document is listed; filled with "deleted by" |
| `deleted_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `media_type` | `text` | yes | 1 to 200 characters; filled with the address of the file |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; a file in the documents workspace (supplier bill, scan, contract), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_stored_document, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.document_folder`](#configdocument_folder) (`id`) | `folder_id` | - |
| index | `folder_id`, `id` | The stored document rows of one folder, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The stored document list in the order of the name, accents and case as people expect |
| index | `owner_id`, `id` | The stored document rows of one owner, the newest first |
| index, where `linked_record_id is not null` | `linked_record_type`, `linked_record_id`, `id` | The stored document rows of one linked record, the newest first |
| index, gin | `search` | Search of the stored document rows by the words of name |

### `config.test_case`

A sample record and the outcome a rule or workflow must give.

- **Entities:** [E-F2-21](../../../02-functional/f02-no-code-configuration/data/e-f02-21-test-case.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Per rule

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `rule_or_workflow_id` | `uuid` | no | - |
| `last_result` | `text` | yes | one of `passed`, `failed`, `broken` |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `automation_rule_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.workflow`](#configworkflow) (`id`) | `rule_or_workflow_id` | - |
| foreign key to [`config.automation_rule`](#configautomation_rule) (`id`) | `automation_rule_id` | - |
| index | `rule_or_workflow_id`, `id` | The test case rows of one rule or workflow, the newest first, and the deletion of that record |
| index, where `automation_rule_id is not null` | `automation_rule_id`, `id` | The test case rows of one automation rule, the newest first, and the deletion of that record |

### `config.test_case_expected_value`

One value of the expected of one test case, so that the document is built back exactly.

- **Entities:** [E-F2-21](../../../02-functional/f02-no-code-configuration/data/e-f02-21-test-case.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `test_case_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.test_case`](#configtest_case) (`id`), deleted with it | `test_case_id` | - |
| unique | `test_case_id`, `path` | One expected value of one test case, and no second one with the same path |

### `config.test_case_sample_value`

One value of the sample record of one test case, so that the document is built back exactly.

- **Entities:** [E-F2-21](../../../02-functional/f02-no-code-configuration/data/e-f02-21-test-case.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `test_case_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.test_case`](#configtest_case) (`id`), deleted with it | `test_case_id` | - |
| unique | `test_case_id`, `path` | One sample value of one test case, and no second one with the same path |

### `config.translation_entry`

One translated text of a screen in one language, with its review state and the pack it ships in (D521).

- **Entities:** [E-F2-33](../../../02-functional/f02-no-code-configuration/data/e-f02-33-translation-entry.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** screen, entries outdated

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `screen_and_element` | `text` | no | 1 to 200 characters; unique with the language |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; an active language of the company |
| `source_text` | `text` | no | 1 to 10,000 characters |
| `translated_text` | `text` | no | 1 to 10,000 characters; keeps every placeholder of the source |
| `machine_suggested` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `draft`, `reviewed`, `published`, `outdated`; default `draft` |
| `written_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `reviewed_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `pack_id` | `uuid` | no | - |
| `source_version` | `integer` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.configuration_pack`](#configconfiguration_pack) (`id`) | `pack_id` | - |
| unique | `language`, `screen_and_element` | One translation entry by its screen and element in one language, and no second one with it |
| index | `pack_id`, `id` | The translation entry rows of one pack, the newest first, and the deletion of that record |
| index | `state`, `id` | The translation entry rows filtered by state, the newest first |

### `config.visual_view`

A kanban, calendar, map, Gantt or timeline view of a record type.

- **Entities:** [E-F2-16](../../../02-functional/f02-no-code-configuration/data/e-f02-16-visual-view.md)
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
| `type` | `text` | no | one of `kanban`, `calendar`, `map`, `gantt`, `timeline` |
| `column_field` | `text` | yes | 1 to 200 characters |
| `date_field` | `text` | yes | 1 to 200 characters |
| `start_field` | `text` | yes | 1 to 200 characters |
| `end_field` | `text` | yes | 1 to 200 characters |
| `address_field` | `text` | yes | 1 to 200 characters |
| `colour_field` | `text` | yes | 1 to 200 characters |
| `state` | `text` | no | one of `draft`, `published`, `archived`; default `draft` |
| `record_type_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| index, where `record_type_id is not null` | `record_type_id`, `id` | The visual view rows of one record type, the newest first, and the deletion of that record |

### `config.visual_view_card_field`

One field shown on the cards, at most four.

- **Entities:** [E-F2-16](../../../02-functional/f02-no-code-configuration/data/e-f02-16-visual-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `visual_view_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.visual_view`](#configvisual_view) (`id`), deleted with it | `visual_view_id` | - |
| unique | `visual_view_id`, `position` | The visual view card field rows of one visual view, in order |

### `config.visual_view_shared_with`

The shared with of one visual view, one row each.

- **Entities:** [E-F2-16](../../../02-functional/f02-no-code-configuration/data/e-f02-16-visual-view.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `visual_view_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `visual_view_id`, `shared_with_id` | The shared with rows of one visual view, each once |
| foreign key to [`config.visual_view`](#configvisual_view) (`id`), deleted with it | `visual_view_id` | - |
| index | `shared_with_id`, `visual_view_id` | The visual view rows of one shared with: the same link, read from the other side |

### `config.workflow`

A multi-step automation drawn in the designer (D129, D130).

- **Entities:** [E-F2-09](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** instances by record

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique |
| `status` | `text` | no | one of `draft`, `published`, `paused`; default `draft` |
| `trigger_kind` | `text` | no | one of `record`, `date`, `schedule`, `outside-event`; proposed |
| `trigger_record_type_id` | `uuid` | yes | the record type watched, for a record or a date; proposed |
| `trigger_field` | `text` | yes | 1 to 200 characters; the field changed, or the date field reached; proposed |
| `trigger_status_id` | `uuid` | yes | the status reached, when the trigger is a status; proposed |
| `trigger_days` | `integer` | yes | -3,650 to 3,650; the days after the date, negative before it; proposed |
| `trigger_every` | `text` | yes | one of `day`, `week`, `month`; for a schedule; proposed |
| `trigger_day` | `smallint` | yes | 1 to 31; the day of the week or of the month; proposed |
| `trigger_time` | `time` | yes | proposed |
| `trigger_outside_event` | `text` | yes | one of `webhook`, `email`, `file`; for an outside event; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `trigger_record_type_id` | - |
| foreign key to [`config.record_status`](#configrecord_status) (`id`) | `trigger_status_id` | - |
| unique | `name` | One workflow by its name, and no second one with it |
| index, where `trigger_record_type_id is not null` | `trigger_record_type_id`, `id` | The workflow rows of one trigger record type, the newest first, and the deletion of that record |
| index, where `trigger_status_id is not null` | `trigger_status_id`, `id` | The workflow rows of one trigger status, the newest first, and the deletion of that record |
| index | `status`, `id` | The workflow rows filtered by status, the newest first |

### `config.workflow_block`

One block of the graph.

- **Entities:** [E-F2-09](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_id` | `uuid` | no | - |
| `key` | `text` | no | 1 to 60 characters; its name in the graph; proposed |
| `kind` | `text` | no | one of `branch`, `wait`, `parallel`, `join`, `human-task`, `form`, `call`, `ai`; proposed |
| `label` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow`](#configworkflow) (`id`), deleted with it | `workflow_id` | - |
| unique | `workflow_id`, `key` | One block of one workflow, and no second one with the same key |

### `config.workflow_block_setting`

One value of the settings of one workflow block, so that the document is built back exactly.

- **Entities:** [E-F2-09](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_block_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow_block`](#configworkflow_block) (`id`), deleted with it | `workflow_block_id` | - |
| unique | `workflow_block_id`, `path` | One setting of one workflow block, and no second one with the same path |

### `config.workflow_link`

One arrow of the graph, from one block to the next.

- **Entities:** [E-F2-09](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_id` | `uuid` | no | - |
| `from_key` | `text` | no | 1 to 60 characters; proposed |
| `to_key` | `text` | no | 1 to 60 characters; proposed |
| `answer` | `text` | yes | 1 to 200 characters; the answer of a branch that follows the arrow; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow`](#configworkflow) (`id`), deleted with it | `workflow_id` | - |
| unique | `workflow_id`, `from_key`, `to_key` | One link of one workflow, and no second one with the same from key and to key |

### `config.workflow_right`

What the workflow's account may do on one record type.

- **Entities:** [E-F2-09](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type_id` | `uuid` | no | - |
| `may_see` | `boolean` | no | default `false` |
| `may_create` | `boolean` | no | default `false` |
| `may_change` | `boolean` | no | default `false` |
| `may_delete` | `boolean` | no | default `false` |
| `may_approve` | `boolean` | no | default `false` |
| `may_export` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow`](#configworkflow) (`id`), deleted with it | `workflow_id` | - |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `record_type_id` | - |
| unique | `workflow_id`, `position` | The workflow right rows of one workflow, in order |
| index | `record_type_id`, `id` | The workflow right rows of one record type, the newest first, and the deletion of that record |

### `config.workflow_template`

The workflow template the flow charts name with the words "Template" (FL-F2-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F2-29](../../../02-functional/f02-no-code-configuration/data/e-f02-29-workflow-template.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** trigger

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |
| `trigger_kind` | `text` | no | one of `record`, `date`, `schedule`, `outside-event`; proposed |
| `trigger_record_type_id` | `uuid` | yes | the record type watched, for a record or a date; proposed |
| `trigger_field` | `text` | yes | 1 to 200 characters; the field changed, or the date field reached; proposed |
| `trigger_status_id` | `uuid` | yes | the status reached, when the trigger is a status; proposed |
| `trigger_days` | `integer` | yes | -3,650 to 3,650; the days after the date, negative before it; proposed |
| `trigger_every` | `text` | yes | one of `day`, `week`, `month`; for a schedule; proposed |
| `trigger_day` | `smallint` | yes | 1 to 31; the day of the week or of the month; proposed |
| `trigger_time` | `time` | yes | proposed |
| `trigger_outside_event` | `text` | yes | one of `webhook`, `email`, `file`; for an outside event; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`config.record_type`](#configrecord_type) (`id`) | `trigger_record_type_id` | - |
| foreign key to [`config.record_status`](#configrecord_status) (`id`) | `trigger_status_id` | - |
| index, where `trigger_record_type_id is not null` | `trigger_record_type_id`, `id` | The workflow template rows of one trigger record type, the newest first, and the deletion of that record |
| index, where `trigger_status_id is not null` | `trigger_status_id`, `id` | The workflow template rows of one trigger status, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The workflow template list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The workflow template rows filtered by state, the newest first |

### `config.workflow_template_block`

One block of the graph.

- **Entities:** [E-F2-29](../../../02-functional/f02-no-code-configuration/data/e-f02-29-workflow-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_template_id` | `uuid` | no | - |
| `key` | `text` | no | 1 to 60 characters; its name in the graph; proposed |
| `kind` | `text` | no | one of `branch`, `wait`, `parallel`, `join`, `human-task`, `form`, `call`, `ai`; proposed |
| `label` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow_template`](#configworkflow_template) (`id`), deleted with it | `workflow_template_id` | - |
| unique | `workflow_template_id`, `key` | One block of one workflow template, and no second one with the same key |

### `config.workflow_template_block_setting`

One value of the settings of one workflow template block, so that the document is built back exactly.

- **Entities:** [E-F2-29](../../../02-functional/f02-no-code-configuration/data/e-f02-29-workflow-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_template_block_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow_template_block`](#configworkflow_template_block) (`id`), deleted with it | `workflow_template_block_id` | - |
| unique | `workflow_template_block_id`, `path` | One setting of one workflow template block, and no second one with the same path |

### `config.workflow_template_link`

One arrow of the graph, from one block to the next.

- **Entities:** [E-F2-29](../../../02-functional/f02-no-code-configuration/data/e-f02-29-workflow-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `workflow_template_id` | `uuid` | no | - |
| `from_key` | `text` | no | 1 to 60 characters; proposed |
| `to_key` | `text` | no | 1 to 60 characters; proposed |
| `answer` | `text` | yes | 1 to 200 characters; the answer of a branch that follows the arrow; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`config.workflow_template`](#configworkflow_template) (`id`), deleted with it | `workflow_template_id` | - |
| unique | `workflow_template_id`, `from_key`, `to_key` | One link of one workflow template, and no second one with the same from key and to key |

### `config.legal_mention`

The legal mention the flow charts name with the words "Legal mentions" (FL-F2-02). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F2-27](../../../02-functional/f02-no-code-configuration/data/e-f02-27-legal-mention.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read
- **Filtered without an index:** document type

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters |
| `document_types` | `text[]` | no | 200 values at most; default `{}` |
| `wording` | `text` | no | 1 to 10,000 characters; the country pack's rule |
| `language` | `text` | yes | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a language of the company |
| `source` | `text` | no | 1 to 200 characters |
| `locked` | `boolean` | no | default `true`; never removed or hidden, BR-F2-10 |
| `state` | `text` | no | one of `active`; default `active` |
| `place` | `text` | no | 1 to 64 characters |
| `type_size` | `text` | no | 1 to 64 characters; never under the minimum legible size |
| `country_rule_id` | `uuid` | yes | the id of [`legal.country_rule`](legal.md#legalcountry_rule) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name`, `pack_version` | One legal mention by its pack version, and no second one with it |

---

⬅️ [Competition](competition.md) · ⬆️ [Up](README.md) · ➡️ [Connectors](connectors.md)
