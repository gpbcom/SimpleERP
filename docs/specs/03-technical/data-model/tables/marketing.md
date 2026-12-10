🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 📣 Marketing

# 📣 Marketing: the tables of `marketing`

**Status:** ✅ specified

The 48 tables of the schema `marketing`, with their columns, keys and indexes. The entities they hold are on
[Marketing](../services/marketing.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `marketing.ab_test`

Variants of a message, the measure, the test share and the winner.

- **Entities:** [E-F5-16](../../../02-functional/f05-social-media/data/e-f05-16-a-b-test.md)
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
| `message` | `text` | no | one of `post`, `email`, `sms` |
| `measure` | `text` | no | one of `opens`, `clicks`, `conversions`, `engagement`; default `clicks` |
| `winner` | `text` | yes | 1 to 200 characters |
| `variants` | `text[]` | no | 2 to 200 values |
| `share_percent` | `numeric(19,6)` | no | check `share_percent > 0 and share_percent <= 100` |
| `ends_at` | `timestamptz` | no | - |
| `state` | `text` | no | one of `running`; default `running` |
| `campaign_id` | `uuid` | yes | - |
| `post_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.campaign`](#marketingcampaign) (`id`) | `campaign_id` | - |
| foreign key to [`marketing.post`](#marketingpost) (`id`) | `post_id` | - |
| index, where `campaign_id is not null` | `campaign_id`, `id` | The ab test rows of one campaign, the newest first, and the deletion of that record |
| index, where `post_id is not null` | `post_id`, `id` | The ab test rows of one post, the newest first, and the deletion of that record |

### `marketing.auto_post_rule`

An event type set to automatic posting (BR-F5-02).

- **Entities:** [E-F5-03](../../../02-functional/f05-social-media/data/e-f05-03-automatic-post-rule.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** network, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `event_type_id` | `uuid` | no | - |
| `template` | `text` | no | 1 to 200 characters |
| `daily_limit` | `integer` | no | default `3` |
| `blocked_words` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `active` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.trigger_event`](#marketingtrigger_event) (`id`) | `event_type_id` | - |
| index | `event_type_id` | The auto post rule rows of one event type, and the deletion of that record |

### `marketing.auto_post_rule_network`

The networks of one auto post rule, one row each.

- **Entities:** [E-F5-03](../../../02-functional/f05-social-media/data/e-f05-03-automatic-post-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `auto_post_rule_id` | `uuid` | no | - |
| `network_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `auto_post_rule_id`, `network_id` | The network rows of one auto post rule, each once |
| foreign key to [`marketing.auto_post_rule`](#marketingauto_post_rule) (`id`), deleted with it | `auto_post_rule_id` | - |
| foreign key to [`marketing.social_account`](#marketingsocial_account) (`id`) | `network_id` | - |
| index | `network_id`, `auto_post_rule_id` | The auto post rule rows of one network: the same link, read from the other side |

### `marketing.brand_asset`

An item of the brand kit or asset library, with its rights.

- **Entities:** [E-F5-15](../../../02-functional/f05-social-media/data/e-f05-15-brand-asset.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(value, s3_url) = 1`, an asset is a file, or a colour or a tone written as text
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** tag, rights

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `logo`, `colour`, `font`, `tone`, `image`, `video` |
| `value` | `text` | yes | 1 to 1,000 characters |
| `ai_generated` | `boolean` | no | default `false` |
| `rights_source` | `text` | yes | 1 to 255 characters |
| `licence` | `text` | yes | 1 to 255 characters |
| `rights_end_on` | `date` | yes | never used after it |
| `state` | `text` | no | one of `draft`, `expired`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; logo, image, video or font of the brand kit, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `kind`, `id` | The brand asset rows filtered by kind, the newest first |

### `marketing.brand_mention`

A public mention of the brand: where it was said, what, by whom in public, its tone and reach (D524).

- **Entities:** [E-F5-24](../../../02-functional/f05-social-media/data/e-f05-24-brand-mention.md)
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
| `source` | `text` | no | 1 to 200 characters; an allowed public source |
| `link` | `text` | no | 1 to 200 characters; the public address of the mention |
| `author` | `text` | yes | 1 to 200 characters; the public name only; personal data |
| `excerpt` | `text` | yes | 1 to 500 characters; at most 500 characters; personal data |
| `watched_term` | `text` | no | 1 to 200 characters |
| `tone` | `text` | no | one of `positive`, `neutral`, `negative`, `not-rated`; default `not-rated`; one of the four |
| `topic` | `text` | yes | 1 to 200 characters |
| `reach` | `integer` | yes | 0 or more; default `0` |
| `collected_at` | `timestamptz` | no | default `now()` |
| `state` | `text` | no | one of `collected`, `rated`, `handled`, `deleted-at-source`, `erased`; default `collected` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `social_message_id` | `uuid` | yes | - |
| `lead_id` | `uuid` | yes | the id of [`sales.lead`](sales.md#saleslead) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.social_message`](#marketingsocial_message) (`id`) | `social_message_id` | - |
| index, where `social_message_id is not null` | `social_message_id`, `collected_at`, `id` | The brand mention rows of one social message, by date, and the deletion of that record |
| index | `source`, `collected_at`, `id` | The brand mention rows filtered by source, by date |
| index | `tone`, `collected_at`, `id` | The brand mention rows filtered by tone, by date |
| index | `topic`, `collected_at`, `id` | The brand mention rows filtered by topic, by date |
| index | `watched_term`, `collected_at`, `id` | The brand mention rows filtered by watched term, by date |
| index | `reach`, `collected_at`, `id` | The brand mention rows filtered by reach, by date |
| index | `collected_at`, `id` | The brand mention list by date, page by page |

### `marketing.campaign`

An email or SMS campaign. Its send date and time follow the SMS sending window of UC-F5-09 (D575, D573).

- **Entities:** [E-F5-05](../../../02-functional/f05-social-media/data/e-f05-05-email-or-sms-campaign.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `scheduled`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `channel` | `text` | no | one of `email`, `sms` |
| `audience_id` | `uuid` | no | - |
| `send_at` | `timestamptz` | yes | default `now()`; required to be Scheduled; for SMS, inside the sending window (UC-F5-09): by default 8:00 to 20:00, never on Sundays or public holidays, as the company may narrow it |
| `state` | `text` | no | one of `draft`, `scheduled`, `sent`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `audience_id` | - |
| index | `audience_id`, `id` | The campaign rows of one audience, the newest first, and the deletion of that record |

### `marketing.campaign_budget`

A campaign's budget and spend per channel.

- **Entities:** [E-F5-17](../../../02-functional/f05-social-media/data/e-f05-17-campaign-budget.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** period

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `campaign_id` | `uuid` | no | - |
| `budget` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `spend_amount` | `numeric(19,4)` | yes | - |
| `state` | `text` | no | one of `open`, `closed`; default `open` |
| `supplier_invoice_id` | `uuid` | yes | the id of [`purchasing.supplier_invoice`](purchasing.md#purchasingsupplier_invoice) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.campaign`](#marketingcampaign) (`id`) | `campaign_id` | - |
| index | `campaign_id`, `id` | The campaign budget rows of one campaign, the newest first, and the deletion of that record |

### `marketing.campaign_variant`

One of the two variants of the message.

- **Entities:** [E-F5-05](../../../02-functional/f05-social-media/data/e-f05-05-email-or-sms-campaign.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `campaign_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `letter` | `text` | no | one of `a`, `b` |
| `subject` | `text` | no | 1 to 255 characters |
| `text` | `text` | no | 1 to 10,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.campaign`](#marketingcampaign) (`id`), deleted with it | `campaign_id` | - |
| unique | `campaign_id`, `position` | The campaign variant rows of one campaign, in order |

### `marketing.consent_record`

A contact's marketing consent per channel with its proof, and their suppression. Postal mail needs no prior consent: its record holds the contact's objection to postal marketing, which BR-F5-23 checks; push holds the opt-in given on each device, which BR-F5-21 checks.

- **Entities:** [E-F5-10](../../../02-functional/f05-social-media/data/e-f05-10-consent-and-suppression-record.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** consent register

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `contact_id` | `uuid` | no | personal data |
| `channel` | `text` | no | one of `email`, `sms`, `whatsapp`, `postal`, `push` |
| `push_device_id` | `uuid` | yes | personal data |
| `status` | `text` | no | one of `given`, `withdrawn`, `suppressed` |
| `proof_text_version` | `text` | no | 1 to 10,000 characters; personal data; proposed |
| `proof_on` | `date` | no | personal data |
| `proof_source` | `text` | no | 1 to 200 characters; personal data; proposed |
| `reason` | `text` | yes | one of `unsubscribe`, `objection`, `bounce`, `complaint` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.contact`](#marketingcontact) (`id`) | `contact_id` | - |
| foreign key to [`marketing.push_device`](#marketingpush_device) (`id`) | `push_device_id` | - |
| index | `contact_id`, `id` | The consent record rows of one contact, the newest first, and the deletion of that record |
| index, where `push_device_id is not null` | `push_device_id`, `id` | The consent record rows of one push device, the newest first, and the deletion of that record |
| index | `channel`, `id` | The consent record rows filtered by channel, the newest first |

### `marketing.contact`

The contact the flow charts name with the words "contacts" (FL-F5-06). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F5-18](../../../02-functional/f05-social-media/data/e-f05-18-contact.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** email within the company, name, city, tags

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `first_name` | `text` | yes | 1 to 200 characters; personal data |
| `last_name` | `text` | yes | 1 to 200 characters; personal data |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `lead_id` | `uuid` | yes | the id of [`sales.lead`](sales.md#saleslead) |
| `email` | `text` | yes | 3 to 320 characters; a valid address, unique per company; personal data |
| `mobile_phone` | `text` | yes | 1 to 200 characters; a valid phone number; personal data |
| `postal_address` | `text` | yes | 1 to 200 characters; passes the format check of BR-F5-23; personal data |
| `address_status` | `text` | yes | one of `valid`, `invalid`; default `valid` |
| `tags` | `text[]` | no | 200 values at most; default `{}` |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(first_name, '') \|\| ' ' \|\| coalesce(last_name, ''))` and stored; computed from first_name, last_name and stored. Read through the function find_contact, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `email` | One contact by its email, and no second one with it |
| index | `last_name collate "und-x-icu"`, `id` | The contact list in the order of the last name, accents and case as people expect |
| index, gin | `search` | Search of a contact by the words of the name |
| index, where `customer_id is not null` | `customer_id`, `id` | The contact rows of one customer, the newest first |
| index | `state`, `id` | The contact rows filtered by state, the newest first |
| index | `address_status`, `id` | The contact rows filtered by address status, the newest first |

### `marketing.contact_segment`

A set of contacts defined by conditions, static or dynamic.

- **Entities:** [E-F5-09](../../../02-functional/f05-social-media/data/e-f05-09-contact-segment.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** use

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
| `kind` | `text` | no | one of `static`, `dynamic`; default `dynamic` |
| `state` | `text` | no | one of `active`, `archived`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The contact segment list in the order of the name, accents and case as people expect |

### `marketing.contact_segment_condition`

One condition that a contact of the segment meets.

- **Entities:** [E-F5-09](../../../02-functional/f05-social-media/data/e-f05-09-contact-segment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `contact_segment_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`), deleted with it | `contact_segment_id` | - |
| unique | `contact_segment_id`, `position` | The contact segment condition rows of one contact segment, in order |

### `marketing.contact_segment_count`

How many contacts of the segment one channel reaches.

- **Entities:** [E-F5-09](../../../02-functional/f05-social-media/data/e-f05-09-contact-segment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `contact_segment_id` | `uuid` | no | - |
| `channel` | `text` | no | 1 to 40 characters; proposed |
| `contacts` | `integer` | no | 0 or more; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`), deleted with it | `contact_segment_id` | - |
| unique | `contact_segment_id`, `channel` | One count of one contact segment, and no second one with the same channel |

### `marketing.event_ticket`

One sold ticket with its code, seat, session and scan.

- **Entities:** [E-F5-12](../../../02-functional/f05-social-media/data/e-f05-12-event-ticket.md)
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
| `code` | `text` | no | 1 to 200 characters; unique; proposed |
| `session_at` | `timestamptz` | no | - |
| `seat` | `text` | yes | 1 to 200 characters |
| `holder_id` | `uuid` | yes | personal data |
| `channel` | `text` | no | one of `online`, `box-office`, `partner` |
| `scanned_at` | `timestamptz` | yes | once. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `sold`, `scanned`, `refunded`; default `sold` |
| `ticket_type_id` | `uuid` | yes | - |
| `sales_order_id` | `uuid` | yes | the id of [`sales.sales_order`](sales.md#salessales_order) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; sold event ticket with its code, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.contact`](#marketingcontact) (`id`) | `holder_id` | - |
| foreign key to [`marketing.ticket_type`](#marketingticket_type) (`id`) | `ticket_type_id` | - |
| unique | `code` | One event ticket by its code, and no second one with it |
| index, where `holder_id is not null` | `holder_id`, `session_at`, `id` | The event ticket rows of one holder, by date, and the deletion of that record |
| index, where `ticket_type_id is not null` | `ticket_type_id`, `session_at`, `id` | The event ticket rows of one ticket type, by date, and the deletion of that record |
| index | `session_at`, `id` | The event ticket list by date, page by page |

### `marketing.journey`

A marketing automation journey.

- **Entities:** [E-F5-06](../../../02-functional/f05-social-media/data/e-f05-06-journey.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(trigger_event_id, contact_segment_id) = 1`, trigger: one of 2 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `trigger_event_id` | `uuid` | yes | - |
| `contact_segment_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.trigger_event`](#marketingtrigger_event) (`id`) | `trigger_event_id` | - |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `contact_segment_id` | - |
| index, where `trigger_event_id is not null` | `trigger_event_id`, `id` | The journey rows of one trigger event, the newest first, and the deletion of that record |
| index, where `contact_segment_id is not null` | `contact_segment_id`, `id` | The journey rows of one contact segment, the newest first, and the deletion of that record |

### `marketing.journey_step`

One step of the journey, in order.

- **Entities:** [E-F5-06](../../../02-functional/f05-social-media/data/e-f05-06-journey.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `journey_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `email`, `sms`, `wait`, `branch`, `update` |
| `message_subject` | `text` | yes | 1 to 200 characters; for an email; proposed |
| `message_text` | `text` | yes | 1 to 20,000 characters; for an email or an SMS; proposed |
| `wait_minutes` | `integer` | yes | more than 0; for a wait; proposed |
| `update_field` | `text` | yes | 1 to 200 characters; the field that an update sets; proposed |
| `update_value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.journey`](#marketingjourney) (`id`), deleted with it | `journey_id` | - |
| unique | `journey_id`, `position` | The journey step rows of one journey, in order |

### `marketing.journey_step_condition`

One condition of a branch.

- **Entities:** [E-F5-06](../../../02-functional/f05-social-media/data/e-f05-06-journey.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `journey_step_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.journey_step`](#marketingjourney_step) (`id`), deleted with it | `journey_step_id` | - |
| unique | `journey_step_id`, `position` | The journey step condition rows of one journey step, in order |

### `marketing.landing_page`

A published page with its form, field mapping and consent texts.

- **Entities:** [E-F5-13](../../../02-functional/f05-social-media/data/e-f05-13-landing-page-and-form.md)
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
| `address` | `text` | no | 1 to 2,048 characters; unique |
| `campaign_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.campaign`](#marketingcampaign) (`id`) | `campaign_id` | - |
| unique | `address` | One landing page by its address, and no second one with it |
| index, where `campaign_id is not null` | `campaign_id`, `id` | The landing page rows of one campaign, the newest first, and the deletion of that record |

### `marketing.landing_page_consent_text`

The consent text of one channel, shown beside an unticked box.

- **Entities:** [E-F5-13](../../../02-functional/f05-social-media/data/e-f05-13-landing-page-and-form.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `landing_page_id` | `uuid` | no | - |
| `channel` | `text` | no | 1 to 40 characters; proposed |
| `text_version` | `integer` | no | 1 or more; proposed |
| `text` | `text` | no | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.landing_page`](#marketinglanding_page) (`id`), deleted with it | `landing_page_id` | - |
| unique | `landing_page_id`, `channel`, `text_version` | One consent text of one landing page, and no second one with the same channel and text version |

### `marketing.landing_page_form_field`

One field of a landing page form.

- **Entities:** [E-F5-13](../../../02-functional/f05-social-media/data/e-f05-13-landing-page-and-form.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `landing_page_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `lead_field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.landing_page`](#marketinglanding_page) (`id`), deleted with it | `landing_page_id` | - |
| unique | `landing_page_id`, `position` | The landing page form field rows of one landing page, in order |

### `marketing.marketing_card`

A card campaign: the template, the segment, the merge fields and the cards generated from them, each with its tracked link (D524).

- **Entities:** [E-F5-21](../../../02-functional/f05-social-media/data/e-f05-21-marketing-card.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Filtered without an index:** date of generation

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
| `template_id` | `uuid` | no | - |
| `segment_id` | `uuid` | no | - |
| `channel` | `text` | no | one of `email`, `sms`, `post`, `export`; default `export`; one of the four |
| `cards_generated` | `numeric(19,6)` | yes | 0 or more; default `0`; Filled once after the document is frozen, then never changed |
| `generic_cards` | `integer` | yes | 0 or more; default `0`; Filled once after the document is frozen, then never changed |
| `expiry_on` | `date` | yes | after today |
| `state` | `text` | no | one of `draft`, `ready`, `sent`, `withdrawn`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.brand_asset`](#marketingbrand_asset) (`id`) | `template_id` | - |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `segment_id` | - |
| unique | `name` | One marketing card by its name, and no second one with it |
| index | `template_id`, `id` | The marketing card rows of one template, the newest first, and the deletion of that record |
| index | `segment_id`, `id` | The marketing card rows of one segment, the newest first, and the deletion of that record |
| index | `state`, `id` | The marketing card rows filtered by state, the newest first |

### `marketing.marketing_card_file`

One file of cards generated from a template.

- **Entities:** [E-F5-21](../../../02-functional/f05-social-media/data/e-f05-21-marketing-card.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name, template, segment, state, date of generation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `marketing_card_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; cards generated from a template, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.marketing_card`](#marketingmarketing_card) (`id`), deleted with it | `marketing_card_id` | - |
| unique | `marketing_card_id`, `position` | The marketing card file rows of one marketing card, in order |

### `marketing.marketing_card_merge_field`

One merge field of a marketing card.

- **Entities:** [E-F5-21](../../../02-functional/f05-social-media/data/e-f05-21-marketing-card.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `marketing_card_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.marketing_card`](#marketingmarketing_card) (`id`), deleted with it | `marketing_card_id` | - |
| unique | `marketing_card_id`, `position` | The marketing card merge field rows of one marketing card, in order |

### `marketing.post`

A post prepared once and published on several networks.

- **Entities:** [E-F5-01](../../../02-functional/f05-social-media/data/e-f05-01-post.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `to-approve`, `scheduled`
- **Filtered without an index:** network

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `happened_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `draft`, `to-approve`, `scheduled`, `published`, `held`, `refused`; default `draft` |
| `origin` | `text` | no | one of `manual`, `ai`, `automatic`; default `manual` |
| `trigger_event_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.trigger_event`](#marketingtrigger_event) (`id`) | `trigger_event_id` | - |
| index, where `trigger_event_id is not null` | `trigger_event_id`, `happened_at`, `id` | The post rows of one trigger event, by date, and the deletion of that record |
| index | `happened_at`, `id` | The post list by date, page by page |

### `marketing.post_media`

The media of one post, one row per file.

- **Entities:** [E-F5-01](../../../02-functional/f05-social-media/data/e-f05-01-post.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `post_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; media file of a post, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.post`](#marketingpost) (`id`), deleted with it | `post_id` | - |
| unique | `post_id`, `position` | The post media rows of one post, in order |

### `marketing.post_network`

The networks of one post, one row each.

- **Entities:** [E-F5-01](../../../02-functional/f05-social-media/data/e-f05-01-post.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `post_id` | `uuid` | no | - |
| `network_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `post_id`, `network_id` | The network rows of one post, each once |
| foreign key to [`marketing.post`](#marketingpost) (`id`), deleted with it | `post_id` | - |
| foreign key to [`marketing.social_account`](#marketingsocial_account) (`id`) | `network_id` | - |
| index | `network_id`, `post_id` | The post rows of one network: the same link, read from the other side |

### `marketing.post_text`

The text of the post on one network, within the limit of that network.

- **Entities:** [E-F5-01](../../../02-functional/f05-social-media/data/e-f05-01-post.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `post_id` | `uuid` | no | - |
| `network` | `text` | no | 1 to 40 characters; proposed |
| `text` | `text` | no | 1 to 65,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.post`](#marketingpost) (`id`), deleted with it | `post_id` | - |
| unique | `post_id`, `network` | One text of one post, and no second one with the same network |

### `marketing.postal_campaign`

A postal mailing: the letter, the segment, the contacts left out, the cost and the posting (D524).

- **Entities:** [E-F5-25](../../../02-functional/f05-social-media/data/e-f05-25-postal-campaign.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** cost (row-level security keeps PostgreSQL from using an index on a decimal number)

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
| `letter_id` | `uuid` | no | - |
| `segment_id` | `uuid` | no | - |
| `letters_planned` | `integer` | yes | 0 or more; default `0` |
| `cost` | `numeric(19,4)` | yes | within the campaign budget. Filled once after the document is frozen, then never changed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `posting_on` | `date` | no | a working day after today |
| `posted` | `integer` | yes | 0 or more; default `0`; Still moves after the document is frozen |
| `returned` | `integer` | yes | 0 or more; Still moves after the document is frozen |
| `state` | `text` | no | one of `draft`, `approved`, `sent`, `cancelled`, `posted`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `campaign_budget_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; mailing file sent to the print partner, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.brand_asset`](#marketingbrand_asset) (`id`) | `letter_id` | - |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `segment_id` | - |
| foreign key to [`marketing.campaign_budget`](#marketingcampaign_budget) (`id`) | `campaign_budget_id` | - |
| unique | `name` | One postal campaign by its name, and no second one with it |
| index | `letter_id`, `posting_on`, `id` | The postal campaign rows of one letter, by date, and the deletion of that record |
| index | `segment_id`, `posting_on`, `id` | The postal campaign rows of one segment, by date, and the deletion of that record |
| index, where `campaign_budget_id is not null` | `campaign_budget_id`, `posting_on`, `id` | The postal campaign rows of one campaign budget, by date, and the deletion of that record |
| index | `state`, `posting_on`, `id` | The postal campaign rows filtered by state, by date |
| index | `posting_on`, `id` | The postal campaign list by date, page by page |

### `marketing.postal_campaign_contacts_left_out`

The contacts left out of one postal campaign, in order.

- **Entities:** [E-F5-25](../../../02-functional/f05-social-media/data/e-f05-25-postal-campaign.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `postal_campaign_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `contact_id` | `uuid` | yes | - |
| `reason` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.postal_campaign`](#marketingpostal_campaign) (`id`), deleted with it | `postal_campaign_id` | - |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `contact_id` | - |
| unique | `postal_campaign_id`, `position` | The postal campaign contacts left out rows of one postal campaign, in order |
| index, where `contact_id is not null` | `contact_id`, `id` | The postal campaign contacts left out rows of one contact, the newest first, and the deletion of that record |

### `marketing.push_campaign`

A push campaign: the message, the segment, the send time and the counts (D524).

- **Entities:** [E-F5-23](../../../02-functional/f05-social-media/data/e-f05-23-push-campaign.md)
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
| `name` | `text` | no | 1 to 200 characters; unique per company |
| `title` | `text` | no | 1 to 50 characters; at most 50 characters |
| `text` | `text` | no | 1 to 140 characters; at most 140 characters |
| `tracked_link_id` | `uuid` | yes | - |
| `segment_id` | `uuid` | no | - |
| `send_at` | `timestamptz` | no | default `now()`; in the future when scheduled |
| `devices_reached` | `integer` | yes | 0 or more; default `0`; Filled once after the document is frozen, then never changed |
| `devices_left_out` | `integer` | yes | 0 or more; default `0`; Filled once after the document is frozen, then never changed |
| `delivered` | `integer` | yes | 0 or more; default `0`; Still moves after the document is frozen |
| `opened` | `integer` | yes | 0 or more; Still moves after the document is frozen |
| `clicked` | `integer` | yes | 0 or more; Still moves after the document is frozen |
| `state` | `text` | no | one of `draft`, `queued`, `sent`, `cancelled`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.tracked_link`](#marketingtracked_link) (`id`) | `tracked_link_id` | - |
| foreign key to [`marketing.contact_segment`](#marketingcontact_segment) (`id`) | `segment_id` | - |
| unique | `name` | One push campaign by its name, and no second one with it |
| index, where `tracked_link_id is not null` | `tracked_link_id`, `send_at`, `id` | The push campaign rows of one tracked link, by date, and the deletion of that record |
| index | `segment_id`, `send_at`, `id` | The push campaign rows of one segment, by date, and the deletion of that record |
| index | `state`, `send_at`, `id` | The push campaign rows filtered by state, by date |
| index | `send_at`, `id` | The push campaign list by date, page by page |

### `marketing.push_device`

A device of a contact that receives push messages.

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
| `contact_id` | `uuid` | no | proposed |
| `label` | `text` | no | 1 to 200 characters; proposed |
| `reachable` | `boolean` | no | default `true`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.contact`](#marketingcontact) (`id`) | `contact_id` | - |
| index | `contact_id`, `id` | The push device rows of one contact, the newest first, and the deletion of that record |

### `marketing.referral`

A referral: who recommended, who was recommended, the order it produced and the reward (D524).

- **Entities:** [E-F5-22](../../../02-functional/f05-social-media/data/e-f05-22-referral.md)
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
| `referrer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `friend_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `order_id` | `uuid` | yes | the id of [`sales.sales_order`](sales.md#salessales_order) |
| `code` | `text` | no | 1 to 200 characters; unique |
| `reward_text` | `text` | yes | 1 to 200 characters; at most the programme's reward |
| `reward_amount` | `numeric(19,4)` | yes | at most the programme's reward |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `paid_on` | `date` | yes | the date of the payment that earned it |
| `held_reason` | `text` | yes | 1 to 10,000 characters; set when marketing must check |
| `state` | `text` | no | one of `pending`, `earned`, `rejected`, `reversed`; default `pending` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `customer_payment_id` | `uuid` | yes | the id of [`sales.customer_payment`](sales.md#salescustomer_payment) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One referral by its code, and no second one with it |
| index | `referrer_id`, `id` | The referral rows of one referrer, the newest first |
| index | `friend_id`, `id` | The referral rows of one friend, the newest first |
| index, where `order_id is not null` | `order_id`, `id` | The referral rows of one order, the newest first |
| index | `state`, `id` | The referral rows filtered by state, the newest first |

### `marketing.registration_event`

An event with registrations.

- **Entities:** [E-F5-07](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md)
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
| `starts_at` | `timestamptz` | no | - |
| `ends_at` | `timestamptz` | yes | check `ends_at >= starts_at` |
| `place` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `draft`, `planned`, `published`, `approved`, `cancelled`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The registration event list in the order of the name, accents and case as people expect |
| index | `starts_at`, `id` | The registration event list by date, page by page |

### `marketing.registration_event_attendee`

The attendees of one registration event, one row each.

- **Entities:** [E-F5-07](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `registration_event_id` | `uuid` | no | - |
| `attendee_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `registration_event_id`, `attendee_id` | The attendee rows of one registration event, each once |
| foreign key to [`marketing.registration_event`](#marketingregistration_event) (`id`), deleted with it | `registration_event_id` | - |
| foreign key to [`marketing.contact`](#marketingcontact) (`id`) | `attendee_id` | - |
| index | `attendee_id`, `registration_event_id` | The registration event rows of one attendee: the same link, read from the other side |

### `marketing.registration_event_ticket`

One kind of ticket.

- **Entities:** [E-F5-07](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `registration_event_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 255 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | 0 or more; default `0` |
| `capacity` | `integer` | yes | more than 0 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.registration_event`](#marketingregistration_event) (`id`), deleted with it | `registration_event_id` | - |
| unique | `registration_event_id`, `position` | The registration event ticket rows of one registration event, in order |

### `marketing.social_account`

A company account on a network (UC-F5-07).

- **Entities:** [E-F5-02](../../../02-functional/f05-social-media/data/e-f05-02-social-account.md)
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
| `network` | `text` | no | one of `linkedin`, `facebook`, `instagram`, `x`, `youtube`, `tiktok`, `mastodon`, `bluesky`, `threads`, `google-business-profile` |
| `page` | `text` | no | 1 to 200 characters |
| `app` | `text` | no | one of `shared`, `own`; default `shared`; D250 |
| `credential_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. D240 |
| `approval` | `boolean` | no | default `true` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `network`, `id` | The social account rows filtered by network, the newest first |

### `marketing.social_message`

A comment, mention or message in the inbox (BR-F5-05).

- **Entities:** [E-F5-04](../../../02-functional/f05-social-media/data/e-f05-04-social-message.md)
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
| `network` | `text` | no | one of `linkedin`, `facebook`, `instagram`, `x`, `youtube`, `tiktok`, `mastodon`, `bluesky`, `threads`, `google-business-profile` |
| `kind` | `text` | no | one of `comment`, `mention`, `message` |
| `sender` | `text` | no | 1 to 200 characters; personal data |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `state` | `text` | no | one of `new`, `answered`, `turned-into-a-request`, `hidden`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `network`, `id` | The social message rows filtered by network, the newest first |

### `marketing.survey`

A survey or live poll.

- **Entities:** [E-F5-08](../../../02-functional/f05-social-media/data/e-f05-08-survey.md)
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
| `mode` | `text` | no | one of `link`, `live-session`; default `link` |
| `state` | `text` | no | one of `draft`, `sent`, `closed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `marketing.survey_question`

One question of a survey, in order.

- **Entities:** [E-F5-08](../../../02-functional/f05-social-media/data/e-f05-08-survey.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `survey_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `condition` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.survey`](#marketingsurvey) (`id`), deleted with it | `survey_id` | - |
| unique | `survey_id`, `position` | The survey question rows of one survey, in order |

### `marketing.ticket_type`

What can be sold for an event: sessions, ticket types, prices, quotas per channel and seats.

- **Entities:** [E-F5-11](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** event

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `registration_event_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | - |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100 |
| `state` | `text` | no | one of `draft`, `on-sale`, `closed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.registration_event`](#marketingregistration_event) (`id`), deleted with it | `registration_event_id` | - |
| unique | `registration_event_id`, `position` | The ticket type rows of one registration event, in order |

### `marketing.ticket_type_quota`

The places that one channel may sell.

- **Entities:** [E-F5-11](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `ticket_type_id` | `uuid` | no | - |
| `channel` | `text` | no | 1 to 40 characters; proposed |
| `places` | `integer` | no | 0 or more; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.ticket_type`](#marketingticket_type) (`id`), deleted with it | `ticket_type_id` | - |
| unique | `ticket_type_id`, `channel` | One quota of one ticket type, and no second one with the same channel |

### `marketing.ticket_type_seat`

One seat of the map.

- **Entities:** [E-F5-11](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `ticket_type_id` | `uuid` | no | - |
| `category` | `text` | no | 1 to 200 characters; proposed |
| `row_label` | `text` | no | 1 to 20 characters; proposed |
| `seat_number` | `integer` | no | 1 or more; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.ticket_type`](#marketingticket_type) (`id`), deleted with it | `ticket_type_id` | - |
| unique | `ticket_type_id`, `row_label`, `seat_number` | One seat of one ticket type, and no second one with the same row label and seat number |

### `marketing.ticket_type_session`

One date of the event.

- **Entities:** [E-F5-11](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `ticket_type_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `starts_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`marketing.ticket_type`](#marketingticket_type) (`id`), deleted with it | `ticket_type_id` | - |
| unique | `ticket_type_id`, `position` | The ticket type session rows of one ticket type, in order |

### `marketing.tracked_link`

A tracked address that counts clicks and attributes leads and orders.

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
| `target_address` | `text` | no | 1 to 1,000 characters; proposed |
| `click_count` | `integer` | no | default `0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `marketing.trigger_event`

The trigger event the flow charts name with the words "Event" (FL-F5-02). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F5-19](../../../02-functional/f05-social-media/data/e-f05-19-trigger-event.md)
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
| `origin` | `text` | no | one of `internal`, `external`; default `internal`; one of the two |
| `source` | `text` | yes | one of `capability`, `webhook`, `feed`, `connected-account`; a capability of SimpleERP for an internal event, a connected source for an external one |
| `fields_carried` | `text[]` | no | 200 values at most; default `{}`; the fields a template may use |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The trigger event of one name: never two |

### `marketing.waiting_list`

The waiting list the flow charts name with the words "Waiting list" (FL-F5-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F5-20](../../../02-functional/f05-social-media/data/e-f05-20-waiting-list.md)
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
| `event_id` | `uuid` | yes | - |
| `session_id` | `uuid` | yes | - |
| `opened_at` | `timestamptz` | yes | when the last place or quota is taken |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_waiting_list, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`marketing.registration_event`](#marketingregistration_event) (`id`) | `event_id` | - |
| foreign key to [`marketing.ticket_type`](#marketingticket_type) (`id`) | `session_id` | - |
| index, where `event_id is not null` | `event_id`, `id` | The waiting list rows of one event, the newest first, and the deletion of that record |
| index, where `session_id is not null` | `session_id`, `id` | The waiting list rows of one session, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The waiting list list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The waiting list rows filtered by state, the newest first |
| index, gin | `search` | Search of the waiting list rows by the words of name |

### `marketing.waiting_list_people_waiting`

The people waiting of one waiting list, one row each.

- **Entities:** [E-F5-20](../../../02-functional/f05-social-media/data/e-f05-20-waiting-list.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `waiting_list_id` | `uuid` | no | - |
| `people_waiting_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `waiting_list_id`, `people_waiting_id` | The people waiting rows of one waiting list, each once |
| foreign key to [`marketing.waiting_list`](#marketingwaiting_list) (`id`), deleted with it | `waiting_list_id` | - |
| foreign key to [`marketing.contact`](#marketingcontact) (`id`) | `people_waiting_id` | - |
| index | `people_waiting_id`, `waiting_list_id` | The waiting list rows of one people waiting: the same link, read from the other side |

### `marketing.whatsapp_template`

A message template submitted to WhatsApp for sending outside the 24-hour window.

- **Entities:** [E-F5-14](../../../02-functional/f05-social-media/data/e-f05-14-whatsapp-template.md)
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
| `text` | `text` | no | 1 to 10,000 characters |
| `status` | `text` | no | one of `draft`, `submitted`, `approved`, `refused`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The whatsapp template list in the order of the name, accents and case as people expect |

---

⬅️ [Maps](maps.md) · ⬆️ [Up](README.md) · ➡️ [Meetings](meetings.md)
