🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 💬 Support assistant

# 💬 Support assistant: the tables of `support_assistant`

**Status:** ✅ specified

The 29 tables of the schema `support_assistant`, with their columns, keys and indexes. The entities they hold are on
[Support assistant](../services/support-assistant.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `support_assistant.access_grant`

One access an engineer is allowed to a customer's screen or app, with its scope, its limit and its record (D539). It differs from the rights record (E-F20-11 Assistant policy), which sets the standing rights of the AI assistant, and from the act-as session of F1 (E-F1-26 Act-as session), which lets an IT provider's user act inside a client company: an access grant is looked at, never acted in.

- **Entities:** [E-F20-20](../../../02-functional/f20-hosted-support-assistant/data/e-f20-20-access-grant.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Filtered without an index:** start

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `request_id` | `uuid` | no | - |
| `engineer_id` | `uuid` | no | personal data |
| `kind` | `text` | no | one of `screen-share`, `read-only-view`; one of the two |
| `role_seen_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |
| `reason` | `text` | no | 1 to 300 characters; at most 300 characters |
| `limit_minutes` | `integer` | no | 5 to 240; default `30` |
| `granted_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `started_at` | `timestamptz` | yes | set at the start |
| `ended_at` | `timestamptz` | yes | start plus at most the limit |
| `end_reason` | `text` | yes | one of `limit-reached`, `revoked`, `never-used`; set at the end |
| `pages_seen` | `text[]` | no | 200 values at most; default `{}`; kept for a view |
| `state` | `text` | no | one of `requested`, `granted`, `refused`, `active`, `ended`; default `requested` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| foreign key to [`support_assistant.engineer_call`](#support_assistantengineer_call) (`company_id`, `id`) | `company_id`, `engineer_id` | - |
| index | `company_id`, `id` | One company's access grant rows, the newest first, page by page |
| index | `company_id`, `request_id`, `id` | The access grant rows of one request, the newest first, and the deletion of that record |
| index | `company_id`, `engineer_id`, `id` | The access grant rows of one engineer, the newest first, and the deletion of that record |
| index | `company_id`, `state`, `id` | The access grant rows filtered by state, the newest first |
| index | `company_id`, `kind`, `id` | The access grant rows filtered by kind, the newest first |

### `support_assistant.assistant_policy`

Rights and masking rules.

- **Entities:** [E-F20-11](../../../02-functional/f20-hosted-support-assistant/data/e-f20-11-assistant-policy.md)
- **Kind:** `setting`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `reads` | `text[]` | no | 200 values at most; default `{}`; BR-F20-03, BR-F20-07; proposed |
| `fix_kinds` | `text[]` | no | 200 values at most; default `{}`; BR-F20-03, BR-F20-07; proposed |
| `masking_rules` | `text[]` | no | 200 values at most; default `{}`; BR-F20-03, BR-F20-07; proposed |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One assistant policy for the whole company |

### `support_assistant.breach_record`

The documentation of a breach.

- **Entities:** [E-F20-09](../../../02-functional/f20-hosted-support-assistant/data/e-f20-09-breach-record.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `incident_id` | `uuid` | no | personal data |
| `nature` | `text` | no | 1 to 200 characters; personal data |
| `people` | `integer` | no | BR-F20-10; personal data; proposed |
| `records` | `integer` | no | BR-F20-10; personal data; proposed |
| `measures` | `text[]` | no | 200 values at most; default `{}`; BR-F20-10; personal data; proposed |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.service_incident`](#support_assistantservice_incident) (`id`) | `incident_id` | - |
| index | `incident_id`, `id` | The breach record rows of one incident, the newest first, and the deletion of that record |

### `support_assistant.breach_record_notification`

One party told of a breach, with the date.

- **Entities:** [E-F20-09](../../../02-functional/f20-hosted-support-assistant/data/e-f20-09-breach-record.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `breach_record_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `party` | `text` | no | 1 to 200 characters; personal data |
| `notified_on` | `date` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.breach_record`](#support_assistantbreach_record) (`id`), deleted with it | `breach_record_id` | - |
| unique | `breach_record_id`, `position` | The breach record notification rows of one breach record, in order |

### `support_assistant.cluster_reading`

A status, log or metric excerpt.

- **Entities:** [E-F20-05](../../../02-functional/f20-hosted-support-assistant/data/e-f20-05-cluster-reading.md)
- **Kind:** `entry`
- **Database:** support assistant
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `request_id` | `uuid` | no | - |
| `kind` | `text` | no | 1 to 200 characters; BR-F20-07; proposed |
| `excerpt` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| index | `company_id`, `id` | One company's cluster reading rows, the newest first, page by page |
| index | `company_id`, `request_id`, `id` | The cluster reading rows of one request, the newest first, and the deletion of that record |

### `support_assistant.conversation_export`

The support conversation export the flow charts name with the words "exports" (FL-F20-04). An export is one support conversation, with its actions and masked screenshots, downloaded by the administrator to keep records (BR-F20-12). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F20-18](../../../02-functional/f20-hosted-support-assistant/data/e-f20-18-support-conversation-export.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on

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
| `support_request_id` | `uuid` | no | - |
| `content` | `text` | no | one of `conversation`, `actions`, `screenshots`; the whole conversation, screenshots masked (BR-F20-06); personal data |
| `format` | `text` | no | one of `pdf`, `json` |
| `zipped` | `boolean` | no | default `false`; yes when the export is too large |
| `exported_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `exported_at` | `timestamptz` | no | default `now()`; set at the export |
| `state` | `text` | no | one of `active`; default `active`; Active |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the downloadable export of one support conversation (PDF and JSON, zipped when large), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_conversation_export, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `support_request_id` | - |
| index | `company_id`, `id` | One company's conversation export rows, the newest first, page by page |
| index | `company_id`, `support_request_id`, `exported_at`, `id` | The conversation export rows of one support request, by date, and the deletion of that record |
| index | `company_id`, `exported_by_id`, `exported_at`, `id` | The conversation export rows of one exported by, by date |
| index | `company_id`, `title collate "und-x-icu"`, `id` | The conversation export list in the order of the title, accents and case as people expect |
| index | `company_id`, `state`, `exported_at`, `id` | The conversation export rows filtered by state, by date |
| index | `company_id`, `exported_at`, `id` | The conversation export list by date, page by page |
| index, gin | `search` | Search of the conversation export rows by the words of title |

### `support_assistant.diagnosis`

What the AI assistant read and concluded.

- **Entities:** [E-F20-04](../../../02-functional/f20-hosted-support-assistant/data/e-f20-04-diagnosis.md)
- **Kind:** `entry`
- **Database:** support assistant
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `request_id` | `uuid` | no | - |
| `resources_read` | `text[]` | no | 1 to 200 values |
| `cause` | `text` | no | 1 to 10,000 characters; BR-F20-03 |
| `confidence` | `text` | no | one of `low`, `medium`, `high` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| index | `company_id`, `id` | One company's diagnosis rows, the newest first, page by page |
| index | `company_id`, `request_id`, `id` | The diagnosis rows of one request, the newest first, and the deletion of that record |

### `support_assistant.engineer_call`

One call between a company's administrator and a hosting engineer, with its slot, its language and its summary (D539). It differs from the support request (E-F20-01 Support request): the request is the problem, the call is one way of treating it.

- **Entities:** [E-F20-19](../../../02-functional/f20-hosted-support-assistant/data/e-f20-19-engineer-call.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Filtered without an index:** slot

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `request_id` | `uuid` | yes | - |
| `topic` | `text` | no | 1 to 200 characters; at most 200 characters |
| `urgency` | `text` | no | one of `urgent`, `normal`; default `normal`; one of the two |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; a supported language |
| `way` | `text` | no | one of `video`, `phone`; default `video`; one of the two |
| `requested_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `engineer_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `summary` | `text` | yes | 1 to 10,000 characters; required to become Held |
| `state` | `text` | no | one of `requested`, `confirmed`, `cancelled`, `held`, `missed`; default `requested` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `starts_at` | `timestamptz` | no | - |
| `duration_minutes` | `integer` | no | more than 0; default `30` |
| `hosted_offer_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| foreign key to [`support_assistant.hosted_offer`](#support_assistanthosted_offer) (`id`) | `hosted_offer_id` | - |
| unique | `company_id`, `id` | One company's engineer call rows, the newest first; and the foreign keys that name the company |
| index, where `request_id is not null` | `company_id`, `request_id`, `id` | The engineer call rows of one request, the newest first, and the deletion of that record |
| index, where `hosted_offer_id is not null` | `hosted_offer_id`, `id` | The engineer call rows of one hosted offer, the newest first, and the deletion of that record |
| index | `company_id`, `state`, `id` | The engineer call rows filtered by state, the newest first |
| index, where `engineer_id is not null` | `company_id`, `engineer_id`, `id` | The engineer call rows of one engineer, the newest first |
| index | `company_id`, `language`, `id` | The engineer call rows filtered by language, the newest first |

### `support_assistant.fix_proposal`

A proposed fix and its approval.

- **Entities:** [E-F20-06](../../../02-functional/f20-hosted-support-assistant/data/e-f20-06-fix-proposal.md)
- **Kind:** `record`
- **Database:** support assistant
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
| `request_id` | `uuid` | no | - |
| `action` | `text` | no | 1 to 10,000 characters; BR-F20-04, BR-F20-05 |
| `risk` | `text` | no | one of `low`, `medium`, `high` |
| `rollback` | `text` | no | 1 to 1,000 characters |
| `approved_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| index | `company_id`, `id` | One company's fix proposal rows, the newest first, page by page |
| index | `company_id`, `request_id`, `id` | The fix proposal rows of one request, the newest first, and the deletion of that record |

### `support_assistant.health_report`

The monthly health report of one company's hosted environment, with its figures, its advice and its sending (D539). It differs from the incident report (E-F20-15 Incident report), which tells one incident; the health report sums up a month.

- **Entities:** [E-F20-21](../../../02-functional/f20-hosted-support-assistant/data/e-f20-21-health-report.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `generated`, `held`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** availability percent (row-level security keeps PostgreSQL from using an index on a decimal number), credits due amount (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `month` | `date` | no | check `extract(day from month) = 1`; a past month |
| `availability_percent` | `numeric(19,6)` | no | 0 to 100 |
| `slowest_report_seconds` | `numeric(19,6)` | yes | 0 or more |
| `last_restore_test_on` | `date` | yes | not in the future |
| `storage_used_percent` | `numeric(19,6)` | no | 0 to 100 |
| `credits_due_amount` | `numeric(19,4)` | no | 0 or more; default `0` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `advice` | `text` | yes | 1 to 1,000 characters |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `incident_count` | `integer` | no | 0 or more; default `0` |
| `incident_minutes` | `integer` | no | 0 or more; default `0` |
| `request_count` | `integer` | no | 0 or more; default `0` |
| `requests_within_target` | `integer` | no | check `requests_within_target between 0 and request_count`; default `0` |
| `state` | `text` | no | one of `generated`, `held`, `sent`, `read`; default `generated` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the monthly health report sent to the administrators, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's health report rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `state`, `month`, `id` | The health report rows filtered by state, by date |
| index | `company_id`, `month`, `id` | The health report list by date, page by page |

### `support_assistant.health_report_recipient`

One administrator or owner the report was sent to.

- **Entities:** [E-F20-21](../../../02-functional/f20-hosted-support-assistant/data/e-f20-21-health-report.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `health_report_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | no | - |
| `role` | `text` | no | one of `administrator`, `owner` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.health_report`](#support_assistanthealth_report) (`company_id`, `id`), deleted with it | `company_id`, `health_report_id` | - |
| unique | `company_id`, `health_report_id`, `position` | The health report recipient rows of one health report, in order |

### `support_assistant.hosted_offer`

One row per version of the single hosted offer (D374), kept by the publisher: its price, the quotas it includes, its support times, its promises and the date it starts. There are no plans: a customer is on the version in force, and a new version applies only after its notice (BR-F20-24, D599, point 1). The file name keeps the old word "plan" so that links stay valid.

- **Entities:** [E-F20-12](../../../02-functional/f20-hosted-support-assistant/data/e-f20-12-support-plan.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `offer_version` | `integer` | no | default `1`; one more than the last version, never reused |
| `published_on` | `date` | no | default `current_date`; the day the publisher publishes it, never changed |
| `starts_on` | `date` | no | at least 30 days after `published on`, except version 1 (BR-F20-24) |
| `monthly_price` | `numeric(19,4)` | no | 0 or more; as in the published price list |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `announced`, `in-force`, `ended`; default `announced` |
| `included_ai_tokens` | `bigint` | no | 0 or more; a month |
| `included_connector_calls` | `bigint` | no | 0 or more; a month |
| `included_scraped_pages` | `bigint` | no | 0 or more; a month |
| `included_storage_gb` | `integer` | no | 0 or more |
| `extra_ai_token_price` | `numeric(19,4)` | no | - |
| `extra_connector_call_price` | `numeric(19,4)` | no | - |
| `extra_scraped_page_price` | `numeric(19,4)` | no | - |
| `extra_storage_gb_price` | `numeric(19,4)` | no | a month |
| `urgent_first_answer_hours` | `integer` | no | 1 or more; default `1` |
| `first_answer_working_days` | `integer` | no | 1 or more; default `1` |
| `included_engineer_calls` | `integer` | no | 0 or more; a month |
| `extra_engineer_call_price` | `numeric(19,4)` | no | - |
| `availability_percent` | `numeric(19,6)` | no | 0 to 100; default `99.5`; a month |
| `maintenance_weekday` | `text` | no | one of `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`; proposed |
| `maintenance_starts_at` | `time` | no | Paris time; proposed |
| `maintenance_ends_at` | `time` | no | Paris time; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `state`, `starts_on`, `id` | The hosted offer rows filtered by state, by date |
| index | `starts_on`, `id` | The hosted offer list by date, page by page |

### `support_assistant.hosted_offer_service_hour`

One period of a day when the engineers answer, Paris time.

- **Entities:** [E-F20-12](../../../02-functional/f20-hosted-support-assistant/data/e-f20-12-support-plan.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Check:** `closes_at > opens_at`, a period ends after it starts, and a night is two rows

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `hosted_offer_id` | `uuid` | no | - |
| `weekday` | `text` | no | one of `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`; proposed |
| `opens_at` | `time` | no | proposed |
| `closes_at` | `time` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.hosted_offer`](#support_assistanthosted_offer) (`id`), deleted with it | `hosted_offer_id` | - |
| unique | `hosted_offer_id`, `weekday`, `opens_at` | One service hour of one hosted offer, and no second one with the same weekday and opens at |

### `support_assistant.incident_report`

The written report sent to customers after an incident.

- **Entities:** [E-F20-15](../../../02-functional/f20-hosted-support-assistant/data/e-f20-15-incident-report.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `incident_id` | `uuid` | no | - |
| `timeline` | `text` | no | 1 to 200 characters |
| `cause` | `text` | no | 1 to 10,000 characters |
| `measures` | `text` | no | 1 to 10,000 characters |
| `approved_on` | `date` | no | within the delay |
| `sent_on` | `date` | no | within the delay |
| `state` | `text` | no | one of `draft`, `approved`, `sent`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the written report sent to customers after an incident, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.service_incident`](#support_assistantservice_incident) (`id`) | `incident_id` | - |
| index | `incident_id`, `sent_on`, `id` | The incident report rows of one incident, by date, and the deletion of that record |
| index | `sent_on`, `id` | The incident report list by date, page by page |

### `support_assistant.incident_report_customer`

One customer sent an incident report.

- **Entities:** [E-F20-15](../../../02-functional/f20-hosted-support-assistant/data/e-f20-15-incident-report.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `incident_report_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.incident_report`](#support_assistantincident_report) (`id`), deleted with it | `incident_report_id` | - |
| unique | `incident_report_id`, `position` | The incident report customer rows of one incident report, in order |

### `support_assistant.maintenance_notice`

An announcement of planned maintenance with its window and effect.

- **Entities:** [E-F20-13](../../../02-functional/f20-hosted-support-assistant/data/e-f20-13-maintenance-notice.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `title` | `text` | no | 1 to 200 characters |
| `effect` | `text` | no | 1 to 200 characters |
| `all_customers` | `boolean` | no | default `true` |
| `status` | `text` | no | one of `planned`, `running`, `done`, `overrun`; default `planned` |
| `starts_at` | `timestamptz` | no | - |
| `ends_at` | `timestamptz` | no | check `ends_at > starts_at` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `status`, `starts_at`, `id` | The maintenance notice rows filtered by status, by date |
| index | `starts_at`, `id` | The maintenance notice list by date, page by page |

### `support_assistant.maintenance_notice_customer`

One customer of a maintenance notice.

- **Entities:** [E-F20-13](../../../02-functional/f20-hosted-support-assistant/data/e-f20-13-maintenance-notice.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `maintenance_notice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.maintenance_notice`](#support_assistantmaintenance_notice) (`id`), deleted with it | `maintenance_notice_id` | - |
| unique | `maintenance_notice_id`, `position` | The maintenance notice customer rows of one maintenance notice, in order |

### `support_assistant.message`

A message of the conversation.

- **Entities:** [E-F20-02](../../../02-functional/f20-hosted-support-assistant/data/e-f20-02-message.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `support_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `text` | `text` | no | 1 to 10,000 characters; BR-F20-07; personal data |
| `sent_at` | `timestamptz` | no | BR-F20-07; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`), deleted with it | `company_id`, `support_request_id` | - |
| unique | `company_id`, `support_request_id`, `position` | The message rows of one support request, in order |

### `support_assistant.nis2_fact_sheet`

The facts a customer under NIS2 needs for its own notification.

- **Entities:** [E-F20-17](../../../02-functional/f20-hosted-support-assistant/data/e-f20-17-nis2-fact-sheet.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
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
| `incident_id` | `uuid` | no | - |
| `facts` | `text` | no | 1 to 200 characters; start, nature, services, data, measures |
| `sent_at` | `timestamptz` | no | within the delay |
| `state` | `text` | no | one of `draft`, `sent`, `updated`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the facts sheet sent to a customer under NIS2, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.service_incident`](#support_assistantservice_incident) (`id`) | `incident_id` | - |
| unique | `company_id`, `id` | One company's nis2 fact sheet rows, the newest first; and the foreign keys that name the company |
| index | `incident_id`, `id` | The nis2 fact sheet rows of one incident, the newest first, and the deletion of that record |

### `support_assistant.nis2_fact_sheet_update`

One update of a NIS2 fact sheet.

- **Entities:** [E-F20-17](../../../02-functional/f20-hosted-support-assistant/data/e-f20-17-nis2-fact-sheet.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `nis2_fact_sheet_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | no | 1 to 1,000 characters |
| `sent_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.nis2_fact_sheet`](#support_assistantnis2_fact_sheet) (`company_id`, `id`), deleted with it | `company_id`, `nis2_fact_sheet_id` | - |
| unique | `company_id`, `nis2_fact_sheet_id`, `position` | The nis2 fact sheet update rows of one nis2 fact sheet, in order |

### `support_assistant.rating`

A rating of a request.

- **Entities:** [E-F20-10](../../../02-functional/f20-hosted-support-assistant/data/e-f20-10-rating.md)
- **Kind:** `entry`
- **Database:** support assistant
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `request_id` | `uuid` | no | - |
| `score` | `integer` | no | proposed |
| `comment` | `text` | no | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`) | `company_id`, `request_id` | - |
| index | `company_id`, `id` | One company's rating rows, the newest first, page by page |
| index | `company_id`, `request_id`, `id` | The rating rows of one request, the newest first, and the deletion of that record |

### `support_assistant.release_note`

The plain-words notes of an upgrade, by capability and role.

- **Entities:** [E-F20-14](../../../02-functional/f20-hosted-support-assistant/data/e-f20-14-upgrade-release-note.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** capability

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `note_version` | `text` | no | 1 to 10,000 characters |
| `dated_on` | `date` | no | before the rollout |
| `languages` | `text[]` | no | any of `fr`, `en` |
| `state` | `text` | no | one of `draft`, `published`, `withdrawn`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the plain-words release notes of an upgrade, in French and English, in the bucket of the installation, never a company's. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `support_assistant.release_note_item`

One change of the version, for one role.

- **Entities:** [E-F20-14](../../../02-functional/f20-hosted-support-assistant/data/e-f20-14-upgrade-release-note.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `release_note_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `capability` | `text` | no | 1 to 16 characters |
| `role` | `text` | no | 1 to 200 characters |
| `text` | `text` | no | 1 to 2,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support_assistant.release_note`](#support_assistantrelease_note) (`id`), deleted with it | `release_note_id` | - |
| unique | `release_note_id`, `position` | The release note item rows of one release note, in order |

### `support_assistant.restore`

A data restore.

- **Entities:** [E-F20-08](../../../02-functional/f20-hosted-support-assistant/data/e-f20-08-restore.md)
- **Kind:** `record`
- **Database:** support assistant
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
| `backup_id` | `uuid` | no | the id of [`platform.restore_point`](platform.md#platformrestore_point) |
| `target` | `text` | no | one of `copy`, `live` |
| `approved_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's restore rows, the newest first, page by page |

### `support_assistant.screenshot`

A masked screenshot.

- **Entities:** [E-F20-03](../../../02-functional/f20-hosted-support-assistant/data/e-f20-03-screenshot.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `support_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `page` | `text` | no | 1 to 200 characters; personal data |
| `masked` | `boolean` | no | default `false`; BR-F20-06; personal data |
| `kept_to` | `date` | no | BR-F20-06; personal data |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; a masked screenshot of a support request, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.support_request`](#support_assistantsupport_request) (`company_id`, `id`), deleted with it | `company_id`, `support_request_id` | - |
| unique | `company_id`, `support_request_id`, `position` | The screenshot rows of one support request, in order |

### `support_assistant.service_credit`

A credit for a month whose targets were missed.

- **Entities:** [E-F20-16](../../../02-functional/f20-hosted-support-assistant/data/e-f20-16-service-credit.md)
- **Kind:** `document`
- **Database:** support assistant
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `computed`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `month` | `date` | no | check `extract(day from month) = 1` |
| `targets_missed` | `text[]` | no | any of `availability`, `urgent-answer-time`, `normal-answer-time` |
| `percent` | `integer` | no | capped at 50 % |
| `amount` | `numeric(19,4)` | no | capped at 50 % |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `credit_note_id` | `uuid` | yes | the id of [`billing.usage_invoice`](billing.md#billingusage_invoice) |
| `state` | `text` | no | one of `computed`, `issued`, `disputed`; default `computed` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's service credit rows, the newest first, page by page |
| index | `company_id`, `month`, `id` | The service credit list by date, page by page |

### `support_assistant.service_incident`

An incident affecting one or more customers.

- **Entities:** [E-F20-07](../../../02-functional/f20-hosted-support-assistant/data/e-f20-07-service-incident.md)
- **Kind:** `record`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `title` | `text` | no | 1 to 200 characters; BR-F20-08; proposed |
| `started_at` | `timestamptz` | no | - |
| `ended_at` | `timestamptz` | yes | - |
| `status` | `text` | no | one of `open`, `resolved`; default `open`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `started_at`, `id` | The service incident list by date, page by page |

### `support_assistant.service_incident_customer`

One company the incident touches.

- **Entities:** [E-F20-07](../../../02-functional/f20-hosted-support-assistant/data/e-f20-07-service-incident.md)
- **Kind:** `line`
- **Database:** support assistant
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `service_incident_id` | `uuid` | no | - |
| `customer_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `service_incident_id`, `customer_company_id` | The customer company rows of one service incident, each once |
| foreign key to [`support_assistant.service_incident`](#support_assistantservice_incident) (`id`), deleted with it | `service_incident_id` | - |
| index | `customer_company_id`, `service_incident_id` | The service incident rows of one customer company: the same link, read from the other side |

### `support_assistant.support_request`

A customer's problem.

- **Entities:** [E-F20-01](../../../02-functional/f20-hosted-support-assistant/data/e-f20-01-support-request.md)
- **Kind:** `record`
- **Database:** support assistant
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
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `title` | `text` | no | 1 to 200 characters; BR-F20-02; personal data; proposed |
| `status` | `text` | no | one of `open`, `waiting-for-you`, `fixed`; default `open`; personal data; proposed |
| `hosted_offer_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support_assistant.hosted_offer`](#support_assistanthosted_offer) (`id`) | `hosted_offer_id` | - |
| unique | `company_id`, `id` | One company's support request rows, the newest first; and the foreign keys that name the company |
| index | `hosted_offer_id`, `id` | The support request rows of one hosted offer, the newest first, and the deletion of that record |

---

⬅️ [Support](support.md) · ⬆️ [Up](README.md) · ➡️ [Websites](websites.md)
