🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🛒 Sales

# 🛒 Sales: the tables of `sales`

**Status:** ✅ specified

The 62 tables of the schema `sales`, with their columns, keys and indexes. The entities they hold are on
[Sales](../services/sales.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `sales.commission_line`

A commission earned or reversed on an invoice for a rep.

- **Entities:** [E-F6-19](../../../02-functional/f06-customers-and-sales/data/e-f06-19-commission-line.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** month

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `rep_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `invoice_id` | `uuid` | no | - |
| `amount` | `numeric(19,4)` | no | personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `statement_month` | `date` | no | check `extract(day from statement_month) = 1` |
| `state` | `text` | no | one of `computed`, `approved`, `paid`; default `computed`; the lifecycle below; a reversal is a new row |
| `commission_plan_id` | `uuid` | yes | - |
| `partner_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| foreign key to [`sales.commission_plan`](#salescommission_plan) (`id`) | `commission_plan_id` | - |
| foreign key to [`sales.partner`](#salespartner) (`id`) | `partner_id` | - |
| index | `invoice_id`, `id` | The commission line rows of one invoice, the newest first, and the deletion of that record |
| index, where `commission_plan_id is not null` | `commission_plan_id`, `id` | The commission line rows of one commission plan, the newest first, and the deletion of that record |
| index, where `partner_id is not null` | `partner_id`, `id` | The commission line rows of one partner, the newest first, and the deletion of that record |
| index | `rep_id`, `id` | The commission line rows of one rep, the newest first |

### `sales.commission_plan`

Targets per rep, team or territory and the commission rules for a period.

- **Entities:** [E-F6-18](../../../02-functional/f06-customers-and-sales/data/e-f06-18-commission-plan-and-target.md)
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
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `base` | `text` | no | one of `paid`, `invoiced`; default `paid` |
| `state` | `text` | no | one of `draft`, `active`, `closed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The commission plan list by date, page by page |

### `sales.commission_plan_rate_and_tier`

One rate of a commission plan.

- **Entities:** [E-F6-18](../../../02-functional/f06-customers-and-sales/data/e-f06-18-commission-plan-and-target.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `commission_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `from_target_percent` | `numeric(9,6)` | no | - |
| `rate_percent` | `numeric(9,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.commission_plan`](#salescommission_plan) (`id`), deleted with it | `commission_plan_id` | - |
| unique | `commission_plan_id`, `position` | The commission plan rate and tier rows of one commission plan, in order |

### `sales.commission_plan_target`

One target of the plan.

- **Entities:** [E-F6-18](../../../02-functional/f06-customers-and-sales/data/e-f06-18-commission-plan-and-target.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(seller_id, department_id, territory) = 1`, a seller, a team or a territory

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `commission_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `seller_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee) |
| `department_id` | `uuid` | yes | the id of [`hr.department`](hr.md#hrdepartment) |
| `territory` | `text` | yes | 1 to 255 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | more than 0 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.commission_plan`](#salescommission_plan) (`id`), deleted with it | `commission_plan_id` | - |
| unique | `commission_plan_id`, `position` | The commission plan target rows of one commission plan, in order |

### `sales.company_identifier`

One identifier of a company, with its scheme, its check and its uses (D525).

- **Entities:** [E-F6-24](../../../02-functional/f06-customers-and-sales/data/e-f06-24-company-identifier.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_id, supplier_id, partner_id) = 1`, company: one of 3 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `customer_id` | `uuid` | yes | - |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `partner_id` | `uuid` | yes | - |
| `scheme` | `text` | no | 1 to 200 characters |
| `value` | `text` | no | 1 to 200 characters; valid for the scheme |
| `checked_on` | `date` | yes | not in the future |
| `check_detail` | `text` | yes | 1 to 10,000 characters |
| `valid_from` | `date` | yes | from before to |
| `ends_on` | `date` | yes | from before to |
| `state` | `text` | no | one of `entered`, `valid`, `invalid`, `retired`; default `entered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `default_for` | `text[]` | no | any of `invoice`, `e-invoice`, `customs`, `filing`; default `{}` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.partner`](#salespartner) (`id`) | `partner_id` | - |
| index, where `customer_id is not null` | `customer_id`, `id` | The company identifier rows of one customer, the newest first, and the deletion of that record |
| index, where `partner_id is not null` | `partner_id`, `id` | The company identifier rows of one partner, the newest first, and the deletion of that record |
| index | `scheme`, `id` | The company identifier rows filtered by scheme, the newest first |
| index | `value`, `id` | The company identifier rows filtered by value, the newest first |
| index | `state`, `id` | The company identifier rows filtered by state, the newest first |

### `sales.credit_limit`

The credit a customer or group may use, and its holds.

- **Entities:** [E-F6-12](../../../02-functional/f06-customers-and-sales/data/e-f06-12-credit-limit.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Credit control list

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `customer_or_group_id` | `uuid` | no | - |
| `overdue_days` | `integer` | yes | default `30` |
| `review_on` | `date` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `limit_amount` | `numeric(19,4)` | no | 0 or more |
| `used_amount` | `numeric(19,4)` | no | 0 or more; default `0` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_or_group_id` | - |
| index | `customer_or_group_id`, `id` | The credit limit rows of one customer or group, the newest first, and the deletion of that record |

### `sales.credit_limit_hold`

One order held by the limit.

- **Entities:** [E-F6-12](../../../02-functional/f06-customers-and-sales/data/e-f06-12-credit-limit.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `credit_limit_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `sales_order_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 1,000 characters |
| `released_at` | `timestamptz` | yes | - |
| `released_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.credit_limit`](#salescredit_limit) (`id`), deleted with it | `credit_limit_id` | - |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`) | `sales_order_id` | - |
| unique | `credit_limit_id`, `position` | The credit limit hold rows of one credit limit, in order |
| index | `sales_order_id`, `id` | The credit limit hold rows of one sales order, the newest first, and the deletion of that record |

### `sales.customer`

A company or person who buys, with its contacts.

- **Entities:** [E-F6-01](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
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
| `name` | `text` | no | 1 to 200 characters; may hold personal data |
| `kind` | `text` | no | one of `company`, `person`; default `company` |
| `siren` | `text` | yes | 1 to 200 characters; 9 digits, checked |
| `price_list_id` | `uuid` | yes | - |
| `reminder_profile_id` | `uuid` | no | - |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_customer, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.price_list`](#salesprice_list) (`id`) | `price_list_id` | - |
| foreign key to [`sales.reminder_profile`](#salesreminder_profile) (`id`) | `reminder_profile_id` | - |
| index | `name collate "und-x-icu"`, `id` | The customer list in the order of the name, accents and case as people expect |
| index, gin | `search` | Search of a customer by the words of the name |
| index, where `price_list_id is not null` | `price_list_id`, `id` | The customer rows of one price list, the newest first, and the deletion of that record |
| index | `reminder_profile_id`, `id` | The customer rows of one reminder profile, the newest first, and the deletion of that record |

### `sales.customer_custom_field_value`

One value of one custom field of one customer. A list has one row per value.

- **Entities:** [E-F6-01](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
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
| `customer_id` | `uuid` | no | - |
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
| foreign key to [`sales.customer`](#salescustomer) (`id`), deleted with it | `customer_id` | - |
| unique | `customer_id`, `custom_field_id`, `place` | One custom field value of one customer, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `customer_id` | A list of customer rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `customer_id` | A list of customer rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `customer_id` | A list of customer rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `customer_id` | A list of customer rows filtered or sorted on a custom field, by linked record |

### `sales.customer_payment`

Money received or refunded.

- **Entities:** [E-F6-06](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md)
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
| `customer_id` | `uuid` | no | - |
| `direction` | `text` | no | one of `received`, `refund`; default `received` |
| `amount` | `numeric(19,4)` | no | more than 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `method` | `text` | no | one of `card`, `wallet`, `sepa-debit`, `transfer`, `cheque`, `cash` |
| `provider_reference` | `text` | yes | 1 to 200 characters; never a card number (BR-F6-02) |
| `mandate_id` | `uuid` | yes | - |
| `bank_line_id` | `uuid` | yes | the id of [`accounting.bank_line`](accounting.md#accountingbank_line) |
| `unallocated_amount` | `numeric(19,4)` | no | the payment less its allocations |
| `state` | `text` | no | one of `unmatched`, `matched`, `failed`, `reversed`; default `unmatched` |
| `received_on` | `date` | no | default `current_date`; proposed |
| `refunded_payment_id` | `uuid` | yes | the payment that a refund gives back; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.direct_debit_mandate`](#salesdirect_debit_mandate) (`id`) | `mandate_id` | - |
| foreign key to [`sales.customer_payment`](#salescustomer_payment) (`id`) | `refunded_payment_id` | - |
| index | `customer_id`, `received_on`, `id` | The customer payment rows of one customer, by date, and the deletion of that record |
| index, where `mandate_id is not null` | `mandate_id`, `received_on`, `id` | The customer payment rows of one mandate, by date, and the deletion of that record |
| index, where `refunded_payment_id is not null` | `refunded_payment_id`, `received_on`, `id` | The customer payment rows of one refunded payment, by date, and the deletion of that record |
| index | `received_on`, `id` | The customer payment list by date, page by page |

### `sales.customer_payment_allocation`

The part of a payment that settles one invoice.

- **Entities:** [E-F6-06](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_payment_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `invoice_id` | `uuid` | no | proposed |
| `amount` | `numeric(19,4)` | no | check `amount <> 0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.customer_payment`](#salescustomer_payment) (`id`), deleted with it | `customer_payment_id` | - |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| unique | `customer_payment_id`, `position` | The customer payment allocation rows of one customer payment, in order |
| index | `invoice_id`, `id` | The customer payment allocation rows of one invoice, the newest first, and the deletion of that record |

### `sales.direct_debit_mandate`

The authorisation of a customer for the company to debit their bank account by SEPA direct debit: its reference, signature, account, scheme and state. It is the legal basis of every debit; the payments it produces are customer payments (E-F6-06). One mandate serves every use that needs a debit: a subscription contract (E-F6-07), a club membership (E-SC18-02 Dues mandate) or a regular gift (E-SC08-07 Debit mandate). Those two sector pages hold only what is special to them and link to this entity, so that a mandate has one page (UC-F6-32).

- **Entities:** [E-F6-29](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** reference is

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `reference` | `text` | no | 1 to 200 characters; unique in the company |
| `customer_id` | `uuid` | no | - |
| `creditor_account_id` | `uuid` | no | the id of [`accounting.bank_account`](accounting.md#accountingbank_account) |
| `scheme` | `text` | no | one of `core`, `business-to-business`; default `core`; business to business only for a business customer |
| `sequence` | `text` | no | one of `first`, `recurrent`, `one-off`, `final`; default `first`; one of the four |
| `used_for_record_type` | `text` | no | 1 to 200 characters; a subscription contract, a club membership or a regular gift of the same customer; proposed |
| `used_for_id` | `text` | no | 1 to 200 characters; a subscription contract, a club membership or a regular gift of the same customer; proposed |
| `signed_at` | `timestamptz` | yes | before the first debit |
| `revoked_on` | `date` | yes | not before the signature |
| `state` | `text` | no | one of `pending`, `active`, `suspended`, `revoked`, `expired`; default `pending` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `debtor_iban_key` | `text` | no | 1 to 256 characters; the entry of the vault that holds the IBAN |
| `debtor_iban_last_digits` | `text` | no | 1 to 4 characters |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the signed mandate, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| unique | `reference` | One direct debit mandate by its reference, and no second one with it |
| index | `customer_id`, `id` | The direct debit mandate rows of one customer, the newest first, and the deletion of that record |
| index | `used_for_id`, `id` | The direct debit mandate rows of one used for, the newest first |
| index | `state`, `id` | The direct debit mandate rows filtered by state, the newest first |

### `sales.formal_notice`

The formal notice the flow charts name with the words "formal notice" (FL-F6-03). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F6-22](../../../02-functional/f06-customers-and-sales/data/e-f06-22-formal-notice.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** title, invoice, date sent

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `customer_id` | `uuid` | no | - |
| `amount_due` | `numeric(19,4)` | no | what is due less any disputed amount (BR-F6-17) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `late_penalties_and_fixed_fee` | `numeric(19,4)` | yes | as the country pack sets them, the fixed fee for business customers only (CR-FR-019) |
| `channel` | `text` | yes | one of `email`, `post`; post when the email bounced |
| `sent_at` | `timestamptz` | yes | not in the future. Filled once after the document is frozen, then never changed |
| `handed_over_to` | `text` | yes | one of `collection-agency`, `court-procedure`; Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `sent`, `handed-over`, `closed`; default `sent` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; formal notice, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| index | `customer_id`, `id` | The formal notice rows of one customer, the newest first, and the deletion of that record |
| index | `state`, `id` | The formal notice rows filtered by state, the newest first |

### `sales.formal_notice_invoice`

The invoices of one formal notice, one row each.

- **Entities:** [E-F6-22](../../../02-functional/f06-customers-and-sales/data/e-f06-22-formal-notice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `formal_notice_id` | `uuid` | no | - |
| `invoice_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `formal_notice_id`, `invoice_id` | The invoice rows of one formal notice, each once |
| foreign key to [`sales.formal_notice`](#salesformal_notice) (`id`), deleted with it | `formal_notice_id` | - |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| index | `invoice_id`, `formal_notice_id` | The formal notice rows of one invoice: the same link, read from the other side |

### `sales.frame_contract`

A frame contract: the agreed prices, the commitment over a period and the balance left (D525).

- **Entities:** [E-F6-25](../../../02-functional/f06-customers-and-sales/data/e-f06-25-frame-contract.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** validity

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | no | 1 to 200 characters; unique |
| `customer_id` | `uuid` | no | - |
| `valid_from` | `date` | no | from before to |
| `ends_on` | `date` | no | from before to |
| `committed_amount` | `numeric(19,4)` | yes | computed from the lines |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `called_off` | `integer` | yes | default `0`; 0 up to the commitment unless approved |
| `balance` | `integer` | yes | committed minus called off |
| `price_above_balance` | `text` | yes | one of `agreed`, `list`; default `list`; one of the two |
| `state` | `text` | no | one of `draft`, `active`, `exhausted`, `expired`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `price_list_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; frame contract, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.price_list`](#salesprice_list) (`id`) | `price_list_id` | - |
| unique | `number` | One frame contract by its number, and no second one with it |
| index | `customer_id`, `id` | The frame contract rows of one customer, the newest first, and the deletion of that record |
| index, where `price_list_id is not null` | `price_list_id`, `id` | The frame contract rows of one price list, the newest first, and the deletion of that record |
| index | `state`, `id` | The frame contract rows filtered by state, the newest first |
| index | `balance`, `id` | The frame contract rows filtered by balance, the newest first |

### `sales.frame_contract_line`

The lines of one frame contract, in order.

- **Entities:** [E-F6-25](../../../02-functional/f06-customers-and-sales/data/e-f06-25-frame-contract.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `frame_contract_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `agreed_price` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `committed_quantity` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.frame_contract`](#salesframe_contract) (`id`), deleted with it | `frame_contract_id` | - |
| unique | `frame_contract_id`, `position` | The frame contract line rows of one frame contract, in order |

### `sales.funder_agreement`

A third party paying part of a beneficiary's services: share, cap and period.

- **Entities:** [E-F6-14](../../../02-functional/f06-customers-and-sales/data/e-f06-14-funder-agreement.md)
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
| `funder_id` | `uuid` | no | - |
| `share_kind` | `text` | no | one of `percent`, `amount` |
| `share_value` | `numeric(19,6)` | no | - |
| `cap_hours` | `numeric(19,6)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `cap_amount` | `numeric(19,4)` | yes | - |
| `cap_period` | `text` | no | one of `month`, `year`, `agreement` |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `format` | `text` | no | one of `chorus-pro`, `funder-file`, `invoice`; default `invoice` |
| `beneficiary_id` | `uuid` | no | - |
| `state` | `text` | no | one of `active`, `expired`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `funder_id` | - |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `beneficiary_id` | - |
| index | `funder_id`, `id` | The funder agreement rows of one funder, the newest first, and the deletion of that record |
| index | `beneficiary_id`, `id` | The funder agreement rows of one beneficiary, the newest first, and the deletion of that record |

### `sales.instalment_plan`

An agreed schedule to pay a balance.

- **Entities:** [E-F6-16](../../../02-functional/f06-customers-and-sales/data/e-f06-16-instalment-plan.md)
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
| `customer_id` | `uuid` | no | - |
| `status` | `text` | no | one of `proposed`, `accepted`, `kept`, `broken`; default `proposed`; kept and broken are final |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| index | `customer_id`, `id` | The instalment plan rows of one customer, the newest first, and the deletion of that record |
| index | `status`, `id` | The instalment plan rows filtered by status, the newest first |

### `sales.instalment_plan_instalment`

One instalment.

- **Entities:** [E-F6-16](../../../02-functional/f06-customers-and-sales/data/e-f06-16-instalment-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `instalment_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `due_on` | `date` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.instalment_plan`](#salesinstalment_plan) (`id`), deleted with it | `instalment_plan_id` | - |
| unique | `instalment_plan_id`, `position` | The instalment plan instalment rows of one instalment plan, in order |

### `sales.instalment_plan_invoice`

The invoices of one instalment plan, one row each.

- **Entities:** [E-F6-16](../../../02-functional/f06-customers-and-sales/data/e-f06-16-instalment-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `instalment_plan_id` | `uuid` | no | - |
| `invoice_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `instalment_plan_id`, `invoice_id` | The invoice rows of one instalment plan, each once |
| foreign key to [`sales.instalment_plan`](#salesinstalment_plan) (`id`), deleted with it | `instalment_plan_id` | - |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| index | `invoice_id`, `instalment_plan_id` | The instalment plan rows of one invoice: the same link, read from the other side |

### `sales.invoice`

An invoice or credit note, numbered without gaps when it is issued. Its state follows what is paid; its e-invoicing status is the platform's answer, and the two never mix.

- **Entities:** [E-F6-05](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Chained:** one per series and year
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
| `number` | `text` | yes | 1 to 200 characters; continuous, never reused, given when the invoice is issued, never to a draft (BR-F6-07). Empty until issued: the number is taken in the transaction that issues the document |
| `customer_id` | `uuid` | no | - |
| `order_id` | `uuid` | yes | - |
| `kind` | `text` | no | one of `deposit`, `progress`, `final`, `credit-note`, `subscription`; default `final` |
| `credited_invoice_id` | `uuid` | yes | - |
| `retention_amount` | `numeric(19,4)` | yes | 5 % when the contract says |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `vat_mention` | `text` | yes | 1 to 200 characters; BR-F6-08 |
| `due_on` | `date` | no | for a business customer, at most the country pack's cap (France: 60 days from the invoice, or 45 days end of month, CR-FR-018) |
| `amount_paid` | `numeric(19,4)` | no | default `0`; the payments and credit notes allocated to it. Still moves after the document is frozen |
| `amount_due` | `numeric(19,4)` | no | totals less the amount paid. Still moves after the document is frozen |
| `e_invoicing_status` | `text` | yes | one of `sent`, `received`, `paid`, `refused` |
| `issued_on` | `date` | yes | proposed |
| `customer_name` | `text` | yes | 1 to 200 characters; the name as it was when issued; proposed |
| `customer_address` | `text` | yes | 1 to 1,000 characters; the address as it was when issued; proposed |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `state` | `text` | no | one of `draft`, `issued`, `partly-paid`, `paid`, `overdue`; default `draft` |
| `chain` | `text` | yes | 1 to 64 characters; the legal sequence: one per series and year |
| `chain_number` | `bigint` | yes | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | yes | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; invoice or credit note, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`) | `order_id` | - |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `credited_invoice_id` | - |
| unique | `number` | One invoice by its number, and no second one with it |
| unique | `chain`, `chain_number` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `state`, `due_on`, `id` | The invoices of one state, the first due first: the unpaid ones to remind |
| index | `customer_id`, `issued_on`, `id` | The invoice rows of one customer, by date, and the deletion of that record |
| index, where `order_id is not null` | `order_id`, `issued_on`, `id` | The invoice rows of one order, by date, and the deletion of that record |
| index, where `credited_invoice_id is not null` | `credited_invoice_id`, `issued_on`, `id` | The invoice rows of one credited invoice, by date, and the deletion of that record |
| index | `issued_on`, `id` | The invoice list by date, page by page |

### `sales.invoice_custom_field_value`

One value of one custom field of one invoice. A list has one row per value.

- **Entities:** [E-F6-05](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md)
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
| `invoice_id` | `uuid` | no | - |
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
| foreign key to [`sales.invoice`](#salesinvoice) (`id`), deleted with it | `invoice_id` | - |
| unique | `invoice_id`, `custom_field_id`, `place` | One custom field value of one invoice, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `invoice_id` | A list of invoice rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `invoice_id` | A list of invoice rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `invoice_id` | A list of invoice rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `invoice_id` | A list of invoice rows filtered or sorted on a custom field, by linked record |

### `sales.invoice_dispute`

A customer's dispute on an invoice or some lines.

- **Entities:** [E-F6-17](../../../02-functional/f06-customers-and-sales/data/e-f06-17-invoice-dispute.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** customer

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `invoice_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 10,000 characters |
| `outcome` | `text` | yes | one of `credit-note`, `rejected`, `mixed` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `disputed_amount` | `numeric(19,4)` | no | more than 0 |
| `state` | `text` | no | one of `open`, `settled`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| index | `invoice_id`, `id` | The invoice dispute rows of one invoice, the newest first, and the deletion of that record |
| index | `state`, `id` | The invoice dispute rows filtered by state, the newest first |

### `sales.invoice_dispute_line`

One line of the invoice in dispute.

- **Entities:** [E-F6-17](../../../02-functional/f06-customers-and-sales/data/e-f06-17-invoice-dispute.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `invoice_dispute_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `invoice_line_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.invoice_dispute`](#salesinvoice_dispute) (`id`), deleted with it | `invoice_dispute_id` | - |
| foreign key to [`sales.invoice_line`](#salesinvoice_line) (`id`) | `invoice_line_id` | - |
| unique | `invoice_dispute_id`, `position` | The invoice dispute line rows of one invoice dispute, in order |
| index | `invoice_line_id`, `id` | The invoice dispute line rows of one invoice line, the newest first, and the deletion of that record |

### `sales.invoice_line`

One line of an invoice.

- **Entities:** [E-F6-05](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line; proposed |
| `description` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | check `quantity <> 0`; default `1`; negative on a credit note; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; the quantity times the price, less the discount; proposed |
| `sales_order_line_id` | `uuid` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`), deleted with it | `invoice_id` | - |
| foreign key to [`sales.sales_order_line`](#salessales_order_line) (`id`) | `sales_order_line_id` | - |
| unique | `invoice_id`, `position` | The invoice line rows of one invoice, in order |
| index, where `sales_order_line_id is not null` | `sales_order_line_id`, `id` | The invoice line rows of one sales order line, the newest first, and the deletion of that record |

### `sales.invoice_tax`

The total of one tax rate of the document.

- **Entities:** [E-F6-05](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; proposed |
| `base_amount` | `numeric(19,4)` | no | proposed |
| `tax_amount` | `numeric(19,4)` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`), deleted with it | `invoice_id` | - |
| unique | `invoice_id`, `position` | The invoice tax rows of one invoice, in order |

### `sales.lead`

The lead the flow charts name with the words "Lead", "leads" (FL-F5-03, FL-F5-05, FL-F5-08, FL-F6-01, FL-F6-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F6-20](../../../02-functional/f06-customers-and-sales/data/e-f06-20-lead.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(post_id, social_message_id, landing_page_id) <= 1`, source record: one of 3 kinds of records
- **Filtered without an index:** title, person assigned, never merged automatically

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `contact_id` | `uuid` | yes | the id of [`marketing.contact`](marketing.md#marketingcontact); personal data |
| `source` | `text` | no | one of `web-form`, `email`, `call`, `social-post`, `import`, `by-hand`; one of the six |
| `post_id` | `uuid` | yes | the id of [`marketing.post`](marketing.md#marketingpost) |
| `social_message_id` | `uuid` | yes | the id of [`marketing.social_message`](marketing.md#marketingsocial_message) |
| `landing_page_id` | `uuid` | yes | the id of [`marketing.landing_page`](marketing.md#marketinglanding_page) |
| `need` | `text` | yes | 1 to 200 characters |
| `budget` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `timing` | `text` | yes | 1 to 200 characters |
| `score` | `integer` | yes | computed from past won leads (S-F6-11) |
| `enrichment_identifier` | `text` | yes | 1 to 200 characters |
| `enrichment_size` | `text` | yes | 1 to 200 characters |
| `enrichment_activity` | `text` | yes | 1 to 200 characters |
| `assigned_to_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `disqualification_reason` | `text` | yes | 1 to 10,000 characters |
| `opportunity_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`, `qualified`, `disqualified`, `converted`; default `active` |
| `customer_id` | `uuid` | yes | when the company is already known |
| `company_name` | `text` | yes | 1 to 200 characters |
| `partner_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.opportunity`](#salesopportunity) (`id`) | `opportunity_id` | - |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.partner`](#salespartner) (`id`) | `partner_id` | - |
| index, where `opportunity_id is not null` | `opportunity_id`, `id` | The lead rows of one opportunity, the newest first, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `id` | The lead rows of one customer, the newest first, and the deletion of that record |
| index, where `partner_id is not null` | `partner_id`, `id` | The lead rows of one partner, the newest first, and the deletion of that record |
| index, where `contact_id is not null` | `contact_id`, `id` | The lead rows of one contact, the newest first |
| index | `state`, `id` | The lead rows filtered by state, the newest first |
| index | `source`, `id` | The lead rows filtered by source, the newest first |
| index | `score`, `id` | The lead rows filtered by score, the newest first |

### `sales.legal_sequence`

One legal sequence: its next number and its last hash, read and changed under one lock.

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
| `code` | `text` | no | 1 to 64 characters; unique; proposed |
| `next_number` | `bigint` | no | 1 or more; default `1`; proposed |
| `last_hash` | `bytea` | yes | check `octet_length(last_hash) = 32`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One legal sequence by its code, and no second one with it |

### `sales.opportunity`

A possible sale in the pipeline.

- **Entities:** [E-F6-02](../../../02-functional/f06-customers-and-sales/data/e-f06-02-opportunity.md)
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
| `customer_id` | `uuid` | no | - |
| `amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `stage_id` | `uuid` | no | - |
| `next_activity_on` | `date` | yes | - |
| `lost_reason` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `active`; default `active` |
| `partner_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.opportunity_stage`](#salesopportunity_stage) (`id`) | `stage_id` | - |
| foreign key to [`sales.partner`](#salespartner) (`id`) | `partner_id` | - |
| index | `customer_id`, `id` | The opportunity rows of one customer, the newest first, and the deletion of that record |
| index | `stage_id`, `id` | The opportunity rows of one stage, the newest first, and the deletion of that record |
| index, where `partner_id is not null` | `partner_id`, `id` | The opportunity rows of one partner, the newest first, and the deletion of that record |

### `sales.opportunity_custom_field_value`

One value of one custom field of one opportunity. A list has one row per value.

- **Entities:** [E-F6-02](../../../02-functional/f06-customers-and-sales/data/e-f06-02-opportunity.md)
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
| `opportunity_id` | `uuid` | no | - |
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
| foreign key to [`sales.opportunity`](#salesopportunity) (`id`), deleted with it | `opportunity_id` | - |
| unique | `opportunity_id`, `custom_field_id`, `place` | One custom field value of one opportunity, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `opportunity_id` | A list of opportunity rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `opportunity_id` | A list of opportunity rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `opportunity_id` | A list of opportunity rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `opportunity_id` | A list of opportunity rows filtered or sorted on a custom field, by linked record |

### `sales.opportunity_stage`

One stage of the sales pipeline, with its probability.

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
| `probability_percent` | `numeric(9,6)` | no | proposed |
| `position` | `integer` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `sales.partner`

A partner company of the programme: its tier, territory, plan, portal user and the leads and deals it holds (D525).

- **Entities:** [E-F6-23](../../../02-functional/f06-customers-and-sales/data/e-f06-23-partner.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** revenue, territory (row-level security keeps PostgreSQL from using an index on an array)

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
| `tier` | `text` | no | one of `registered`, `silver`, `gold`; default `registered`; one of the three |
| `commission_plan_id` | `uuid` | no | - |
| `protection_period_days` | `integer` | yes | 1 to 365; default `90` |
| `portal_user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `applied`, `active`, `refused`, `suspended`, `ended`; default `applied` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `territory` | `text[]` | no | 0 to 200 values; default `{}`; regions or countries |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.commission_plan`](#salescommission_plan) (`id`) | `commission_plan_id` | - |
| unique | `name` | One partner by its name, and no second one with it |
| index | `commission_plan_id`, `id` | The partner rows of one commission plan, the newest first, and the deletion of that record |
| index | `tier`, `id` | The partner rows filtered by tier, the newest first |
| index | `state`, `id` | The partner rows filtered by state, the newest first |

### `sales.partner_legal_identifier`

The legal identifiers of one partner, one row each.

- **Entities:** [E-F6-23](../../../02-functional/f06-customers-and-sales/data/e-f06-23-partner.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `partner_id` | `uuid` | no | - |
| `legal_identifier_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `partner_id`, `legal_identifier_id` | The legal identifier rows of one partner, each once |
| foreign key to [`sales.partner`](#salespartner) (`id`), deleted with it | `partner_id` | - |
| foreign key to [`sales.company_identifier`](#salescompany_identifier) (`id`) | `legal_identifier_id` | - |
| index | `legal_identifier_id`, `partner_id` | The partner rows of one legal identifier: the same link, read from the other side |

### `sales.payment_reminder`

The payment reminder the flow charts name with the words "Reminders", "reminders" (FL-F6-03, FL-F6-08). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F6-21](../../../02-functional/f06-customers-and-sales/data/e-f06-21-payment-reminder.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** title

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `invoice_id` | `uuid` | no | - |
| `customer_id` | `uuid` | no | - |
| `step` | `integer` | no | a step of the customer's reminder profile |
| `days_late` | `integer` | no | computed from the invoice's due date |
| `amount_reminded` | `numeric(19,4)` | no | what is due less any disputed amount (BR-F6-17) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `late_penalties_and_fixed_fee` | `numeric(19,4)` | yes | as the country pack sets them, the fixed fee for business customers only (CR-FR-019) |
| `channel` | `text` | yes | one of `email`, `post`; post when the email bounced |
| `sent_at` | `timestamptz` | yes | not in the future |
| `next_step` | `text` | yes | 1 to 200 characters; the next step of the sequence, or none |
| `state` | `text` | no | one of `active`, `paused`, `stopped`; default `active` |
| `invoice_dispute_id` | `uuid` | yes | - |
| `instalment_plan_id` | `uuid` | yes | - |
| `formal_notice_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; payment reminder, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.invoice_dispute`](#salesinvoice_dispute) (`id`) | `invoice_dispute_id` | - |
| foreign key to [`sales.instalment_plan`](#salesinstalment_plan) (`id`) | `instalment_plan_id` | - |
| foreign key to [`sales.formal_notice`](#salesformal_notice) (`id`) | `formal_notice_id` | - |
| index | `invoice_id`, `id` | The payment reminder rows of one invoice, the newest first, and the deletion of that record |
| index | `customer_id`, `id` | The payment reminder rows of one customer, the newest first, and the deletion of that record |
| index, where `invoice_dispute_id is not null` | `invoice_dispute_id`, `id` | The payment reminder rows of one invoice dispute, the newest first, and the deletion of that record |
| index, where `instalment_plan_id is not null` | `instalment_plan_id`, `id` | The payment reminder rows of one instalment plan, the newest first, and the deletion of that record |
| index, where `formal_notice_id is not null` | `formal_notice_id`, `id` | The payment reminder rows of one formal notice, the newest first, and the deletion of that record |
| index | `state`, `id` | The payment reminder rows filtered by state, the newest first |
| index | `step`, `id` | The payment reminder rows filtered by step, the newest first |
| index | `days_late`, `id` | The payment reminder rows filtered by days late, the newest first |

### `sales.price_list`

Prices and discount rules for a group, currency or period.

- **Entities:** [E-F6-08](../../../02-functional/f06-customers-and-sales/data/e-f06-08-sales-price-list.md)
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
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; default `EUR` |
| `valid_from` | `date` | yes | - |
| `valid_to` | `date` | yes | check `valid_to >= valid_from` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One price list by its name, and no second one with it |

### `sales.price_list_discount_threshold`

The highest discount that one role gives without approval.

- **Entities:** [E-F6-08](../../../02-functional/f06-customers-and-sales/data/e-f06-08-sales-price-list.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `price_list_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | the id of [`identity.role`](identity.md#identityrole); proposed |
| `percent` | `numeric(9,6)` | no | 0 to 100; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.price_list`](#salesprice_list) (`id`), deleted with it | `price_list_id` | - |
| unique | `price_list_id`, `role_id` | One discount threshold of one price list, and no second one with the same role |

### `sales.price_list_rule`

One discount rule of a price list.

- **Entities:** [E-F6-08](../../../02-functional/f06-customers-and-sales/data/e-f06-08-sales-price-list.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `price_list_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `minimum_quantity` | `numeric(19,6)` | yes | - |
| `discount_percent` | `numeric(9,6)` | no | - |
| `starts_on` | `date` | yes | - |
| `ends_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.price_list`](#salesprice_list) (`id`), deleted with it | `price_list_id` | - |
| unique | `price_list_id`, `position` | The price list rule rows of one price list, in order |

### `sales.pro_forma_invoice`

A priced document before an invoice, with its own numbering.

- **Entities:** [E-F6-15](../../../02-functional/f06-customers-and-sales/data/e-f06-15-pro-forma-invoice.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Check:** `num_nonnulls(quote_id, sales_order_id) = 1`, source: one of 2 kinds of records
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
| `customer_id` | `uuid` | no | - |
| `number` | `text` | no | 1 to 200 characters; own range, never the invoice sequence (BR-F6-15); proposed |
| `quote_id` | `uuid` | yes | - |
| `sales_order_id` | `uuid` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | - |
| `total_tax` | `numeric(19,4)` | no | - |
| `total_incl_tax` | `numeric(19,4)` | no | - |
| `valid_until` | `date` | yes | - |
| `state` | `text` | no | one of `issued`, `superseded`, `expired`; default `issued` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; pro-forma invoice, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.quote`](#salesquote) (`id`) | `quote_id` | - |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`) | `sales_order_id` | - |
| unique | `number` | One pro forma invoice by its number, and no second one with it |
| index | `customer_id`, `id` | The pro forma invoice rows of one customer, the newest first, and the deletion of that record |
| index, where `quote_id is not null` | `quote_id`, `id` | The pro forma invoice rows of one quote, the newest first, and the deletion of that record |
| index, where `sales_order_id is not null` | `sales_order_id`, `id` | The pro forma invoice rows of one sales order, the newest first, and the deletion of that record |

### `sales.pro_forma_invoice_line`

One line of a pro-forma invoice.

- **Entities:** [E-F6-15](../../../02-functional/f06-customers-and-sales/data/e-f06-15-pro-forma-invoice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pro_forma_invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `label` | `text` | no | 1 to 200 characters |
| `quantity` | `numeric(19,6)` | no | - |
| `unit_price` | `numeric(19,4)` | no | - |
| `discount_percent` | `numeric(9,6)` | no | - |
| `tax_rate_percent` | `numeric(9,6)` | no | - |
| `amount_excl_tax` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.pro_forma_invoice`](#salespro_forma_invoice) (`id`), deleted with it | `pro_forma_invoice_id` | - |
| unique | `pro_forma_invoice_id`, `position` | The pro forma invoice line rows of one pro forma invoice, in order |

### `sales.public_buyer_setting`

A public customer's Chorus Pro references.

- **Entities:** [E-F6-13](../../../02-functional/f06-customers-and-sales/data/e-f06-13-public-buyer-setting.md)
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
| `customer_id` | `uuid` | no | - |
| `siret` | `text` | no | 1 to 200 characters; valid |
| `service_code` | `text` | yes | 1 to 200 characters; as the buyer's |
| `engagement_number_required` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| unique | `customer_id` | The public buyer setting of one customer: never two |

### `sales.quote`

An offer to a customer, versioned, accepted or signed.

- **Entities:** [E-F6-03](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `to-approve`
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
| `number` | `text` | no | 1 to 200 characters; unique; one sequence per kind of document and per year, numbered from the draft, gaps allowed (BR-F1-05, D599); kept by every version |
| `quote_version` | `integer` | no | 1 or more; default `1`; a new version keeps the number |
| `customer_id` | `uuid` | no | - |
| `opportunity_id` | `uuid` | yes | - |
| `price_list_id` | `uuid` | yes | - |
| `valid_until` | `date` | no | after the quote date |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `draft`, `to-approve`, `sent`, `accepted`, `refused`, `expired`, `superseded`; default `draft` |
| `accepted_by_name` | `text` | yes | 1 to 200 characters; filled once after the document is frozen, then never changed; personal data |
| `accepted_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed; personal data |
| `accepted_ip` | `inet` | yes | filled once after the document is frozen, then never changed; personal data |
| `agreement_wording` | `text` | yes | 1 to 200 characters; filled once after the document is frozen, then never changed; personal data |
| `dated_on` | `date` | no | default `current_date`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; quote, with its signature file as acceptance proof, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.opportunity`](#salesopportunity) (`id`) | `opportunity_id` | - |
| foreign key to [`sales.price_list`](#salesprice_list) (`id`) | `price_list_id` | - |
| unique | `number` | One quote by its number, and no second one with it |
| index | `state`, `valid_until`, `id` | The quotes of one state, and those about to expire |
| index | `customer_id`, `dated_on`, `id` | The quote rows of one customer, by date, and the deletion of that record |
| index, where `opportunity_id is not null` | `opportunity_id`, `dated_on`, `id` | The quote rows of one opportunity, by date, and the deletion of that record |
| index, where `price_list_id is not null` | `price_list_id`, `dated_on`, `id` | The quote rows of one price list, by date, and the deletion of that record |
| index | `dated_on`, `id` | The quote list by date, page by page |

### `sales.quote_custom_field_value`

One value of one custom field of one quote. A list has one row per value.

- **Entities:** [E-F6-03](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md)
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
| `quote_id` | `uuid` | no | - |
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
| foreign key to [`sales.quote`](#salesquote) (`id`), deleted with it | `quote_id` | - |
| unique | `quote_id`, `custom_field_id`, `place` | One custom field value of one quote, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `quote_id` | A list of quote rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `quote_id` | A list of quote rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `quote_id` | A list of quote rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `quote_id` | A list of quote rows filtered or sorted on a custom field, by linked record |

### `sales.quote_line`

One line of a quote.

- **Entities:** [E-F6-03](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `quote_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line; proposed |
| `description` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1`; proposed |
| `unit` | `text` | no | 1 to 16 characters; default `unit`; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `optional` | `boolean` | no | default `false`; the customer may leave it out; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; the quantity times the price, less the discount; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.quote`](#salesquote) (`id`), deleted with it | `quote_id` | - |
| unique | `quote_id`, `position` | The quote line rows of one quote, in order |

### `sales.quote_tax`

The total of one tax rate of the document.

- **Entities:** [E-F6-03](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `quote_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; proposed |
| `base_amount` | `numeric(19,4)` | no | proposed |
| `tax_amount` | `numeric(19,4)` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.quote`](#salesquote) (`id`), deleted with it | `quote_id` | - |
| unique | `quote_id`, `position` | The quote tax rows of one quote, in order |

### `sales.rate_plan`

How usage is priced and measured.

- **Entities:** [E-F6-10](../../../02-functional/f06-customers-and-sales/data/e-f06-10-rate-plan-and-meter.md)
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
| `customer_id` | `uuid` | no | - |
| `contract_id` | `uuid` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `credit_balance` | `numeric(19,4)` | no | default `0` |
| `commitment_quantity` | `numeric(19,6)` | yes | 0 or more |
| `overage_price` | `numeric(19,4)` | yes | 0 or more; the price of one unit above the commitment |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.subscription_contract`](#salessubscription_contract) (`id`) | `contract_id` | - |
| index | `customer_id`, `id` | The rate plan rows of one customer, the newest first, and the deletion of that record |
| index, where `contract_id is not null` | `contract_id`, `id` | The rate plan rows of one contract, the newest first, and the deletion of that record |

### `sales.rate_plan_reading`

The readings of one rate plan, in order.

- **Entities:** [E-F6-10](../../../02-functional/f06-customers-and-sales/data/e-f06-10-rate-plan-and-meter.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `rate_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `quantity` | `numeric(19,6)` | yes | - |
| `dated_on` | `date` | yes | - |
| `source` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.rate_plan`](#salesrate_plan) (`id`), deleted with it | `rate_plan_id` | - |
| unique | `rate_plan_id`, `position` | The rate plan reading rows of one rate plan, in order |

### `sales.rate_plan_tier`

One tier of the prices, in order.

- **Entities:** [E-F6-10](../../../02-functional/f06-customers-and-sales/data/e-f06-10-rate-plan-and-meter.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `rate_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `from_quantity` | `numeric(19,6)` | no | 0 or more |
| `unit_price` | `numeric(19,4)` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.rate_plan`](#salesrate_plan) (`id`), deleted with it | `rate_plan_id` | - |
| unique | `rate_plan_id`, `position` | The rate plan tier rows of one rate plan, in order |

### `sales.reminder_profile`

The sequence of reminders a customer receives for late invoices: when each step goes out, by which channel, and whether the legal late penalties and the fixed recovery fee are added. Every customer record holds one (E-F6-01); the payment reminders and the formal notice follow it (UC-F6-08, BR-F6-05).

- **Entities:** [E-F6-28](../../../02-functional/f06-customers-and-sales/data/e-f06-28-reminder-profile.md)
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
| `late_penalties_and_fixed_fee` | `boolean` | no | default `true`; as the country pack sets them, the fixed fee for business customers only (CR-FR-019) |
| `default` | `boolean` | no | default `false`; one default profile per company |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `name` | `text` | no | 1 to 200 characters; unique; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One reminder profile by its name, and no second one with it |

### `sales.reminder_profile_step`

One reminder of the profile, in order.

- **Entities:** [E-F6-28](../../../02-functional/f06-customers-and-sales/data/e-f06-28-reminder-profile.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `reminder_profile_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `days_from_due` | `integer` | no | negative before the due date, positive after; proposed |
| `kind` | `text` | no | one of `reminder`, `formal-notice`; default `reminder`; a formal notice only as the last step; proposed |
| `channel` | `text` | no | one of `email`, `post`; default `email`; proposed |
| `message` | `text` | no | 1 to 10,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.reminder_profile`](#salesreminder_profile) (`id`), deleted with it | `reminder_profile_id` | - |
| unique | `reminder_profile_id`, `position` | The reminder profile step rows of one reminder profile, in order |

### `sales.rental`

A rental of an item for a period.

- **Entities:** [E-F6-09](../../../02-functional/f06-customers-and-sales/data/e-f06-09-rental.md)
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
| `renter_id` | `uuid` | no | - |
| `item_id` | `uuid` | no | the id of [`stock.lot`](stock.md#stocklot) |
| `starts_on` | `date` | no | not overlapping another rental of the item (BR-F6-09) |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; not overlapping another rental of the item (BR-F6-09) |
| `price` | `numeric(19,4)` | no | the published rate of the price list for the period |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `returned_on` | `date` | yes | not before the pick-up |
| `order_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `booked`, `picked-up`, `returned`, `late`, `cancelled`; default `booked` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `renter_id` | - |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`) | `order_id` | - |
| index | `renter_id`, `starts_on`, `id` | The rental rows of one renter, by date, and the deletion of that record |
| index, where `order_id is not null` | `order_id`, `starts_on`, `id` | The rental rows of one order, by date, and the deletion of that record |
| index | `starts_on`, `id` | The rental list by date, page by page |

### `sales.sales_order`

An accepted quote to deliver or carry out.

- **Entities:** [E-F6-04](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md)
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
| `number` | `text` | no | 1 to 200 characters; unique; one sequence per kind of document and per year, numbered from the draft, gaps allowed (BR-F1-05, D599) |
| `customer_id` | `uuid` | no | - |
| `quote_id` | `uuid` | yes | - |
| `frame_contract_id` | `uuid` | yes | - |
| `progress_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; from the delivered quantities |
| `state` | `text` | no | one of `open`, `in-progress`, `done`, `cancelled`; default `open` |
| `dated_on` | `date` | no | default `current_date`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; order confirmation, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.quote`](#salesquote) (`id`) | `quote_id` | - |
| foreign key to [`sales.frame_contract`](#salesframe_contract) (`id`) | `frame_contract_id` | - |
| unique | `number` | One sales order by its number, and no second one with it |
| index | `state`, `dated_on`, `id` | The orders of one state, by date |
| index | `customer_id`, `dated_on`, `id` | The sales order rows of one customer, by date, and the deletion of that record |
| index, where `quote_id is not null` | `quote_id`, `dated_on`, `id` | The sales order rows of one quote, by date, and the deletion of that record |
| index, where `frame_contract_id is not null` | `frame_contract_id`, `dated_on`, `id` | The sales order rows of one frame contract, by date, and the deletion of that record |
| index | `dated_on`, `id` | The sales order list by date, page by page |

### `sales.sales_order_custom_field_value`

One value of one custom field of one sales order. A list has one row per value.

- **Entities:** [E-F6-04](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md)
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
| `sales_order_id` | `uuid` | no | - |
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
| foreign key to [`sales.sales_order`](#salessales_order) (`id`), deleted with it | `sales_order_id` | - |
| unique | `sales_order_id`, `custom_field_id`, `place` | One custom field value of one sales order, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `sales_order_id` | A list of sales order rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `sales_order_id` | A list of sales order rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `sales_order_id` | A list of sales order rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `sales_order_id` | A list of sales order rows filtered or sorted on a custom field, by linked record |

### `sales.sales_order_line`

One line of an order, with what is delivered and invoiced.

- **Entities:** [E-F6-04](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `sales_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line; proposed |
| `description` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1`; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; the quantity times the price, less the discount; proposed |
| `delivered_quantity` | `numeric(19,6)` | no | check `delivered_quantity between 0 and quantity`; default `0`; kept in the transaction of each delivery; proposed |
| `invoiced_quantity` | `numeric(19,6)` | no | check `invoiced_quantity between 0 and quantity`; default `0`; kept in the transaction of each invoice; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`), deleted with it | `sales_order_id` | - |
| unique | `sales_order_id`, `position` | The sales order line rows of one sales order, in order |

### `sales.solvency_report`

A solvency report on a customer: provider, score, recommended limit and validity (D525).

- **Entities:** [E-F6-26](../../../02-functional/f06-customers-and-sales/data/e-f06-26-solvency-report.md)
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
| `customer_id` | `uuid` | no | - |
| `provider` | `text` | no | 1 to 200 characters; a connected provider |
| `identifier_used_id` | `uuid` | no | - |
| `score` | `integer` | yes | 0 to 10 |
| `recommended_limit_amount` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `reasons` | `text` | yes | 1 to 200 characters; personal data |
| `received_on` | `date` | yes | not in the future |
| `valid_until` | `date` | yes | after received on |
| `state` | `text` | no | one of `requested`, `received`, `failed`, `expired`; default `requested` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `credit_limit_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; provider's solvency report PDF, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.company_identifier`](#salescompany_identifier) (`id`) | `identifier_used_id` | - |
| foreign key to [`sales.credit_limit`](#salescredit_limit) (`id`) | `credit_limit_id` | - |
| index | `customer_id`, `valid_until`, `id` | The solvency report rows of one customer, by date, and the deletion of that record |
| index | `identifier_used_id`, `valid_until`, `id` | The solvency report rows of one identifier used, by date, and the deletion of that record |
| index, where `credit_limit_id is not null` | `credit_limit_id`, `valid_until`, `id` | The solvency report rows of one credit limit, by date, and the deletion of that record |
| index | `provider`, `valid_until`, `id` | The solvency report rows filtered by provider, by date |
| index | `state`, `valid_until`, `id` | The solvency report rows filtered by state, by date |
| index | `score`, `valid_until`, `id` | The solvency report rows filtered by score, by date |
| index | `valid_until`, `id` | The solvency report list by date, page by page |

### `sales.subscription_contract`

A recurring contract with a customer. It issues the invoices on schedule, sends the reminders of the customer's profile and applies the renewals and the indexation. It is also the contract a sector record creates when it bills over time: a coworking membership (E-SC10-20) or a basket subscription (E-SC13-20) keeps only what is special to it and never invoices itself (BR-F6-24, D599, point 8).

- **Entities:** [E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)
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
| `reference` | `text` | no | 1 to 200 characters; unique in the company |
| `customer_id` | `uuid` | no | - |
| `source_record_type` | `text` | yes | 1 to 200 characters; the sector record that created it: a membership or a basket subscription; proposed |
| `source_id` | `text` | yes | 1 to 200 characters; the sector record that created it: a membership or a basket subscription; proposed |
| `period` | `text` | no | one of `month`, `quarter`, `year`; default `year`; how often an invoice is issued |
| `billing_day` | `integer` | no | 1 to 28; default `1` |
| `schedule` | `text` | no | one of `every-period`, `dated-instalments`; default `every-period`; dated instalments add up exactly to the fixed price |
| `starts_on` | `date` | no | default `current_date` |
| `ends_on` | `date` | yes | after the start; a fixed term ends there |
| `next_invoice_on` | `date` | yes | computed from the period and the billing day |
| `renewal` | `text` | no | one of `automatic`, `with-notice`; default `automatic` |
| `notice_days` | `integer` | yes | 0 or more; default `30` |
| `index` | `text` | yes | 1 to 200 characters; an index published for the country (Syntec, INSEE) |
| `indexation_on` | `date` | yes | - |
| `payment_method` | `text` | no | one of `card-at-the-provider`, `sepa-debit`, `transfer`; default `transfer` |
| `mandate_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `ended`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; subscription contract, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.direct_debit_mandate`](#salesdirect_debit_mandate) (`id`) | `mandate_id` | - |
| unique | `reference` | One subscription contract by its reference, and no second one with it |
| index | `customer_id`, `starts_on`, `id` | The subscription contract rows of one customer, by date, and the deletion of that record |
| index, where `mandate_id is not null` | `mandate_id`, `starts_on`, `id` | The subscription contract rows of one mandate, by date, and the deletion of that record |
| index | `starts_on`, `id` | The subscription contract list by date, page by page |

### `sales.subscription_contract_custom_field_value`

One value of one custom field of one subscription contract. A list has one row per value.

- **Entities:** [E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)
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
| `subscription_contract_id` | `uuid` | no | - |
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
| foreign key to [`sales.subscription_contract`](#salessubscription_contract) (`id`), deleted with it | `subscription_contract_id` | - |
| unique | `subscription_contract_id`, `custom_field_id`, `place` | One custom field value of one subscription contract, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `subscription_contract_id` | A list of subscription contract rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `subscription_contract_id` | A list of subscription contract rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `subscription_contract_id` | A list of subscription contract rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `subscription_contract_id` | A list of subscription contract rows filtered or sorted on a custom field, by linked record |

### `sales.subscription_contract_instalment`

One dated instalment.

- **Entities:** [E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `subscription_contract_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `due_on` | `date` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | more than 0 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.subscription_contract`](#salessubscription_contract) (`id`), deleted with it | `subscription_contract_id` | - |
| unique | `subscription_contract_id`, `position` | The subscription contract instalment rows of one subscription contract, in order |

### `sales.subscription_contract_line`

One line billed at each period.

- **Entities:** [E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `subscription_contract_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line |
| `description` | `text` | no | 1 to 1,000 characters |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_price` | `numeric(19,4)` | no | default `0` |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written |
| `metered` | `boolean` | no | default `false`; billed from the readings |
| `indexed` | `boolean` | no | default `false`; follows the index of the contract |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.subscription_contract`](#salessubscription_contract) (`id`), deleted with it | `subscription_contract_id` | - |
| unique | `subscription_contract_id`, `position` | The subscription contract line rows of one subscription contract, in order |

### `sales.timeline_entry`

One event of an account's timeline: an email, call, meeting, document, order, invoice, payment or request.

- **Entities:** [E-F6-11](../../../02-functional/f06-customers-and-sales/data/e-f06-11-timeline-entry.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `account_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `email`, `call`, `meeting`, `quote`, `order`, `invoice`, `payment`, `request` |
| `happened_at` | `timestamptz` | no | - |
| `summary` | `text` | no | 1 to 10,000 characters; personal data |
| `link_type` | `text` | no | 1 to 64 characters |
| `link_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `account_id` | - |
| index | `account_id`, `happened_at`, `id` | The timeline entry rows of one account, by date, and the deletion of that record |
| index | `kind`, `happened_at`, `id` | The timeline entry rows filtered by kind, by date |
| index | `happened_at`, `id` | The timeline entry list by date, page by page |

### `sales.transport_invoice_line`

A billed item.

- **Entities:** [E-SC07-13](../../../08-sectors/sc07-transport/data/e-sc07-13-transport-invoice-line.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `order_id` | `uuid` | no | the id of [`sc07.transport_order`](sc07.md#sc07transport_order) |
| `kind` | `text` | no | 1 to 200 characters; proposed |
| `amount` | `numeric(19,4)` | no | BR-SC07-12, BR-SC07-14 |
| `co2_kg` | `numeric(19,6)` | no | BR-SC07-12, BR-SC07-14 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`), deleted with it | `invoice_id` | - |
| unique | `invoice_id`, `position` | The transport invoice line rows of one invoice, in order |

### `sales.warranty`

The warranty of a delivered item and the claims made on it: the two guarantees, the decision and the remedy (D525).

- **Entities:** [E-F6-27](../../../02-functional/f06-customers-and-sales/data/e-f06-27-warranty.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** serial, end of each guarantee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `order_line_id` | `uuid` | no | - |
| `customer_id` | `uuid` | no | personal data |
| `delivered_on` | `date` | no | from the delivery note |
| `legal_guarantee_ends_on` | `date` | no | from the delivery date and the country pack |
| `commercial_warranty_ends_on` | `date` | yes | after delivered on |
| `claim` | `text` | yes | 1 to 200 characters; personal data |
| `guarantee_applied` | `text` | yes | one of `legal`, `commercial`, `none`; one of the three |
| `remedy` | `text` | yes | one of `repair`, `replace`, `price-reduction`, `refund`; one of the four |
| `state` | `text` | no | one of `covered`, `claimed`, `accepted`, `refused`, `resolved`, `expired`; default `covered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `serial_number` | `text` | yes | 1 to 200 characters |
| `repair_order_id` | `uuid` | yes | the id of [`stock.repair_order`](stock.md#stockrepair_order) |
| `invoice_id` | `uuid` | yes | - |
| `delivery_note_id` | `uuid` | yes | the id of [`stock.delivery_note`](stock.md#stockdelivery_note) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`sales.sales_order`](#salessales_order) (`id`) | `order_line_id` | - |
| foreign key to [`sales.customer`](#salescustomer) (`id`) | `customer_id` | - |
| foreign key to [`sales.invoice`](#salesinvoice) (`id`) | `invoice_id` | - |
| index | `order_line_id`, `id` | The warranty rows of one order line, the newest first, and the deletion of that record |
| index | `customer_id`, `id` | The warranty rows of one customer, the newest first, and the deletion of that record |
| index, where `invoice_id is not null` | `invoice_id`, `id` | The warranty rows of one invoice, the newest first, and the deletion of that record |
| index | `item_id`, `id` | The warranty rows of one item, the newest first |
| index | `state`, `id` | The warranty rows filtered by state, the newest first |

### `sales.warranty_claim_image`

One file of photos of the warranty claim.

- **Entities:** [E-F6-27](../../../02-functional/f06-customers-and-sales/data/e-f06-27-warranty.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** customer, item, serial, state, end of each guarantee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `warranty_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; photos of the warranty claim, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`sales.warranty`](#saleswarranty) (`id`), deleted with it | `warranty_id` | - |
| unique | `warranty_id`, `position` | The warranty claim image rows of one warranty, in order |

---

⬅️ [RAG](rag.md) · ⬆️ [Up](README.md) · ➡️ [Shop](shop.md)
