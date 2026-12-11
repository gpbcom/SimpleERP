🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🌐 Websites

# 🌐 Websites: the tables of `websites`

**Status:** ✅ specified

The 21 tables of the schema `websites`, with their columns, keys and indexes. The entities they hold are on
[Websites](../services/websites.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `websites.accessibility_statement`

The accessibility statement of a hosted site, the page that holds its accessibility information: the requirements that apply and how the site meets them, which the law asks (CR-FR-222), then the standard, the level reached, the known gaps, the contact and the dates, which SimpleERP adds D537. It holds what the law asks in two fields of their own, as UC-F18-30 and BR-F18-24 say. It differs from the publication check report (E-F18-10 Publication check report), which is one run of checks, not the public statement.

- **Entities:** [E-F18-22](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-22-accessibility-statement.md)
- **Kind:** `document`
- **Database:** websites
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
| `site_id` | `uuid` | no | the id of [`shop.website`](shop.md#shopwebsite) |
| `requirements_that_apply` | `text[]` | no | 200 values at most; default `{}`; the accessibility requirements of the country pack for this service |
| `standard` | `text` | no | 1 to 200 characters; the standard of the country pack |
| `level` | `text` | no | one of `accessible`, `partly-accessible`, `not-accessible`; one of the three |
| `checked_on` | `date` | no | not in the future |
| `contact` | `text` | no | 3 to 320 characters; a monitored address |
| `text` | `text` | no | 1 to 10,000 characters; the statement as published |
| `address` | `text` | yes | 1 to 1,000 characters |
| `state` | `text` | no | one of `draft`, `published`, `outdated`, `replaced`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the accessibility statement of a hosted site, as published, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's accessibility statement rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `site_id`, `checked_on`, `id` | The accessibility statement rows of one site, by date |
| index | `company_id`, `level`, `checked_on`, `id` | The accessibility statement rows filtered by level, by date |
| index | `company_id`, `state`, `checked_on`, `id` | The accessibility statement rows filtered by state, by date |
| index | `company_id`, `checked_on`, `id` | The accessibility statement list by date, page by page |

### `websites.accessibility_statement_gap`

The gaps of one accessibility statement, in order.

- **Entities:** [E-F18-22](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-22-accessibility-statement.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accessibility_statement_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | yes | 1 to 10,000 characters |
| `reason` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`websites.accessibility_statement`](#websitesaccessibility_statement) (`company_id`, `id`), deleted with it | `company_id`, `accessibility_statement_id` | - |
| unique | `company_id`, `accessibility_statement_id`, `position` | The accessibility statement gap rows of one accessibility statement, in order |

### `websites.accessibility_statement_requirement_met`

How the site meets one requirement that applies.

- **Entities:** [E-F18-22](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-22-accessibility-statement.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accessibility_statement_id` | `uuid` | no | - |
| `requirement` | `text` | no | 1 to 200 characters; proposed |
| `how_it_is_met` | `text` | no | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`websites.accessibility_statement`](#websitesaccessibility_statement) (`company_id`, `id`), deleted with it | `company_id`, `accessibility_statement_id` | - |
| unique | `accessibility_statement_id`, `requirement` | One requirement met of one accessibility statement, and no second one with the same requirement |
| index | `company_id`, `accessibility_statement_id`, `id` | The accessibility statement requirement met rows of one accessibility statement, the newest first, and the deletion of that record |

### `websites.audience_figure`

Consented audience and search figures.

- **Entities:** [E-F18-11](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-11-audience-figure.md)
- **Kind:** `computed`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `site_id` | `uuid` | no | the id of [`shop.website`](shop.md#shopwebsite) |
| `starts_on` | `date` | no | BR-F18-14 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F18-14 |
| `visits` | `integer` | no | BR-F18-14; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's audience figure rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `starts_on`, `id` | The audience figure list by date, page by page |

### `websites.audience_figure_top_page`

One of the most read pages.

- **Entities:** [E-F18-11](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-11-audience-figure.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `audience_figure_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `address` | `text` | no | 1 to 2,000 characters |
| `visit_count` | `integer` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`websites.audience_figure`](#websitesaudience_figure) (`company_id`, `id`), deleted with it | `company_id`, `audience_figure_id` | - |
| unique | `company_id`, `audience_figure_id`, `position` | The audience figure top page rows of one audience figure, in order |

### `websites.contact_message`

A message from the contact form.

- **Entities:** [E-F18-04](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-04-contact-message.md)
- **Kind:** `record`
- **Database:** websites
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
| `name` | `text` | no | 1 to 200 characters; personal data; proposed |
| `email` | `text` | no | 3 to 320 characters; personal data |
| `message` | `text` | no | 1 to 10,000 characters; personal data |
| `marketing_consent` | `boolean` | no | default `false`; personal data |
| `state` | `text` | no | one of `sent`, `held`, `lost`; default `sent` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's contact message rows, the newest first; and the foreign keys that name the company |

### `websites.contact_message_custom_field_value`

One value of one custom field of one contact message. A list has one row per value.

- **Entities:** [E-F18-04](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-04-contact-message.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(text_value, number_value, yes_value, date_value, record_value, latitude, s3_url) = 1`, one value a row, in the column of the type of its field
- **Check:** `num_nulls(latitude, longitude) in (0, 2)`, a place has its latitude and its longitude
- **Check:** `num_nulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, a file has its address, its size and its hash
- **Check:** `currency is null or number_value is not null`, a currency goes with an amount

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `contact_message_id` | `uuid` | no | - |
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
| foreign key to [`websites.contact_message`](#websitescontact_message) (`company_id`, `id`), deleted with it | `company_id`, `contact_message_id` | - |
| unique | `contact_message_id`, `custom_field_id`, `place` | One custom field value of one contact message, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `contact_message_id` | A list of contact message rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `contact_message_id` | A list of contact message rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `contact_message_id` | A list of contact message rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `contact_message_id` | A list of contact message rows filtered or sorted on a custom field, by linked record |
| index | `company_id`, `contact_message_id`, `id` | The contact message custom field value rows of one contact message, the newest first, and the deletion of that record |

### `websites.dns_record`

A record of the zone.

- **Entities:** [E-F18-08](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-08-dns-record.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `domain_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `type` | `text` | no | 1 to 200 characters; BR-F18-11, BR-F18-12; proposed |
| `name` | `text` | no | 1 to 200 characters; BR-F18-11, BR-F18-12; proposed |
| `value` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`websites.domain`](#websitesdomain) (`company_id`, `id`), deleted with it | `company_id`, `domain_id` | - |
| unique | `company_id`, `domain_id`, `position` | The dns record rows of one domain, in order |

### `websites.domain`

A domain held or connected.

- **Entities:** [E-F18-07](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-07-domain.md)
- **Kind:** `record`
- **Database:** websites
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
| `name` | `text` | no | 1 to 200 characters; BR-F18-10; proposed |
| `registrar` | `text` | no | 1 to 200 characters |
| `auto_renew` | `boolean` | no | default `true` |
| `holder` | `text` | no | 1 to 255 characters; the person or company the registrar names |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's domain rows, the newest first; and the foreign keys that name the company |
| unique | `name` | One domain by its name, and no second one with it |

### `websites.job_posting`

An opening posted on a channel.

- **Entities:** [E-F18-05](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-05-job-posting.md)
- **Kind:** `record`
- **Database:** websites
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
| `opening_id` | `uuid` | no | the id of [`hr.job_position`](hr.md#hrjob_position) |
| `channel` | `text` | no | 1 to 200 characters; BR-F18-07; proposed |
| `status` | `text` | no | one of `checked`, `live`, `blocked`; default `checked`; proposed |
| `posted_on` | `date` | no | BR-F18-07 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's job posting rows, the newest first, page by page |
| index | `company_id`, `posted_on`, `id` | The job posting list by date, page by page |

### `websites.mailbox`

A mailbox or a shared address on the company's domain.

- **Entities:** [E-F18-15](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-15-mailbox.md)
- **Kind:** `record`
- **Database:** websites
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
| `address` | `text` | no | 3 to 320 characters; on the domain, unique; personal data |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `kind` | `text` | no | one of `personal`, `shared`, `forward`; default `personal` |
| `size` | `integer` | no | as the hosted offer sets |
| `status` | `text` | no | one of `active`, `forwarding`, `closed`; default `active` |
| `domain_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`websites.domain`](#websitesdomain) (`company_id`, `id`) | `company_id`, `domain_id` | - |
| unique | `address` | One mailbox by its address, and no second one with it |
| index | `company_id`, `id` | One company's mailbox rows, the newest first, page by page |
| index, where `domain_id is not null` | `company_id`, `domain_id`, `id` | The mailbox rows of one domain, the newest first, and the deletion of that record |
| index | `company_id`, `address`, `id` | The mailbox rows filtered by address, the newest first |
| index | `company_id`, `owner_id`, `id` | The mailbox rows of one owner, the newest first |
| index | `company_id`, `status`, `id` | The mailbox rows filtered by status, the newest first |

### `websites.page_audience`

Who may read a page of a hosted site: the audience of a members-only page, its indexing state and its reads D537. It differs from the page (E-F18-02 Page), which holds the content: the audience says who may see it.

- **Entities:** [E-F18-23](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-23-page-audience.md)
- **Kind:** `record`
- **Database:** websites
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
| `page_id` | `uuid` | no | the id of [`shop.web_page`](shop.md#shopweb_page) |
| `audience` | `text` | no | one of `all-customers`, `group`, `named-people`; default `all-customers`; one of the three |
| `indexed` | `boolean` | no | default `false`; always no |
| `in_sitemap` | `boolean` | no | default `false`; always no |
| `reads_over_30_days` | `integer` | yes | default `0`; counted per member, shown as a total |
| `live_since_on` | `date` | yes | set at approval |
| `state` | `text` | no | one of `draft`, `live`, `withdrawn`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's page audience rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `page_id`, `live_since_on`, `id` | The page audience rows of one page, by date |
| index | `company_id`, `audience`, `live_since_on`, `id` | The page audience rows filtered by audience, by date |
| index | `company_id`, `state`, `live_since_on`, `id` | The page audience rows filtered by state, by date |
| index | `company_id`, `live_since_on`, `id` | The page audience list by date, page by page |

### `websites.page_audience_group_or_person`

The group or people of one page audience, one row each.

- **Entities:** [E-F18-23](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-23-page-audience.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `page_audience_id` | `uuid` | no | - |
| `group_or_person_id` | `uuid` | no | the id of [`identity.portal_account`](identity.md#identityportal_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `page_audience_id`, `group_or_person_id` | The group or person rows of one page audience, each once |
| foreign key to [`websites.page_audience`](#websitespage_audience) (`company_id`, `id`), deleted with it | `company_id`, `page_audience_id` | - |
| index | `company_id`, `group_or_person_id`, `page_audience_id` | The page audience rows of one group or person: the same link, read from the other side |
| index | `company_id`, `page_audience_id` | The page audience group or person rows of one page audience, the newest first, and the deletion of that record |

### `websites.page_test`

A test of two versions of one page of a hosted site, with its goal, its figures and its result D537. It differs from the A/B test of F5 (E-F5-16 A/B test), which tests posts, emails and messages, not the pages of the site.

- **Entities:** [E-F18-20](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-20-page-test.md)
- **Kind:** `record`
- **Database:** websites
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
| `page_id` | `uuid` | no | the id of [`shop.web_page`](shop.md#shopweb_page) |
| `goal` | `text` | no | one of `form-sent`, `click`, `next-page`; default `form-sent`; one of the three |
| `split_percent` | `integer` | no | 10 to 90; default `50` |
| `starts_on` | `date` | yes | set at the start |
| `ends_on` | `date` | no | after the start, at most 8 weeks later |
| `visitors_per_version` | `numeric(19,6)` | yes | default `0`; counted with consent only |
| `goals_per_version` | `numeric(19,6)` | yes | default `0`; counted with consent only |
| `significance_percent` | `numeric(19,6)` | yes | computed |
| `winner` | `text` | yes | one of `a`, `b`, `none`; set at the end |
| `state` | `text` | no | one of `draft`, `running`, `paused`, `ended`, `applied`, `dropped`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `company_id`, `id` | One company's page test rows, the newest first; and the foreign keys that name the company |
| index | `company_id`, `page_id`, `starts_on`, `id` | The page test rows of one page, by date |
| index | `company_id`, `goal`, `starts_on`, `id` | The page test rows filtered by goal, by date |
| index | `company_id`, `state`, `starts_on`, `id` | The page test rows filtered by state, by date |
| index | `company_id`, `winner`, `starts_on`, `id` | The page test rows filtered by winner, by date |
| index | `company_id`, `starts_on`, `id` | The page test list by date, page by page |

### `websites.page_test_version_b_value`

One value of the version b of one page test, so that the document is built back exactly.

- **Entities:** [E-F18-20](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-20-page-test.md)
- **Kind:** `line`
- **Database:** websites
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `page_test_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`websites.page_test`](#websitespage_test) (`company_id`, `id`), deleted with it | `company_id`, `page_test_id` | - |
| unique | `page_test_id`, `path` | One version b value of one page test, and no second one with the same path |
| index | `company_id`, `page_test_id`, `id` | The page test version b value rows of one page test, the newest first, and the deletion of that record |

### `websites.publication_check`

Results of the publication checks.

- **Entities:** [E-F18-10](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-10-publication-check-report.md)
- **Kind:** `entry`
- **Database:** websites
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `site_version` | `text` | no | 1 to 200 characters; BR-F18-04; proposed |
| `check_name` | `text` | no | one of `links`, `forms`, `mobile-and-desktop`, `accessibility`, `speed`, `legal-notices`, `cookie-banner`, `careers`, `contact`, `dns`, `certificate` |
| `result` | `text` | no | 1 to 200 characters; BR-F18-04; proposed |
| `website_id` | `uuid` | yes | the id of [`shop.website`](shop.md#shopwebsite) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's publication check rows, the newest first, page by page |

### `websites.sector_template`

A set of page designs for a sector with the mandatory information each page must show.

- **Entities:** [E-F18-17](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-17-sector-template.md)
- **Kind:** `reference`
- **Database:** websites
- **Service user may:** read
- **Filtered without an index:** sector

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `sector_pack_id` | `uuid` | no | the id of [`store.store_listing`](store.md#storestore_listing) |
| `pages` | `text[]` | no | 1 to 200 values |
| `mandatory` | `text[]` | no | 1 to 200 values |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `websites.site_visit`

One visit of a consenting visitor to the hosted site, with its pages and source, anonymous until the visitor identifies themselves D537. It differs from the audience figure (E-F18-11 Audience figure), which is a total that holds no visitor.

- **Entities:** [E-F18-21](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-21-visit.md)
- **Kind:** `record`
- **Database:** websites
- **Service user may:** read, add, change, delete
- **Filtered without an index:** page, visit date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()`; proposed |
| `created_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `changed_at` | `timestamptz` | no | default `now()`; proposed |
| `changed_by` | `uuid` | yes | the user, the key of identity.user_account; proposed |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused; proposed |
| `visitor_number` | `integer` | no | random, tied to a device; personal data |
| `site_id` | `uuid` | no | the id of [`shop.website`](shop.md#shopwebsite) |
| `pages_seen` | `text[]` | no | 200 values at most; default `{}`; pages of the site; personal data |
| `source` | `text` | no | one of `search`, `link`, `campaign`, `direct`; default `direct`; one of the four |
| `visited_at` | `timestamptz` | no | not in the future |
| `consent_given_at` | `timestamptz` | no | before the first visit saved |
| `contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact); personal data |
| `erase_on` | `date` | no | consent date plus the retention |
| `state` | `text` | no | one of `anonymous`, `identified`, `erased`; default `anonymous` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's site visit rows, the newest first, page by page |
| index | `company_id`, `visitor_number`, `id` | The site visit rows filtered by visitor number, the newest first |
| index, where `contact_id is not null` | `company_id`, `contact_id`, `id` | The site visit rows of one contact, the newest first |
| index | `company_id`, `source`, `id` | The site visit rows filtered by source, the newest first |
| index | `company_id`, `state`, `id` | The site visit rows filtered by state, the newest first |

### `websites.spam_hold`

A form message kept aside as suspected spam, with why.

- **Entities:** [E-F18-16](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-16-spam-hold.md)
- **Kind:** `record`
- **Database:** websites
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
| `form_id` | `uuid` | no | the id of [`marketing.landing_page`](marketing.md#marketinglanding_page) |
| `received_at` | `timestamptz` | no | default `now()` |
| `reason` | `text` | no | one of `hidden-field`, `too-fast`, `rate`, `content` |
| `content` | `text` | no | 1 to 10,000 characters; personal data |
| `decision` | `text` | yes | one of `released`, `deleted` |
| `state` | `text` | no | one of `held`, `released`, `deleted`; default `held` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's spam hold rows, the newest first, page by page |
| index | `company_id`, `form_id`, `received_at`, `id` | The spam hold rows of one form, by date |
| index | `company_id`, `reason`, `received_at`, `id` | The spam hold rows filtered by reason, by date |
| index | `company_id`, `received_at`, `id` | The spam hold list by date, page by page |

### `websites.tls_certificate`

A TLS certificate.

- **Entities:** [E-F18-09](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-09-tls-certificate.md)
- **Kind:** `record`
- **Database:** websites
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
| `domain_id` | `uuid` | no | - |
| `issuer` | `text` | no | 1 to 200 characters |
| `expires_on` | `date` | no | BR-F18-13 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`websites.domain`](#websitesdomain) (`company_id`, `id`) | `company_id`, `domain_id` | - |
| index | `company_id`, `id` | One company's tls certificate rows, the newest first, page by page |
| index | `company_id`, `domain_id`, `expires_on`, `id` | The tls certificate rows of one domain, by date, and the deletion of that record |
| index | `company_id`, `expires_on`, `id` | The tls certificate list by date, page by page |

### `websites.uptime_event`

Downtime and renewal events.

- **Entities:** [E-F18-12](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-12-uptime-event.md)
- **Kind:** `entry`
- **Database:** websites
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()`; proposed |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself; proposed |
| `site_id` | `uuid` | no | the id of [`shop.website`](shop.md#shopwebsite) |
| `event` | `text` | no | one of `downtime`, `renewal` |
| `started_at` | `timestamptz` | no | - |
| `ended_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `company_id`, `id` | One company's uptime event rows, the newest first, page by page |
| index | `company_id`, `started_at`, `id` | The uptime event list by date, page by page |

---

⬅️ [Support assistant](support-assistant.md) · ⬆️ [Up](README.md) · ➡️ [SC01 Construction](sc01.md)
