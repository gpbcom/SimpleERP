🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🎧 Support

# 🎧 Support: the tables of `support`

**Status:** ✅ specified

The 28 tables of the schema `support`, with their columns, keys and indexes. The entities they hold are on
[Support](../services/support.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `support.chat_session`

A live chat between a visitor and the AI agent or a person, from its first message to its closing (D535).

- **Entities:** [E-F16-14](../../../02-functional/f16-customer-support-agents/data/e-f16-14-chat-session.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_id, visitor_code) >= 1`, a customer or a visitor code
- **Filtered without an index:** visitor

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `page` | `text` | yes | 1 to 200 characters; a page of the site; proposed |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; detected or chosen |
| `started_at` | `timestamptz` | no | default `now()` |
| `handled_by` | `text` | no | one of `ai-agent`, `user`; default `ai-agent` |
| `handed_over_at` | `timestamptz` | yes | after the start |
| `outcome` | `text` | yes | one of `answered`, `handed-over`, `request-created`, `missed`; one of the four |
| `rating` | `integer` | yes | 1 to 5 |
| `state` | `text` | no | one of `with-ai`, `waiting`, `with-agent`, `closed`, `missed`; default `with-ai` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `visitor_code` | `text` | yes | 1 to 64 characters; a visitor who is not signed in |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `customer_request_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`) | `customer_request_id` | - |
| index, where `customer_request_id is not null` | `customer_request_id`, `started_at`, `id` | The chat session rows of one customer request, by date, and the deletion of that record |
| index | `language`, `started_at`, `id` | The chat session rows filtered by language, by date |
| index | `state`, `started_at`, `id` | The chat session rows filtered by state, by date |
| index | `handled_by`, `started_at`, `id` | The chat session rows filtered by handled by, by date |
| index | `started_at`, `id` | The chat session list by date, page by page |

### `support.customer_request`

A request from a customer, on any channel.

- **Entities:** [E-F16-01](../../../02-functional/f16-customer-support-agents/data/e-f16-01-customer-request.md)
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
| `channel` | `text` | no | one of `email`, `portal`, `form`, `chat`, `social`, `phone` |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `intent_id` | `uuid` | yes | - |
| `handled_by` | `text` | no | one of `agent`, `person` |
| `state` | `text` | no | one of `new`, `in-progress`, `waiting`, `resolved`, `escalated`; default `new` |
| `judge_score_percent` | `numeric(19,6)` | yes | - |
| `service_level_policy_id` | `uuid` | yes | - |
| `queue_id` | `uuid` | yes | - |
| `outreach_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.intent`](#supportintent) (`id`) | `intent_id` | - |
| foreign key to [`support.service_level_policy`](#supportservice_level_policy) (`id`) | `service_level_policy_id` | - |
| foreign key to [`support.queue`](#supportqueue) (`id`) | `queue_id` | - |
| foreign key to [`support.outreach`](#supportoutreach) (`id`) | `outreach_id` | - |
| index, where `intent_id is not null` | `intent_id`, `id` | The customer request rows of one intent, the newest first, and the deletion of that record |
| index, where `service_level_policy_id is not null` | `service_level_policy_id`, `id` | The customer request rows of one service level policy, the newest first, and the deletion of that record |
| index, where `queue_id is not null` | `queue_id`, `id` | The customer request rows of one queue, the newest first, and the deletion of that record |
| index, where `outreach_id is not null` | `outreach_id`, `id` | The customer request rows of one outreach, the newest first, and the deletion of that record |
| index | `state`, `id` | The customer request rows filtered by state, the newest first |

### `support.forum_category`

A category of the community forum.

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
| `name` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `support.forum_post`

A post of the community forum: a question, an answer or a comment, with its state and votes (D535).

- **Entities:** [E-F16-13](../../../02-functional/f16-customer-support-agents/data/e-f16-13-forum-post.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(portal_account_id, author_user_id) = 1`, one of them, and only one
- **Filtered without an index:** author, votes

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `question`, `answer`, `comment`; one of the three |
| `category_id` | `uuid` | no | - |
| `title` | `text` | yes | 1 to 200 characters; required for a question |
| `body` | `text` | no | 1 to 5,000 characters; at most 5,000 characters; personal data |
| `parent_id` | `uuid` | yes | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; the post's language |
| `votes` | `integer` | no | 0 or more; default `0` |
| `flag_reason` | `text` | yes | 1 to 10,000 characters; set by the checks or a reader |
| `state` | `text` | no | one of `submitted`, `published`, `flagged`, `removed`, `hidden`; default `submitted` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `author_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); a member of the staff |
| `help_article_id` | `uuid` | yes | - |
| `portal_account_id` | `uuid` | yes | the id of [`identity.portal_account`](identity.md#identityportal_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.forum_category`](#supportforum_category) (`id`) | `category_id` | - |
| foreign key to [`support.forum_post`](#supportforum_post) (`id`) | `parent_id` | - |
| foreign key to [`support.help_article`](#supporthelp_article) (`id`) | `help_article_id` | - |
| index | `category_id`, `id` | The forum post rows of one category, the newest first, and the deletion of that record |
| index, where `parent_id is not null` | `parent_id`, `id` | The forum post rows of one parent, the newest first, and the deletion of that record |
| index, where `help_article_id is not null` | `help_article_id`, `id` | The forum post rows of one help article, the newest first, and the deletion of that record |
| index | `kind`, `id` | The forum post rows filtered by kind, the newest first |
| index | `state`, `id` | The forum post rows filtered by state, the newest first |
| index | `language`, `id` | The forum post rows filtered by language, the newest first |

### `support.fraud_signal`

A sign that a request or customer may be abusing refunds, attached to the request it stops.

- **Entities:** [E-F16-11](../../../02-functional/f16-customer-support-agents/data/e-f16-11-fraud-signal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** customer

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `refund-rate`, `new-high-value-account`, `contradicting-proof` |
| `evidence` | `text` | no | 1 to 200 characters; personal data |
| `decision` | `text` | yes | one of `genuine`, `abuse` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`), deleted with it | `customer_request_id` | - |
| unique | `customer_request_id`, `position` | The fraud signal rows of one customer request, in order |
| index | `kind`, `id` | The fraud signal rows filtered by kind, the newest first |
| index | `decision`, `id` | The fraud signal rows filtered by decision, the newest first |

### `support.help_article`

A public article of the help centre, in one or more languages.

- **Entities:** [E-F16-09](../../../02-functional/f16-customer-support-agents/data/e-f16-09-help-centre-article.md)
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
| `title` | `text` | no | 1 to 200 characters |
| `body` | `text` | no | 1 to 10,000 characters; no customer data (BR-F16-10) |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; supported languages |
| `status` | `text` | no | one of `draft`, `published`, `archived`; default `draft` |
| `updated_on` | `date` | no | - |
| `helpful` | `integer` | yes | default `0`; count of votes |
| `intent_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; public help article, in one or more languages, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.intent`](#supportintent) (`id`) | `intent_id` | - |
| index, where `intent_id is not null` | `intent_id`, `id` | The help article rows of one intent, the newest first, and the deletion of that record |
| index | `status`, `id` | The help article rows filtered by status, the newest first |

### `support.helpdesk_connection`

The built-in inbox or an outside helpdesk.

- **Entities:** [E-F16-04](../../../02-functional/f16-customer-support-agents/data/e-f16-04-helpdesk-connection.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** intent, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `built-in`, `zendesk`, `intercom`, `hubspot`, `freshdesk`, `notion`; default `built-in` |
| `credential_key` | `text` | yes | 1 to 256 characters; the name of the entry in the vault, never the secret. D240 |
| `state` | `text` | no | one of `connected`, `failing`; default `connected` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `kind` | The helpdesk connection of one kind: never two |

### `support.intent`

A kind of request with its procedure and mode.

- **Entities:** [E-F16-02](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** intent, date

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
| `procedure_version` | `integer` | no | - |
| `mode` | `text` | no | one of `human`, `shadow`, `automatic`; default `human`; BR-F16-01 |
| `driver` | `text` | no | one of `workflow`, `agent`; default `agent`; D238 |
| `accuracy_percent` | `numeric(19,6)` | yes | - |
| `accuracy_case_count` | `integer` | yes | - |
| `state` | `text` | no | one of `new`, `accepted`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One intent by its name, and no second one with it |

### `support.intent_allowed_action`

The allowed actions of one intent, one row each.

- **Entities:** [E-F16-02](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `intent_id` | `uuid` | no | - |
| `allowed_action_id` | `uuid` | no | the id of [`connectors.connector_action`](connectors.md#connectorsconnector_action) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `intent_id`, `allowed_action_id` | The allowed action rows of one intent, each once |
| foreign key to [`support.intent`](#supportintent) (`id`), deleted with it | `intent_id` | - |
| index | `allowed_action_id`, `intent_id` | The intent rows of one allowed action: the same link, read from the other side |

### `support.intent_candidate`

A group of past requests the discovery found alike, proposed as a new intent.

- **Entities:** [E-F16-10](../../../02-functional/f16-customer-support-agents/data/e-f16-10-intent-candidate.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** size

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `label` | `text` | no | 1 to 200 characters |
| `requests` | `numeric(19,6)` | no | - |
| `share_handled_by_people` | `numeric(19,6)` | no | - |
| `status` | `text` | no | one of `proposed`, `accepted`, `merged`, `dismissed`; default `proposed` |
| `intent_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.intent`](#supportintent) (`id`) | `intent_id` | - |
| index, where `intent_id is not null` | `intent_id`, `id` | The intent candidate rows of one intent, the newest first, and the deletion of that record |
| index | `status`, `id` | The intent candidate rows filtered by status, the newest first |

### `support.intent_candidate_example`

One example request of an intent candidate.

- **Entities:** [E-F16-10](../../../02-functional/f16-customer-support-agents/data/e-f16-10-intent-candidate.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `intent_candidate_id` | `uuid` | no | - |
| `customer_request_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `intent_candidate_id`, `customer_request_id` | The customer request rows of one intent candidate, each once |
| foreign key to [`support.intent_candidate`](#supportintent_candidate) (`id`), deleted with it | `intent_candidate_id` | - |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`) | `customer_request_id` | - |
| index | `customer_request_id`, `intent_candidate_id` | The intent candidate rows of one customer request: the same link, read from the other side |

### `support.intent_limit`

One limit that the agent never passes.

- **Entities:** [E-F16-02](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `intent_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `rule` | `text` | no | 1 to 500 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.intent`](#supportintent) (`id`), deleted with it | `intent_id` | - |
| unique | `intent_id`, `position` | The intent limit rows of one intent, in order |

### `support.intent_procedure_version`

One version of the procedure of an intent.

- **Entities:** [E-F16-02](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `intent_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `version` | `integer` | no | - |
| `procedure` | `text` | no | 1 to 20,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.intent`](#supportintent) (`id`), deleted with it | `intent_id` | - |
| unique | `intent_id`, `position` | The intent procedure version rows of one intent, in order |

### `support.macro`

A saved answer with placeholders an office worker inserts and adapts.

- **Entities:** [E-F16-07](../../../02-functional/f16-customer-support-agents/data/e-f16-07-macro.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** intent, language

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; unique |
| `text` | `text` | no | 1 to 10,000 characters; placeholders allowed |
| `languages` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `sends_text` | `boolean` | no | default `false`; a macro that sends a text needs a language and variables |
| `uses` | `integer` | no | 0 or more; default `0` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `active`, `archived`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `title` | One macro by its title, and no second one with it |

### `support.macro_intent`

The intents of one macro, one row each.

- **Entities:** [E-F16-07](../../../02-functional/f16-customer-support-agents/data/e-f16-07-macro.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `macro_id` | `uuid` | no | - |
| `intent_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `macro_id`, `intent_id` | The intent rows of one macro, each once |
| foreign key to [`support.macro`](#supportmacro) (`id`), deleted with it | `macro_id` | - |
| foreign key to [`support.intent`](#supportintent) (`id`) | `intent_id` | - |
| index | `intent_id`, `macro_id` | The macro rows of one intent: the same link, read from the other side |

### `support.macro_variable`

One placeholder of the text and where its value comes from.

- **Entities:** [E-F16-07](../../../02-functional/f16-customer-support-agents/data/e-f16-07-macro.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `macro_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `record_type` | `text` | no | 1 to 200 characters |
| `field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.macro`](#supportmacro) (`id`), deleted with it | `macro_id` | - |
| unique | `macro_id`, `position` | The macro variable rows of one macro, in order |

### `support.outreach`

A proactive message to the customers a known cause affects, with its audience, channel and results (D535).

- **Entities:** [E-F16-15](../../../02-functional/f16-customer-support-agents/data/e-f16-15-outreach.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `cause` | `text` | no | 1 to 10,000 characters; a known incident, delay or defect |
| `audience_size` | `integer` | no | 1 or more; computed, 1 or more |
| `channel` | `text` | no | one of `email`, `sms`, `in-app`; default `email` |
| `message` | `text` | no | 1 to 10,000 characters; variables from the customer's records |
| `send_at` | `timestamptz` | no | outside quiet hours |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `sent` | `integer` | yes | 0 or more; default `0`; Still moves after the document is frozen |
| `delivered` | `integer` | yes | 0 or more; Still moves after the document is frozen |
| `replies` | `integer` | yes | 0 or more; Still moves after the document is frozen |
| `state` | `text` | no | one of `draft`, `approved`, `sent`, `cancelled`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `audience_record_type` | `text` | no | 1 to 200 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `cause`, `send_at`, `id` | The outreach rows filtered by cause, by date |
| index | `state`, `send_at`, `id` | The outreach rows filtered by state, by date |
| index | `channel`, `send_at`, `id` | The outreach rows filtered by channel, by date |
| index | `send_at`, `id` | The outreach list by date, page by page |

### `support.outreach_audience_filter`

One filter of the audience: an outreach has at least one, never the whole list.

- **Entities:** [E-F16-15](../../../02-functional/f16-customer-support-agents/data/e-f16-15-outreach.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `outreach_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.outreach`](#supportoutreach) (`id`), deleted with it | `outreach_id` | - |
| unique | `outreach_id`, `position` | The outreach audience filter rows of one outreach, in order |

### `support.queue`

A list of requests for people, with the rule that assigns them.

- **Entities:** [E-F16-06](../../../02-functional/f16-customer-support-agents/data/e-f16-06-queue.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** member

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
| `filter` | `text` | no | 1 to 200 characters; intents, languages, priorities |
| `assignment` | `text` | no | one of `round-robin`, `least-busy`, `manual`; default `least-busy` |
| `state` | `text` | no | one of `open`, `paused`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One queue by its name, and no second one with it |

### `support.queue_member`

One member of a queue.

- **Entities:** [E-F16-06](../../../02-functional/f16-customer-support-agents/data/e-f16-06-queue.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `queue_id` | `uuid` | no | - |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `queue_id`, `user_id` | The user rows of one queue, each once |
| foreign key to [`support.queue`](#supportqueue) (`id`), deleted with it | `queue_id` | - |
| index | `user_id`, `queue_id` | The queue rows of one user: the same link, read from the other side |

### `support.resolution_review`

A person's check of a resolution.

- **Entities:** [E-F16-03](../../../02-functional/f16-customer-support-agents/data/e-f16-03-resolution-review.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** intent, state, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `reason` | `text` | no | one of `sample`, `low-score`, `escalation` |
| `outcome` | `text` | no | one of `approved`, `corrected` |
| `correction` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`), deleted with it | `customer_request_id` | - |
| unique | `customer_request_id`, `position` | The resolution review rows of one customer request, in order |

### `support.satisfaction_rating`

A customer's score and comment on a resolved request.

- **Entities:** [E-F16-08](../../../02-functional/f16-customer-support-agents/data/e-f16-08-satisfaction-rating.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** intent, period, handler

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `score` | `integer` | yes | 1 to 5; Empty until the customer answers |
| `comment` | `text` | yes | 1 to 10,000 characters; 500 characters; personal data |
| `handled_by` | `text` | no | one of `agent`, `person` |
| `asked_at` | `timestamptz` | yes | when the customer was asked; an answer is taken for 7 days |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`), deleted with it | `customer_request_id` | - |
| unique | `customer_request_id`, `position` | The satisfaction rating rows of one customer request, in order |
| index | `score`, `id` | The satisfaction rating rows filtered by score, the newest first |

### `support.service_level_policy`

The targets of a priority: first response and resolution, counted in business hours.

- **Entities:** [E-F16-05](../../../02-functional/f16-customer-support-agents/data/e-f16-05-service-level-policy.md)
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
| `name` | `text` | no | 1 to 200 characters; unique |
| `priority` | `text` | no | one of `low`, `normal`, `high`, `urgent`; default `normal` |
| `first_response_minutes` | `integer` | no | more than 0; above 0 |
| `resolution_minutes` | `integer` | no | above first response |
| `business_hours` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`, `changed`, `retired`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One service level policy by its name, and no second one with it |
| unique | `name`, `priority` | The service level policy of one name and priority: never two |

### `support.support_contract`

A prepaid support contract: a block of hours bought by a customer, with its balance and its validity (D535).

- **Entities:** [E-F16-16](../../../02-functional/f16-customer-support-agents/data/e-f16-16-support-contract.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** balance

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `hours_bought` | `numeric(19,6)` | no | more than 0; above 0 |
| `hours_used` | `numeric(19,6)` | no | default `0`; 0 to the hours bought plus consented extras |
| `rate_amount` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | hours times rate |
| `valid_until` | `date` | no | after the start |
| `consented_extra_hours` | `numeric(19,6)` | yes | 0 or more; default `0` |
| `invoice_id` | `uuid` | yes | the id of [`sales.invoice`](sales.md#salesinvoice) |
| `state` | `text` | no | one of `offered`, `active`, `used-up`, `expired`, `cancelled`; default `offered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `customer_id`, `valid_until`, `id` | The support contract rows of one customer, by date |
| index | `state`, `valid_until`, `id` | The support contract rows filtered by state, by date |
| index | `valid_until`, `id` | The support contract list by date, page by page |

### `support.work_request`

One piece of work a customer asked for, ready to be scheduled, whatever the channel it came from and whatever its kind: a service or an intervention, an order to fulfil and deliver, a project or an engagement, a booking or an appointment. The AI drafts it from the customer's words and a person confirms it when the AI is unsure. It is the single input of scheduling (decided by the owner on 2026-11-13, VD-30 and VD-31).

- **Entities:** [E-F16-12](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** needs, assigned person, window

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | no | 1 to 200 characters; unique in the company |
| `channel` | `text` | no | one of `portal`, `email`, `phone`, `chat`, `order`, `contract`, `care-plan`, `api` |
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `request_type_id` | `uuid` | no | the id of [`config.request_type`](config.md#configrequest_type) |
| `place_id` | `uuid` | yes | the id of [`maps.geocoded_place`](maps.md#mapsgeocoded_place); personal data |
| `time_window_starts_at` | `timestamptz` | no | from before to |
| `time_window_ends_at` | `timestamptz` | no | check `time_window_ends_at >= time_window_starts_at`; from before to |
| `duration_minutes` | `integer` | no | more than 0 |
| `needs` | `text` | yes | 1 to 200 characters; may hold personal data |
| `priority` | `text` | no | one of `low`, `normal`, `urgent`; default `normal` |
| `linked_record_type` | `text` | yes | 1 to 64 characters |
| `linked_record_id` | `uuid` | yes | check `(linked_record_type is null) = (linked_record_id is null)` |
| `drafted_by` | `text` | no | one of `ai`, `person` |
| `confirmed_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `drafted`, `to-confirm`, `ready`, `proposed`, `blocked`, `scheduled`, `in-progress`, `done`, `cancelled`; default `drafted` |
| `cancel_reason` | `text` | yes | 1 to 10,000 characters; when cancelled; may hold personal data |
| `customer_request_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`support.customer_request`](#supportcustomer_request) (`id`) | `customer_request_id` | - |
| unique | `number` | One work request by its number, and no second one with it |
| index, where `customer_request_id is not null` | `customer_request_id`, `id` | The work request rows of one customer request, the newest first, and the deletion of that record |
| index | `customer_id`, `id` | The work request rows of one customer, the newest first |
| index, where `place_id is not null` | `place_id`, `id` | The work request rows of one place, the newest first |
| index | `state`, `id` | The work request rows filtered by state, the newest first |
| index | `request_type_id`, `id` | The work request rows of one request type, the newest first |
| index | `channel`, `id` | The work request rows filtered by channel, the newest first |
| index | `priority`, `id` | The work request rows filtered by priority, the newest first |
| index | `linked_record_type`, `id` | The work request rows filtered by linked record type, the newest first |

### `support.work_request_assigned_to`

The assigned to of one work request, one row each.

- **Entities:** [E-F16-12](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_request_id` | `uuid` | no | - |
| `assigned_to_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `work_request_id`, `assigned_to_id` | The assigned to rows of one work request, each once |
| foreign key to [`support.work_request`](#supportwork_request) (`id`), deleted with it | `work_request_id` | - |
| index | `assigned_to_id`, `work_request_id` | The work request rows of one assigned to: the same link, read from the other side |

### `support.work_request_attribute_change`

One attribute added, changed or removed by a person.

- **Entities:** [E-F16-12](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `change` | `text` | no | 1 to 200 characters |
| `reason` | `text` | no | 1 to 1,000 characters |
| `made_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `made_at` | `timestamptz` | no | default `now()` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.work_request`](#supportwork_request) (`id`), deleted with it | `work_request_id` | - |
| unique | `work_request_id`, `position` | The work request attribute change rows of one work request, in order |

### `support.work_request_field_confidence`

The AI confidence of one field of a work request.

- **Entities:** [E-F16-12](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters |
| `confidence_percent` | `smallint` | no | 0 to 100 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`support.work_request`](#supportwork_request) (`id`), deleted with it | `work_request_id` | - |
| unique | `work_request_id`, `position` | The work request field confidence rows of one work request, in order |

---

⬅️ [Plugin store](store.md) · ⬆️ [Up](README.md) · ➡️ [Support assistant](support-assistant.md)
