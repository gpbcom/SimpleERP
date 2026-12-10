🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 📐 Projects

# 📐 Projects: the tables of `projects`

**Status:** ✅ specified

The 15 tables of the schema `projects`, with their columns, keys and indexes. The entities they hold are on
[Projects](../services/projects.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `projects.change_request`

A requested change to a project's scope, cost, days or date, with its decision and its application (D528).

- **Entities:** [E-F9-51](../../../02-functional/f09-hr-and-projects/data/e-f09-51-change-request.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(approver_contact_id, approver_user_id) = 1`, one of them, and only one
- **Filtered without an index:** approver, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `project_id` | `uuid` | no | - |
| `title` | `text` | no | 1 to 120 characters; up to 120 characters |
| `reason` | `text` | no | 1 to 10,000 characters |
| `impact_on_cost` | `numeric(19,4)` | no | default `0` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `impact_on_days` | `integer` | no | default `0` |
| `new_end_on` | `date` | yes | after the project's start |
| `requested_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `draft`, `submitted`, `approved`, `rejected`, `applied`, `withdrawn`; default `draft` |
| `decided_at` | `timestamptz` | yes | - |
| `decision_reason` | `text` | yes | 1 to 2,000 characters |
| `approver_contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact); the contact of the customer |
| `approver_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); the owner |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| index | `project_id`, `id` | The change request rows of one project, the newest first, and the deletion of that record |
| index | `state`, `id` | The change request rows filtered by state, the newest first |

### `projects.field_worksheet`

The field worksheet the flow charts name with the words "Worksheet" (FL-F9-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-37](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `active`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** field worker, worksheets of a day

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
| `filled_by_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `dated_on` | `date` | yes | - |
| `place` | `text` | yes | 1 to 200 characters; the task's place; personal data |
| `work_done` | `text[]` | no | 200 values at most; default `{}` |
| `time_spent_hours` | `numeric(19,6)` | yes | - |
| `customer_signature` | `text` | yes | 1 to 200 characters; CR-FR-020. Filled once after the document is frozen, then never changed; personal data |
| `invoice_id` | `uuid` | yes | the id of [`sales.invoice`](sales.md#salesinvoice) |
| `task_id` | `uuid` | no | - |
| `project_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`, `signed`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; signed field worksheet, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`) | `task_id` | - |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| index | `task_id`, `dated_on`, `id` | The field worksheet rows of one task, by date, and the deletion of that record |
| index, where `project_id is not null` | `project_id`, `dated_on`, `id` | The field worksheet rows of one project, by date, and the deletion of that record |
| index | `state`, `dated_on`, `id` | The field worksheet rows filtered by state, by date |
| index | `dated_on`, `id` | The field worksheet list by date, page by page |

### `projects.field_worksheet_part`

The parts of one field worksheet, in order.

- **Entities:** [E-F9-37](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `field_worksheet_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`projects.field_worksheet`](#projectsfield_worksheet) (`id`), deleted with it | `field_worksheet_id` | - |
| unique | `field_worksheet_id`, `position` | The field worksheet part rows of one field worksheet, in order |

### `projects.project`

A project: its manager, its steps, its milestones and its budget. Its file keeps the name `e-f09-18-project-and-task.md` so that no link breaks, but since the owner's interview of 2026-12-10 (D599, point 7) the entity is the project alone: its tasks are E-F9-58 Project task, and the steps they go through are E-F9-57 Project step.

- **Entities:** [E-F9-18](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)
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
| `name` | `text` | no | 1 to 120 characters; up to 120 characters |
| `manager_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `budget` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `new`, `planned`, `active`, `delivered`, `done`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `projects.project_custom_field_value`

One value of one custom field of one project. A list has one row per value.

- **Entities:** [E-F9-18](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)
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
| `project_id` | `uuid` | no | - |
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
| foreign key to [`projects.project`](#projectsproject) (`id`), deleted with it | `project_id` | - |
| unique | `project_id`, `custom_field_id`, `place` | One custom field value of one project, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `project_id` | A list of project rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `project_id` | A list of project rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `project_id` | A list of project rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `project_id` | A list of project rows filtered or sorted on a custom field, by linked record |

### `projects.project_milestone`

One milestone of a project.

- **Entities:** [E-F9-18](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `project_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `done_at` | `timestamptz` | yes | - |
| `decision` | `text` | yes | one of `validated`, `refused` |
| `decision_comment` | `text` | yes | 1 to 200 characters |
| `decided_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`projects.project`](#projectsproject) (`id`), deleted with it | `project_id` | - |
| unique | `project_id`, `position` | The project milestone rows of one project, in order |

### `projects.project_step`

A step a project's tasks go through, such as To do or Blocked. Each project has its own steps, which its manager renames, adds and orders, and each step counts as open or as done so that reports stay comparable (D599, point 7; UC-F9-49).

- **Entities:** [E-F9-57](../../../02-functional/f09-hr-and-projects/data/e-f09-57-project-step.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `project_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 60 characters; up to 60 characters; unique within the project |
| `order` | `integer` | no | whole number from 1; each step of a project has its own place |
| `counts_as` | `text` | no | one of `open`, `done`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`), deleted with it | `project_id` | - |
| unique | `project_id`, `name` | One project step by its name in one project, and no second one with it |
| unique | `project_id`, `position` | The project step rows of one project, in order |
| index | `order`, `id` | The project step rows filtered by order, the newest first |
| index | `name collate "und-x-icu"`, `id` | The project step list in the order of the name, accents and case as people expect |

### `projects.project_task`

One piece of work of a project, or one task that no project holds, such as a prepared LinkedIn message to send. Taken out of E-F9-18, which keeps the project (D599, point 7).

- **Entities:** [E-F9-58](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** assignee, overdue, blocked

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `project_id` | `uuid` | yes | - |
| `title` | `text` | no | 1 to 200 characters; up to 200 characters |
| `step_id` | `uuid` | no | - |
| `planned_start_on` | `date` | yes | - |
| `due_on` | `date` | yes | not before the planned start |
| `estimated_hours` | `numeric(19,6)` | yes | more than 0; above 0, in hours |
| `parent_task_id` | `uuid` | yes | - |
| `prepared_outreach_message_id` | `uuid` | yes | the id of [`hr.outreach_message`](hr.md#hroutreach_message); personal data |
| `due_at` | `timestamptz` | yes | the message's prepared at and expires at, 7 days later (D570) |
| `expires_at` | `timestamptz` | yes | the message's prepared at and expires at, 7 days later (D570) |
| `outcome` | `text` | yes | one of `sent`, `expired`, `cancelled`; as the message's status |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| foreign key to [`projects.project_step`](#projectsproject_step) (`id`) | `step_id` | - |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`) | `parent_task_id` | - |
| index, where `project_id is not null` | `project_id`, `due_on`, `id` | The project task rows of one project, by date, and the deletion of that record |
| index | `step_id`, `due_on`, `id` | The project task rows of one step, by date, and the deletion of that record |
| index, where `parent_task_id is not null` | `parent_task_id`, `due_on`, `id` | The project task rows of one parent task, by date, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The project task list in the order of the title, accents and case as people expect |
| index | `due_on`, `id` | The project task list by date, page by page |

### `projects.project_task_assignee`

The assignees of one project task, one row each.

- **Entities:** [E-F9-58](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `project_task_id` | `uuid` | no | - |
| `assignee_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `project_task_id`, `assignee_id` | The assignee rows of one project task, each once |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`), deleted with it | `project_task_id` | - |
| index | `assignee_id`, `project_task_id` | The project task rows of one assignee: the same link, read from the other side |

### `projects.project_task_custom_field_value`

One value of one custom field of one project task. A list has one row per value.

- **Entities:** [E-F9-58](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md)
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
| `project_task_id` | `uuid` | no | - |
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
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`), deleted with it | `project_task_id` | - |
| unique | `project_task_id`, `custom_field_id`, `place` | One custom field value of one project task, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `project_task_id` | A list of project task rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `project_task_id` | A list of project task rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `project_task_id` | A list of project task rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `project_task_id` | A list of project task rows filtered or sorted on a custom field, by linked record |

### `projects.project_task_dependency`

One task that must be done before.

- **Entities:** [E-F9-58](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `project_task_id` | `uuid` | no | - |
| `needed_task_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `project_task_id`, `needed_task_id` | The needed task rows of one project task, each once |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`), deleted with it | `project_task_id` | - |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`) | `needed_task_id` | - |
| index | `needed_task_id`, `project_task_id` | The project task rows of one needed task: the same link, read from the other side |

### `projects.resource_allocation`

Hours of a person planned on a project for a week.

- **Entities:** [E-F9-25](../../../02-functional/f09-hr-and-projects/data/e-f09-25-resource-allocation.md)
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
| `person_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `project_id` | `uuid` | no | - |
| `week` | `date` | no | check `extract(isodow from week) = 1`; within capacity or reason |
| `hours` | `numeric(19,6)` | no | within capacity or reason |
| `state` | `text` | no | one of `planned`, `done`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| index | `project_id`, `week`, `id` | The resource allocation rows of one project, by date, and the deletion of that record |
| index | `person_id`, `week`, `id` | The resource allocation rows of one person, by date |
| index | `week`, `id` | The resource allocation list by date, page by page |

### `projects.subcontractor_assignment`

A subcontractor or freelancer on a project with scope, price and documents.

- **Entities:** [E-F9-27](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(progress_percent, progress_hours) <= 1`, progress is a percentage or hours, never both

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `supplier_id` | `uuid` | no | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `price` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `progress_percent` | `numeric(9,6)` | yes | - |
| `progress_hours` | `numeric(19,6)` | yes | - |
| `project_id` | `uuid` | no | - |
| `scope` | `text` | no | 1 to 1,000 characters |
| `state` | `text` | no | one of `proposed`, `active`, `done`; default `proposed` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| index | `project_id`, `id` | The subcontractor assignment rows of one project, the newest first, and the deletion of that record |
| index | `supplier_id`, `id` | The subcontractor assignment rows of one supplier, the newest first |

### `projects.subcontractor_assignment_document`

One vigilance document of a subcontractor.

- **Entities:** [E-F9-27](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `subcontractor_assignment_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | 1 to 200 characters |
| `dated_on` | `date` | no | - |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; subcontractor documents with dates, for example URSSAF certificate, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`projects.subcontractor_assignment`](#projectssubcontractor_assignment) (`id`), deleted with it | `subcontractor_assignment_id` | - |
| unique | `subcontractor_assignment_id`, `position` | The subcontractor assignment document rows of one subcontractor assignment, in order |

### `projects.timesheet_line`

Time spent on a task on a given day.

- **Entities:** [E-F9-17](../../../02-functional/f09-hr-and-projects/data/e-f09-17-timesheet-line.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee) |
| `project_id` | `uuid` | no | - |
| `task_id` | `uuid` | no | - |
| `hours` | `numeric(19,6)` | no | more than 0; above 0, in hours; the employee's lines of one day total at most 24 |
| `state` | `text` | no | one of `draft`, `submitted`, `validated`, `billed`; default `draft`; BR-F9-10 |
| `worked_on` | `date` | no | default `current_date` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`projects.project`](#projectsproject) (`id`) | `project_id` | - |
| foreign key to [`projects.project_task`](#projectsproject_task) (`id`) | `task_id` | - |
| index | `project_id`, `worked_on`, `id` | The timesheet line rows of one project, by date, and the deletion of that record |
| index | `task_id`, `worked_on`, `id` | The timesheet line rows of one task, by date, and the deletion of that record |
| index | `worked_on`, `id` | The timesheet line list by date, page by page |

---

⬅️ [Till](pos.md) · ⬆️ [Up](README.md) · ➡️ [Purchasing](purchasing.md)
