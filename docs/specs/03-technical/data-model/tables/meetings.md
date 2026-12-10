🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🎙️ Meetings

# 🎙️ Meetings: the tables of `meetings`

**Status:** ✅ specified

The 63 tables of the schema `meetings`, with their columns, keys and indexes. The entities they hold are on
[Meetings](../services/meetings.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `meetings.accuracy_measure`

Transcription accuracy per language, model and period.

- **Entities:** [E-F4-15](../../../02-functional/f04-meetings/data/e-f04-15-accuracy-measure.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'` |
| `model_id` | `uuid` | no | the id of [`ai.ai_model`](ai.md#aiai_model) |
| `words_right_percent` | `numeric(19,6)` | no | - |
| `meetings` | `integer` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `language`, `id` | The accuracy measure rows filtered by language, the newest first |
| index | `model_id`, `id` | The accuracy measure rows of one model, the newest first |

### `meetings.action_item`

Something someone must do after a meeting (D225).

- **Entities:** [E-F4-04](../../../02-functional/f04-meetings/data/e-f04-04-action-item.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(assignee_id, assignee_name) = 1`, a colleague or an outside person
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
| `text` | `text` | no | 1 to 10,000 characters |
| `due_on` | `date` | yes | - |
| `becomes` | `text` | no | one of `task`, `follow-up-line`; BR-F4-14 |
| `status` | `text` | no | one of `open`, `done`; default `open` |
| `assignee_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); a colleague |
| `assignee_name` | `text` | yes | 1 to 200 characters; a person outside the company |
| `meeting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| index, where `meeting_id is not null` | `meeting_id`, `id` | The action item rows of one meeting, the newest first, and the deletion of that record |
| index | `status`, `id` | The action item rows filtered by status, the newest first |

### `meetings.appointment_type`

What customers can book.

- **Entities:** [E-F4-11](../../../02-functional/f04-meetings/data/e-f04-11-appointment-type.md)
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
| `name` | `text` | no | 1 to 200 characters |
| `with` | `text` | no | one of `people`, `resources`; BR-F4-23 |
| `duration_minutes` | `integer` | no | - |
| `notice_hours` | `numeric(19,6)` | no | - |
| `payment` | `text` | no | one of `none`, `deposit`, `full`; default `none` |
| `state` | `text` | no | one of `active`; default `active` |
| `bookable_resource_setting_id` | `uuid` | yes | the id of [`config.bookable_resource_setting`](config.md#configbookable_resource_setting) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The appointment type of one name: never two |

### `meetings.calendar_sync`

One user's calendar kept in step with SimpleERP (D228 to D230).

- **Entities:** [E-F4-05](../../../02-functional/f04-meetings/data/e-f04-05-calendar-sync.md)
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
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `provider` | `text` | no | one of `google-calendar`, `microsoft-365` |
| `mode` | `text` | no | one of `workspace`, `personal`; D229 |
| `last_change_received_at` | `timestamptz` | no | - |
| `status` | `text` | no | one of `in-sync`, `to-reconnect`, `failing`; default `in-sync` |
| `personal_connection_id` | `uuid` | yes | the id of [`ai.personal_connection`](ai.md#aipersonal_connection) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `user_id`, `id` | The calendar sync rows of one user, the newest first |
| index | `status`, `id` | The calendar sync rows filtered by status, the newest first |

### `meetings.call_route`

How incoming calls are routed.

- **Entities:** [E-F4-12](../../../02-functional/f04-meetings/data/e-f04-12-call-route.md)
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
| `number` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `number` | The call route of one number: never two |

### `meetings.call_route_hour`

One period of a day when the route answers.

- **Entities:** [E-F4-12](../../../02-functional/f04-meetings/data/e-f04-12-call-route.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `closes_at > opens_at`, a period ends after it starts, and a night is two rows

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `call_route_id` | `uuid` | no | - |
| `weekday` | `text` | no | one of `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`; proposed |
| `opens_at` | `time` | no | proposed |
| `closes_at` | `time` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.call_route`](#meetingscall_route) (`id`), deleted with it | `call_route_id` | - |
| unique | `call_route_id`, `weekday`, `opens_at` | One hour of one call route, and no second one with the same weekday and opens at |

### `meetings.call_route_menu_option`

One option of the voice menu.

- **Entities:** [E-F4-12](../../../02-functional/f04-meetings/data/e-f04-12-call-route.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `call_route_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `digit` | `char(1)` | no | - |
| `label` | `text` | no | 1 to 200 characters |
| `queue_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.call_route`](#meetingscall_route) (`id`), deleted with it | `call_route_id` | - |
| foreign key to [`meetings.call_route_queue`](#meetingscall_route_queue) (`id`) | `queue_id` | - |
| unique | `call_route_id`, `position` | The call route menu option rows of one call route, in order |
| index | `queue_id`, `id` | The call route menu option rows of one queue, the newest first, and the deletion of that record |

### `meetings.call_route_queue`

One call queue of a call route.

- **Kind:** `record`, proposed: no entity page describes it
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
| `call_route_id` | `uuid` | no | proposed |
| `name` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.call_route`](#meetingscall_route) (`id`) | `call_route_id` | - |
| index | `call_route_id`, `id` | The call route queue rows of one call route, the newest first, and the deletion of that record |

### `meetings.call_route_queue_member`

One user who staffs a call queue of a call route.

- **Kind:** `record`, proposed: no entity page describes it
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
| `call_route_queue_id` | `uuid` | no | proposed |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.call_route_queue`](#meetingscall_route_queue) (`id`) | `call_route_queue_id` | - |
| index | `call_route_queue_id`, `id` | The call route queue member rows of one call route queue, the newest first, and the deletion of that record |

### `meetings.call_topic`

A theme found across checked meetings, with its count and quoted passages.

- **Entities:** [E-F4-13](../../../02-functional/f04-meetings/data/e-f04-13-call-topic.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** period

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `name` | `text` | no | 1 to 200 characters |
| `kind` | `text` | no | one of `objection`, `competitor`, `request`, `theme` |
| `count_per_period` | `numeric(19,6)` | no | - |
| `passages` | `text[]` | no | any of `meeting`, `time`, `text`; default `{}`; personal data |
| `meeting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| index, where `meeting_id is not null` | `meeting_id`, `id` | The call topic rows of one meeting, the newest first, and the deletion of that record |
| index | `kind`, `id` | The call topic rows filtered by kind, the newest first |
| index | `name collate "und-x-icu"`, `id` | The call topic list in the order of the name, accents and case as people expect |

### `meetings.chat_channel`

A channel or direct conversation.

- **Entities:** [E-F4-10](../../../02-functional/f04-meetings/data/e-f04-10-chat-channel.md)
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
| `retention_months` | `integer` | no | default `24`; storage limitation (country pack) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The chat channel list in the order of the name, accents and case as people expect |

### `meetings.chat_channel_member`

One user or guest of the channel.

- **Entities:** [E-F4-10](../../../02-functional/f04-meetings/data/e-f04-10-chat-channel.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(user_id, guest_email) = 1`, a member is a user or a guest

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `chat_channel_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `guest_email` | `text` | yes | 1 to 320 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.chat_channel`](#meetingschat_channel) (`id`), deleted with it | `chat_channel_id` | - |
| unique | `chat_channel_id`, `position` | The chat channel member rows of one chat channel, in order |

### `meetings.client_video_meeting`

A video meeting with a client through the connected suite, with its one-meeting link.

- **Entities:** [E-F4-16](../../../02-functional/f04-meetings/data/e-f04-16-client-video-meeting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the client's record

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `link_url` | `text` | no | 1 to 2,048 characters; valid for this meeting |
| `consent_to_record` | `boolean` | no | default `false` |
| `status` | `text` | no | one of `planned`, `waiting`, `live`, `ended`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id` | The client video meeting of one meeting, once |

### `meetings.employee_calendar`

Every employee's calendar (D519, VC-13: "All employes MUST have one. Provide the ability to compare one employee agenda to others", clarified "both"): the meetings, appointments and absences of one employee, so that several employees' calendars can be compared side by side, each user seeing what BR-F4-32 lets them see. It is synced with the employee's own calendar when they connect one (E-F4-05 Calendar sync).

- **Entities:** [E-F4-26](../../../02-functional/f04-meetings/data/e-f04-26-employee-calendar.md)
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
| `employee_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `active`, `archived`; default `active` |
| `calendar_sync_id` | `uuid` | yes | - |
| `working_hours` | `text` | yes | 1 to 200 characters |
| `time_zone` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.calendar_sync`](#meetingscalendar_sync) (`id`) | `calendar_sync_id` | - |
| index, where `calendar_sync_id is not null` | `calendar_sync_id`, `id` | The employee calendar rows of one calendar sync, the newest first, and the deletion of that record |
| index | `employee_id`, `id` | The employee calendar rows of one employee, the newest first |
| index | `status`, `id` | The employee calendar rows filtered by status, the newest first |
| index | `time_zone`, `id` | The employee calendar rows filtered by time zone, the newest first |

### `meetings.evaluation_grid`

An interview's criteria, scores and match score (D234, BR-F4-21).

- **Entities:** [E-F4-07](../../../02-functional/f04-meetings/data/e-f04-07-evaluation-grid.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `job_id` | `uuid` | no | the id of [`hr.job_position`](hr.md#hrjob_position) |
| `match_score` | `smallint` | yes | 0 to 100; to validate; personal data |
| `validated_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The evaluation grid rows of one meeting, in order |

### `meetings.evaluation_grid_answer`

One answer, with what was said and its score.

- **Entities:** [E-F4-07](../../../02-functional/f04-meetings/data/e-f04-07-evaluation-grid.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `evaluation_grid_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `question` | `text` | no | 1 to 1,000 characters |
| `answer` | `text` | yes | 1 to 5,000 characters |
| `quote` | `text` | yes | 1 to 5,000 characters |
| `said_at_second` | `integer` | yes | 0 or more |
| `score` | `smallint` | yes | 0 to 5 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.evaluation_grid`](#meetingsevaluation_grid) (`id`), deleted with it | `evaluation_grid_id` | - |
| unique | `evaluation_grid_id`, `position` | The evaluation grid answer rows of one evaluation grid, in order |

### `meetings.evaluation_grid_criterion`

One job-related criterion of the grid.

- **Entities:** [E-F4-07](../../../02-functional/f04-meetings/data/e-f04-07-evaluation-grid.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `evaluation_grid_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.evaluation_grid`](#meetingsevaluation_grid) (`id`), deleted with it | `evaluation_grid_id` | - |
| unique | `evaluation_grid_id`, `position` | The evaluation grid criterion rows of one evaluation grid, in order |

### `meetings.follow_up_email`

The follow-up email the flow charts name with the words "Follow-up draft" (FL-F4-03). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-19](../../../02-functional/f04-meetings/data/e-f04-19-follow-up-email.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Filtered without an index:** recipient

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `subject` | `text` | no | 1 to 200 characters |
| `meeting_id` | `uuid` | no | - |
| `body` | `text` | no | 1 to 10,000 characters; personal data |
| `link_valid_until` | `date` | yes | 30 days after sending, for a customer with no portal account |
| `sent_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `sent_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed |
| `reminded_on` | `date` | yes | once, 3 days after sending without an answer. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `draft`, `sent`, `confirmed`, `change-asked`; default `draft` |
| `meeting_summary_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| foreign key to [`meetings.meeting_summary`](#meetingsmeeting_summary) (`id`) | `meeting_summary_id` | - |
| index | `meeting_id`, `id` | The follow up email rows of one meeting, the newest first, and the deletion of that record |
| index, where `meeting_summary_id is not null` | `meeting_summary_id`, `id` | The follow up email rows of one meeting summary, the newest first, and the deletion of that record |
| index | `subject`, `id` | The follow up email rows filtered by subject, the newest first |
| index | `state`, `id` | The follow up email rows filtered by state, the newest first |

### `meetings.follow_up_email_action`

The actions of one follow up email, one row each.

- **Entities:** [E-F4-19](../../../02-functional/f04-meetings/data/e-f04-19-follow-up-email.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `follow_up_email_id` | `uuid` | no | - |
| `action_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `follow_up_email_id`, `action_id` | The action rows of one follow up email, each once |
| foreign key to [`meetings.follow_up_email`](#meetingsfollow_up_email) (`id`), deleted with it | `follow_up_email_id` | - |
| foreign key to [`meetings.action_item`](#meetingsaction_item) (`id`) | `action_id` | - |
| index | `action_id`, `follow_up_email_id` | The follow up email rows of one action: the same link, read from the other side |

### `meetings.follow_up_email_recipient`

One outside participant the email goes to.

- **Entities:** [E-F4-19](../../../02-functional/f04-meetings/data/e-f04-19-follow-up-email.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `follow_up_email_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `participant_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.follow_up_email`](#meetingsfollow_up_email) (`id`), deleted with it | `follow_up_email_id` | - |
| foreign key to [`meetings.meeting_participant`](#meetingsmeeting_participant) (`id`) | `participant_id` | - |
| unique | `follow_up_email_id`, `position` | The follow up email recipient rows of one follow up email, in order |
| index | `participant_id`, `id` | The follow up email recipient rows of one participant, the newest first, and the deletion of that record |

### `meetings.human_review_request`

The human review request the flow charts name with the words "Human review" (FL-F4-09). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-20](../../../02-functional/f04-meetings/data/e-f04-20-human-review-request.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(asked_by_employee_id, asked_by_applicant_id) = 1`, the person scored is an employee or an applicant
- **Filtered without an index:** asker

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
| `subject` | `text` | no | one of `scorecard`, `evaluation-grid` |
| `asked_by_employee_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `asked_by_applicant_id` | `uuid` | yes | the id of [`hr.applicant`](hr.md#hrapplicant); personal data |
| `asks` | `text` | no | one of `explanation`, `human-review`; BR-F4-21 |
| `asked_on` | `date` | no | - |
| `reviewer_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `answer` | `text` | yes | 1 to 10,000 characters; the criteria, the quoted answers and the validation, BR-F4-21; personal data |
| `answered_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |
| `scorecard_id` | `uuid` | yes | - |
| `evaluation_grid_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.scorecard`](#meetingsscorecard) (`id`) | `scorecard_id` | - |
| foreign key to [`meetings.evaluation_grid`](#meetingsevaluation_grid) (`id`) | `evaluation_grid_id` | - |
| index, where `scorecard_id is not null` | `scorecard_id`, `id` | The human review request rows of one scorecard, the newest first, and the deletion of that record |
| index, where `evaluation_grid_id is not null` | `evaluation_grid_id`, `id` | The human review request rows of one evaluation grid, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The human review request list in the order of the title, accents and case as people expect |
| index | `subject`, `id` | The human review request rows filtered by subject, the newest first |
| index | `state`, `id` | The human review request rows filtered by state, the newest first |

### `meetings.interview_debrief`

The interview debrief the flow charts name with the words "Debrief" (FL-F4-09). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-21](../../../02-functional/f04-meetings/data/e-f04-21-interview-debrief.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `to-validate`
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
| `interview_id` | `uuid` | no | - |
| `applicant_id` | `uuid` | no | the id of [`hr.applicant`](hr.md#hrapplicant); personal data |
| `job_position_id` | `uuid` | no | the id of [`hr.job_position`](hr.md#hrjob_position) |
| `candidate_report` | `text` | yes | 1 to 200 characters; the company's template; personal data |
| `evaluation_grid_id` | `uuid` | yes | personal data |
| `hiring_manager_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `sent_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `to-validate`, `sent`; default `to-validate` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; interview debrief with the candidate report, sent to the hiring manager, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `interview_id` | - |
| foreign key to [`meetings.evaluation_grid`](#meetingsevaluation_grid) (`id`) | `evaluation_grid_id` | - |
| index | `interview_id`, `id` | The interview debrief rows of one interview, the newest first, and the deletion of that record |
| index, where `evaluation_grid_id is not null` | `evaluation_grid_id`, `id` | The interview debrief rows of one evaluation grid, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The interview debrief list in the order of the title, accents and case as people expect |
| index | `applicant_id`, `id` | The interview debrief rows of one applicant, the newest first |
| index | `job_position_id`, `id` | The interview debrief rows of one job position, the newest first |
| index | `hiring_manager_id`, `id` | The interview debrief rows of one hiring manager, the newest first |
| index | `state`, `id` | The interview debrief rows filtered by state, the newest first |

### `meetings.key_moment`

A marked passage, maybe clipped (UC-F4-11).

- **Entities:** [E-F4-08](../../../02-functional/f04-meetings/data/e-f04-08-key-moment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `from_time` | `time` | no | - |
| `to_time` | `time` | no | - |
| `title` | `text` | no | 1 to 200 characters |
| `clip` | `text` | yes | one of `audio`, `video`; while recordings are kept; personal data |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; audio or video clip of a marked passage, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The key moment rows of one meeting, in order |

### `meetings.meeting`

A meeting and what came out of it (D208 to D211).

- **Entities:** [E-F4-01](../../../02-functional/f04-meetings/data/e-f04-01-meeting.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** participant, linked record, transcripts, through T8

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
| `starts_at` | `timestamptz` | no | - |
| `platform` | `text` | no | one of `teams`, `meet`, `zoom`, `jitsi`, `bigbluebutton`, `in-person`, `phone` |
| `recording` | `boolean` | no | default `true`; BR-F4-06 |
| `source` | `text` | no | one of `bot`, `platform-transcript`, `app`, `phone-system`; BR-F4-07 |
| `kind` | `text` | no | one of `ordinary`, `hr`; default `ordinary` |
| `status` | `text` | no | one of `planned`, `live`, `ended`, `waiting-for-review`, `checked`; default `planned` |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_meeting, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `title collate "und-x-icu"`, `id` | The meeting list in the order of the title, accents and case as people expect |
| index | `starts_at`, `id` | The meeting list by date, page by page |
| index, gin | `search` | Search of the meeting rows by the words of title |

### `meetings.meeting_agenda`

The meeting agenda the flow charts name with the words "Agenda" (FL-F4-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-22](../../../02-functional/f04-meetings/data/e-f04-22-meeting-agenda.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** employee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `drafted_from` | `text` | no | one of `invitation-and-linked-records`, `previous-occurrence`; BR-F4-16, BR-F4-31 |
| `points` | `text[]` | no | 200 values at most; default `{}` |
| `shared_at` | `timestamptz` | yes | before the meeting, BR-F4-16 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The meeting agenda rows of one meeting, in order |
| index | `title collate "und-x-icu"`, `id` | The meeting agenda list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The meeting agenda rows filtered by state, the newest first |

### `meetings.meeting_agenda_open_action`

The open actions of one meeting agenda, one row each.

- **Entities:** [E-F4-22](../../../02-functional/f04-meetings/data/e-f04-22-meeting-agenda.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_agenda_id` | `uuid` | no | - |
| `open_action_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `meeting_agenda_id`, `open_action_id` | The open action rows of one meeting agenda, each once |
| foreign key to [`meetings.meeting_agenda`](#meetingsmeeting_agenda) (`id`), deleted with it | `meeting_agenda_id` | - |
| foreign key to [`meetings.action_item`](#meetingsaction_item) (`id`) | `open_action_id` | - |
| index | `open_action_id`, `meeting_agenda_id` | The meeting agenda rows of one open action: the same link, read from the other side |

### `meetings.meeting_custom_field_value`

One value of one custom field of one meeting. A list has one row per value.

- **Entities:** [E-F4-01](../../../02-functional/f04-meetings/data/e-f04-01-meeting.md)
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
| `meeting_id` | `uuid` | no | - |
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
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `custom_field_id`, `place` | One custom field value of one meeting, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `meeting_id` | A list of meeting rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `meeting_id` | A list of meeting rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `meeting_id` | A list of meeting rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `meeting_id` | A list of meeting rows filtered or sorted on a custom field, by linked record |

### `meetings.meeting_linked_record`

One record the meeting is about.

- **Entities:** [E-F4-01](../../../02-functional/f04-meetings/data/e-f04-01-meeting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The meeting linked record rows of one meeting, in order |

### `meetings.meeting_participant`

One person at a meeting: a colleague or somebody from outside.

- **Entities:** [E-F4-01](../../../02-functional/f04-meetings/data/e-f04-01-meeting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee); proposed |
| `contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact); proposed |
| `name` | `text` | no | check `num_nonnulls(employee_id, contact_id) <= 1`; as shown in the meeting; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The meeting participant rows of one meeting, in order |

### `meetings.meeting_summary`

The meeting summary the flow charts name with the words "Summaries", "Summary", "summary" (FL-F4-03, FL-F4-04, FL-F4-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-17](../../../02-functional/f04-meetings/data/e-f04-17-meeting-summary.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** full text, meaning, the participants, once published, checked, employee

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
| `meeting_id` | `uuid` | no | - |
| `summary_template_id` | `uuid` | no | - |
| `note_template_id` | `uuid` | yes | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; BR-F4-05 |
| `typed_notes` | `text` | yes | 1 to 10,000 characters; personal data |
| `shared_with_the_manager` | `boolean` | no | default `false`; HR meetings only, BR-F4-18 |
| `state` | `text` | no | one of `draft`, `published`, `not-checked`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; published meeting summary, exported as a document, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| foreign key to [`meetings.summary_template`](#meetingssummary_template) (`id`) | `summary_template_id` | - |
| foreign key to [`meetings.note_template`](#meetingsnote_template) (`id`) | `note_template_id` | - |
| index | `meeting_id`, `id` | The meeting summary rows of one meeting, the newest first, and the deletion of that record |
| index | `summary_template_id`, `id` | The meeting summary rows of one summary template, the newest first, and the deletion of that record |
| index, where `note_template_id is not null` | `note_template_id`, `id` | The meeting summary rows of one note template, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The meeting summary list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The meeting summary rows filtered by state, the newest first |

### `meetings.meeting_summary_correction_request`

The correction requests of one meeting summary, in order.

- **Entities:** [E-F4-17](../../../02-functional/f04-meetings/data/e-f04-17-meeting-summary.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_summary_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `comment` | `text` | yes | 1 to 10,000 characters; personal data |
| `answer` | `text` | yes | 1 to 10,000 characters; filled once after the document is frozen, then never changed; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.meeting_summary`](#meetingsmeeting_summary) (`id`), deleted with it | `meeting_summary_id` | - |
| unique | `meeting_summary_id`, `position` | The meeting summary correction request rows of one meeting summary, in order |

### `meetings.meeting_summary_note_field`

One field of the note template, filled in.

- **Entities:** [E-F4-17](../../../02-functional/f04-meetings/data/e-f04-17-meeting-summary.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_summary_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `value` | `text` | yes | 1 to 5,000 characters |
| `said_at_second` | `integer` | yes | 0 or more |
| `confirmed` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.meeting_summary`](#meetingsmeeting_summary) (`id`), deleted with it | `meeting_summary_id` | - |
| unique | `meeting_summary_id`, `position` | The meeting summary note field rows of one meeting summary, in order |

### `meetings.meeting_summary_section`

The sections of one meeting summary, in order.

- **Entities:** [E-F4-17](../../../02-functional/f04-meetings/data/e-f04-17-meeting-summary.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_summary_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `heading` | `text` | yes | 1 to 200 characters; personal data |
| `text` | `text` | yes | 1 to 10,000 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.meeting_summary`](#meetingsmeeting_summary) (`id`), deleted with it | `meeting_summary_id` | - |
| unique | `meeting_summary_id`, `position` | The meeting summary section rows of one meeting summary, in order |

### `meetings.note_template`

The named fields the notes of one kind of meeting must hold, and where confirmed values go (D523).

- **Entities:** [E-F4-29](../../../02-functional/f04-meetings/data/e-f04-29-note-template.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** meeting kind, team

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique per team |
| `template_version` | `integer` | no | default `1` |
| `state` | `text` | no | one of `draft`, `active`, `retired`; default `draft` |
| `meetings_using_it` | `integer` | yes | default `0` |
| `department_id` | `uuid` | yes | the id of [`hr.department`](hr.md#hrdepartment); empty when every team uses it |
| `summary_template_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.summary_template`](#meetingssummary_template) (`id`) | `summary_template_id` | - |
| unique | `name` | One note template by its name, and no second one with it |
| index | `summary_template_id` | The note template rows of one summary template, and the deletion of that record |

### `meetings.note_template_field`

The fields of one note template, in order.

- **Entities:** [E-F4-29](../../../02-functional/f04-meetings/data/e-f04-29-note-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `note_template_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | yes | 1 to 200 characters |
| `type` | `text` | yes | 1 to 200 characters |
| `hint` | `text` | yes | 1 to 200 characters |
| `record_field` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.note_template`](#meetingsnote_template) (`id`), deleted with it | `note_template_id` | - |
| unique | `note_template_id`, `position` | The note template field rows of one note template, in order |

### `meetings.prep_brief`

The meeting prep brief the flow charts name with the words "Prep brief" (FL-F4-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-24](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the organiser, internal participants

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `title` | `text` | no | 1 to 200 characters |
| `meeting_id` | `uuid` | no | - |
| `agenda_id` | `uuid` | yes | - |
| `drafted_at` | `timestamptz` | no | an hour before the meeting, or on demand |
| `state` | `text` | no | one of `active`; default `active` |
| `open_points` | `text[]` | no | 0 to 200 values; default `{}` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| foreign key to [`meetings.meeting_agenda`](#meetingsmeeting_agenda) (`id`) | `agenda_id` | - |
| index | `meeting_id`, `id` | The prep brief rows of one meeting, the newest first, and the deletion of that record |
| index, where `agenda_id is not null` | `agenda_id`, `id` | The prep brief rows of one agenda, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The prep brief list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The prep brief rows filtered by state, the newest first |

### `meetings.prep_brief_last_exchange`

One earlier meeting or email, in short.

- **Entities:** [E-F4-24](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prep_brief_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `meeting`, `email` |
| `meeting_id` | `uuid` | yes | - |
| `happened_on` | `date` | no | - |
| `summary` | `text` | no | 1 to 2,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.prep_brief`](#meetingsprep_brief) (`id`), deleted with it | `prep_brief_id` | - |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| unique | `prep_brief_id`, `position` | The prep brief last exchange rows of one prep brief, in order |
| index, where `meeting_id is not null` | `meeting_id`, `id` | The prep brief last exchange rows of one meeting, the newest first, and the deletion of that record |

### `meetings.prep_brief_linked_record`

One record the brief is about.

- **Entities:** [E-F4-24](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prep_brief_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.prep_brief`](#meetingsprep_brief) (`id`), deleted with it | `prep_brief_id` | - |
| unique | `prep_brief_id`, `position` | The prep brief linked record rows of one prep brief, in order |

### `meetings.prep_brief_open_action`

The open actions of one prep brief, one row each.

- **Entities:** [E-F4-24](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prep_brief_id` | `uuid` | no | - |
| `open_action_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `prep_brief_id`, `open_action_id` | The open action rows of one prep brief, each once |
| foreign key to [`meetings.prep_brief`](#meetingsprep_brief) (`id`), deleted with it | `prep_brief_id` | - |
| foreign key to [`meetings.action_item`](#meetingsaction_item) (`id`) | `open_action_id` | - |
| index | `open_action_id`, `prep_brief_id` | The prep brief rows of one open action: the same link, read from the other side |

### `meetings.prep_brief_participant`

The participants of one prep brief, in order.

- **Entities:** [E-F4-24](../../../02-functional/f04-meetings/data/e-f04-24-meeting-prep-brief.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `prep_brief_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `person` | `text` | yes | 1 to 200 characters; personal data |
| `role` | `text` | yes | 1 to 200 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.prep_brief`](#meetingsprep_brief) (`id`), deleted with it | `prep_brief_id` | - |
| unique | `prep_brief_id`, `position` | The prep brief participant rows of one prep brief, in order |

### `meetings.recording_notice`

The recording notice the flow charts name with the words "Spoken message", "message", "notice" (FL-F4-01, FL-F4-02, FL-F4-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-18](../../../02-functional/f04-meetings/data/e-f04-18-recording-notice.md)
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
| `name` | `text` | no | 1 to 200 characters |
| `channel` | `text` | no | one of `bot-chat`, `spoken-message`, `call-chat`, `in-person-confirmation`; BR-F4-01, BR-F4-19 |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'` |
| `words` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The recording notice of one name: never two |

### `meetings.recording_setting`

The meeting recording setting the flow charts name with the words "Recording retention" (FL-F4-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F4-25](../../../02-functional/f04-meetings/data/e-f04-25-meeting-recording-setting.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** what it applies to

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
| `applies_to_company` | `text` | no | 1 to 200 characters; proposed |
| `applies_to_team` | `text` | no | 1 to 200 characters; proposed |
| `applies_to_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `retention` | `integer` | no | default `7`; BR-F4-03 |
| `recording_mode` | `text` | no | one of `audio-and-video`, `audio-only`, `transcript-only` |
| `bot_joins_calendar_meetings` | `boolean` | no | default `true`; BR-F4-06 |
| `bot_display_name` | `text` | no | 1 to 200 characters; fixed, not editable: the bot joins as "SimpleERP recorder", BR-F4-01 |
| `custom_vocabulary` | `text[]` | no | 200 values at most; default `{}`; per team |
| `desktop_capture` | `boolean` | no | default `true`; BR-F4-19 |
| `video_messages` | `boolean` | no | default `false` |
| `candidate_scoring` | `boolean` | no | default `false`; after the deployer duties are accepted, BR-F4-21 |
| `locked` | `boolean` | no | default `false`; by an administrator |
| `state` | `text` | no | one of `active`; default `active` |
| `call_recording_purposes` | `text[]` | no | any of `training`, `proof-of-an-order`, `quality`; default `{}` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The recording setting of one name: never two |

### `meetings.scheduled_digest`

A recurring request run by the AI assistant (UC-F4-15).

- **Entities:** [E-F4-09](../../../02-functional/f04-meetings/data/e-f04-09-scheduled-digest.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** meeting

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `request` | `text` | no | 1 to 200 characters |
| `schedule` | `text` | no | 1 to 200 characters |
| `channel` | `text` | no | one of `email`, `in-app`; default `in-app` |
| `status` | `text` | no | one of `active`, `paused`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `owner_id`, `id` | The scheduled digest rows of one owner, the newest first |

### `meetings.scorecard`

A sales call's scores (D234).

- **Entities:** [E-F4-06](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `total` | `smallint` | no | 0 to 100 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id`, `position` | The scorecard rows of one meeting, in order |

### `meetings.scorecard_change`

One change of a score; the original is kept.

- **Entities:** [E-F4-06](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scorecard_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `old_score` | `smallint` | no | personal data |
| `new_score` | `smallint` | no | personal data |
| `changed_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `changed_at` | `timestamptz` | no | personal data |
| `score_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.scorecard`](#meetingsscorecard) (`id`), deleted with it | `scorecard_id` | - |
| foreign key to [`meetings.scorecard_score`](#meetingsscorecard_score) (`id`) | `score_id` | - |
| unique | `scorecard_id`, `position` | The scorecard change rows of one scorecard, in order |
| index | `score_id`, `id` | The scorecard change rows of one score, the newest first, and the deletion of that record |

### `meetings.scorecard_criteria`

The criteria of one scorecard, in order.

- **Entities:** [E-F4-06](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scorecard_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `definition` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.scorecard`](#meetingsscorecard) (`id`), deleted with it | `scorecard_id` | - |
| unique | `scorecard_id`, `position` | The scorecard criteria rows of one scorecard, in order |

### `meetings.scorecard_score`

One score of the call, with its quote.

- **Entities:** [E-F4-06](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scorecard_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `score` | `smallint` | no | 0 to 5; personal data |
| `quote` | `text` | yes | 1 to 1,000 characters; personal data |
| `at_time` | `time` | yes | personal data |
| `criterion_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.scorecard`](#meetingsscorecard) (`id`), deleted with it | `scorecard_id` | - |
| foreign key to [`meetings.scorecard_criteria`](#meetingsscorecard_criteria) (`id`) | `criterion_id` | - |
| unique | `scorecard_id`, `position` | The scorecard score rows of one scorecard, in order |
| index | `criterion_id`, `id` | The scorecard score rows of one criterion, the newest first, and the deletion of that record |

### `meetings.scorecard_speaker_talk_time`

The talk time of one speaker.

- **Entities:** [E-F4-06](../../../02-functional/f04-meetings/data/e-f04-06-scorecard.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scorecard_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `speaker` | `text` | no | 1 to 200 characters; personal data |
| `talk_time_percent` | `numeric(19,6)` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.scorecard`](#meetingsscorecard) (`id`), deleted with it | `scorecard_id` | - |
| unique | `scorecard_id`, `position` | The scorecard speaker talk time rows of one scorecard, in order |

### `meetings.speaker_request`

An outside speaker's objection or erasure request and its handling.

- **Entities:** [E-F4-14](../../../02-functional/f04-meetings/data/e-f04-14-speaker-request.md)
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
| `person` | `text` | no | 1 to 200 characters; personal data |
| `kind` | `text` | no | one of `objection`, `erasure` |
| `due_on` | `date` | no | received + 1 month |
| `outcome` | `text` | yes | one of `removed`, `restricted`, `refused` |
| `state` | `text` | no | one of `received`, `done`, `refused`; default `received` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `person`, `id` | The speaker request rows filtered by person, the newest first |
| index | `state`, `id` | The speaker request rows filtered by state, the newest first |

### `meetings.speaker_request_meeting`

The meetings of one speaker request, one row each.

- **Entities:** [E-F4-14](../../../02-functional/f04-meetings/data/e-f04-14-speaker-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `speaker_request_id` | `uuid` | no | - |
| `meeting_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `speaker_request_id`, `meeting_id` | The meeting rows of one speaker request, each once |
| foreign key to [`meetings.speaker_request`](#meetingsspeaker_request) (`id`), deleted with it | `speaker_request_id` | - |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`) | `meeting_id` | - |
| index | `meeting_id`, `speaker_request_id` | The speaker request rows of one meeting: the same link, read from the other side |

### `meetings.summary_template`

The sections of a summary for a meeting kind (D224).

- **Entities:** [E-F4-03](../../../02-functional/f04-meetings/data/e-f04-03-summary-template.md)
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
| `kind` | `text` | no | 1 to 200 characters; unique |
| `origin` | `text` | no | one of `shipped`, `configured`, `pack`; default `configured` |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `kind` | One summary template by its kind, and no second one with it |
| unique | `kind`, `origin` | The summary template of one kind and origin: never two |

### `meetings.summary_template_section`

One section of the summary template.

- **Entities:** [E-F4-03](../../../02-functional/f04-meetings/data/e-f04-03-summary-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `summary_template_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `heading` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.summary_template`](#meetingssummary_template) (`id`), deleted with it | `summary_template_id` | - |
| unique | `summary_template_id`, `position` | The summary template section rows of one summary template, in order |

### `meetings.transcript`

What was said in a meeting, by whom and when.

- **Entities:** [E-F4-02](../../../02-functional/f04-meetings/data/e-f04-02-transcript.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Check:** `num_nonnulls(audio_s3_url, audio_file_size_bytes, audio_file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** Full text, meaning

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `source` | `text` | no | one of `bot`, `platform`, `app`, `phone` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; meeting transcript, with its audio recording until it is checked, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `audio_s3_url` | `text` | yes | check `audio_s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(audio_s3_url) <= 2048`; meeting transcript, with its audio recording until it is checked, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `audio_file_size_bytes` | `bigint` | yes | 0 or more |
| `audio_file_sha256` | `text` | yes | check `audio_file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `state` | `text` | no | one of `live`, `complete`, `checked`; default `live` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.meeting`](#meetingsmeeting) (`id`), deleted with it | `meeting_id` | - |
| unique | `meeting_id` | The transcript of one meeting, once |

### `meetings.transcript_gap`

One part that was not recorded.

- **Entities:** [E-F4-02](../../../02-functional/f04-meetings/data/e-f04-02-transcript.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `transcript_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `starts_at_second` | `integer` | no | 0 or more |
| `ends_at_second` | `integer` | no | check `ends_at_second > starts_at_second` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.transcript`](#meetingstranscript) (`id`), deleted with it | `transcript_id` | - |
| unique | `transcript_id`, `position` | The transcript gap rows of one transcript, in order |

### `meetings.transcript_segment`

One passage of one speaker.

- **Entities:** [E-F4-02](../../../02-functional/f04-meetings/data/e-f04-02-transcript.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `transcript_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `starts_at_second` | `integer` | no | 0 or more |
| `speaker` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 10,000 characters |
| `language` | `text` | no | 1 to 10 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.transcript`](#meetingstranscript) (`id`), deleted with it | `transcript_id` | - |
| unique | `transcript_id`, `position` | The transcript segment rows of one transcript, in order |

### `meetings.video_message`

A short video recorded by a user to share, with its transcript, summary, link and views (D523).

- **Entities:** [E-F4-27](../../../02-functional/f04-meetings/data/e-f04-27-video-message.md)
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
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `source` | `text` | no | one of `screen`, `camera`, `both`; default `both` |
| `recording_id` | `uuid` | no | personal data |
| `transcript` | `text` | yes | 1 to 200 characters; personal data |
| `summary` | `text` | yes | 1 to 600 characters; up to 600 characters |
| `linked_record_type` | `text` | yes | 1 to 64 characters |
| `linked_record_id` | `uuid` | yes | check `(linked_record_type is null) = (linked_record_id is null)` |
| `link_ends_on` | `date` | yes | at most the retention end |
| `password_key` | `text` | yes | 1 to 256 characters; the name of the entry in the vault, never the secret |
| `delete_on` | `date` | no | the meeting retention |
| `state` | `text` | no | one of `recording`, `uploaded`, `shared`, `expired`, `deleted`; default `recording` |
| `open_with_link` | `boolean` | no | default `false` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; recorded video message (screen and camera, up to 10 minutes), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.recording_setting`](#meetingsrecording_setting) (`id`) | `recording_id` | - |
| index | `recording_id`, `delete_on`, `id` | The video message rows of one recording, by date, and the deletion of that record |
| index | `author_id`, `delete_on`, `id` | The video message rows of one author, by date |
| index | `state`, `delete_on`, `id` | The video message rows filtered by state, by date |
| index, where `linked_record_id is not null` | `linked_record_type`, `linked_record_id`, `delete_on`, `id` | The video message rows of one linked record, by date |
| index | `delete_on`, `id` | The video message list by date, page by page |

### `meetings.video_message_share`

One person who may watch the message.

- **Entities:** [E-F4-27](../../../02-functional/f04-meetings/data/e-f04-27-video-message.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `video_message_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `email` | `text` | no | 1 to 320 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.video_message`](#meetingsvideo_message) (`id`), deleted with it | `video_message_id` | - |
| unique | `video_message_id`, `position` | The video message share rows of one video message, in order |

### `meetings.video_message_view`

The views of one video message, in order.

- **Entities:** [E-F4-27](../../../02-functional/f04-meetings/data/e-f04-27-video-message.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `video_message_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `viewer` | `text` | yes | 1 to 200 characters; personal data |
| `dated_on` | `date` | yes | personal data |
| `duration_minutes` | `integer` | yes | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.video_message`](#meetingsvideo_message) (`id`), deleted with it | `video_message_id` | - |
| unique | `video_message_id`, `position` | The video message view rows of one video message, in order |

### `meetings.webinar`

A live online talk with its registrations, attendance, questions, replay and leads (D523).

- **Entities:** [E-F4-28](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** registrations by email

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
| `starts_at` | `timestamptz` | no | in the future when scheduled |
| `maximum_attendees` | `integer` | yes | 1 to 500; default `100` |
| `replay` | `text` | yes | one of `offered`, `ready`, `link`; default `offered`; ends with the retention |
| `follow_up_email` | `text` | yes | 1 to 200 characters; approved by the host |
| `state` | `text` | no | one of `draft`, `scheduled`, `live`, `ended`, `replay-published`, `cancelled`; default `draft` |
| `leads_created` | `integer` | yes | default `0`; only consenting attendees |
| `host_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `client_video_meeting_id` | `uuid` | yes | - |
| `lead_id` | `uuid` | yes | the id of [`sales.lead`](sales.md#saleslead) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; webinar replay, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`meetings.client_video_meeting`](#meetingsclient_video_meeting) (`id`) | `client_video_meeting_id` | - |
| index, where `client_video_meeting_id is not null` | `client_video_meeting_id`, `starts_at`, `id` | The webinar rows of one client video meeting, by date, and the deletion of that record |
| index | `state`, `starts_at`, `id` | The webinar rows filtered by state, by date |
| index | `host_id`, `starts_at`, `id` | The webinar rows of one host, by date |
| index | `starts_at`, `id` | The webinar list by date, page by page |

### `meetings.webinar_attendance`

How long one person was present.

- **Entities:** [E-F4-28](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `webinar_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `person` | `text` | no | 1 to 200 characters |
| `present_minutes` | `integer` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.webinar`](#meetingswebinar) (`id`), deleted with it | `webinar_id` | - |
| unique | `webinar_id`, `position` | The webinar attendance rows of one webinar, in order |

### `meetings.webinar_question`

The questions of one webinar, in order.

- **Entities:** [E-F4-28](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `webinar_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | yes | 1 to 10,000 characters; personal data |
| `asker` | `text` | yes | 1 to 200 characters; personal data |
| `answer` | `text` | yes | 1 to 10,000 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.webinar`](#meetingswebinar) (`id`), deleted with it | `webinar_id` | - |
| unique | `webinar_id`, `position` | The webinar question rows of one webinar, in order |

### `meetings.webinar_registration`

One person registered, with their two separate agreements.

- **Entities:** [E-F4-28](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `webinar_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `email` | `text` | no | 1 to 320 characters |
| `agreed_to_recording` | `boolean` | no | default `false` |
| `agreed_to_contact` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.webinar`](#meetingswebinar) (`id`), deleted with it | `webinar_id` | - |
| unique | `webinar_id`, `position` | The webinar registration rows of one webinar, in order |

### `meetings.webinar_speaker`

One speaker, a user or a guest.

- **Entities:** [E-F4-28](../../../02-functional/f04-meetings/data/e-f04-28-webinar.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(user_id, guest_name) = 1`, a speaker is a user or a guest

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `webinar_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `guest_name` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`meetings.webinar`](#meetingswebinar) (`id`), deleted with it | `webinar_id` | - |
| unique | `webinar_id`, `position` | The webinar speaker rows of one webinar, in order |

---

⬅️ [Marketing](marketing.md) · ⬆️ [Up](README.md) · ➡️ [Notifications](notifications.md)
