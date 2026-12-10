🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🤖 AI

# 🤖 AI: the tables of `ai`

**Status:** ✅ specified

The 46 tables of the schema `ai`, with their columns, keys and indexes. The entities they hold are on
[AI](../services/ai.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `ai.addin_connection`

The link between a user's spreadsheet application and SimpleERP: who, which application, what scope and when it was last used (D522).

- **Entities:** [E-F3-25](../../../02-functional/f03-assistant/data/e-f03-25-add-in-connection.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** last used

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
| `application` | `text` | no | 1 to 200 characters |
| `scope` | `text` | no | one of `read`, `read-and-ask`; default `read-and-ask`; never write |
| `personal_token_id` | `uuid` | no | the id of [`identity.api_token`](identity.md#identityapi_token) |
| `connected_at` | `timestamptz` | no | default `now()` |
| `expires_at_on` | `date` | no | within 90 days |
| `last_used_at` | `timestamptz` | yes | - |
| `refreshes_today` | `integer` | yes | default `0` |
| `state` | `text` | no | one of `connected`, `expired`, `revoked`; default `connected` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `user_id`, `id` | The addin connection rows of one user, the newest first |
| index | `state`, `id` | The addin connection rows filtered by state, the newest first |

### `ai.agent`

An AI agent and its settings.

- **Entities:** [E-F3-15](../../../02-functional/f03-assistant/data/e-f03-15-agent.md)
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
| `role` | `text` | no | 1 to 200 characters |
| `instructions` | `text` | no | 1 to 10,000 characters; checked by the audit agent |
| `tools` | `text[]` | no | 1 to 200 values |
| `sources` | `text[]` | no | 1 to 200 values |
| `run` | `text` | no | one of `always-on`, `scheduled`, `on-demand`; default `on-demand` |
| `threshold_percent` | `numeric(19,6)` | no | BR-F3-35 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `limit_amount` | `numeric(19,4)` | no | 0 or more; the most one action may commit |
| `state` | `text` | no | one of `paid`, `paused`; default `paid` |
| `agent_template_id` | `uuid` | yes | the id of [`ai.agent_template`](#aiagent_template) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The agent list in the order of the name, accents and case as people expect |

### `ai.ai_feature_setting`

Where one AI feature runs (D5, D82).

- **Entities:** [E-F1-09](../../../02-functional/f01-administration/data/e-f01-09-ai-feature-setting.md)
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
| `feature` | `text` | no | one of `assistant`, `meetings-speech-to-text`, `meetings-summaries`, `legal-assistant`, `social-media-drafts`, `workflow-ai-steps`, `assistant-voice`, `photo-reading`, `default` |
| `secret_key` | `text` | yes | 1 to 256 characters; the name of the entry in the vault, never the secret. stored encrypted, never shown again |
| `time_limit_seconds` | `integer` | no | 5 to 120; default `20` |
| `provider` | `text` | no | 1 to 200 characters; default `local`; local, or the name of an outside provider |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `feature` | The ai feature setting of one feature: never two |

### `ai.ai_field`

A field filled by the AI.

- **Entities:** [E-F3-16](../../../02-functional/f03-assistant/data/e-f03-16-ai-field.md)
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
| `prompt` | `text` | no | 1 to 200 characters |
| `refresh` | `text` | no | one of `on-change`, `daily`, `on-demand`; default `on-demand` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `ai.answer_feedback`

A user's rating of one answer (D186).

- **Entities:** [E-F3-14](../../../02-functional/f03-assistant/data/e-f03-14-answer-feedback.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Filtered without an index:** the dashboard

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `answer_id` | `uuid` | no | - |
| `rating` | `text` | no | one of `up`, `down` |
| `reason` | `text` | yes | one of `wrong`, `incomplete`, `out-of-date`, `too-slow`; for down only |
| `comment` | `text` | yes | 1 to 10,000 characters; 500 characters; may hold personal data |
| `knowledge_item_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.assistant_answer`](#aiassistant_answer) (`id`) | `answer_id` | - |
| foreign key to [`ai.knowledge_item`](#aiknowledge_item) (`id`) | `knowledge_item_id` | - |
| index | `answer_id`, `id` | The answer feedback rows of one answer, the newest first, and the deletion of that record |
| index, where `knowledge_item_id is not null` | `knowledge_item_id`, `id` | The answer feedback rows of one knowledge item, the newest first, and the deletion of that record |
| index | `reason`, `id` | The answer feedback rows filtered by reason, the newest first |

### `ai.assistant_answer`

One answer of the AI assistant, with what it used (D149 to D152).

- **Entities:** [E-F3-02](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Within its conversation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `conversation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `question` | `text` | no | 1 to 10,000 characters; may hold personal data |
| `text` | `text` | no | 1 to 10,000 characters; may hold personal data |
| `kind` | `text` | no | one of `answer`, `clarifying-question`, `not-found`, `error`; default `answer` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation`](#aiconversation) (`id`), deleted with it | `conversation_id` | - |
| unique | `conversation_id`, `position` | The assistant answer rows of one conversation, in order |

### `ai.assistant_answer_query`

One query that the answer read.

- **Entities:** [E-F3-02](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assistant_answer_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters; proposed |
| `period_starts_on` | `date` | yes | proposed |
| `period_ends_on` | `date` | yes | proposed |
| `fields` | `text[]` | no | 1 to 200 values; proposed |
| `row_count` | `integer` | no | 0 or more; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.assistant_answer`](#aiassistant_answer) (`id`), deleted with it | `assistant_answer_id` | - |
| unique | `assistant_answer_id`, `position` | The assistant answer query rows of one assistant answer, in order |

### `ai.assistant_answer_query_filter`

One filter of the query.

- **Entities:** [E-F3-02](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assistant_answer_query_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.assistant_answer_query`](#aiassistant_answer_query) (`id`), deleted with it | `assistant_answer_query_id` | - |
| unique | `assistant_answer_query_id`, `position` | The assistant answer query filter rows of one assistant answer query, in order |

### `ai.assistant_answer_source`

One record or document the answer cites.

- **Entities:** [E-F3-02](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `assistant_answer_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_id` | `uuid` | no | - |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.assistant_answer`](#aiassistant_answer) (`id`), deleted with it | `assistant_answer_id` | - |
| unique | `assistant_answer_id`, `position` | The assistant answer source rows of one assistant answer, in order |

### `ai.assistant_request`

The AI assistant request the flow charts name with the words "Request" (FL-F3-03, FL-F3-04, FL-F3-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F3-22](../../../02-functional/f03-assistant/data/e-f03-22-ai-assistant-request.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `outside_call_added_at`: as its parent, so that a month leaves with it

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `text` | `text` | no | 1 to 10,000 characters; may hold personal data |
| `kind` | `text` | no | one of `create`, `change`, `delete`, `irreversible`, `outward-act`, `summary`, `draft`, `outside-tool` |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `conversation_id` | `uuid` | no | - |
| `context_type` | `text` | yes | 1 to 64 characters |
| `context_id` | `uuid` | yes | check `(context_type is null) = (context_id is null)` |
| `asked_at` | `timestamptz` | no | default `now()` |
| `result` | `text` | yes | one of `change-batch`, `answer`, `draft`, `outside-call`, `refused-with-its-reason` |
| `state` | `text` | no | one of `active`; default `active` |
| `assistant_answer_id` | `uuid` | yes | - |
| `change_batch_id` | `uuid` | yes | - |
| `outside_call_id` | `uuid` | yes | - |
| `outside_call_added_at` | `timestamptz` | no | the added_at of its parent, part of its key |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `outside_call_added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation`](#aiconversation) (`id`) | `conversation_id` | - |
| foreign key to [`ai.assistant_answer`](#aiassistant_answer) (`id`) | `assistant_answer_id` | - |
| foreign key to [`ai.change_batch`](#aichange_batch) (`id`) | `change_batch_id` | - |
| foreign key to [`ai.outside_call`](#aioutside_call) (`id`, `added_at`) | `outside_call_id`, `outside_call_added_at` | - |
| index | `conversation_id`, `id` | The assistant request rows of one conversation, the newest first, and the deletion of that record |
| index, where `assistant_answer_id is not null` | `assistant_answer_id`, `id` | The assistant request rows of one assistant answer, the newest first, and the deletion of that record |
| index, where `change_batch_id is not null` | `change_batch_id`, `id` | The assistant request rows of one change batch, the newest first, and the deletion of that record |
| index, where `outside_call_id is not null` | `outside_call_id`, `outside_call_added_at`, `id` | The assistant request rows of one outside call, the newest first, and the deletion of that record |
| index | `text`, `id` | The assistant request rows filtered by text, the newest first |
| index | `user_id`, `id` | The assistant request rows of one user, the newest first |
| index | `kind`, `id` | The assistant request rows filtered by kind, the newest first |
| index | `state`, `id` | The assistant request rows filtered by state, the newest first |

### `ai.briefing`

The daily briefing of one user for one day: its sections, its items, its delivery and what the reader did with it (D522).

- **Entities:** [E-F3-26](../../../02-functional/f03-assistant/data/e-f03-26-briefing.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `planned`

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
| `dated_on` | `date` | no | default `current_date`; one per user and day |
| `delivery_time` | `time` | no | app, email or chat |
| `delivery_channel` | `text` | no | 1 to 200 characters; app, email or chat; proposed |
| `generated_at` | `timestamptz` | yes | - |
| `delivered_at` | `timestamptz` | yes | - |
| `read_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `planned`, `generated`, `delivered`, `read`, `failed`, `skipped`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `user_id`, `dated_on`, `id` | The briefing rows of one user, by date |
| index | `state`, `dated_on`, `id` | The briefing rows filtered by state, by date |
| index | `dated_on`, `id` | The briefing list by date, page by page |

### `ai.briefing_item`

One item of the briefing, with the reader's mark.

- **Entities:** [E-F3-26](../../../02-functional/f03-assistant/data/e-f03-26-briefing.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `briefing_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | no | 1 to 2,000 characters |
| `source` | `text` | no | 1 to 200 characters |
| `record_type` | `text` | yes | 1 to 200 characters |
| `record_id` | `uuid` | yes | - |
| `mark` | `text` | yes | one of `done`, `snoozed`, `not-useful` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.briefing`](#aibriefing) (`id`), deleted with it | `briefing_id` | - |
| unique | `briefing_id`, `position` | The briefing item rows of one briefing, in order |

### `ai.briefing_missing_section`

One section that could not be built.

- **Entities:** [E-F3-26](../../../02-functional/f03-assistant/data/e-f03-26-briefing.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `briefing_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `section` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.briefing`](#aibriefing) (`id`), deleted with it | `briefing_id` | - |
| unique | `briefing_id`, `position` | The briefing missing section rows of one briefing, in order |

### `ai.briefing_section`

One section of the briefing.

- **Entities:** [E-F3-26](../../../02-functional/f03-assistant/data/e-f03-26-briefing.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `briefing_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `section` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.briefing`](#aibriefing) (`id`), deleted with it | `briefing_id` | - |
| unique | `briefing_id`, `position` | The briefing section rows of one briefing, in order |

### `ai.change_batch`

A set of changes the AI assistant made after one confirmation (D157 to D160).

- **Entities:** [E-F3-04](../../../02-functional/f03-assistant/data/e-f03-04-assistant-change-batch.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `proposed`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `conversation_id` | `uuid` | no | - |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `proposed`, `cancelled`, `done`, `partly-done`, `undone`; default `proposed` |
| `confirmed_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation`](#aiconversation) (`id`) | `conversation_id` | - |
| index | `conversation_id`, `id` | The change batch rows of one conversation, the newest first, and the deletion of that record |
| index | `user_id`, `id` | The change batch rows of one user, the newest first |

### `ai.change_batch_change`

One field of one record, before and after.

- **Entities:** [E-F3-04](../../../02-functional/f03-assistant/data/e-f03-04-assistant-change-batch.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `change_batch_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `record_id` | `uuid` | no | - |
| `field` | `text` | no | 1 to 200 characters |
| `value_before` | `text` | yes | 1 to 10,000 characters |
| `value_after` | `text` | yes | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.change_batch`](#aichange_batch) (`id`), deleted with it | `change_batch_id` | - |
| unique | `change_batch_id`, `position` | The change batch change rows of one change batch, in order |

### `ai.configuration_request`

What a user asked the ERP to do that it cannot do yet (D168).

- **Entities:** [E-F3-06](../../../02-functional/f03-assistant/data/e-f03-06-configuration-request.md)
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
| `text` | `text` | no | 1 to 10,000 characters |
| `requester_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `open`, `planned`, `done`, `declined`; default `open` |
| `answer` | `text` | yes | 1 to 10,000 characters |
| `screen` | `text` | yes | 1 to 255 characters; the screen the request is about |
| `record_type_id` | `uuid` | yes | the id of [`config.record_type`](config.md#configrecord_type) |
| `configuration_version_id` | `uuid` | yes | the id of [`config.configuration_version`](config.md#configconfiguration_version) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `status`, `id` | The configuration request rows filtered by status, the newest first |
| index, where `record_type_id is not null` | `record_type_id`, `id` | The configuration request rows of one record type, the newest first |
| index | `text`, `id` | The configuration request rows filtered by text, the newest first |

### `ai.configuration_request_voter`

The voters of one configuration request, one row each.

- **Entities:** [E-F3-06](../../../02-functional/f03-assistant/data/e-f03-06-configuration-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `configuration_request_id` | `uuid` | no | - |
| `voter_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `configuration_request_id`, `voter_id` | The voter rows of one configuration request, each once |
| foreign key to [`ai.configuration_request`](#aiconfiguration_request) (`id`), deleted with it | `configuration_request_id` | - |
| index | `voter_id`, `configuration_request_id` | The configuration request rows of one voter: the same link, read from the other side |

### `ai.conversation`

A series of questions and answers between a user and the AI assistant (D141, D177 to D180).

- **Entities:** [E-F3-01](../../../02-functional/f03-assistant/data/e-f03-01-conversation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Full text, tag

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
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `copied_from_id` | `uuid` | yes | - |
| `folder_id` | `uuid` | yes | - |
| `tags` | `text[]` | yes | 0 to 200 values |
| `pinned` | `boolean` | no | default `false` |
| `started_at` | `timestamptz` | no | default `now()` |
| `last_message_at` | `timestamptz` | no | default `now()` |
| `provider` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `private`, `shared`, `deleted`; default `private` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation`](#aiconversation) (`id`) | `copied_from_id` | - |
| foreign key to [`ai.conversation_folder`](#aiconversation_folder) (`id`) | `folder_id` | - |
| index, where `copied_from_id is not null` | `copied_from_id`, `id` | The conversation rows of one copied from, the newest first, and the deletion of that record |
| index, where `folder_id is not null` | `folder_id`, `id` | The conversation rows of one folder, the newest first, and the deletion of that record |
| index | `owner_id`, `id` | The conversation rows of one owner, the newest first |

### `ai.conversation_folder`

A user's own folder of conversations (D180).

- **Entities:** [E-F3-12](../../../02-functional/f03-assistant/data/e-f03-12-conversation-folder.md)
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
| `name` | `text` | no | 1 to 200 characters; unique for its owner |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `parent_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation_folder`](#aiconversation_folder) (`id`) | `parent_id` | - |
| unique | `owner_id`, `name` | One conversation folder by its name in one owner, and no second one with it |
| index, where `parent_id is not null` | `parent_id`, `id` | The conversation folder rows of one parent, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The conversation folder list in the order of the name, accents and case as people expect |

### `ai.conversation_shared_department`

One team that may read the conversation.

- **Entities:** [E-F3-01](../../../02-functional/f03-assistant/data/e-f03-01-conversation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `conversation_id` | `uuid` | no | - |
| `department_id` | `uuid` | no | the id of [`hr.department`](hr.md#hrdepartment) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `conversation_id`, `department_id` | The department rows of one conversation, each once |
| foreign key to [`ai.conversation`](#aiconversation) (`id`), deleted with it | `conversation_id` | - |
| index | `department_id`, `conversation_id` | The conversation rows of one department: the same link, read from the other side |

### `ai.conversation_shared_with`

The shared with of one conversation, one row each.

- **Entities:** [E-F3-01](../../../02-functional/f03-assistant/data/e-f03-01-conversation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `conversation_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `conversation_id`, `shared_with_id` | The shared with rows of one conversation, each once |
| foreign key to [`ai.conversation`](#aiconversation) (`id`), deleted with it | `conversation_id` | - |
| index | `shared_with_id`, `conversation_id` | The conversation rows of one shared with: the same link, read from the other side |

### `ai.evaluation_question`

A test question with its expected facts, sources and role.

- **Entities:** [E-F3-17](../../../02-functional/f03-assistant/data/e-f03-17-evaluation-question.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(expected = 'facts') = (cardinality(expected_facts) > 0)`, facts are named, a refusal has none
- **Filtered without an index:** topic

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `question` | `text` | no | 1 to 10,000 characters |
| `expected` | `text` | no | one of `facts`, `refusal` |
| `ask_as_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |
| `status` | `text` | no | one of `active`, `stale`, `archived`; default `active` |
| `expected_facts` | `text[]` | no | 0 to 200 values; default `{}`; the facts the answer must hold |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `status`, `id` | The evaluation question rows filtered by status, the newest first |

### `ai.evaluation_run`

One run of the evaluation set, with its scores and what triggered it.

- **Entities:** [E-F3-18](../../../02-functional/f03-assistant/data/e-f03-18-evaluation-run.md)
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
| `trigger` | `text` | no | one of `model-change`, `prompt-change`, `schedule`, `manual` |
| `score_percent` | `numeric(19,6)` | no | - |
| `decision` | `text` | no | one of `live`, `blocked`, `overridden` |
| `state` | `text` | no | one of `running`, `passed`, `blocked`, `incomplete`, `overridden`; default `running` |
| `ai_feature_setting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.ai_feature_setting`](#aiai_feature_setting) (`id`) | `ai_feature_setting_id` | - |
| index, where `ai_feature_setting_id is not null` | `ai_feature_setting_id`, `id` | The evaluation run rows of one ai feature setting, the newest first, and the deletion of that record |
| index | `trigger`, `id` | The evaluation run rows filtered by trigger, the newest first |

### `ai.evaluation_run_result`

The result of one evaluation question in the run.

- **Entities:** [E-F3-18](../../../02-functional/f03-assistant/data/e-f03-18-evaluation-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `evaluation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `evaluation_question_id` | `uuid` | no | - |
| `passed` | `boolean` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.evaluation_run`](#aievaluation_run) (`id`), deleted with it | `evaluation_run_id` | - |
| foreign key to [`ai.evaluation_question`](#aievaluation_question) (`id`) | `evaluation_question_id` | - |
| unique | `evaluation_run_id`, `position` | The evaluation run result rows of one evaluation run, in order |
| index | `evaluation_question_id`, `id` | The evaluation run result rows of one evaluation question, the newest first, and the deletion of that record |

### `ai.injection_alert`

Instructions aimed at an AI found in content the AI assistant read.

- **Entities:** [E-F3-19](../../../02-functional/f03-assistant/data/e-f03-19-injection-alert.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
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
| `text_found` | `text` | no | 1 to 10,000 characters |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `new`, `harmless`, `confirmed`; default `new` |
| `source_kind` | `text` | no | one of `document`, `email`, `page`, `tool` |
| `source_name` | `text` | no | 1 to 2,048 characters |
| `assistant_answer_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the document or content in which instructions aimed at an AI were found, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.assistant_answer`](#aiassistant_answer) (`id`) | `assistant_answer_id` | - |
| index, where `assistant_answer_id is not null` | `assistant_answer_id`, `id` | The injection alert rows of one assistant answer, the newest first, and the deletion of that record |
| index | `source_name`, `id` | The injection alert rows filtered by source name, the newest first |
| index | `status`, `id` | The injection alert rows filtered by status, the newest first |

### `ai.knowledge_folder`

A group of knowledge items with a default audience, editors and, maybe, a synced origin.

- **Entities:** [E-F3-10](../../../02-functional/f03-assistant/data/e-f03-10-knowledge-folder.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(synced_origin is null) = (synced_address is null)`, an origin comes with its address

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique in its parent |
| `parent_id` | `uuid` | yes | - |
| `audience` | `text` | no | one of `everyone`, `roles`, `sites`, `teams`; default `everyone` |
| `synced_origin` | `text` | yes | one of `shared-drive-folder`, `website-section`; reachable |
| `review_period_months` | `integer` | no | default `12`; 3, 6, 12, 24, never |
| `synced_address` | `text` | yes | 1 to 2,048 characters; the address of the folder or of the section |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.knowledge_folder`](#aiknowledge_folder) (`id`) | `parent_id` | - |
| unique | `parent_id`, `name` | One knowledge folder by its name in one parent, and no second one with it |
| index | `name collate "und-x-icu"`, `id` | The knowledge folder list in the order of the name, accents and case as people expect |

### `ai.knowledge_folder_editor`

The editors of one knowledge folder, one row each.

- **Entities:** [E-F3-10](../../../02-functional/f03-assistant/data/e-f03-10-knowledge-folder.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `knowledge_folder_id` | `uuid` | no | - |
| `editor_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `knowledge_folder_id`, `editor_id` | The editor rows of one knowledge folder, each once |
| foreign key to [`ai.knowledge_folder`](#aiknowledge_folder) (`id`), deleted with it | `knowledge_folder_id` | - |
| index | `editor_id`, `knowledge_folder_id` | The knowledge folder rows of one editor: the same link, read from the other side |

### `ai.knowledge_item`

One piece of company knowledge the AI assistant can use (D173 to D175).

- **Entities:** [E-F3-09](../../../02-functional/f03-assistant/data/e-f03-09-knowledge-item.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(content_text, s3_url) = 1`, an item is a text or a file
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** Full text, meaning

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
| `origin` | `text` | no | one of `upload`, `page`, `synced`; default `upload` |
| `content_text` | `text` | yes | 1 to 20,000 characters |
| `folder_id` | `uuid` | no | - |
| `audience` | `text` | no | one of `everyone`, `roles`, `sites`, `teams` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `review_on` | `date` | yes | - |
| `status` | `text` | no | one of `draft`, `published`, `to-review`, `removed`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; company knowledge item (uploaded file such as expense-policy.pdf, or rich text), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.knowledge_folder`](#aiknowledge_folder) (`id`) | `folder_id` | - |
| index | `folder_id`, `id` | The knowledge item rows of one folder, the newest first, and the deletion of that record |
| index | `audience`, `id` | The knowledge item rows filtered by audience, the newest first |

### `ai.knowledge_proposal`

A user's proposed item or fix, waiting for an editor (D176).

- **Entities:** [E-F3-11](../../../02-functional/f03-assistant/data/e-f03-11-knowledge-proposal.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** folder

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `new-item`, `fix`; default `fix` |
| `item_id` | `uuid` | yes | - |
| `text` | `text` | yes | 1 to 20,000 characters |
| `proposer_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `open`, `approved`, `declined`; default `open` |
| `reason` | `text` | yes | 1 to 10,000 characters |
| `knowledge_folder_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; proposed item or fix, text or file, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.knowledge_item`](#aiknowledge_item) (`id`) | `item_id` | - |
| foreign key to [`ai.knowledge_folder`](#aiknowledge_folder) (`id`) | `knowledge_folder_id` | - |
| index, where `item_id is not null` | `item_id`, `id` | The knowledge proposal rows of one item, the newest first, and the deletion of that record |
| index, where `knowledge_folder_id is not null` | `knowledge_folder_id`, `id` | The knowledge proposal rows of one knowledge folder, the newest first, and the deletion of that record |
| index | `status`, `id` | The knowledge proposal rows filtered by status, the newest first |

### `ai.memory_item`

A preference the user asked the AI assistant to keep.

- **Entities:** [E-F3-20](../../../02-functional/f03-assistant/data/e-f03-20-memory-item.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Only by its user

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
| `text` | `text` | no | 1 to 10,000 characters; no other person's personal data; personal data |
| `kept_at_on` | `date` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `ai.outside_call`

One call of the AI assistant to an outside tool, for the log and the caps (D169, D172).

- **Entities:** [E-F3-08](../../../02-functional/f03-assistant/data/e-f03-08-outside-call.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: Kept 13 months
- **Check:** `num_nonnulls(outside_connection_id, personal_connection_id) = 1`, one of them, and only one
- **Filtered without an index:** connection, the caps

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `operation` | `text` | no | 1 to 200 characters |
| `categories_sent` | `text` | no | one of `none`, `business`, `personal`; allowed by the connection |
| `status` | `text` | no | one of `done`, `refused`, `failed`, `capped` |
| `happened_at` | `timestamptz` | no | default `now()` |
| `personal_connection_id` | `uuid` | yes | - |
| `outside_connection_id` | `uuid` | yes | the id of [`gateway.outside_connection`](gateway.md#gatewayoutside_connection) |
| `conversation_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.personal_connection`](#aipersonal_connection) (`id`) | `personal_connection_id` | - |
| foreign key to [`ai.conversation`](#aiconversation) (`id`) | `conversation_id` | - |
| index, where `personal_connection_id is not null` | `personal_connection_id`, `happened_at`, `id` | The outside call rows of one personal connection, by date, and the deletion of that record |
| index, where `conversation_id is not null` | `conversation_id`, `happened_at`, `id` | The outside call rows of one conversation, by date, and the deletion of that record |
| index | `user_id`, `happened_at`, `id` | The outside call rows of one user, by date |
| index | `happened_at`, `id` | The outside call list by date, page by page |

### `ai.personal_connection`

A user's own account at an allowed service, used by the AI assistant for them only (D171).

- **Entities:** [E-F3-07](../../../02-functional/f03-assistant/data/e-f03-07-personal-connection.md)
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
| `service` | `text` | no | 1 to 200 characters |
| `account` | `text` | no | 1 to 200 characters; personal data |
| `tokens_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. stored encrypted, never shown; personal data |
| `status` | `text` | no | one of `connected`, `expired`; default `connected` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `user_id`, `id` | The personal connection rows of one user, the newest first |

### `ai.queued_question`

A question asked offline on a phone, waiting for the network (D182).

- **Entities:** [E-F3-13](../../../02-functional/f03-assistant/data/e-f03-13-queued-question.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(project_task_id, work_request_id) <= 1`, one context at most
- **Check:** `num_nonnulls(question_text, s3_url) >= 1`, a text, a photo, or both
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** the phone

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `asked_at` | `timestamptz` | no | default `now()` |
| `status` | `text` | no | one of `queued`, `sent`, `answered`, `failed`; default `queued` |
| `question_text` | `text` | yes | 1 to 4,000 characters; empty for a photo alone |
| `project_task_id` | `uuid` | yes | the id of [`projects.project_task`](projects.md#projectsproject_task) |
| `work_request_id` | `uuid` | yes | the id of [`support.work_request`](support.md#supportwork_request); the visit |
| `conversation_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the photo of the question, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.conversation`](#aiconversation) (`id`) | `conversation_id` | - |
| index, where `conversation_id is not null` | `conversation_id`, `asked_at`, `id` | The queued question rows of one conversation, by date, and the deletion of that record |
| index | `asked_at`, `id` | The queued question list by date, page by page |

### `ai.suggested_question`

A ready-made question shown in the panel for a record type (D154).

- **Entities:** [E-F3-03](../../../02-functional/f03-assistant/data/e-f03-03-suggested-question.md)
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
| `where` | `text` | no | one of `record`, `list`, `both`; default `record` |
| `origin` | `text` | no | one of `shipped`, `configured`, `pack`; default `configured` |
| `active` | `boolean` | no | default `true` |
| `state` | `text` | no | one of `draft`, `published`, `shipped`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `ai.suggested_question_role`

The roles of one suggested question, one row each.

- **Entities:** [E-F3-03](../../../02-functional/f03-assistant/data/e-f03-03-suggested-question.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `suggested_question_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `suggested_question_id`, `role_id` | The role rows of one suggested question, each once |
| foreign key to [`ai.suggested_question`](#aisuggested_question) (`id`), deleted with it | `suggested_question_id` | - |
| index | `role_id`, `suggested_question_id` | The suggested question rows of one role: the same link, read from the other side |

### `ai.suggested_question_translation`

The texts of one suggested question in one language.

- **Entities:** [E-F3-03](../../../02-functional/f03-assistant/data/e-f03-03-suggested-question.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `suggested_question_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `text` | `text` | no | 1 to 60 characters; at most 60 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.suggested_question`](#aisuggested_question) (`id`), deleted with it | `suggested_question_id` | - |
| unique | `suggested_question_id`, `language` | One translation of one suggested question, and no second one with the same language |

### `ai.to_do`

A personal to-do or memo of one user, private unless shared (D522).

- **Entities:** [E-F3-27](../../../02-functional/f03-assistant/data/e-f03-27-to-do.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(done_by_id is null) = (done_at is null)`, the person and the moment come together
- **Filtered without an index:** full-text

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
| `title` | `text` | no | 1 to 200 characters; up to 200 characters; personal data |
| `note` | `text` | yes | 1 to 5,000 characters; up to 5,000 characters; personal data |
| `due_on` | `date` | yes | - |
| `reminder_at` | `timestamptz` | yes | - |
| `linked_record_type` | `text` | yes | 1 to 64 characters; one the owner may see |
| `linked_record_id` | `uuid` | yes | check `(linked_record_type is null) = (linked_record_id is null)`; one the owner may see |
| `source` | `text` | no | one of `typed`, `voice`, `ai-assistant`, `meeting`, `email`; default `typed` |
| `state` | `text` | no | one of `open`, `done`, `dropped`; default `open` |
| `done_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `done_at` | `timestamptz` | yes | - |
| `action_item_id` | `uuid` | yes | the id of [`meetings.action_item`](meetings.md#meetingsaction_item) |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_to_do, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `owner_id`, `due_on`, `id` | The to do rows of one owner, by date |
| index | `state`, `due_on`, `id` | The to do rows filtered by state, by date |
| index, where `linked_record_id is not null` | `linked_record_type`, `linked_record_id`, `due_on`, `id` | The to do rows of one linked record, by date |
| index | `due_on`, `id` | The to do list by date, page by page |
| index, gin | `search` | Search of the to do rows by the words of title |

### `ai.to_do_shared_with`

The shared with of one to do, one row each.

- **Entities:** [E-F3-27](../../../02-functional/f03-assistant/data/e-f03-27-to-do.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `to_do_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `to_do_id`, `shared_with_id` | The shared with rows of one to do, each once |
| foreign key to [`ai.to_do`](#aito_do) (`id`), deleted with it | `to_do_id` | - |
| index | `shared_with_id`, `to_do_id` | The to do rows of one shared with: the same link, read from the other side |

### `ai.unanswered_topic`

Questions the AI assistant could not answer, grouped by topic, without who asked.

- **Entities:** [E-F3-21](../../../02-functional/f03-assistant/data/e-f03-21-unanswered-topic.md)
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
| `topic` | `text` | no | 1 to 200 characters |
| `count` | `integer` | no | - |
| `samples` | `text[]` | yes | 0 to 200 values |
| `status` | `text` | no | one of `open`, `proposal`, `answered`; default `open` |
| `knowledge_proposal_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`ai.knowledge_proposal`](#aiknowledge_proposal) (`id`) | `knowledge_proposal_id` | - |
| index, where `knowledge_proposal_id is not null` | `knowledge_proposal_id`, `id` | The unanswered topic rows of one knowledge proposal, the newest first, and the deletion of that record |
| index | `count`, `id` | The unanswered topic rows filtered by count, the newest first |
| index | `status`, `id` | The unanswered topic rows filtered by status, the newest first |

### `ai.writing_style`

How the AI assistant writes for the company (D162); one per company.

- **Entities:** [E-F3-05](../../../02-functional/f03-assistant/data/e-f03-05-company-writing-style.md)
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
| `tone` | `text` | no | one of `warm`, `professional`, `very-formal`; default `professional` |
| `address` | `text` | no | one of `formal`, `informal`; default `formal` |
| `words_to_use` | `text[]` | yes | 0 to 200 values |
| `words_to_avoid` | `text[]` | yes | 0 to 200 values |
| `ai_mention` | `boolean` | no | default `false`; always on for F5 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One writing style for the whole company |

### `ai.writing_style_sample`

One sample text of the company's writing, a text or a file.

- **Entities:** [E-F3-05](../../../02-functional/f03-assistant/data/e-f03-05-company-writing-style.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `writing_style_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | yes | 1 to 20,000 characters |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; sample texts the company gives to teach its style (up to 10 files or text), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.writing_style`](#aiwriting_style) (`id`), deleted with it | `writing_style_id` | - |
| unique | `writing_style_id`, `position` | The writing style sample rows of one writing style, in order |

### `ai.agent_template`

A ready-made agent a company can switch on: what it reads, what it suggests, what it may do alone later and its default thresholds (D522).

- **Entities:** [E-F3-24](../../../02-functional/f03-assistant/data/e-f03-24-agent-template.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters; unique |
| `purpose` | `text` | no | 1 to 300 characters; up to 300 characters |
| `capability` | `text` | no | 1 to 200 characters |
| `data_read` | `text[]` | no | 200 values at most; default `{}` |
| `actions_suggested` | `text[]` | no | 1 to 200 values |
| `actions_alone_later` | `text[]` | yes | 0 to 200 values |
| `default_mode` | `text` | no | one of `suggestion`; default `suggestion` |
| `languages` | `text[]` | no | 1 to 200 values |
| `template_version` | `integer` | no | default `1` |
| `state` | `text` | no | one of `draft`, `published`, `withdrawn`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One agent template by its name, and no second one with it |

### `ai.agent_template_threshold`

One default threshold of the agent.

- **Entities:** [E-F3-24](../../../02-functional/f03-assistant/data/e-f03-24-agent-template.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `agent_template_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `value` | `numeric(19,6)` | no | - |
| `unit` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`ai.agent_template`](#aiagent_template) (`id`), deleted with it | `agent_template_id` | - |
| unique | `agent_template_id`, `position` | The agent template threshold rows of one agent template, in order |

### `ai.ai_model`

A model that may be called.

- **Entities:** [E-T07-01](../../t07-ai-providers-and-models/data/e-t07-01-model.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters |
| `source` | `text` | no | 1 to 200 characters |
| `checksum` | `text` | no | 1 to 200 characters |
| `licence` | `text` | no | 1 to 200 characters |
| `runtime` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name`, `pack_version` | One ai model by its pack version, and no second one with it |

### `ai.prompt_template_version`

A versioned prompt.

- **Entities:** [E-T07-03](../../t07-ai-providers-and-models/data/e-t07-03-prompt-template-version.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `feature` | `text` | no | 1 to 200 characters |
| `version` | `integer` | no | - |
| `tests` | `text[]` | no | 1 to 200 values |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Administration](admin.md) · ⬆️ [Up](README.md) · ➡️ [Audit](audit.md)
