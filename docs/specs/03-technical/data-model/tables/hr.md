🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 👥 HR

# 👥 HR: the tables of `hr`

**Status:** ✅ specified

The 95 tables of the schema `hr`, with their columns, keys and indexes. The entities they hold are on
[HR](../services/hr.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `hr.activity_plan`

An onboarding or offboarding plan.

- **Entities:** [E-F9-04](../../../02-functional/f09-hr-and-projects/data/e-f09-04-activity-plan.md)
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
| `kind` | `text` | no | one of `onboarding`, `offboarding` |
| `department_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `department_id` | - |
| index, where `department_id is not null` | `department_id`, `id` | The activity plan rows of one department, the newest first, and the deletion of that record |

### `hr.activity_plan_step`

One step of the plan, in order.

- **Entities:** [E-F9-04](../../../02-functional/f09-hr-and-projects/data/e-f09-04-activity-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `activity_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `email`, `call`, `meeting`, `to-do`, `document`, `signature` |
| `label` | `text` | no | 1 to 200 characters |
| `days_after_start` | `integer` | no | default `0` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; document of an onboarding step (to sign or read), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.activity_plan`](#hractivity_plan) (`id`), deleted with it | `activity_plan_id` | - |
| unique | `activity_plan_id`, `position` | The activity plan step rows of one activity plan, in order |

### `hr.applicant`

A candidate for a job.

- **Entities:** [E-F9-07](../../../02-functional/f09-hr-and-projects/data/e-f09-07-applicant.md)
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
| `name` | `text` | no | 1 to 200 characters; personal data |
| `contact` | `text` | no | 1 to 200 characters; personal data |
| `job_id` | `uuid` | no | - |
| `stage_id` | `uuid` | no | - |
| `source` | `text` | no | one of `board`, `referral`, `sourcing`, `site` |
| `kept_until` | `date` | no | BR-F9-11 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.job_position`](#hrjob_position) (`id`) | `job_id` | - |
| foreign key to [`hr.recruitment_stage`](#hrrecruitment_stage) (`id`) | `stage_id` | - |
| index | `job_id`, `kept_until`, `id` | The applicant rows of one job, by date, and the deletion of that record |
| index | `stage_id`, `kept_until`, `id` | The applicant rows of one stage, by date, and the deletion of that record |
| index | `kept_until`, `id` | The applicant list by date, page by page |

### `hr.appraisal`

An appraisal and its goals.

- **Entities:** [E-F9-11](../../../02-functional/f09-hr-and-projects/data/e-f09-11-appraisal.md)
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
| `employee_id` | `uuid` | no | personal data |
| `template_id` | `uuid` | no | - |
| `kinds` | `text[]` | no | any of `self`, `manager`, `360`; default `{}` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.appraisal_template`](#hrappraisal_template) (`id`) | `template_id` | - |
| index | `employee_id`, `id` | The appraisal rows of one employee, the newest first, and the deletion of that record |
| index | `template_id`, `id` | The appraisal rows of one template, the newest first, and the deletion of that record |

### `hr.appraisal_goal`

The goals of one appraisal, one row each.

- **Entities:** [E-F9-11](../../../02-functional/f09-hr-and-projects/data/e-f09-11-appraisal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `appraisal_id` | `uuid` | no | - |
| `goal_id` | `uuid` | no | the id of [`simulation.goal`](simulation.md#simulationgoal) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `appraisal_id`, `goal_id` | The goal rows of one appraisal, each once |
| foreign key to [`hr.appraisal`](#hrappraisal) (`id`), deleted with it | `appraisal_id` | - |
| index | `goal_id`, `appraisal_id` | The appraisal rows of one goal: the same link, read from the other side |

### `hr.appraisal_template`

The form of an appraisal, with its questions and how often it runs, such as the yearly review (D599, point 6; UC-F9-48).

- **Entities:** [E-F9-55](../../../02-functional/f09-hr-and-projects/data/e-f09-55-appraisal-template.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** hidden

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 80 characters; up to 80 characters; unique among the company's appraisal templates |
| `rhythm` | `text` | no | one of `once`, `yearly`, `every-six-months`, `every-quarter`; default `yearly` |
| `origin` | `text` | no | one of `country-pack`, `company` |
| `state` | `text` | no | one of `active`, `hidden`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One appraisal template by its name, and no second one with it |

### `hr.appraisal_template_question`

One question, in order.

- **Entities:** [E-F9-55](../../../02-functional/f09-hr-and-projects/data/e-f09-55-appraisal-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `appraisal_template_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | no | 1 to 1,000 characters |
| `answer_kind` | `text` | no | one of `text`, `score`, `yes-or-no` |
| `answered_by` | `text` | no | one of `employee`, `manager` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.appraisal_template`](#hrappraisal_template) (`id`), deleted with it | `appraisal_template_id` | - |
| unique | `appraisal_template_id`, `position` | The appraisal template question rows of one appraisal template, in order |

### `hr.approval_request`

A request needing approval.

- **Entities:** [E-F9-14](../../../02-functional/f09-hr-and-projects/data/e-f09-14-approval-request.md)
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
| `type_id` | `uuid` | no | - |
| `requester_id` | `uuid` | no | - |
| `state` | `text` | no | one of `to-approve`, `approved`, `refused`; default `to-approve` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.approval_type`](#hrapproval_type) (`id`) | `type_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `requester_id` | - |
| index | `type_id`, `id` | The approval request rows of one type, the newest first, and the deletion of that record |
| index | `requester_id`, `id` | The approval request rows of one requester, the newest first, and the deletion of that record |

### `hr.approval_request_approver`

The approvers of one approval request, one row each.

- **Entities:** [E-F9-14](../../../02-functional/f09-hr-and-projects/data/e-f09-14-approval-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approval_request_id` | `uuid` | no | - |
| `approver_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `approval_request_id`, `approver_id` | The approver rows of one approval request, each once |
| foreign key to [`hr.approval_request`](#hrapproval_request) (`id`), deleted with it | `approval_request_id` | - |
| index | `approver_id`, `approval_request_id` | The approval request rows of one approver: the same link, read from the other side |

### `hr.approval_type`

A kind of request that needs approval, such as a remote day or a purchase, with the people who approve it and the fields the requester fills. HR defines it, not a configurator (D599, point 6; UC-F9-48).

- **Entities:** [E-F9-54](../../../02-functional/f09-hr-and-projects/data/e-f09-54-approval-type.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** hidden

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 80 characters; up to 80 characters; unique among the company's approval types |
| `origin` | `text` | no | one of `country-pack`, `company` |
| `state` | `text` | no | one of `active`, `hidden`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One approval type by its name, and no second one with it |

### `hr.approval_type_approver`

One approver, in turn.

- **Entities:** [E-F9-54](../../../02-functional/f09-hr-and-projects/data/e-f09-54-approval-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(user_id, role_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approval_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.approval_type`](#hrapproval_type) (`id`), deleted with it | `approval_type_id` | - |
| unique | `approval_type_id`, `position` | The approval type approver rows of one approval type, in order |

### `hr.approval_type_field`

One field of the request.

- **Entities:** [E-F9-54](../../../02-functional/f09-hr-and-projects/data/e-f09-54-approval-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approval_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `kind` | `text` | no | one of `text`, `number`, `date`, `amount`, `file` |
| `required` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.approval_type`](#hrapproval_type) (`id`), deleted with it | `approval_type_id` | - |
| unique | `approval_type_id`, `position` | The approval type field rows of one approval type, in order |

### `hr.assignment_proposal`

What the scheduling engine found for one work request: the best candidate, the next ones with their scores and reasons, the people excluded and why, and the route on the map. By default the planner confirms, edits or overrides it; in automatic mode the engine applies it, and stops and notifies the planner at the first problem (decided by the owner on 2026-11-13, VD-33).

- **Entities:** [E-F9-28](../../../02-functional/f09-hr-and-projects/data/e-f09-28-assignment-proposal.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** - By work request, chosen person, date, request type

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `work_request_id` | `uuid` | no | the id of [`support.work_request`](support.md#supportwork_request) |
| `mode` | `text` | no | one of `proposed`, `automatic`; default `proposed`; automatic only if allowed |
| `computed_at` | `timestamptz` | no | default `now()` |
| `chosen_id` | `uuid` | yes | personal data |
| `route_id` | `uuid` | yes | the id of [`maps.route`](maps.md#mapsroute) |
| `problem` | `text` | yes | one of `no-eligible-person`, `legal-conflict`, `window-missed`, `over-cost-limit`, `overlap` |
| `state` | `text` | no | one of `waiting`, `no-candidate`, `applied`, `stopped`, `confirmed`, `overridden`, `superseded`; default `waiting` |
| `decided_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `override_reason` | `text` | yes | 1 to 10,000 characters; not empty; may hold personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `chosen_id` | - |
| index, where `chosen_id is not null` | `chosen_id`, `id` | The assignment proposal rows of one chosen, the newest first, and the deletion of that record |
| index | `state`, `id` | The assignment proposal rows filtered by state, the newest first |
| index | `mode`, `id` | The assignment proposal rows filtered by mode, the newest first |
| index | `problem`, `id` | The assignment proposal rows filtered by problem, the newest first |

### `hr.assignment_proposal_candidate`

One eligible person, ranked by the score.

- **Entities:** [E-F9-28](../../../02-functional/f09-hr-and-projects/data/e-f09-28-assignment-proposal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assignment_proposal_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | no | - |
| `score` | `smallint` | no | 0 to 100 |
| `preferred_attributes` | `text[]` | no | 0 to 200 values; default `{}`; the preferred attributes that the person meets |
| `travel_minutes` | `integer` | yes | 0 or more |
| `late_minutes` | `integer` | yes | 0 or more |
| `continuity_points` | `numeric(19,6)` | yes | as the request type weighs it |
| `fairness_points` | `numeric(19,6)` | yes | as the request type weighs it |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `cost` | `numeric(19,4)` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.assignment_proposal`](#hrassignment_proposal) (`id`), deleted with it | `assignment_proposal_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| unique | `assignment_proposal_id`, `position` | The assignment proposal candidate rows of one assignment proposal, in order |
| index | `employee_id`, `id` | The assignment proposal candidate rows of one employee, the newest first, and the deletion of that record |

### `hr.assignment_proposal_excluded`

The excluded of one assignment proposal, in order.

- **Entities:** [E-F9-28](../../../02-functional/f09-hr-and-projects/data/e-f09-28-assignment-proposal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assignment_proposal_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `person_id` | `uuid` | yes | - |
| `reason` | `text` | yes | 1 to 200 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.assignment_proposal`](#hrassignment_proposal) (`id`), deleted with it | `assignment_proposal_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `person_id` | - |
| unique | `assignment_proposal_id`, `position` | The assignment proposal excluded rows of one assignment proposal, in order |
| index, where `person_id is not null` | `person_id`, `id` | The assignment proposal excluded rows of one person, the newest first, and the deletion of that record |

### `hr.assignment_proposal_notified`

The notified of one assignment proposal, one row each.

- **Entities:** [E-F9-28](../../../02-functional/f09-hr-and-projects/data/e-f09-28-assignment-proposal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assignment_proposal_id` | `uuid` | no | - |
| `notified_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `assignment_proposal_id`, `notified_id` | The notified rows of one assignment proposal, each once |
| foreign key to [`hr.assignment_proposal`](#hrassignment_proposal) (`id`), deleted with it | `assignment_proposal_id` | - |
| index | `notified_id`, `assignment_proposal_id` | The assignment proposal rows of one notified: the same link, read from the other side |

### `hr.attendance`

A check-in and check-out.

- **Entities:** [E-F9-10](../../../02-functional/f09-hr-and-projects/data/e-f09-10-attendance.md)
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
| `employee_id` | `uuid` | no | personal data |
| `in_time` | `time` | no | - |
| `out_time` | `time` | no | - |
| `mode` | `text` | no | one of `kiosk`, `badge`, `pin`, `phone` |
| `in_latitude` | `numeric(9,6)` | yes | -90 to 90 |
| `in_longitude` | `numeric(9,6)` | yes | -180 to 180 |
| `out_latitude` | `numeric(9,6)` | yes | -90 to 90 |
| `out_longitude` | `numeric(9,6)` | yes | -180 to 180 |
| `overtime_hours` | `numeric(19,6)` | yes | 0 or more |
| `overtime_approved` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `employee_id`, `id` | The attendance rows of one employee, the newest first, and the deletion of that record |

### `hr.attendance_kiosk`

The attendance kiosk the flow charts name with the words "kiosk" (FL-F9-03). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-34](../../../02-functional/f09-hr-and-projects/data/e-f09-34-attendance-kiosk.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the list S-F9-L34 sorts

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
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_attendance_kiosk, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The attendance kiosk list in the order of the name, accents and case as people expect |
| index, where `site_id is not null` | `site_id`, `id` | The attendance kiosk rows of one site, the newest first |
| index | `state`, `id` | The attendance kiosk rows filtered by state, the newest first |
| index, gin | `search` | Search of the attendance kiosk rows by the words of name |

### `hr.attribute_reading`

What the AI read from one document about an employee: the degrees, qualifications, skills and languages it found, each with its confidence. HR confirms, corrects or rejects each reading with the source document beside it; until then the attributes stay "to verify" and scheduling ignores them (decided by the owner on 2026-11-13, VD-25 and VD-26). The employee is told what was read.

- **Entities:** [E-F9-31](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** - By employee, date, Readings to verify list, status to verify, oldest first

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `document_kind` | `text` | no | one of `cv`, `diploma`, `licence-or-certificate`, `training-record` |
| `confidence_percent` | `numeric(19,6)` | no | lowest of the rows; a field under 80 % is marked for HR (D517) |
| `model_id` | `uuid` | no | the id of [`ai.ai_model`](ai.md#aiai_model) |
| `status` | `text` | no | one of `reading`, `to-verify`, `failed`, `confirmed`, `corrected`, `rejected`; default `reading` |
| `reviewer_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `reviewed_at` | `timestamptz` | yes | - |
| `employee_told_at` | `timestamptz` | yes | - |
| `failure` | `text` | yes | 1 to 200 characters |
| `stored_document_id` | `uuid` | yes | the id of [`config.stored_document`](config.md#configstored_document) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `employee_id`, `id` | The attribute reading rows of one employee, the newest first, and the deletion of that record |
| index | `status`, `id` | The attribute reading rows filtered by status, the newest first |
| index | `document_kind`, `id` | The attribute reading rows filtered by document kind, the newest first |
| index, where `reviewer_id is not null` | `reviewer_id`, `id` | The attribute reading rows of one reviewer, the newest first |

### `hr.attribute_reading_field`

One thing read in the document, and what HR decided.

- **Entities:** [E-F9-31](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `attribute_reading_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `target` | `text` | no | one of `degree`, `qualification`, `skill`, `language` |
| `confidence_percent` | `numeric(19,6)` | no | 0 to 100 |
| `place` | `text` | yes | 1 to 200 characters; where in the document |
| `decision` | `text` | yes | one of `confirmed`, `corrected`, `rejected` |
| `found_title` | `text` | no | 1 to 200 characters; proposed |
| `found_type` | `text` | yes | 1 to 200 characters; proposed |
| `found_level` | `text` | yes | 1 to 200 characters; proposed |
| `found_starts_on` | `date` | yes | proposed |
| `found_ends_on` | `date` | yes | proposed |
| `found_issuer` | `text` | yes | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.attribute_reading`](#hrattribute_reading) (`id`), deleted with it | `attribute_reading_id` | - |
| unique | `attribute_reading_id`, `position` | The attribute reading field rows of one attribute reading, in order |

### `hr.budgeted_position`

One budgeted job in a department: its cost, start date and whether it is open or filled (D528).

- **Entities:** [E-F9-49](../../../02-functional/f09-hr-and-projects/data/e-f09-49-position.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** open, over-budget positions

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `department_id` | `uuid` | no | - |
| `title` | `text` | no | 1 to 80 characters; up to 80 characters |
| `full_time_equivalent` | `integer` | no | more than 0; default `1`; above 0, up to 1 |
| `yearly_cost` | `numeric(19,4)` | no | more than 0; above 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `start_month` | `date` | no | check `extract(day from start_month) = 1` |
| `job_offer_id` | `uuid` | yes | - |
| `holder_id` | `uuid` | yes | personal data |
| `state` | `text` | no | one of `planned`, `approved`, `cancelled`, `open`, `filled`, `frozen`; default `planned` |
| `budget_plan_id` | `uuid` | yes | the id of [`accounting.budget_plan`](accounting.md#accountingbudget_plan) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `department_id` | - |
| foreign key to [`hr.job_offer`](#hrjob_offer) (`id`) | `job_offer_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `holder_id` | - |
| index | `department_id`, `start_month`, `id` | The budgeted position rows of one department, by date, and the deletion of that record |
| index, where `job_offer_id is not null` | `job_offer_id`, `start_month`, `id` | The budgeted position rows of one job offer, by date, and the deletion of that record |
| index, where `holder_id is not null` | `holder_id`, `start_month`, `id` | The budgeted position rows of one holder, by date, and the deletion of that record |
| index | `state`, `start_month`, `id` | The budgeted position rows filtered by state, by date |
| index | `start_month`, `id` | The budgeted position list by date, page by page |

### `hr.company_vehicle`

A company vehicle.

- **Entities:** [E-F9-13](../../../02-functional/f09-hr-and-projects/data/e-f09-13-company-vehicle.md)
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
| `plate` | `text` | no | 1 to 200 characters; unique |
| `driver_id` | `uuid` | yes | - |
| `contracts` | `text[]` | no | any of `leasing`, `service`; default `{}`; expiry alerts |
| `last_inspection_on` | `date` | yes | proposed |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `driver_id` | - |
| unique | `plate` | One company vehicle by its plate, and no second one with it |
| index, where `driver_id is not null` | `driver_id`, `id` | The company vehicle rows of one driver, the newest first, and the deletion of that record |

### `hr.company_vehicle_cost`

One cost of a company vehicle.

- **Entities:** [E-F9-13](../../../02-functional/f09-hr-and-projects/data/e-f09-13-company-vehicle.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `company_vehicle_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |
| `incurred_on` | `date` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.company_vehicle`](#hrcompany_vehicle) (`id`), deleted with it | `company_vehicle_id` | - |
| unique | `company_vehicle_id`, `position` | The company vehicle cost rows of one company vehicle, in order |

### `hr.contract_template`

A contract template made of articles.

- **Entities:** [E-F9-19](../../../02-functional/f09-hr-and-projects/data/e-f09-19-contract-template.md)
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
| `name` | `text` | no | 1 to 200 characters; unique |
| `kind` | `text` | no | one of `cdi`, `cdd`, `apprenticeship`, `amendment` |
| `legal_check` | `text` | no | one of `ok`, `warnings`, `blocking`; BR-F9-13 |
| `state` | `text` | no | one of `draft`, `published`, `archived`; default `draft`; no publish if blocking |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One contract template by its name, and no second one with it |

### `hr.contract_template_article`

One clause of a contract template, in order.

- **Entities:** [E-F9-19](../../../02-functional/f09-hr-and-projects/data/e-f09-19-contract-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `contract_template_id` | `uuid` | no | - |
| `clause_id` | `uuid` | no | the id of [`legal.clause`](legal.md#legalclause) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `contract_template_id`, `clause_id` | The clause rows of one contract template, each once |
| foreign key to [`hr.contract_template`](#hrcontract_template) (`id`), deleted with it | `contract_template_id` | - |
| index | `clause_id`, `contract_template_id` | The contract template rows of one clause: the same link, read from the other side |

### `hr.degree`

A degree an employee holds. The field is optional and structured: an employee has none, one or several. It is entered by hand or read by the AI from a document; an AI reading counts only once HR has confirmed it (decided by the owner on 2026-11-13, VD-24 to VD-26).

- **Entities:** [E-F9-29](../../../02-functional/f09-hr-and-projects/data/e-f09-29-degree.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(verified_by_id is null) = (verified_on is null)`, the person and the moment come together
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** - By employee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `title` | `text` | no | 1 to 200 characters; personal data |
| `eqf_level` | `smallint` | yes | 1 to 8; personal data |
| `national_level` | `text` | yes | 1 to 200 characters; personal data |
| `field_of_study` | `text` | yes | 1 to 200 characters; personal data |
| `institution` | `text` | yes | 1 to 200 characters; personal data |
| `country` | `char(2)` | yes | check `country ~ '^[A-Z]{2}$'`; ISO 3166; personal data |
| `year` | `smallint` | yes | 1,900 to 2,200; not in the future; personal data |
| `status` | `text` | no | one of `to-verify`, `verified`, `rejected`; default `to-verify` |
| `source` | `text` | no | one of `by-hand`, `ai-reading`; default `by-hand` |
| `reading_id` | `uuid` | yes | - |
| `verified_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `verified_on` | `date` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; proof of a degree (diploma scan or photo), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.attribute_reading`](#hrattribute_reading) (`id`) | `reading_id` | - |
| index | `employee_id`, `id` | The degree rows of one employee, the newest first, and the deletion of that record |
| index, where `reading_id is not null` | `reading_id`, `id` | The degree rows of one reading, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The degree list in the order of the title, accents and case as people expect |
| index | `eqf_level`, `id` | The degree rows filtered by eqf level, the newest first |
| index | `national_level`, `id` | The degree rows filtered by national level, the newest first |
| index | `field_of_study`, `id` | The degree rows filtered by field of study, the newest first |
| index | `status`, `id` | The degree rows filtered by status, the newest first |
| index | `source`, `id` | The degree rows filtered by source, the newest first |

### `hr.department`

A department with its manager.

- **Entities:** [E-F9-03](../../../02-functional/f09-hr-and-projects/data/e-f09-03-department.md)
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
| `parent_id` | `uuid` | yes | - |
| `manager_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `parent_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `manager_id` | - |
| index, where `parent_id is not null` | `parent_id`, `id` | The department rows of one parent, the newest first, and the deletion of that record |
| index, where `manager_id is not null` | `manager_id`, `id` | The department rows of one manager, the newest first, and the deletion of that record |

### `hr.employee`

A person employed by the company.

- **Entities:** [E-F9-01](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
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
| `name` | `text` | no | 1 to 200 characters; personal data |
| `job` | `text` | no | 1 to 200 characters |
| `department_id` | `uuid` | no | - |
| `manager_id` | `uuid` | yes | - |
| `coach_id` | `uuid` | yes | - |
| `birth_on` | `date` | yes | used only for the age checks (BR-F9-29); personal data |
| `medical_fitness` | `text` | yes | one of `fit`, `fit-with-restrictions`, `unfit`; never a diagnosis (BR-F9-29); personal data |
| `home_base` | `text` | yes | 1 to 200 characters; geocoded (REQ-T13-02); personal data |
| `zones` | `text[]` | no | 200 values at most; default `{}` |
| `maximum_travel_minutes` | `integer` | yes | - |
| `vehicle` | `text` | yes | one of `company-vehicle`, `own-vehicle`, `none`; default `none` |
| `cost_rate` | `numeric(19,4)` | yes | personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `number` | `text` | no | 1 to 64 characters; unique; proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; resume of the employee, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_employee, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `department_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `manager_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `coach_id` | - |
| unique | `number` | One employee by its number, and no second one with it |
| index | `name collate "und-x-icu"`, `id` | The employee list in the order of the name, accents and case as people expect |
| index, gin | `search` | Search of a employee by the words of the name |
| index | `department_id`, `id` | The employee rows of one department, the newest first, and the deletion of that record |
| index, where `manager_id is not null` | `manager_id`, `id` | The employee rows of one manager, the newest first, and the deletion of that record |
| index, where `coach_id is not null` | `coach_id`, `id` | The employee rows of one coach, the newest first, and the deletion of that record |

### `hr.employee_badge`

The employee badge the flow charts name with the words "badge" (FL-F9-03). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-35](../../../02-functional/f09-hr-and-projects/data/e-f09-35-employee-badge.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** employee's name, the list S-F9-L35 sorts

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; personal data |
| `employee_id` | `uuid` | no | personal data |
| `badge_number` | `text` | yes | 1 to 200 characters; unique |
| `assigned_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_employee_badge, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| unique | `badge_number` | One employee badge by its badge number, and no second one with it |
| index | `employee_id`, `id` | The employee badge rows of one employee, the newest first, and the deletion of that record |
| index | `state`, `id` | The employee badge rows filtered by state, the newest first |
| index, gin | `search` | Search of the employee badge rows by the words of title |

### `hr.employee_custom_field_value`

One value of one custom field of one employee. A list has one row per value.

- **Entities:** [E-F9-01](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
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
| `employee_id` | `uuid` | no | - |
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
| foreign key to [`hr.employee`](#hremployee) (`id`), deleted with it | `employee_id` | - |
| unique | `employee_id`, `custom_field_id`, `place` | One custom field value of one employee, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `employee_id` | A list of employee rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `employee_id` | A list of employee rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `employee_id` | A list of employee rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `employee_id` | A list of employee rows filtered or sorted on a custom field, by linked record |

### `hr.employee_language`

One language of the employee.

- **Entities:** [E-F9-01](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `employee_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `language` | `text` | no | 1 to 200 characters |
| `level` | `text` | no | one of `a1`, `a2`, `b1`, `b2`, `c1`, `c2` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.employee`](#hremployee) (`id`), deleted with it | `employee_id` | - |
| unique | `employee_id`, `position` | The employee language rows of one employee, in order |

### `hr.employee_private_detail`

The private data of an employee, apart so that no list reads it and so that it is erased while the employee record stays.

- **Entities:** [E-F9-01](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `employee_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `home_address` | `text` | yes | 1 to 1,000 characters; proposed |
| `bank_account_key` | `text` | yes | 1 to 256 characters; the entry of the vault that holds the IBAN; proposed |
| `family_situation` | `text` | yes | 1 to 200 characters; proposed |
| `emergency_contact` | `text` | yes | 1 to 500 characters; proposed |
| `fitness_restrictions` | `text` | yes | 1 to 2,000 characters; proposed |
| `restrictions_start_on` | `date` | yes | proposed |
| `restrictions_end_on` | `date` | yes | check `restrictions_end_on >= restrictions_start_on`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.employee`](#hremployee) (`id`), deleted with it | `employee_id` | - |
| unique | `employee_id` | The employee private detail of one employee, once |

### `hr.employee_referral`

The employee referral the flow charts name with the words "Referrals" (FL-F9-02). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-36](../../../02-functional/f09-hr-and-projects/data/e-f09-36-employee-referral.md)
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
| `title` | `text` | no | 1 to 200 characters; personal data |
| `referrer_id` | `uuid` | no | personal data |
| `job_position_id` | `uuid` | no | - |
| `candidate` | `text` | no | 1 to 200 characters; personal data |
| `applicant_id` | `uuid` | yes | personal data |
| `counted` | `boolean` | no | default `false`; no when the candidate was already in the pipeline |
| `shared_through` | `text` | yes | one of `email`, `linkedin` |
| `points` | `integer` | yes | earned per stage the candidate reaches |
| `state` | `text` | no | one of `tracked`, `not-counted`, `hired`; default `tracked` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `referrer_id` | - |
| foreign key to [`hr.job_position`](#hrjob_position) (`id`) | `job_position_id` | - |
| foreign key to [`hr.applicant`](#hrapplicant) (`id`) | `applicant_id` | - |
| index | `referrer_id`, `id` | The employee referral rows of one referrer, the newest first, and the deletion of that record |
| index | `job_position_id`, `id` | The employee referral rows of one job position, the newest first, and the deletion of that record |
| index, where `applicant_id is not null` | `applicant_id`, `id` | The employee referral rows of one applicant, the newest first, and the deletion of that record |
| index | `state`, `id` | The employee referral rows filtered by state, the newest first |

### `hr.employee_skill`

One skill of the employee.

- **Entities:** [E-F9-01](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `employee_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `skill` | `text` | no | 1 to 200 characters |
| `level` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.employee`](#hremployee) (`id`), deleted with it | `employee_id` | - |
| unique | `employee_id`, `position` | The employee skill rows of one employee, in order |

### `hr.employment_contract`

An employment contract.

- **Entities:** [E-F9-02](../../../02-functional/f09-hr-and-projects/data/e-f09-02-contract.md)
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
| `kind` | `text` | no | one of `cdi`, `cdd`, `apprenticeship`, `internship` |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `schedule_hours_per_week` | `numeric(19,6)` | no | - |
| `idcc_code` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `draft`, `running`, `expired`; default `draft` |
| `employee_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; signed employment contract, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index, where `employee_id is not null` | `employee_id`, `starts_on`, `id` | The employment contract rows of one employee, by date, and the deletion of that record |
| index | `starts_on`, `id` | The employment contract list by date, page by page |

### `hr.equality_index`

A year's equality index, pay gaps per category and measures.

- **Entities:** [E-F9-20](../../../02-functional/f09-hr-and-projects/data/e-f09-20-equality-index.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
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
| `year` | `smallint` | no | 1,900 to 2,200 |
| `published_on` | `date` | yes | filled once after the document is frozen, then never changed |
| `score_points` | `smallint` | no | 0 to 100 |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; published equality index, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `year`, `id` | The equality index rows filtered by year, the newest first |

### `hr.equality_index_gap`

The pay gap of one category.

- **Entities:** [E-F9-20](../../../02-functional/f09-hr-and-projects/data/e-f09-20-equality-index.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `equality_index_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `category` | `text` | no | 1 to 200 characters |
| `gap_percent` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.equality_index`](#hrequality_index) (`id`), deleted with it | `equality_index_id` | - |
| unique | `equality_index_id`, `position` | The equality index gap rows of one equality index, in order |

### `hr.equality_index_indicator`

One indicator of the index, with its points.

- **Entities:** [E-F9-20](../../../02-functional/f09-hr-and-projects/data/e-f09-20-equality-index.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `equality_index_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `indicator` | `text` | no | 1 to 255 characters |
| `points` | `smallint` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.equality_index`](#hrequality_index) (`id`), deleted with it | `equality_index_id` | - |
| unique | `equality_index_id`, `position` | The equality index indicator rows of one equality index, in order |

### `hr.equality_index_measure`

The measures of one equality index, in order.

- **Entities:** [E-F9-20](../../../02-functional/f09-hr-and-projects/data/e-f09-20-equality-index.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `equality_index_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | yes | 1 to 10,000 characters |
| `owner_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `starts_on` | `date` | yes | - |
| `ends_on` | `date` | yes | check `ends_on >= starts_on` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.equality_index`](#hrequality_index) (`id`), deleted with it | `equality_index_id` | - |
| unique | `equality_index_id`, `position` | The equality index measure rows of one equality index, in order |

### `hr.hr_duty`

A legal HR duty and its due date.

- **Entities:** [E-F9-05](../../../02-functional/f09-hr-and-projects/data/e-f09-05-hr-duty.md)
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
| `kind` | `text` | no | one of `dpae`, `register-entry`, `career-path-interview`, `8-year-review`, `health-visit`, `display`, `bdese` |
| `employee_id` | `uuid` | yes | - |
| `due_on` | `date` | no | - |
| `state` | `text` | no | one of `due`, `done`, `late`; default `due` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index, where `employee_id is not null` | `employee_id`, `due_on`, `id` | The hr duty rows of one employee, by date, and the deletion of that record |
| index | `due_on`, `id` | The hr duty list by date, page by page |

### `hr.job_offer`

The job offer the flow charts name with the words "Online offer" (FL-F9-02). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-38](../../../02-functional/f09-hr-and-projects/data/e-f09-38-job-offer.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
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
| `title` | `text` | no | 1 to 200 characters |
| `applicant_id` | `uuid` | no | personal data |
| `job_position_id` | `uuid` | yes | - |
| `gross_salary` | `numeric(19,4)` | yes | personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `package` | `text[]` | no | 200 values at most; default `{}`; within the limits HR sets; personal data |
| `starts_on` | `date` | yes | - |
| `sent_on` | `date` | yes | - |
| `signed_on` | `date` | yes | - |
| `signature_id` | `uuid` | yes | the id of [`config.signature_request`](config.md#configsignature_request); personal data |
| `refusal_reason` | `text` | yes | 1 to 10,000 characters |
| `employee_id` | `uuid` | yes | personal data |
| `state` | `text` | no | one of `sent`, `signed`, `refused`, `hired`; default `sent` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; signed job offer, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.applicant`](#hrapplicant) (`id`) | `applicant_id` | - |
| foreign key to [`hr.job_position`](#hrjob_position) (`id`) | `job_position_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `applicant_id`, `id` | The job offer rows of one applicant, the newest first, and the deletion of that record |
| index, where `job_position_id is not null` | `job_position_id`, `id` | The job offer rows of one job position, the newest first, and the deletion of that record |
| index, where `employee_id is not null` | `employee_id`, `id` | The job offer rows of one employee, the newest first, and the deletion of that record |
| index | `state`, `id` | The job offer rows filtered by state, the newest first |

### `hr.job_position`

A job to fill.

- **Entities:** [E-F9-06](../../../02-functional/f09-hr-and-projects/data/e-f09-06-job-position.md)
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
| `title` | `text` | no | 1 to 200 characters |
| `salary_range` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `skills` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `published` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `hr.job_position_interviewer`

One interviewer of a job position.

- **Entities:** [E-F9-06](../../../02-functional/f09-hr-and-projects/data/e-f09-06-job-position.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `job_position_id` | `uuid` | no | - |
| `interviewer_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `job_position_id`, `interviewer_id` | The interviewer rows of one job position, each once |
| foreign key to [`hr.job_position`](#hrjob_position) (`id`), deleted with it | `job_position_id` | - |
| index | `interviewer_id`, `job_position_id` | The job position rows of one interviewer: the same link, read from the other side |

### `hr.live_position`

An employee's position recorded during working hours, when their team has the live-position option. The option exists for drivers (SC07) and carers (SC04) only, with its purpose and impact assessment; it is off outside working hours and never used for speed or performance. The default stays the position at check-in and check-out (BR-F9-06). The employee sees a live indicator, what is recorded, who sees it, and may pause it during breaks (decided by the owner on 2026-11-13, VD-21 to VD-23).

- **Entities:** [E-F9-32](../../../02-functional/f09-hr-and-projects/data/e-f09-32-live-position.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(work_request_id, round_stop_id) <= 1`, one of them at most
- **Filtered without an index:** - By employee, manages

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `team_id` | `uuid` | no | - |
| `purpose` | `text` | no | one of `safety`, `planning-of-the-next-visit`, `proof-of-service` |
| `recorded_at` | `timestamptz` | no | default `now()`; within working hours; personal data |
| `position_latitude` | `numeric(9,6)` | no | -90 to 90; personal data |
| `position_longitude` | `numeric(9,6)` | no | -180 to 180; personal data |
| `accuracy_m` | `numeric(19,6)` | no | - |
| `sharing` | `text` | no | one of `sharing`, `paused`; default `sharing`; personal data |
| `erased_on` | `date` | no | 2 months at most (D517) |
| `round_stop_id` | `uuid` | yes | a stop of a round |
| `state` | `text` | no | one of `off`, `sharing`, `paused`, `erased`; default `off` |
| `work_request_id` | `uuid` | yes | the id of [`support.work_request`](support.md#supportwork_request) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `team_id` | - |
| index | `employee_id`, `recorded_at`, `id` | The live position rows of one employee, by date, and the deletion of that record |
| index | `team_id`, `recorded_at`, `id` | The live position rows of one team, by date, and the deletion of that record |
| index | `recorded_at`, `id` | The live position list by date, page by page |

### `hr.live_position_history`

Every version of one live position, the current one included.

- **Entities:** [E-F9-32](../../../02-functional/f09-hr-and-projects/data/e-f09-32-live-position.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: Its retention deletes it month by month: 2 months at most

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `live_position_id` | `uuid` | no | - |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `team_id` | `uuid` | no | - |
| `purpose` | `text` | no | one of `safety`, `planning-of-the-next-visit`, `proof-of-service` |
| `recorded_at` | `timestamptz` | no | within working hours; personal data |
| `position_latitude` | `numeric(9,6)` | no | -90 to 90; personal data |
| `position_longitude` | `numeric(9,6)` | no | -180 to 180; personal data |
| `accuracy_m` | `numeric(19,6)` | no | - |
| `sharing` | `text` | no | one of `sharing`, `paused`; personal data |
| `erased_on` | `date` | no | 2 months at most (D517) |
| `round_stop_id` | `uuid` | yes | a stop of a round |
| `state` | `text` | no | one of `off`, `sharing`, `paused`, `erased` |
| `work_request_id` | `uuid` | yes | the id of [`support.work_request`](support.md#supportwork_request) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One version by its key |
| foreign key to [`hr.live_position`](#hrlive_position) (`id`), deleted with it | `live_position_id` | - |
| index | `live_position_id`, `id` | The live position history rows of one live position, the newest first, and the deletion of that record |

### `hr.lunch_order`

The lunch order the flow charts name with the words "Lunch orders" (FL-F9-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-39](../../../02-functional/f09-hr-and-projects/data/e-f09-39-lunch-order.md)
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
| `title` | `text` | no | 1 to 200 characters; personal data |
| `employee_id` | `uuid` | no | personal data |
| `dated_on` | `date` | no | - |
| `team_id` | `uuid` | yes | - |
| `vendor_id` | `uuid` | no | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `dish` | `text` | no | 1 to 200 characters |
| `price` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `sent_by_id` | `uuid` | yes | personal data |
| `sent_at` | `timestamptz` | yes | personal data |
| `confirm_by_time` | `time` | yes | - |
| `state` | `text` | no | one of `active`, `sent`, `confirmed`, `not-confirmed`, `delivered`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `team_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `sent_by_id` | - |
| index | `employee_id`, `dated_on`, `id` | The lunch order rows of one employee, by date, and the deletion of that record |
| index, where `team_id is not null` | `team_id`, `dated_on`, `id` | The lunch order rows of one team, by date, and the deletion of that record |
| index, where `sent_by_id is not null` | `sent_by_id`, `dated_on`, `id` | The lunch order rows of one sent by, by date, and the deletion of that record |
| index | `vendor_id`, `dated_on`, `id` | The lunch order rows of one vendor, by date |
| index | `state`, `dated_on`, `id` | The lunch order rows filtered by state, by date |
| index | `dated_on`, `id` | The lunch order list by date, page by page |

### `hr.online_course`

A course taken online, with its modules, price, assessment and the results of its learners (D528).

- **Entities:** [E-F9-52](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** learner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 120 characters; up to 120 characters |
| `audience` | `text` | no | one of `staff`, `customers`, `public`; default `staff` |
| `price` | `numeric(19,4)` | yes | default `0`; 0 or above |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `pass_mark_percent` | `numeric(19,6)` | no | 1 to 100; default `80` |
| `attempts_allowed` | `integer` | no | 1 or more; default `3`; at least 1 |
| `certificate_validity_months` | `integer` | yes | - |
| `state` | `text` | no | one of `draft`, `published`, `unpublished`, `archived`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `title collate "und-x-icu"`, `id` | The online course list in the order of the title, accents and case as people expect |
| index | `audience`, `id` | The online course rows filtered by audience, the newest first |
| index | `state`, `id` | The online course rows filtered by state, the newest first |

### `hr.online_course_learners_and_result`

One learner and their result.

- **Entities:** [E-F9-52](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_course_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | no | - |
| `progress_percent` | `numeric(19,6)` | no | 0 to 100; default `0` |
| `score` | `smallint` | yes | 0 to 100 |
| `certificate_issued` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.online_course`](#hronline_course) (`id`), deleted with it | `online_course_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| unique | `online_course_id`, `position` | The online course learners and result rows of one online course, in order |
| index | `employee_id`, `id` | The online course learners and result rows of one employee, the newest first, and the deletion of that record |

### `hr.online_course_module`

One module of the course, in order.

- **Entities:** [E-F9-52](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_course_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `text` | `text` | yes | 1 to 20,000 characters |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; module of an online course (text, video or quiz), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.online_course`](#hronline_course) (`id`), deleted with it | `online_course_id` | - |
| unique | `online_course_id`, `position` | The online course module rows of one online course, in order |

### `hr.online_course_module_question`

One question of the quiz of the module.

- **Entities:** [E-F9-52](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_course_module_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `question` | `text` | no | 1 to 1,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.online_course_module`](#hronline_course_module) (`id`), deleted with it | `online_course_module_id` | - |
| unique | `online_course_module_id`, `position` | The online course module question rows of one online course module, in order |

### `hr.online_course_module_question_answer`

One answer offered.

- **Entities:** [E-F9-52](../../../02-functional/f09-hr-and-projects/data/e-f09-52-online-course.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_course_module_question_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `answer` | `text` | no | 1 to 1,000 characters; proposed |
| `correct` | `boolean` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.online_course_module_question`](#hronline_course_module_question) (`id`), deleted with it | `online_course_module_question_id` | - |
| unique | `online_course_module_question_id`, `position` | The online course module question answer rows of one online course module question, in order |

### `hr.outreach_message`

One message of an outreach sequence, sent to a prospect or received from them, with the AI assistant's class for a reply (D518).

- **Entities:** [E-F9-47](../../../02-functional/f09-hr-and-projects/data/e-f09-47-outreach-message.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `sent_by = 'hr-user' or sent_by_user_id is null`, the sequence names no user
- **Filtered without an index:** date, replies waiting for HR

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `sequence_id` | `uuid` | no | - |
| `prospect_id` | `uuid` | no | personal data |
| `direction` | `text` | no | one of `sent`, `received` |
| `kind` | `text` | no | one of `invitation-note`, `direct-message`, `follow-up`, `booking-link-reply`, `thank-you`, `hr-reply`, `reply` |
| `text` | `text` | no | 1 to 10,000 characters; an approved template, filled in, for what SimpleERP sends; personal data |
| `planned_at` | `timestamptz` | yes | by day 60 |
| `prepared_at` | `timestamptz` | yes | expires 7 days after its task was created, unless HR clicked Send (D570) |
| `expires_at` | `timestamptz` | yes | expires 7 days after its task was created, unless HR clicked Send (D570) |
| `task_id` | `uuid` | yes | the id of [`projects.project_task`](projects.md#projectsproject_task); personal data |
| `sent_or_received_at` | `timestamptz` | yes | - |
| `provider_message_id` | `text` | yes | 1 to 10,000 characters; unique, as Unipile returns it |
| `class` | `text` | yes | one of `positive`, `negative`, `question`, `unclear`; personal data |
| `classified_by` | `text` | yes | one of `ai-assistant`, `hr`; default `ai-assistant` |
| `status` | `text` | no | one of `planned`, `prepared`, `sent`, `failed`, `cancelled`, `expired`, `received`, `classified`, `reviewed`; default `planned` |
| `class_reason` | `text` | yes | 1 to 1,000 characters |
| `class_confidence_percent` | `numeric(19,6)` | yes | 0 to 100 |
| `sent_by` | `text` | no | one of `hr-user`, `sequence` |
| `sent_by_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); the HR user who sent it |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.outreach_sequence`](#hroutreach_sequence) (`id`) | `sequence_id` | - |
| foreign key to [`hr.prospect`](#hrprospect) (`id`) | `prospect_id` | - |
| unique | `provider_message_id` | One outreach message by its provider message id, and no second one with it |
| index | `sequence_id`, `id` | The outreach message rows of one sequence, the newest first, and the deletion of that record |
| index | `prospect_id`, `id` | The outreach message rows of one prospect, the newest first, and the deletion of that record |

### `hr.outreach_sequence`

The messages a sourcing search sends: its steps and their days, its templates, HR's approval, and its stop rules (D518).

- **Entities:** [E-F9-46](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(approved_by_id is null) = (approved_at is null)`, the person and the moment come together
- **Filtered without an index:** owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `sourcing_search_id` | `uuid` | no | - |
| `linkedin_account_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection); personal data |
| `sending_mode` | `text` | no | one of `prepared`, `automatic`; automatic only when the administrator turned it on for the company's Unipile connection; fixed when the sequence starts, a later change of the company's setting applies only to sequences started after it (D570) |
| `reply_check_starts_on` | `date` | no | every few hours |
| `reply_check_ends_on` | `date` | no | check `reply_check_ends_on >= reply_check_starts_on`; every few hours |
| `privacy_notice_link_url` | `text` | no | 1 to 2,048 characters; reachable |
| `state` | `text` | no | one of `draft`, `running`, `paused`, `ended`; default `draft` |
| `pause_reason` | `text` | yes | 1 to 10,000 characters |
| `applicant_count` | `integer` | no | default `0` |
| `declined_count` | `integer` | no | default `0` |
| `no_answer_count` | `integer` | no | default `0` |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `approved_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.sourcing_search`](#hrsourcing_search) (`id`) | `sourcing_search_id` | - |
| index | `sourcing_search_id`, `id` | The outreach sequence rows of one sourcing search, the newest first, and the deletion of that record |
| index | `state`, `id` | The outreach sequence rows filtered by state, the newest first |

### `hr.outreach_sequence_approved_shortlist`

The approved shortlist of one outreach sequence, one row each.

- **Entities:** [E-F9-46](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `outreach_sequence_id` | `uuid` | no | - |
| `approved_shortlist_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `outreach_sequence_id`, `approved_shortlist_id` | The approved shortlist rows of one outreach sequence, each once |
| foreign key to [`hr.outreach_sequence`](#hroutreach_sequence) (`id`), deleted with it | `outreach_sequence_id` | - |
| foreign key to [`hr.prospect`](#hrprospect) (`id`) | `approved_shortlist_id` | - |
| index | `approved_shortlist_id`, `outreach_sequence_id` | The outreach sequence rows of one approved shortlist: the same link, read from the other side |

### `hr.outreach_sequence_step`

One message of the sequence, by its day.

- **Entities:** [E-F9-46](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `outreach_sequence_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `day_number` | `smallint` | no | 0 to 60 |
| `kind` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.outreach_sequence`](#hroutreach_sequence) (`id`), deleted with it | `outreach_sequence_id` | - |
| unique | `outreach_sequence_id`, `position` | The outreach sequence step rows of one outreach sequence, in order |

### `hr.outreach_sequence_template`

One message template of the sequence.

- **Entities:** [E-F9-46](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `outreach_sequence_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `invitation-note`, `direct-message`, `follow-up-1`, `follow-up-2`, `booking-link-reply`, `thank-you` |
| `text` | `text` | no | 1 to 4,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.outreach_sequence`](#hroutreach_sequence) (`id`), deleted with it | `outreach_sequence_id` | - |
| unique | `outreach_sequence_id`, `position` | The outreach sequence template rows of one outreach sequence, in order |

### `hr.personnel_register`

The personnel register the flow charts name with the words "Personnel register" (FL-F9-01). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-40](../../../02-functional/f09-hr-and-projects/data/e-f09-40-personnel-register.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** entry date, exit date, year of entry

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
| `establishment_id` | `uuid` | no | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `establishment_id`, `id` | The personnel register rows of one establishment, the newest first |

### `hr.personnel_register_entry`

One employee, in the order of hiring.

- **Entities:** [E-F9-40](../../../02-functional/f09-hr-and-projects/data/e-f09-40-personnel-register.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `personnel_register_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | no | - |
| `entered_on` | `date` | no | - |
| `left_on` | `date` | yes | check `left_on >= entered_on` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.personnel_register`](#hrpersonnel_register) (`id`), deleted with it | `personnel_register_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| unique | `personnel_register_id`, `position` | The personnel register entry rows of one personnel register, in order |
| index | `employee_id`, `id` | The personnel register entry rows of one employee, the newest first, and the deletion of that record |

### `hr.pre_hiring_declaration`

The pre-hiring declaration (dpae) the flow charts name with the words "DPAE" (FL-F9-01). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-41](../../../02-functional/f09-hr-and-projects/data/e-f09-41-pre-hiring-declaration-dpae.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `to-send`, `refused`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** refused ones

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; personal data |
| `employee_id` | `uuid` | no | personal data |
| `job_offer_id` | `uuid` | yes | - |
| `starts_on` | `date` | no | sent and acknowledged before the start (BR-F9-03, CR-FR-037) |
| `sent_at` | `timestamptz` | yes | - |
| `acknowledged_at` | `timestamptz` | yes | URSSAF's acknowledgement |
| `refusal_reason` | `text` | yes | 1 to 10,000 characters; URSSAF's reason, shown to HR |
| `declared_last_name` | `text` | no | 1 to 200 characters; proposed |
| `declared_first_names` | `text` | no | 1 to 200 characters; proposed |
| `declared_born_on` | `date` | no | proposed |
| `declared_birth_place` | `text` | no | 1 to 200 characters; proposed |
| `declared_social_security_number` | `text` | yes | 1 to 15 characters; proposed |
| `declared_contract_kind` | `text` | no | 1 to 200 characters; proposed |
| `declared_starts_at` | `timestamptz` | no | proposed |
| `declared_ends_on` | `date` | yes | for a fixed term; proposed |
| `declared_trial_days` | `integer` | yes | 0 or more; proposed |
| `state` | `text` | no | one of `to-send`, `sent`, `acknowledged`, `refused`; default `to-send` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; pre-hiring declaration (DPAE) sent to URSSAF, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.job_offer`](#hrjob_offer) (`id`) | `job_offer_id` | - |
| index | `employee_id`, `starts_on`, `id` | The pre hiring declaration rows of one employee, by date, and the deletion of that record |
| index, where `job_offer_id is not null` | `job_offer_id`, `starts_on`, `id` | The pre hiring declaration rows of one job offer, by date, and the deletion of that record |
| index | `state`, `starts_on`, `id` | The pre hiring declaration rows filtered by state, by date |
| index | `starts_on`, `id` | The pre hiring declaration list by date, page by page |

### `hr.prospect`

A person found on LinkedIn for a job position, before they become an applicant: what of their public profile the criteria use, their score and its reason, and where they are in the outreach (D518).

- **Entities:** [E-F9-45](../../../02-functional/f09-hr-and-projects/data/e-f09-45-prospect.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(shortlisted_by_id is null) = (shortlisted_at is null)`, the person and the moment come together
- **Filtered without an index:** LinkedIn profile ID per

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `sourcing_search_id` | `uuid` | no | - |
| `linkedin_profile_id` | `text` | no | 1 to 200 characters; unique per search; personal data |
| `name` | `text` | no | 1 to 200 characters; personal data |
| `headline` | `text` | yes | 1 to 200 characters; personal data |
| `current_position` | `text` | yes | 1 to 200 characters; personal data |
| `location` | `text` | yes | 1 to 200 characters; personal data |
| `score` | `integer` | yes | 0 to 100; personal data |
| `reason` | `text` | yes | 1 to 10,000 characters; one short sentence; personal data |
| `already_connected` | `boolean` | no | default `false`; as Unipile reports it; personal data |
| `state` | `text` | no | one of `found`, `shortlisted`, `discarded`, `invited`, `connected`, `waiting-for-hr`, `applicant`, `declined`, `no-answer`, `erased`; default `found` |
| `applicant_id` | `uuid` | yes | personal data |
| `kept_until` | `date` | no | BR-F9-39 |
| `shortlisted_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `shortlisted_at` | `timestamptz` | yes | - |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_prospect, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.sourcing_search`](#hrsourcing_search) (`id`) | `sourcing_search_id` | - |
| foreign key to [`hr.applicant`](#hrapplicant) (`id`) | `applicant_id` | - |
| unique | `sourcing_search_id`, `linkedin_profile_id` | One prospect by its linkedin profile id in one sourcing search, and no second one with it |
| index, where `applicant_id is not null` | `applicant_id`, `id` | The prospect rows of one applicant, the newest first, and the deletion of that record |
| index | `state`, `id` | The prospect rows filtered by state, the newest first |
| index | `score`, `id` | The prospect rows filtered by score, the newest first |
| index, gin | `search` | Search of the prospect rows by the words of name |

### `hr.prospect_criterion`

One criterion met or missed by a prospect.

- **Entities:** [E-F9-45](../../../02-functional/f09-hr-and-projects/data/e-f09-45-prospect.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prospect_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `criterion` | `text` | no | 1 to 200 characters; personal data |
| `met` | `boolean` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.prospect`](#hrprospect) (`id`), deleted with it | `prospect_id` | - |
| unique | `prospect_id`, `position` | The prospect criterion rows of one prospect, in order |

### `hr.prospect_profile_field`

One field of the profile that a criterion uses.

- **Entities:** [E-F9-45](../../../02-functional/f09-hr-and-projects/data/e-f09-45-prospect.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prospect_id` | `uuid` | no | - |
| `name` | `text` | no | 1 to 200 characters; personal data; proposed |
| `value` | `text` | no | 1 to 2,000 characters; personal data; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.prospect`](#hrprospect) (`id`), deleted with it | `prospect_id` | - |
| unique | `prospect_id`, `name` | One profile field of one prospect, and no second one with the same name |

### `hr.qualification`

A qualification an employee holds, of a type from the catalogue, with its level, its validity and its proof: a licence, an operator certificate, an authorisation, a training, a professional registration (D506 to D509).

- **Entities:** [E-F9-12](../../../02-functional/f09-hr-and-projects/data/e-f09-12-certification.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** level, expiry date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `type_id` | `uuid` | no | - |
| `level_or_category_id` | `uuid` | yes | - |
| `issued_on` | `date` | yes | not in the future |
| `expires_on` | `date` | yes | after issued; reminder 90 days before |
| `issuer` | `text` | yes | 1 to 200 characters |
| `status` | `text` | no | one of `to-verify`, `verified`, `rejected`, `expired`; default `to-verify`; expired set from the expiry date |
| `source` | `text` | no | one of `by-hand`, `ai-reading`; default `by-hand` |
| `verified_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `verified_at` | `timestamptz` | yes | HR only (BR-F9-28); personal data |
| `attribute_reading_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; proof of a qualification (certificate, licence), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.qualification_type`](#hrqualification_type) (`id`) | `type_id` | - |
| foreign key to [`hr.qualification_type`](#hrqualification_type) (`id`) | `level_or_category_id` | - |
| foreign key to [`hr.attribute_reading`](#hrattribute_reading) (`id`) | `attribute_reading_id` | - |
| index | `employee_id`, `id` | The qualification rows of one employee, the newest first, and the deletion of that record |
| index | `type_id`, `id` | The qualification rows of one type, the newest first, and the deletion of that record |
| index, where `level_or_category_id is not null` | `level_or_category_id`, `id` | The qualification rows of one level or category, the newest first, and the deletion of that record |
| index, where `attribute_reading_id is not null` | `attribute_reading_id`, `id` | The qualification rows of one attribute reading, the newest first, and the deletion of that record |
| index | `status`, `id` | The qualification rows filtered by status, the newest first |

### `hr.qualification_type`

One kind of qualification an employee may hold, from a catalogue: its levels or categories, how long it stays valid, and the tasks the law ties to it. The catalogues are YAML files shipped in the country packs and the sector packs; a company may add its own types. Each qualification record (E-F9-12, generalised from Certification) points to one type.

- **Entities:** [E-F9-30](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name in every language

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `code` | `text` | no | 1 to 200 characters; unique in the catalogue |
| `kind` | `text` | no | one of `licence`, `operator-certificate`, `electrical-authorisation`, `training`, `professional-registration`, `professional-card`, `medical-fitness`, `other` |
| `reminder_days` | `integer` | no | default `90` |
| `tasks_tied` | `text[]` | no | 200 values at most; default `{}` |
| `legal` | `boolean` | no | default `false`; yes only from a country pack |
| `country_rule_id` | `uuid` | yes | the id of [`legal.country_rule`](legal.md#legalcountry_rule) |
| `source` | `text` | no | one of `country-pack`, `sector-pack`, `company`; default `company` |
| `proof_expected` | `text` | yes | 1 to 200 characters |
| `status` | `text` | no | one of `active`, `retired`; default `active` |
| `validity_months` | `integer` | yes | more than 0; empty when it never ends |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One qualification type by its code, and no second one with it |
| index | `kind`, `id` | The qualification type rows filtered by kind, the newest first |
| index | `source`, `id` | The qualification type rows filtered by source, the newest first |
| index | `status`, `id` | The qualification type rows filtered by status, the newest first |

### `hr.qualification_type_level`

One level or category of a qualification type.

- **Entities:** [E-F9-30](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `qualification_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `code` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.qualification_type`](#hrqualification_type) (`id`), deleted with it | `qualification_type_id` | - |
| unique | `qualification_type_id`, `position` | The qualification type level rows of one qualification type, in order |

### `hr.qualification_type_translation`

The texts of one qualification type in one language.

- **Entities:** [E-F9-30](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `qualification_type_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `name` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.qualification_type`](#hrqualification_type) (`id`), deleted with it | `qualification_type_id` | - |
| unique | `qualification_type_id`, `language` | One translation of one qualification type, and no second one with the same language |

### `hr.reception_kiosk`

The reception kiosk the flow charts name with the words "kiosk" (FL-F9-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-42](../../../02-functional/f09-hr-and-projects/data/e-f09-42-reception-kiosk.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the list S-F9-L42 sorts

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
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_reception_kiosk, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The reception kiosk list in the order of the name, accents and case as people expect |
| index, where `site_id is not null` | `site_id`, `id` | The reception kiosk rows of one site, the newest first |
| index | `state`, `id` | The reception kiosk rows filtered by state, the newest first |
| index, gin | `search` | Search of the reception kiosk rows by the words of name |

### `hr.reception_kiosk_reception`

The reception of one reception kiosk, one row each.

- **Entities:** [E-F9-42](../../../02-functional/f09-hr-and-projects/data/e-f09-42-reception-kiosk.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `reception_kiosk_id` | `uuid` | no | - |
| `reception_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `reception_kiosk_id`, `reception_id` | The reception rows of one reception kiosk, each once |
| foreign key to [`hr.reception_kiosk`](#hrreception_kiosk) (`id`), deleted with it | `reception_kiosk_id` | - |
| index | `reception_id`, `reception_kiosk_id` | The reception kiosk rows of one reception: the same link, read from the other side |

### `hr.recruitment_stage`

A stage an applicant goes through, such as New, Interview or Hired, with its place in the order and whether it ends the process (D599, point 6; UC-F9-48).

- **Entities:** [E-F9-56](../../../02-functional/f09-hr-and-projects/data/e-f09-56-recruitment-stage.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** hidden

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 80 characters; up to 80 characters; unique among the company's recruitment stages |
| `order` | `integer` | no | whole number from 1; each visible stage has its own place |
| `ends_the_process` | `boolean` | no | default `false`; yes: an applicant in this stage is no longer in the pipeline, and its term starts, BR-F9-11 |
| `origin` | `text` | no | one of `country-pack`, `company` |
| `state` | `text` | no | one of `active`, `hidden`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One recruitment stage by its name, and no second one with it |

### `hr.risk_assessment`

The risk assessment the flow charts name with the words "Risk assessment" (FL-F12-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F12-26](../../../02-functional/f12-manufacturing/data/e-f12-26-risk-assessment.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** site

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; one document for the company, BR-F12-15 |
| `assessment_version` | `integer` | no | more than 0; default `1`; above 0; a new version keeps the old one, BR-F12-15 |
| `version_on` | `date` | no | - |
| `next_update_due_on` | `date` | yes | the yearly update and the update after an accident, CR-FR-076 |
| `state` | `text` | no | one of `active`; default `active` |
| `company_site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; single risk assessment document (DUERP), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `title collate "und-x-icu"`, `id` | The risk assessment list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The risk assessment rows filtered by state, the newest first |

### `hr.risk_assessment_line`

A risk of a work unit with its rating and prevention actions.

- **Entities:** [E-F9-24](../../../02-functional/f09-hr-and-projects/data/e-f09-24-risk-assessment-line.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `risk_assessment_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `work_unit` | `text` | no | one of `site`, `team` |
| `hazard` | `text` | no | 1 to 200 characters |
| `severity` | `smallint` | no | 1 to 4 |
| `likelihood` | `smallint` | no | 1 to 4 |
| `actions_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `actions_on` | `date` | yes | - |
| `line_version_on` | `date` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.risk_assessment`](#hrrisk_assessment) (`id`), deleted with it | `risk_assessment_id` | - |
| unique | `risk_assessment_id`, `position` | The risk assessment line rows of one risk assessment, in order |
| index | `work_unit`, `id` | The risk assessment line rows filtered by work unit, the newest first |

### `hr.round`

An ordered list of visits or deliveries for one person on one day, with travel times.

- **Entities:** [E-F9-26](../../../02-functional/f09-hr-and-projects/data/e-f09-26-round.md)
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
| `person_id` | `uuid` | no | personal data |
| `day_on` | `date` | no | - |
| `travel_minutes` | `integer` | no | proposed |
| `travel_km` | `numeric(19,6)` | no | proposed |
| `status` | `text` | no | one of `draft`, `published`, `changed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `person_id` | - |
| index | `person_id`, `day_on`, `id` | The round rows of one person, by date, and the deletion of that record |
| index | `day_on`, `id` | The round list by date, page by page |

### `hr.round_stop`

One visit of a round, in order.

- **Entities:** [E-F9-26](../../../02-functional/f09-hr-and-projects/data/e-f09-26-round.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `round_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `work_request_id` | `uuid` | no | the id of [`support.work_request`](support.md#supportwork_request); personal data |
| `planned_start_at` | `timestamptz` | no | personal data |
| `planned_end_at` | `timestamptz` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.round`](#hrround) (`id`), deleted with it | `round_id` | - |
| unique | `round_id`, `position` | The round stop rows of one round, in order |

### `hr.scheduling_automation`

Whether the scheduling engine assigns and re-plans on its own for one team, and for which request types. By default the engine only proposes and the planner confirms. Automatic mode must be enabled by hand; in it the engine stops and notifies the planner at the first problem (decided by the owner on 2026-11-13, VD-33).

- **Entities:** [E-F9-33](../../../02-functional/f09-hr-and-projects/data/e-f09-33-automatic-scheduling-setting.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** an admin list

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `team_id` | `uuid` | no | - |
| `state` | `text` | no | one of `off`, `on`; default `off`; switched by hand only |
| `switched_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `switched_at` | `timestamptz` | yes | - |
| `stopping_problems` | `text[]` | no | any of `no-eligible-person`, `legal-conflict`, `window-missed`, `over-cost-limit`, `overlap` |
| `cost_limit` | `numeric(19,4)` | yes | more than 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `notice_channel` | `text` | no | one of `in-the-app`, `email`, `phone`; default `in-the-app` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.department`](#hrdepartment) (`id`) | `team_id` | - |
| unique | `team_id` | The scheduling automation of one team: never two |

### `hr.scheduling_automation_planners_notified`

The planners notified of one scheduling automation, one row each.

- **Entities:** [E-F9-33](../../../02-functional/f09-hr-and-projects/data/e-f09-33-automatic-scheduling-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scheduling_automation_id` | `uuid` | no | - |
| `planners_notified_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `scheduling_automation_id`, `planners_notified_id` | The planners notified rows of one scheduling automation, each once |
| foreign key to [`hr.scheduling_automation`](#hrscheduling_automation) (`id`), deleted with it | `scheduling_automation_id` | - |
| index | `planners_notified_id`, `scheduling_automation_id` | The scheduling automation rows of one planners notified: the same link, read from the other side |

### `hr.scheduling_automation_request_type`

One request type that the engine may plan by itself.

- **Entities:** [E-F9-33](../../../02-functional/f09-hr-and-projects/data/e-f09-33-automatic-scheduling-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scheduling_automation_id` | `uuid` | no | - |
| `request_type_id` | `uuid` | no | the id of [`config.request_type`](config.md#configrequest_type) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `scheduling_automation_id`, `request_type_id` | The request type rows of one scheduling automation, each once |
| foreign key to [`hr.scheduling_automation`](#hrscheduling_automation) (`id`), deleted with it | `scheduling_automation_id` | - |
| index | `request_type_id`, `scheduling_automation_id` | The scheduling automation rows of one request type: the same link, read from the other side |

### `hr.shift`

A planned shift.

- **Entities:** [E-F9-16](../../../02-functional/f09-hr-and-projects/data/e-f09-16-shift.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(employee_id, equipment_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |
| `starts_at` | `timestamptz` | no | - |
| `ends_at` | `timestamptz` | no | check `ends_at > starts_at` |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |
| `equipment_id` | `uuid` | yes | the id of [`manufacturing.equipment`](manufacturing.md#manufacturingequipment) |
| `employee_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index, where `employee_id is not null` | `employee_id`, `starts_at`, `id` | The shift rows of one employee, by date, and the deletion of that record |
| index | `starts_at`, `id` | The shift list by date, page by page |

### `hr.sourcing_search`

A saved LinkedIn search for a job position: its criteria, the LinkedIn account it runs on through Unipile, and its runs (D518).

- **Entities:** [E-F9-44](../../../02-functional/f09-hr-and-projects/data/e-f09-44-sourcing-search.md)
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
| `job_position_id` | `uuid` | no | - |
| `linkedin_account_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection); personal data |
| `titles` | `text[]` | no | 200 values at most; default `{}` |
| `skills` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `seniority` | `text` | yes | 1 to 200 characters; proposed |
| `years_of_experience_min` | `smallint` | yes | - |
| `years_of_experience_max` | `smallint` | yes | check `years_of_experience_max >= years_of_experience_min` |
| `industries` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `education` | `text` | yes | 1 to 200 characters; proposed |
| `keywords` | `text` | yes | 1 to 200 characters; balanced quotes and brackets |
| `open_to_work` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `draft`, `running`, `ranked`, `failed`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `employers_included` | `text[]` | no | 0 to 200 values; default `{}` |
| `employers_excluded` | `text[]` | no | 0 to 200 values; default `{}` |
| `ai_criteria` | `text[]` | no | 0 to 200 values; default `{}`; the criteria that the account's search lacks |
| `place` | `text` | yes | 1 to 200 characters |
| `radius_km` | `numeric(19,6)` | yes | more than 0 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.job_position`](#hrjob_position) (`id`) | `job_position_id` | - |
| index | `job_position_id`, `id` | The sourcing search rows of one job position, the newest first, and the deletion of that record |
| index | `owner_id`, `id` | The sourcing search rows of one owner, the newest first |
| index | `state`, `id` | The sourcing search rows filtered by state, the newest first |

### `hr.sourcing_search_language`

The languages of one sourcing search, in order.

- **Entities:** [E-F9-44](../../../02-functional/f09-hr-and-projects/data/e-f09-44-sourcing-search.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `sourcing_search_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `level` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.sourcing_search`](#hrsourcing_search) (`id`), deleted with it | `sourcing_search_id` | - |
| unique | `sourcing_search_id`, `position` | The sourcing search language rows of one sourcing search, in order |

### `hr.sourcing_search_run`

One run of the search.

- **Entities:** [E-F9-44](../../../02-functional/f09-hr-and-projects/data/e-f09-44-sourcing-search.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `sourcing_search_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `ran_on` | `date` | no | - |
| `profile_count` | `integer` | no | 0 or more |
| `limit_reached` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.sourcing_search`](#hrsourcing_search) (`id`), deleted with it | `sourcing_search_id` | - |
| unique | `sourcing_search_id`, `position` | The sourcing search run rows of one sourcing search, in order |

### `hr.succession_plan`

The cover plan of one key position: its successors, their readiness and the actions to prepare them (D528).

- **Entities:** [E-F9-50](../../../02-functional/f09-hr-and-projects/data/e-f09-50-succession-plan.md)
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
| `position` | `text` | no | 1 to 200 characters; a key position |
| `holder_id` | `uuid` | no | personal data |
| `vacancy_risk` | `text` | no | one of `low`, `medium`, `high`; default `medium` |
| `next_review_on` | `date` | no | within 12 months |
| `state` | `text` | no | one of `draft`, `active`, `under-review`, `closed`; default `draft` |
| `budgeted_position_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `holder_id` | - |
| foreign key to [`hr.budgeted_position`](#hrbudgeted_position) (`id`) | `budgeted_position_id` | - |
| index | `holder_id`, `next_review_on`, `id` | The succession plan rows of one holder, by date, and the deletion of that record |
| index, where `budgeted_position_id is not null` | `budgeted_position_id`, `next_review_on`, `id` | The succession plan rows of one budgeted position, by date, and the deletion of that record |
| index | `position`, `next_review_on`, `id` | The succession plan rows filtered by position, by date |
| index | `state`, `next_review_on`, `id` | The succession plan rows filtered by state, by date |
| index | `vacancy_risk`, `next_review_on`, `id` | The succession plan rows filtered by vacancy risk, by date |
| index | `next_review_on`, `id` | The succession plan list by date, page by page |

### `hr.succession_plan_gaps_and_action`

The gaps and actions of one succession plan, in order.

- **Entities:** [E-F9-50](../../../02-functional/f09-hr-and-projects/data/e-f09-50-succession-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `succession_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | yes | 1 to 10,000 characters |
| `training` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.succession_plan`](#hrsuccession_plan) (`id`), deleted with it | `succession_plan_id` | - |
| unique | `succession_plan_id`, `position` | The succession plan gaps and action rows of one succession plan, in order |

### `hr.succession_plan_successor`

One possible successor.

- **Entities:** [E-F9-50](../../../02-functional/f09-hr-and-projects/data/e-f09-50-succession-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `succession_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | no | - |
| `readiness` | `text` | yes | one of `ready-now`, `one-to-two-years`, `three-years-or-more` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.succession_plan`](#hrsuccession_plan) (`id`), deleted with it | `succession_plan_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| unique | `succession_plan_id`, `position` | The succession plan successor rows of one succession plan, in order |
| index | `employee_id`, `id` | The succession plan successor rows of one employee, the newest first, and the deletion of that record |

### `hr.time_off_allocation`

Days granted to an employee.

- **Entities:** [E-F9-08](../../../02-functional/f09-hr-and-projects/data/e-f09-08-time-off-allocation.md)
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
| `type_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `regular`, `accrual`; default `regular` |
| `days` | `integer` | no | - |
| `valid_from` | `date` | yes | - |
| `valid_to` | `date` | yes | check `valid_to >= valid_from` |
| `state` | `text` | no | one of `active`; default `active` |
| `employee_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.time_off_type`](#hrtime_off_type) (`id`) | `type_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `type_id`, `id` | The time off allocation rows of one type, the newest first, and the deletion of that record |
| index, where `employee_id is not null` | `employee_id`, `id` | The time off allocation rows of one employee, the newest first, and the deletion of that record |

### `hr.time_off_request`

A request for time off.

- **Entities:** [E-F9-09](../../../02-functional/f09-hr-and-projects/data/e-f09-09-time-off-request.md)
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
| `type_id` | `uuid` | no | - |
| `state` | `text` | no | one of `to-approve`, `approved`, `refused`, `cancelled`; default `to-approve`; BR-F9-05 |
| `employee_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.time_off_type`](#hrtime_off_type) (`id`) | `type_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `type_id`, `id` | The time off request rows of one type, the newest first, and the deletion of that record |
| index, where `employee_id is not null` | `employee_id`, `id` | The time off request rows of one employee, the newest first, and the deletion of that record |

### `hr.time_off_type`

A kind of time off HR offers, such as paid leave or sick leave, with its unit and what it needs. It is one of the four HR lists that HR manages on one settings screen (D599, point 6; UC-F9-48).

- **Entities:** [E-F9-53](../../../02-functional/f09-hr-and-projects/data/e-f09-53-time-off-type.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** hidden, used by no request

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 80 characters; up to 80 characters; unique among the company's time-off types |
| `unit` | `text` | no | one of `days`, `half-days`, `hours`; default `days` |
| `paid` | `boolean` | no | default `true` |
| `needs_an_allocation` | `boolean` | no | default `true`; yes: a request is refused when the employee's balance of this type is too low, BR-F9-05 |
| `needs_an_approval` | `boolean` | no | default `true`; no: the request is approved on submission |
| `needs_a_document` | `boolean` | no | default `false`; yes: the request cannot be submitted without a file, such as a medical certificate |
| `origin` | `text` | no | one of `country-pack`, `company` |
| `state` | `text` | no | one of `active`, `hidden`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One time off type by its name, and no second one with it |

### `hr.training_session`

A planned training with its trainees, cost and funding.

- **Entities:** [E-F9-22](../../../02-functional/f09-hr-and-projects/data/e-f09-22-training-session.md)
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
| `course` | `text` | no | 1 to 200 characters |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `provider_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `state` | `text` | no | one of `planned`, `closed`, `held`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `course`, `starts_on`, `id` | The training session rows filtered by course, by date |
| index | `starts_on`, `id` | The training session list by date, page by page |

### `hr.training_session_funding`

What one funder pays.

- **Entities:** [E-F9-22](../../../02-functional/f09-hr-and-projects/data/e-f09-22-training-session.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `training_session_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `funder` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.training_session`](#hrtraining_session) (`id`), deleted with it | `training_session_id` | - |
| unique | `training_session_id`, `position` | The training session funding rows of one training session, in order |

### `hr.training_session_trainee`

The trainees of one training session, one row each.

- **Entities:** [E-F9-22](../../../02-functional/f09-hr-and-projects/data/e-f09-22-training-session.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `training_session_id` | `uuid` | no | - |
| `trainee_id` | `uuid` | no | personal data |
| `present` | `boolean` | yes | empty until the session is held; personal data; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `training_session_id`, `trainee_id` | The trainee rows of one training session, each once |
| foreign key to [`hr.training_session`](#hrtraining_session) (`id`), deleted with it | `training_session_id` | - |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `trainee_id` | - |
| index | `trainee_id`, `training_session_id` | The training session rows of one trainee: the same link, read from the other side |

### `hr.visitor`

A visitor at a station.

- **Entities:** [E-F9-15](../../../02-functional/f09-hr-and-projects/data/e-f09-15-visitor.md)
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
| `name` | `text` | no | 1 to 200 characters; personal data |
| `company` | `text` | no | 1 to 200 characters; personal data |
| `host_id` | `uuid` | no | - |
| `in_time` | `time` | no | - |
| `out_time` | `time` | no | - |
| `state` | `text` | no | one of `checked`, `planned`; default `checked` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `host_id` | - |
| index | `host_id`, `id` | The visitor rows of one host, the newest first, and the deletion of that record |

### `hr.visitor_badge`

The visitor badge the flow charts name with the words "badge" (FL-F9-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F9-43](../../../02-functional/f09-hr-and-projects/data/e-f09-43-visitor-badge.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the list S-F9-L43 sorts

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
| `number` | `text` | yes | 1 to 200 characters; unique |
| `visitor_id` | `uuid` | no | personal data |
| `printed_at_id` | `uuid` | yes | - |
| `printed_at` | `timestamptz` | yes | at the visitor's check-in |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_visitor_badge, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.visitor`](#hrvisitor) (`id`) | `visitor_id` | - |
| foreign key to [`hr.reception_kiosk`](#hrreception_kiosk) (`id`) | `printed_at_id` | - |
| unique | `number` | One visitor badge by its number, and no second one with it |
| index | `visitor_id`, `id` | The visitor badge rows of one visitor, the newest first, and the deletion of that record |
| index, where `printed_at_id is not null` | `printed_at_id`, `id` | The visitor badge rows of one printed at, the newest first, and the deletion of that record |
| index | `state`, `id` | The visitor badge rows filtered by state, the newest first |
| index, gin | `search` | Search of the visitor badge rows by the words of title |

### `hr.whistleblowing_report`

A report with its facts, files, handler and dates, identity protected.

- **Entities:** [E-F9-21](../../../02-functional/f09-hr-and-projects/data/e-f09-21-whistleblowing-report.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** handlers

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `code` | `text` | no | 1 to 200 characters; unique |
| `reporter` | `text` | yes | one of `identity`, `anonymous`; handlers only; personal data |
| `acknowledged_on` | `date` | yes | 7 days, 3 months |
| `feedback_on` | `date` | yes | 7 days, 3 months |
| `facts` | `text` | no | 1 to 20,000 characters |
| `state` | `text` | no | one of `received`, `acknowledged`, `closed`; default `received` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One whistleblowing report by its code, and no second one with it |

### `hr.whistleblowing_report_file`

One file of files attached to a report.

- **Entities:** [E-F9-21](../../../02-functional/f09-hr-and-projects/data/e-f09-21-whistleblowing-report.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** code, handlers

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `whistleblowing_report_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; files attached to a report, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`hr.whistleblowing_report`](#hrwhistleblowing_report) (`id`), deleted with it | `whistleblowing_report_id` | - |
| unique | `whistleblowing_report_id`, `position` | The whistleblowing report file rows of one whistleblowing report, in order |

### `hr.work_accident`

An accident at work or on the way, its declaration and leave.

- **Entities:** [E-F9-23](../../../02-functional/f09-hr-and-projects/data/e-f09-23-work-accident.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** site, year

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | personal data |
| `happened_at` | `timestamptz` | no | - |
| `where` | `text` | no | 1 to 200 characters |
| `what_happened` | `text` | no | 1 to 200 characters; personal data |
| `declared_at` | `timestamptz` | yes | within 48 h |
| `leave_starts_on` | `date` | yes | personal data |
| `leave_ends_on` | `date` | yes | check `leave_ends_on >= leave_starts_on`; personal data |
| `state` | `text` | no | one of `active`, `closed`; default `active` |
| `risk_assessment_line_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| foreign key to [`hr.risk_assessment_line`](#hrrisk_assessment_line) (`id`) | `risk_assessment_line_id` | - |
| index | `employee_id`, `id` | The work accident rows of one employee, the newest first, and the deletion of that record |
| index, where `risk_assessment_line_id is not null` | `risk_assessment_line_id`, `id` | The work accident rows of one risk assessment line, the newest first, and the deletion of that record |

### `hr.work_location_day`

One employee's declared work location for one day, with its validation and the allowance it earns (D528).

- **Entities:** [E-F9-48](../../../02-functional/f09-hr-and-projects/data/e-f09-48-work-location-day.md)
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
| `employee_id` | `uuid` | no | personal data |
| `dated_on` | `date` | no | one record per employee and day |
| `location` | `text` | no | one of `office`, `home`, `other-site`, `travelling`; default `office` |
| `other_site` | `text` | yes | 1 to 200 characters |
| `allowance_amount` | `numeric(19,4)` | yes | default `0`; from the agreement, never above its ceiling |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `declared_by` | `text` | no | one of `employee`, `manager`; default `employee`; personal data |
| `validated_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `exception_reason` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `declared`, `validated`, `refused`, `withdrawn`, `passed-to-pay`; default `declared` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`hr.employee`](#hremployee) (`id`) | `employee_id` | - |
| index | `employee_id`, `dated_on`, `id` | The work location day rows of one employee, by date, and the deletion of that record |
| index | `location`, `dated_on`, `id` | The work location day rows filtered by location, by date |
| index | `state`, `dated_on`, `id` | The work location day rows filtered by state, by date |
| index | `dated_on`, `id` | The work location day list by date, page by page |

---

⬅️ [Gateway](gateway.md) · ⬆️ [Up](README.md) · ➡️ [Identity](identity.md)
