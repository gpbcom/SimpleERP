🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › ⚖️ Legal

# ⚖️ Legal: the tables of `legal`

**Status:** ✅ specified

The 40 tables of the schema `legal`, with their columns, keys and indexes. The entities they hold are on
[Legal](../services/legal.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `legal.ai_use`

One AI use of the company in the inventory: feature, purpose, provider, data, risk class and impact assessment.

- **Entities:** [E-F15-09](../../../02-functional/f15-legal-assistant/data/e-f15-09-ai-use.md)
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
| `feature_id` | `uuid` | no | the id of [`ai.ai_feature_setting`](ai.md#aiai_feature_setting) |
| `purpose` | `text` | no | 1 to 10,000 characters |
| `provider` | `text` | no | 1 to 200 characters |
| `data_used` | `text[]` | no | 200 values at most; default `{}`; categories; proposed |
| `risk_class` | `text` | no | one of `minimal`, `limited`, `high` |
| `status` | `text` | no | one of `listed`, `assessed`, `on`, `off`; default `off` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; impact assessment PDF of an AI use, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `feature_id`, `id` | The ai use rows of one feature, the newest first |
| index | `risk_class`, `id` | The ai use rows filtered by risk class, the newest first |
| index | `status`, `id` | The ai use rows filtered by status, the newest first |

### `legal.clause`

A clause of the company's library: its approved wording, its variants and where it may be used (D534).

- **Entities:** [E-F15-18](../../../02-functional/f15-legal-assistant/data/e-f15-18-clause.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** contract kind

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; unique per library and language |
| `text` | `text` | no | 1 to 10,000 characters; the approved wording |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'` |
| `variant_of_id` | `uuid` | yes | - |
| `law_source_id` | `uuid` | yes | the id of [`legal.legal_source`](#legallegal_source) |
| `clause_version` | `integer` | no | 1 or more; default `1` |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `draft`, `pending`, `approved`, `rejected`, `retired`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `contract_kinds` | `text[]` | no | 1 to 200 values |
| `contract_record_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.clause`](#legalclause) (`id`) | `variant_of_id` | - |
| foreign key to [`legal.contract_record`](#legalcontract_record) (`id`) | `contract_record_id` | - |
| unique | `language`, `title` | One clause by its title in one language, and no second one with it |
| index, where `variant_of_id is not null` | `variant_of_id`, `id` | The clause rows of one variant of, the newest first, and the deletion of that record |
| index, where `contract_record_id is not null` | `contract_record_id`, `id` | The clause rows of one contract record, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The clause list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The clause rows filtered by state, the newest first |
| index, where `law_source_id is not null` | `law_source_id`, `id` | The clause rows of one law source, the newest first |

### `legal.compliance_duty`

A dated legal duty of the company: what to do, by when, by whom, from which rule, and its proof.

- **Entities:** [E-F15-05](../../../02-functional/f15-legal-assistant/data/e-f15-05-compliance-duty.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(country_rule_id, article_version_id) = 1`, a duty comes from a rule of a country pack or from an article
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** source, calendar, list views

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
| `country_rule_id` | `uuid` | yes | the id of [`legal.country_rule`](#legalcountry_rule) |
| `article_version_id` | `uuid` | yes | the id of [`legal.article_version`](#legalarticle_version) |
| `due_on` | `date` | no | - |
| `recurrence` | `text` | no | one of `once`, `monthly`, `yearly` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `planned`, `done`, `overdue`; default `planned` |
| `law_pack_id` | `uuid` | yes | the id of [`legal.law_pack`](#legallaw_pack) |
| `contract_record_id` | `uuid` | yes | - |
| `corporate_decision_id` | `uuid` | yes | - |
| `ip_right_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; proof of a legal duty done, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.contract_record`](#legalcontract_record) (`id`) | `contract_record_id` | - |
| foreign key to [`legal.corporate_decision`](#legalcorporate_decision) (`id`) | `corporate_decision_id` | - |
| foreign key to [`legal.ip_right`](#legalip_right) (`id`) | `ip_right_id` | - |
| index, where `contract_record_id is not null` | `contract_record_id`, `due_on`, `id` | The compliance duty rows of one contract record, by date, and the deletion of that record |
| index, where `corporate_decision_id is not null` | `corporate_decision_id`, `due_on`, `id` | The compliance duty rows of one corporate decision, by date, and the deletion of that record |
| index, where `ip_right_id is not null` | `ip_right_id`, `due_on`, `id` | The compliance duty rows of one ip right, by date, and the deletion of that record |
| index | `owner_id`, `due_on`, `id` | The compliance duty rows of one owner, by date |
| index | `status`, `due_on`, `id` | The compliance duty rows filtered by status, by date |
| index | `due_on`, `id` | The compliance duty list by date, page by page |

### `legal.contract_record`

A contract the company signed (lease, insurance, supplier, maintenance) with its term, renewal kind and notice period.

- **Entities:** [E-F15-06](../../../02-functional/f15-legal-assistant/data/e-f15-06-contract-record.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** party, last notice day

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `title` | `text` | no | 1 to 200 characters; proposed |
| `partner_id` | `uuid` | no | the id of [`sales.partner`](sales.md#salespartner) |
| `kind` | `text` | no | one of `lease`, `insurance`, `supplier`, `maintenance`, `other` |
| `starts_on` | `date` | no | end after start |
| `term_end_on` | `date` | no | end after start |
| `renewal` | `text` | no | one of `tacit`, `explicit`, `none`; default `tacit` |
| `notice_period_minutes` | `integer` | yes | - |
| `last_notice_day_on` | `date` | yes | BR-F15-12 |
| `state` | `text` | no | one of `active`, `notice-given`, `renewed`, `ended`; default `active` |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; signed contract (lease, insurance, supplier), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `kind`, `term_end_on`, `id` | The contract record rows filtered by kind, by date |
| index | `term_end_on`, `id` | The contract record list by date, page by page |

### `legal.corporate_decision`

A decision of the company's bodies (general meeting, board, sole shareholder) with its minutes, and its entry in the decisions register.

- **Entities:** [E-F15-07](../../../02-functional/f15-legal-assistant/data/e-f15-07-corporate-decision.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `prepared`, `held`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `body` | `text` | no | one of `general-meeting`, `board`, `sole-shareholder` |
| `dated_on` | `date` | no | - |
| `agenda` | `text` | no | 1 to 200 characters |
| `resolutions` | `text` | no | 1 to 200 characters |
| `register_number` | `integer` | no | continuous |
| `state` | `text` | no | one of `prepared`, `held`, `registered`; default `prepared` |
| `general_meeting_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.general_meeting`](#legalgeneral_meeting) (`id`) | `general_meeting_id` | - |
| index, where `general_meeting_id is not null` | `general_meeting_id`, `dated_on`, `id` | The corporate decision rows of one general meeting, by date, and the deletion of that record |
| index | `body`, `dated_on`, `id` | The corporate decision rows filtered by body, by date |
| index | `register_number`, `dated_on`, `id` | The corporate decision rows filtered by register number, by date |
| index | `dated_on`, `id` | The corporate decision list by date, page by page |

### `legal.corporate_decision_minute`

The minutes of one corporate decision, one row per file.

- **Entities:** [E-F15-07](../../../02-functional/f15-legal-assistant/data/e-f15-07-corporate-decision.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `corporate_decision_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; personal data; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; one file of the minutes of a decision, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.corporate_decision`](#legalcorporate_decision) (`id`), deleted with it | `corporate_decision_id` | - |
| unique | `corporate_decision_id`, `position` | The corporate decision minute rows of one corporate decision, in order |

### `legal.corporate_filing`

The corporate filing the flow charts name with the words "filings" (FL-F15-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F15-14](../../../02-functional/f15-legal-assistant/data/e-f15-14-corporate-filing.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** filing date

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
| `duty_id` | `uuid` | yes | - |
| `decision_id` | `uuid` | yes | - |
| `filed_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `filed_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active`; active |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; receipt of a corporate filing, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.compliance_duty`](#legalcompliance_duty) (`id`) | `duty_id` | - |
| foreign key to [`legal.corporate_decision`](#legalcorporate_decision) (`id`) | `decision_id` | - |
| index, where `duty_id is not null` | `duty_id`, `id` | The corporate filing rows of one duty, the newest first, and the deletion of that record |
| index, where `decision_id is not null` | `decision_id`, `id` | The corporate filing rows of one decision, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The corporate filing list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The corporate filing rows filtered by state, the newest first |

### `legal.data_subject_request`

A person's request for access to or erasure of their personal data, with the identity check and the answer.

- **Entities:** [E-F15-08](../../../02-functional/f15-legal-assistant/data/e-f15-08-data-subject-request.md)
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
| `person` | `text` | no | 1 to 200 characters; name and contact; personal data |
| `kind` | `text` | no | one of `access`, `erasure`, `correction`, `objection` |
| `received_on` | `date` | no | due is one month later (BR-F15-14) |
| `due_on` | `date` | no | due is one month later (BR-F15-14) |
| `identity_checked` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `received`, `verified`, `answered`, `overdue`; default `received` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; answer to a data subject request (copy.zip), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `person`, `due_on`, `id` | The data subject request rows filtered by person, by date |
| index | `kind`, `due_on`, `id` | The data subject request rows filtered by kind, by date |
| index | `state`, `due_on`, `id` | The data subject request rows filtered by state, by date |
| index | `due_on`, `id` | The data subject request list by date, page by page |

### `legal.data_subject_request_record_type`

One record type holding data of the person.

- **Entities:** [E-F15-08](../../../02-functional/f15-legal-assistant/data/e-f15-08-data-subject-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `data_subject_request_id` | `uuid` | no | - |
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `data_subject_request_id`, `record_type_id` | The record type rows of one data subject request, each once |
| foreign key to [`legal.data_subject_request`](#legaldata_subject_request) (`id`), deleted with it | `data_subject_request_id` | - |
| index | `record_type_id`, `data_subject_request_id` | The data subject request rows of one record type: the same link, read from the other side |

### `legal.dispute`

A dispute the company is in: parties, court, amounts, risk, hearings and outcome (D534).

- **Entities:** [E-F15-21](../../../02-functional/f15-legal-assistant/data/e-f15-21-dispute.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** court

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `counterparty` | `text` | no | 1 to 200 characters; personal data |
| `subject` | `text` | no | 1 to 200 characters |
| `court_or_body` | `text` | no | 1 to 10,000 characters |
| `lawyer` | `text` | yes | 1 to 200 characters; personal data |
| `amount_claimed` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `risk` | `text` | no | one of `remote`, `possible`, `probable`; default `possible`; one of the three |
| `estimated_loss_amount` | `numeric(19,4)` | yes | required when probable |
| `next_hearing_on` | `date` | yes | - |
| `provision_amount` | `numeric(19,4)` | yes | default `0`; approved by accounting |
| `state` | `text` | no | one of `open`, `proceedings`, `settled`, `judged`, `closed`; default `open` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `journal_entry_id` | `uuid` | yes | the id of [`accounting.journal_entry`](accounting.md#accountingjournal_entry) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `counterparty`, `next_hearing_on`, `id` | The dispute rows filtered by counterparty, by date |
| index | `risk`, `next_hearing_on`, `id` | The dispute rows filtered by risk, by date |
| index | `state`, `next_hearing_on`, `id` | The dispute rows filtered by state, by date |
| index | `next_hearing_on`, `id` | The dispute list by date, page by page |

### `legal.dispute_document`

One file of documents of a dispute.

- **Entities:** [E-F15-21](../../../02-functional/f15-legal-assistant/data/e-f15-21-dispute.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** counterparty, court, risk, state, next hearing

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `dispute_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; documents of a dispute, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.dispute`](#legaldispute) (`id`), deleted with it | `dispute_id` | - |
| unique | `dispute_id`, `position` | The dispute document rows of one dispute, in order |

### `legal.document_check`

The result of checking a document against the law (BR-F15-08).

- **Entities:** [E-F15-03](../../../02-functional/f15-legal-assistant/data/e-f15-03-document-check.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Check:** `num_nonnulls(document_template_id, contract_id, stored_document_id) = 1`, a template, a contract or a file
- **Filtered without an index:** kind, record

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `law_pack_id` | `uuid` | no | the id of [`legal.law_pack`](#legallaw_pack) |
| `checked_at` | `timestamptz` | no | default `now()` |
| `document_template_id` | `uuid` | yes | the id of [`config.document_template`](config.md#configdocument_template) |
| `contract_id` | `uuid` | yes | - |
| `stored_document_id` | `uuid` | yes | the id of [`config.stored_document`](config.md#configstored_document) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.contract_record`](#legalcontract_record) (`id`) | `contract_id` | - |
| index, where `contract_id is not null` | `contract_id`, `checked_at`, `id` | The document check rows of one contract, by date, and the deletion of that record |
| index | `checked_at`, `id` | The document check list by date, page by page |

### `legal.document_check_clause`

One clause that is missing or at risk.

- **Entities:** [E-F15-03](../../../02-functional/f15-legal-assistant/data/e-f15-03-document-check.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `document_check_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `finding` | `text` | no | one of `missing`, `at-risk` |
| `clause` | `text` | no | 1 to 200 characters |
| `article` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.document_check`](#legaldocument_check) (`id`), deleted with it | `document_check_id` | - |
| unique | `document_check_id`, `position` | The document check clause rows of one document check, in order |

### `legal.document_check_found`

The found of one document check, one row each.

- **Entities:** [E-F15-03](../../../02-functional/f15-legal-assistant/data/e-f15-03-document-check.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `document_check_id` | `uuid` | no | - |
| `found_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `document_check_id`, `found_id` | The found rows of one document check, each once |
| foreign key to [`legal.document_check`](#legaldocument_check) (`id`), deleted with it | `document_check_id` | - |
| foreign key to [`legal.clause`](#legalclause) (`id`) | `found_id` | - |
| index | `found_id`, `document_check_id` | The document check rows of one found: the same link, read from the other side |

### `legal.equity_grant`

A grant of equity to a beneficiary under an approved plan, with its vesting and exercise (D534).

- **Entities:** [E-F15-16](../../../02-functional/f15-legal-assistant/data/e-f15-16-equity-grant.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** next vesting date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `beneficiary_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `plan_id` | `uuid` | no | - |
| `instrument` | `text` | no | one of `warrant`, `free-share`, `option`; one the plan allows |
| `quantity` | `numeric(19,6)` | no | within the pool |
| `strike_price` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `granted_on` | `date` | no | default `current_date`; within the plan's period |
| `cliff_on` | `date` | no | after the grant date |
| `vesting_months` | `integer` | no | 1 or more; default `48` |
| `vested` | `integer` | no | default `0`; 0 to the quantity |
| `exercised` | `integer` | no | default `0`; 0 to the vested |
| `state` | `text` | no | one of `proposed`, `granted`, `vesting`, `vested`, `exercised`, `lapsed`, `cancelled`; default `proposed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.corporate_decision`](#legalcorporate_decision) (`id`) | `plan_id` | - |
| index | `plan_id`, `id` | The equity grant rows of one plan, the newest first, and the deletion of that record |
| index | `beneficiary_id`, `id` | The equity grant rows of one beneficiary, the newest first |
| index | `instrument`, `id` | The equity grant rows filtered by instrument, the newest first |
| index | `state`, `id` | The equity grant rows filtered by state, the newest first |

### `legal.funding_round`

A fundraising round simulated before it happens: its terms, its scenarios and the table after (D534).

- **Entities:** [E-F15-17](../../../02-functional/f15-legal-assistant/data/e-f15-17-funding-round.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** date, amount

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; unique per company |
| `round_on` | `date` | yes | - |
| `amount_raised` | `numeric(19,4)` | no | more than 0; above 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `pre_money_valuation_amount` | `numeric(19,4)` | no | more than 0; above 0 |
| `price_per_new_share` | `numeric(19,4)` | no | computed |
| `new_shares` | `integer` | no | computed |
| `pool_top_up_percent` | `numeric(19,6)` | yes | 0 to 100; default `0` |
| `state` | `text` | no | one of `simulating`, `shared`, `executed`, `abandoned`; default `simulating` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `other_company_id` | `text` | yes | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One funding round by its name, and no second one with it |
| index | `state`, `id` | The funding round rows filtered by state, the newest first |

### `legal.funding_round_investor`

The investors of one funding round, in order.

- **Entities:** [E-F15-17](../../../02-functional/f15-legal-assistant/data/e-f15-17-funding-round.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `funding_round_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `amount` | `numeric(19,4)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.funding_round`](#legalfunding_round) (`id`), deleted with it | `funding_round_id` | - |
| unique | `funding_round_id`, `position` | The funding round investor rows of one funding round, in order |

### `legal.general_meeting`

A shareholders' general meeting: its convocation, its quorum, its resolutions and votes, and its minutes (D534).

- **Entities:** [E-F15-19](../../../02-functional/f15-legal-assistant/data/e-f15-19-general-meeting.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** resolution

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `ordinary`, `extraordinary`, `written-consultation`; one of the three |
| `meeting_at` | `timestamptz` | no | after the notice period |
| `convocation_sent_on` | `date` | yes | before the latest allowed date |
| `notice_days` | `integer` | no | default `15`; from the statutes or the pack |
| `quorum_required_percent` | `numeric(19,6)` | no | 0 to 100 |
| `present_and_represented_percent` | `numeric(19,6)` | yes | computed at the opening |
| `state` | `text` | no | one of `planned`, `convened`, `held`, `adjourned`, `minuted`, `cancelled`; default `planned` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `kind`, `meeting_at`, `id` | The general meeting rows filtered by kind, by date |
| index | `state`, `meeting_at`, `id` | The general meeting rows filtered by state, by date |
| index | `meeting_at`, `id` | The general meeting list by date, page by page |

### `legal.general_meeting_minute`

The minutes of one general meeting, one row per file.

- **Entities:** [E-F15-19](../../../02-functional/f15-legal-assistant/data/e-f15-19-general-meeting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `general_meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; one file of the minutes of a general meeting, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.general_meeting`](#legalgeneral_meeting) (`id`), deleted with it | `general_meeting_id` | - |
| unique | `general_meeting_id`, `position` | The general meeting minute rows of one general meeting, in order |

### `legal.general_meeting_resolution`

One resolution and its vote.

- **Entities:** [E-F15-19](../../../02-functional/f15-legal-assistant/data/e-f15-19-general-meeting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `general_meeting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `title` | `text` | no | 1 to 200 characters |
| `majority` | `text` | no | 1 to 200 characters |
| `votes_for` | `integer` | yes | 0 or more |
| `votes_against` | `integer` | yes | 0 or more |
| `abstentions` | `integer` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.general_meeting`](#legalgeneral_meeting) (`id`), deleted with it | `general_meeting_id` | - |
| unique | `general_meeting_id`, `position` | The general meeting resolution rows of one general meeting, in order |

### `legal.impact_assessment`

The data protection impact assessment the flow charts name with the words "DPIA", "Impact assessment" (FL-F15-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F15-13](../../../02-functional/f15-legal-assistant/data/e-f15-13-data-protection-impact-assessment.md)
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
| `title` | `text` | no | 1 to 200 characters |
| `ai_use_id` | `uuid` | yes | - |
| `drafted_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `deployer_duties_accepted` | `boolean` | no | default `false`; CR-FR-058 |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `approved_on` | `date` | yes | the owner of the company; personal data |
| `next_review_on` | `date` | yes | the yearly review of UC-F15-11 |
| `state` | `text` | no | one of `draft`, `approved`, `refused`; default `draft` |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; data protection impact assessment (DPIA), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.ai_use`](#legalai_use) (`id`) | `ai_use_id` | - |
| index, where `ai_use_id is not null` | `ai_use_id`, `id` | The impact assessment rows of one ai use, the newest first, and the deletion of that record |
| index | `title collate "und-x-icu"`, `id` | The impact assessment list in the order of the title, accents and case as people expect |
| index | `state`, `id` | The impact assessment rows filtered by state, the newest first |

### `legal.ip_right`

A right of the company's own intellectual property, with its dates and its state (D534).

- **Entities:** [E-F15-20](../../../02-functional/f15-legal-assistant/data/e-f15-20-ip-right.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** country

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
| `type` | `text` | no | one of `trademark`, `patent`, `design`, `domain`, `copyright-registration`; one of the five |
| `filing_number` | `text` | yes | 1 to 200 characters |
| `filed_on` | `date` | no | - |
| `registered_on` | `date` | yes | after the filing |
| `renewal_on` | `date` | yes | after the registration |
| `renewal_fee` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `holder_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `state` | `text` | no | one of `filed`, `registered`, `refused`, `due`, `lapsed`, `sold`; default `filed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `countries` | `text[]` | no | 1 to 250 values; ISO 3166-1 alpha-2 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The ip right list in the order of the name, accents and case as people expect |
| index | `type`, `renewal_on`, `id` | The ip right rows filtered by type, by date |
| index | `state`, `renewal_on`, `id` | The ip right rows filtered by state, by date |
| index | `renewal_on`, `id` | The ip right list by date, page by page |

### `legal.lawyer_handoff`

A package handed to a lawyer: the question, the facts used, the answer with its sources and confidence, and the documents chosen by the asker.

- **Entities:** [E-F15-10](../../../02-functional/f15-legal-assistant/data/e-f15-10-lawyer-hand-off.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Filtered without an index:** the asker only

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `question` | `text` | no | 1 to 10,000 characters; personal data |
| `answer` | `text` | no | 1 to 10,000 characters |
| `sources` | `text` | no | 1 to 200 characters |
| `confidence` | `text` | no | 1 to 200 characters |
| `lawyer` | `text` | no | 1 to 200 characters; name and email; personal data |
| `sent_on` | `date` | yes | - |
| `state` | `text` | no | one of `draft`, `sent`, `discarded`; default `draft` |
| `conversation_id` | `uuid` | yes | the id of [`ai.conversation`](ai.md#aiconversation) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `legal.lawyer_handoff_document`

The documents of one lawyer handoff, one row per file.

- **Entities:** [E-F15-10](../../../02-functional/f15-legal-assistant/data/e-f15-10-lawyer-hand-off.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `lawyer_handoff_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; personal data; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; one document of a lawyer handoff, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.lawyer_handoff`](#legallawyer_handoff) (`id`), deleted with it | `lawyer_handoff_id` | - |
| unique | `lawyer_handoff_id`, `position` | The lawyer handoff document rows of one lawyer handoff, in order |

### `legal.lawyer_handoff_fact`

One fact handed to the lawyer.

- **Entities:** [E-F15-10](../../../02-functional/f15-legal-assistant/data/e-f15-10-lawyer-hand-off.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `lawyer_handoff_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters; personal data |
| `record_type_id` | `uuid` | yes | the id of [`config.record_type`](config.md#configrecord_type); personal data |
| `record_id` | `text` | yes | 1 to 200 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.lawyer_handoff`](#legallawyer_handoff) (`id`), deleted with it | `lawyer_handoff_id` | - |
| unique | `lawyer_handoff_id`, `position` | The lawyer handoff fact rows of one lawyer handoff, in order |

### `legal.legal_warning`

A warning shown on an action (BR-F15-07).

- **Entities:** [E-F15-02](../../../02-functional/f15-legal-assistant/data/e-f15-02-legal-warning.md)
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
| `kind` | `text` | no | 1 to 200 characters; per law pack; proposed |
| `record_type` | `text` | no | 1 to 64 characters |
| `record_id` | `uuid` | no | - |
| `rule_id` | `uuid` | no | the id of [`legal.country_rule`](#legalcountry_rule) |
| `status` | `text` | no | one of `shown`, `dismissed`; default `shown` |
| `reason` | `text` | yes | 1 to 10,000 characters |
| `warning_trigger_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.warning_trigger`](#legalwarning_trigger) (`id`) | `warning_trigger_id` | - |
| index, where `warning_trigger_id is not null` | `warning_trigger_id`, `id` | The legal warning rows of one warning trigger, the newest first, and the deletion of that record |
| index | `kind`, `id` | The legal warning rows filtered by kind, the newest first |
| index | `record_type`, `record_id`, `id` | The legal warning rows of one record, the newest first |

### `legal.legal_warning_shown_to`

The shown to of one legal warning, one row each.

- **Entities:** [E-F15-02](../../../02-functional/f15-legal-assistant/data/e-f15-02-legal-warning.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `legal_warning_id` | `uuid` | no | - |
| `shown_to_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `legal_warning_id`, `shown_to_id` | The shown to rows of one legal warning, each once |
| foreign key to [`legal.legal_warning`](#legallegal_warning) (`id`), deleted with it | `legal_warning_id` | - |
| index | `shown_to_id`, `legal_warning_id` | The legal warning rows of one shown to: the same link, read from the other side |

### `legal.rule_flag`

A rule flagged by an article change.

- **Entities:** [E-T11-04](../../t11-legal-corpora/data/e-t11-04-rule-flag.md)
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
| `rule_id` | `uuid` | no | the id of [`legal.country_rule`](#legalcountry_rule) |
| `article_id` | `uuid` | no | the id of [`legal.article_version`](#legalarticle_version) |
| `state` | `text` | no | one of `open`, `fixed`; default `open`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `legal.shareholding`

One line of the share-movement register: a holder's shares of a class that change by an issue, a transfer or a cancellation (D534).

- **Entities:** [E-F15-15](../../../02-functional/f15-legal-assistant/data/e-f15-15-shareholding.md)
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
| `holder_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `class` | `text` | no | 1 to 200 characters; a share class of the company |
| `movement` | `text` | no | one of `issue`, `transfer`, `cancellation`; one of the three |
| `quantity` | `numeric(19,6)` | no | more than 0; above 0, within the balance |
| `price_per_share` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `counterparty_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `authorising_decision_id` | `uuid` | yes | - |
| `entry_number` | `text` | yes | 1 to 200 characters; given on registering |
| `registered_on` | `date` | yes | set on registering |
| `state` | `text` | no | one of `proposed`, `approved`, `registered`, `cancelled`; default `proposed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `funding_round_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.corporate_decision`](#legalcorporate_decision) (`id`) | `authorising_decision_id` | - |
| foreign key to [`legal.funding_round`](#legalfunding_round) (`id`) | `funding_round_id` | - |
| index, where `authorising_decision_id is not null` | `authorising_decision_id`, `id` | The shareholding rows of one authorising decision, the newest first, and the deletion of that record |
| index, where `funding_round_id is not null` | `funding_round_id`, `id` | The shareholding rows of one funding round, the newest first, and the deletion of that record |
| index | `holder_id`, `id` | The shareholding rows of one holder, the newest first |
| index | `class`, `id` | The shareholding rows filtered by class, the newest first |
| index | `movement`, `id` | The shareholding rows filtered by movement, the newest first |
| index | `entry_number`, `id` | The shareholding rows filtered by entry number, the newest first |

### `legal.warning_trigger`

One kind of action that raises a legal warning, with its block, family, country-pack rule and whether it is on.

- **Entities:** [E-F15-11](../../../02-functional/f15-legal-assistant/data/e-f15-11-warning-trigger.md)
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
| `block` | `text` | no | one of `f5`, `f6`, `f9`, `f10`, `f13` |
| `family` | `text` | no | 1 to 200 characters; the four of D202 or the block's; proposed |
| `condition` | `text` | no | 1 to 200 characters |
| `rule_id` | `uuid` | no | the id of [`legal.country_rule`](#legalcountry_rule) |
| `on` | `boolean` | no | default `true` |
| `state` | `text` | no | one of `on`, `off`; default `on` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `rule_id`, `block` | The warning trigger of one rule and block: never two |

### `legal.article_version`

A law article in force at a date.

- **Entities:** [E-T11-03](../../t11-legal-corpora/data/e-t11-03-article-version.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `source_id` | `uuid` | no | - |
| `valid_from` | `date` | no | REQ-T11-03 |
| `text` | `text` | no | 1 to 10,000 characters; REQ-T11-03 |
| `article_number` | `text` | no | 1 to 64 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.legal_source`](#legallegal_source) (`id`) | `source_id` | - |
| index | `source_id` | The article version rows of one source, and the deletion of that record |

### `legal.country_pack`

A country's pack and its version.

- **Entities:** [E-T11-01](../../t11-legal-corpora/data/e-t11-01-country-pack.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; REQ-T11-01 |
| `signature` | `text` | no | 1 to 10,000 characters; REQ-T11-01 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `legal.country_rule`

A value with its validity dates.

- **Entities:** [E-T11-02](../../t11-legal-corpora/data/e-t11-02-country-rule.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `rule` | `text` | no | 1 to 64 characters |
| `valid_from` | `date` | no | - |
| `valid_to` | `date` | yes | check `valid_to >= valid_from` |
| `country_pack_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.country_pack`](#legalcountry_pack) (`id`) | `country_pack_id` | - |
| index | `country_pack_id` | The country rule rows of one country pack, and the deletion of that record |

### `legal.country_rule_value`

One value of the rule value of one country rule, so that the document is built back exactly.

- **Entities:** [E-T11-02](../../t11-legal-corpora/data/e-t11-02-country-rule.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `country_rule_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.country_rule`](#legalcountry_rule) (`id`), deleted with it | `country_rule_id` | - |
| unique | `country_rule_id`, `path` | One value of one country rule, and no second one with the same path |

### `legal.law_pack`

A country's law pack for the legal assistant: the country's legal corpora of T11 Legal corpora, whose official sources are ingested, pulled on a schedule and versioned by date there (REQ-T11-03, E-T11-03 Article version), plus the pack's warnings and referral contacts (D199, D205). The pack keeps no source list of its own: T11 owns the sources, their licences and their schedule.

- **Entities:** [E-F15-01](../../../02-functional/f15-legal-assistant/data/e-f15-01-law-pack.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read
- **Filtered without an index:** kind, record, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; one pack per country |
| `warnings` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `publisher` | `text` | no | one of `simpleerp`, `partner`; default `simpleerp`; no review: content pulled from official sources (D205) |
| `country_pack_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.country_pack`](#legalcountry_pack) (`id`) | `country_pack_id` | - |
| unique | `name`, `pack_version` | One law pack by its pack version, and no second one with it |
| index | `country_pack_id` | The law pack rows of one country pack, and the deletion of that record |

### `legal.law_pack_referral_contact`

One referral contact of a law pack.

- **Entities:** [E-F15-01](../../../02-functional/f15-legal-assistant/data/e-f15-01-law-pack.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `law_pack_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `contact` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.law_pack`](#legallaw_pack) (`id`), deleted with it | `law_pack_id` | - |
| unique | `law_pack_id`, `position` | The law pack referral contact rows of one law pack, in order |

### `legal.legal_source`

The legal source the flow charts name with the words "Source", "source" (FL-F15-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572). A legal source is a source of the country's corpora in T11 Legal corpora, which ingests and versions it (REQ-T11-03); this record is how F15 shows it and its pulls, not a second list.

- **Entities:** [E-F15-12](../../../02-functional/f15-legal-assistant/data/e-f15-12-legal-source.md)
- **Kind:** `record`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `name` | `text` | no | 1 to 200 characters |
| `law_pack_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `national-law`, `eu-regulation`, `official-guidance`, `case-law`, `sector-technical-rules` |
| `access` | `text` | no | one of `api`, `official-download` |
| `licence` | `text` | no | 1 to 200 characters; the source's licence (T11) |
| `pull_schedule` | `text` | no | one of `daily`, `weekly` |
| `last_pull_at` | `timestamptz` | yes | set by each pull |
| `pull_result` | `text` | yes | one of `ok`, `unreachable` |
| `state` | `text` | no | one of `active`; default `active`; active |
| `country_rule_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`legal.law_pack`](#legallaw_pack) (`id`) | `law_pack_id` | - |
| foreign key to [`legal.country_rule`](#legalcountry_rule) (`id`) | `country_rule_id` | - |
| index | `law_pack_id`, `id` | The legal source rows of one law pack, the newest first, and the deletion of that record |
| index, where `country_rule_id is not null` | `country_rule_id`, `id` | The legal source rows of one country rule, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The legal source list in the order of the name, accents and case as people expect |
| index | `kind`, `id` | The legal source rows filtered by kind, the newest first |
| index | `pull_schedule`, `id` | The legal source rows filtered by pull schedule, the newest first |
| index | `pull_result`, `id` | The legal source rows filtered by pull result, the newest first |

### `legal.legal_source_change`

One article that the last pull changed.

- **Entities:** [E-F15-12](../../../02-functional/f15-legal-assistant/data/e-f15-12-legal-source.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `legal_source_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `article` | `text` | no | 1 to 200 characters |
| `change` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`legal.legal_source`](#legallegal_source) (`id`), deleted with it | `legal_source_id` | - |
| unique | `legal_source_id`, `position` | The legal source change rows of one legal source, in order |

### `legal.standard_register_entry`

One copyrighted standard in the register (D207), never its text.

- **Entities:** [E-F15-04](../../../02-functional/f15-legal-assistant/data/e-f15-04-standard-register-entry.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read
- **Filtered without an index:** sector

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `reference` | `text` | no | 1 to 200 characters |
| `title` | `text` | no | 1 to 200 characters |
| `edition_and_status` | `text` | no | 1 to 200 characters |
| `sectors` | `text[]` | yes | any of `sc01`, `sc02`, `sc03`, `sc04`, `sc05`, `sc06`, `sc07`, `sc08`, `sc09`, `sc10`, `sc11`, `sc12`, `sc13`, `sc14`, `sc15`, `sc16`, `sc17`, `sc18`, `sc19`, `sc20` |
| `where_to_obtain` | `text` | no | 1 to 200 characters |
| `note` | `text` | yes | 1 to 10,000 characters; in SimpleERP's own words |
| `source` | `text` | no | one of `iso-open-data`, `legal-text`, `curated` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `reference`, `pack_version` | One standard register entry by its pack version, and no second one with it |

### `legal.standard_register_entry_citation`

One legal text citing a standard.

- **Entities:** [E-F15-04](../../../02-functional/f15-legal-assistant/data/e-f15-04-standard-register-entry.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `standard_register_entry_id` | `uuid` | no | - |
| `article_version_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `standard_register_entry_id`, `article_version_id` | The article version rows of one standard register entry, each once |
| foreign key to [`legal.standard_register_entry`](#legalstandard_register_entry) (`id`), deleted with it | `standard_register_entry_id` | - |
| foreign key to [`legal.article_version`](#legalarticle_version) (`id`) | `article_version_id` | - |
| index | `article_version_id`, `standard_register_entry_id` | The standard register entry rows of one article version: the same link, read from the other side |

---

⬅️ [Integrations](integrations.md) · ⬆️ [Up](README.md) · ➡️ [Manufacturing](manufacturing.md)
