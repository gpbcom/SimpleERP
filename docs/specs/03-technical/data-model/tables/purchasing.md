🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 📥 Purchasing

# 📥 Purchasing: the tables of `purchasing`

**Status:** ✅ specified

The 23 tables of the schema `purchasing`, with their columns, keys and indexes. The entities they hold are on
[Purchasing](../services/purchasing.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `purchasing.approved_catalogue`

Items employees may order directly, or a supplier's punch-out connection.

- **Entities:** [E-F7-17](../../../02-functional/f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** department

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `catalogue`, `punch-out` |
| `supplier_id` | `uuid` | no | - |
| `punch_out_address` | `text` | yes | 1 to 2,000 characters |
| `state` | `text` | no | one of `active`, `closed`; default `active` |
| `supplier_contract_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| foreign key to [`purchasing.supplier_contract`](#purchasingsupplier_contract) (`id`) | `supplier_contract_id` | - |
| index | `supplier_id`, `id` | The approved catalogue rows of one supplier, the newest first, and the deletion of that record |
| index, where `supplier_contract_id is not null` | `supplier_contract_id`, `id` | The approved catalogue rows of one supplier contract, the newest first, and the deletion of that record |

### `purchasing.approved_catalogue_item`

One item at its contract price.

- **Entities:** [E-F7-17](../../../02-functional/f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approved_catalogue_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `contract_price` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.approved_catalogue`](#purchasingapproved_catalogue) (`id`), deleted with it | `approved_catalogue_id` | - |
| unique | `approved_catalogue_id`, `position` | The approved catalogue item rows of one approved catalogue, in order |

### `purchasing.approved_catalogue_reader`

One department or role that may buy from it: none means every employee.

- **Entities:** [E-F7-17](../../../02-functional/f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(department_id, role_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `approved_catalogue_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `department_id` | `uuid` | yes | the id of [`hr.department`](hr.md#hrdepartment) |
| `role_id` | `uuid` | yes | the id of [`identity.role`](identity.md#identityrole) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.approved_catalogue`](#purchasingapproved_catalogue) (`id`), deleted with it | `approved_catalogue_id` | - |
| unique | `approved_catalogue_id`, `position` | The approved catalogue reader rows of one approved catalogue, in order |

### `purchasing.call_for_tenders`

Alternative quotes compared.

- **Entities:** [E-F7-13](../../../02-functional/f07-purchasing-and-stock/data/e-f07-13-call-for-tenders.md)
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
| `request_id` | `uuid` | no | - |
| `winner_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.purchase_request`](#purchasingpurchase_request) (`id`) | `request_id` | - |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `winner_id` | - |
| index | `request_id`, `id` | The call for tenders rows of one request, the newest first, and the deletion of that record |
| index, where `winner_id is not null` | `winner_id`, `id` | The call for tenders rows of one winner, the newest first, and the deletion of that record |

### `purchasing.call_for_tenders_answer`

One supplier's answer to a call for tenders.

- **Entities:** [E-F7-13](../../../02-functional/f07-purchasing-and-stock/data/e-f07-13-call-for-tenders.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `call_for_tenders_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `supplier_id` | `uuid` | no | - |
| `lead_time_days` | `integer` | no | 0 or more |
| `conditions` | `text` | yes | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.call_for_tenders`](#purchasingcall_for_tenders) (`id`), deleted with it | `call_for_tenders_id` | - |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| unique | `call_for_tenders_id`, `position` | The call for tenders answer rows of one call for tenders, in order |
| index | `supplier_id`, `id` | The call for tenders answer rows of one supplier, the newest first, and the deletion of that record |

### `purchasing.call_for_tenders_answer_line`

One line of a supplier's answer, chosen or not.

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
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem); proposed |
| `quantity` | `numeric(19,6)` | no | proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_price` | `numeric(19,4)` | no | proposed |
| `chosen` | `boolean` | no | default `false`; proposed |
| `call_for_tenders_answer_id` | `uuid` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.call_for_tenders_answer`](#purchasingcall_for_tenders_answer) (`id`) | `call_for_tenders_answer_id` | - |
| index | `call_for_tenders_answer_id`, `id` | The call for tenders answer line rows of one call for tenders answer, the newest first, and the deletion of that record |

### `purchasing.edi_message`

One EDI message exchanged with a supplier: its type, direction, content and delivery state (D526).

- **Entities:** [E-F7-26](../../../02-functional/f07-purchasing-and-stock/data/e-f07-26-edi-message.md)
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
| `supplier_id` | `uuid` | no | - |
| `direction` | `text` | no | one of `out`, `in`; default `out`; one of the two |
| `type` | `text` | no | one of `order`, `order-response`, `despatch-advice`, `invoice`; one of the four |
| `reference` | `text` | no | 1 to 200 characters; unique per supplier and direction |
| `order_id` | `uuid` | yes | - |
| `content` | `text` | no | 1 to 10,000 characters; valid for its format |
| `tries` | `integer` | yes | default `0`; 0 to the agreed maximum |
| `failure_reason` | `text` | yes | 1 to 10,000 characters; set when Failed or Rejected |
| `sent_or_received_at` | `timestamptz` | yes | default `now()` |
| `state` | `text` | no | one of `queued`, `sent`, `acknowledged`, `retrying`, `failed`, `rejected`, `received`, `processed`; default `queued` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `supplier_invoice_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; EDI message body as received, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| foreign key to [`purchasing.purchase_order`](#purchasingpurchase_order) (`id`) | `order_id` | - |
| foreign key to [`purchasing.supplier_invoice`](#purchasingsupplier_invoice) (`id`) | `supplier_invoice_id` | - |
| unique | `supplier_id`, `direction`, `reference` | One edi message by its reference in one supplier, and no second one with it |
| index, where `order_id is not null` | `order_id`, `id` | The edi message rows of one order, the newest first, and the deletion of that record |
| index, where `supplier_invoice_id is not null` | `supplier_invoice_id`, `id` | The edi message rows of one supplier invoice, the newest first, and the deletion of that record |
| index | `type`, `id` | The edi message rows filtered by type, the newest first |
| index | `direction`, `id` | The edi message rows filtered by direction, the newest first |
| index | `reference`, `id` | The edi message rows filtered by reference, the newest first |
| index | `state`, `id` | The edi message rows filtered by state, the newest first |

### `purchasing.purchase_order`

A purchase order in purchasing and stock.

- **Entities:** [E-F7-03](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md)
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
| `number` | `text` | no | 1 to 200 characters; unique; one sequence per year, numbered from the draft, gaps allowed (BR-F1-05) |
| `supplier_id` | `uuid` | no | - |
| `request_id` | `uuid` | yes | - |
| `expected_on` | `date` | no | lead time |
| `kind` | `text` | no | one of `standard`, `blanket`, `dropship`; default `standard` |
| `state` | `text` | no | one of `draft`, `sent`, `confirmed`, `partly-received`, `received`, `billed`, `cancelled`; default `draft` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `supplier_contract_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; purchase order sent to the supplier, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| foreign key to [`purchasing.purchase_request`](#purchasingpurchase_request) (`id`) | `request_id` | - |
| foreign key to [`purchasing.supplier_contract`](#purchasingsupplier_contract) (`id`) | `supplier_contract_id` | - |
| unique | `number` | One purchase order by its number, and no second one with it |
| index | `supplier_id`, `expected_on`, `id` | The purchase order rows of one supplier, by date, and the deletion of that record |
| index, where `request_id is not null` | `request_id`, `expected_on`, `id` | The purchase order rows of one request, by date, and the deletion of that record |
| index, where `supplier_contract_id is not null` | `supplier_contract_id`, `expected_on`, `id` | The purchase order rows of one supplier contract, by date, and the deletion of that record |
| index | `expected_on`, `id` | The purchase order list by date, page by page |

### `purchasing.purchase_order_custom_field_value`

One value of one custom field of one purchase order. A list has one row per value.

- **Entities:** [E-F7-03](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md)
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
| `purchase_order_id` | `uuid` | no | - |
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
| foreign key to [`purchasing.purchase_order`](#purchasingpurchase_order) (`id`), deleted with it | `purchase_order_id` | - |
| unique | `purchase_order_id`, `custom_field_id`, `place` | One custom field value of one purchase order, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `purchase_order_id` | A list of purchase order rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `purchase_order_id` | A list of purchase order rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `purchase_order_id` | A list of purchase order rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `purchase_order_id` | A list of purchase order rows filtered or sorted on a custom field, by linked record |

### `purchasing.purchase_order_line`

One line of a purchase order, with what is received and billed.

- **Entities:** [E-F7-03](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `purchase_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem); proposed |
| `description` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1`; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; the quantity times the price, less the discount; proposed |
| `received_quantity` | `numeric(19,6)` | no | 0 or more; default `0`; set by the receipts. Still moves after the document is frozen; proposed |
| `billed_quantity` | `numeric(19,6)` | no | 0 or more; default `0`; kept in the transaction of each bill. Still moves after the document is frozen; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.purchase_order`](#purchasingpurchase_order) (`id`), deleted with it | `purchase_order_id` | - |
| unique | `purchase_order_id`, `position` | The purchase order line rows of one purchase order, in order |

### `purchasing.purchase_request`

A purchase request in purchasing and stock.

- **Entities:** [E-F7-02](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md)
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
| `requester_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `supplier_id` | `uuid` | yes | - |
| `project_or_department_id` | `uuid` | yes | the id of [`hr.department`](hr.md#hrdepartment) |
| `amount` | `numeric(19,4)` | no | the total of the lines |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `draft`, `to-approve`, `approved`, `refused`, `ordered`; default `draft`; BR-F7-01, the lifecycle below |
| `project_id` | `uuid` | yes | the id of [`projects.project`](projects.md#projectsproject) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| index, where `supplier_id is not null` | `supplier_id`, `id` | The purchase request rows of one supplier, the newest first, and the deletion of that record |

### `purchasing.purchase_request_custom_field_value`

One value of one custom field of one purchase request. A list has one row per value.

- **Entities:** [E-F7-02](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md)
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
| `purchase_request_id` | `uuid` | no | - |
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
| foreign key to [`purchasing.purchase_request`](#purchasingpurchase_request) (`id`), deleted with it | `purchase_request_id` | - |
| unique | `purchase_request_id`, `custom_field_id`, `place` | One custom field value of one purchase request, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `purchase_request_id` | A list of purchase request rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `purchase_request_id` | A list of purchase request rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `purchase_request_id` | A list of purchase request rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `purchase_request_id` | A list of purchase request rows filtered or sorted on a custom field, by linked record |

### `purchasing.purchase_request_line`

One item asked.

- **Entities:** [E-F7-02](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `purchase_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1` |
| `estimated_price` | `numeric(19,4)` | yes | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.purchase_request`](#purchasingpurchase_request) (`id`), deleted with it | `purchase_request_id` | - |
| unique | `purchase_request_id`, `position` | The purchase request line rows of one purchase request, in order |

### `purchasing.supplier`

A supplier in purchasing and stock.

- **Entities:** [E-F7-01](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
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
| `portal_access` | `text` | yes | one of `link`, `account`; default `link`; D17 |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_supplier, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The supplier list in the order of the name, accents and case as people expect |
| index, gin | `search` | Search of a supplier by the words of the name |

### `purchasing.supplier_contract`

A supplier agreement with its prices, rebates, validity and notice.

- **Entities:** [E-F7-15](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md)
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
| `supplier_id` | `uuid` | no | - |
| `valid_from` | `date` | no | - |
| `valid_to` | `date` | no | check `valid_to >= valid_from` |
| `notice_months` | `integer` | yes | - |
| `state` | `text` | no | one of `draft`, `active`, `renewed`, `ended`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; supplier contract, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| index | `supplier_id`, `valid_to`, `id` | The supplier contract rows of one supplier, by date, and the deletion of that record |
| index | `valid_to`, `id` | The supplier contract list by date, page by page |

### `purchasing.supplier_contract_price`

One agreed price, or one discount on a category.

- **Entities:** [E-F7-15](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(item_id, item_category_id) = 1`, an item or a category
- **Check:** `num_nonnulls(unit_price, discount_percent) = 1`, a price or a discount

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `supplier_contract_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `item_category_id` | `uuid` | yes | the id of [`stock.item_category`](stock.md#stockitem_category) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_price` | `numeric(19,4)` | yes | 0 or more |
| `discount_percent` | `numeric(19,6)` | yes | check `discount_percent > 0 and discount_percent <= 100` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.supplier_contract`](#purchasingsupplier_contract) (`id`), deleted with it | `supplier_contract_id` | - |
| unique | `supplier_contract_id`, `position` | The supplier contract price rows of one supplier contract, in order |

### `purchasing.supplier_contract_rebate_tier`

One rebate tier of a supplier contract.

- **Entities:** [E-F7-15](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `supplier_contract_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `threshold` | `numeric(19,4)` | no | - |
| `rebate_percent` | `numeric(9,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.supplier_contract`](#purchasingsupplier_contract) (`id`), deleted with it | `supplier_contract_id` | - |
| unique | `supplier_contract_id`, `position` | The supplier contract rebate tier rows of one supplier contract, in order |

### `purchasing.supplier_custom_field_value`

One value of one custom field of one supplier. A list has one row per value.

- **Entities:** [E-F7-01](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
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
| `supplier_id` | `uuid` | no | - |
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
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`), deleted with it | `supplier_id` | - |
| unique | `supplier_id`, `custom_field_id`, `place` | One custom field value of one supplier, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `supplier_id` | A list of supplier rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `supplier_id` | A list of supplier rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `supplier_id` | A list of supplier rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `supplier_id` | A list of supplier rows filtered or sorted on a custom field, by linked record |

### `purchasing.supplier_invoice`

A supplier invoice in purchasing and stock.

- **Entities:** [E-F7-05](../../../02-functional/f07-purchasing-and-stock/data/e-f07-05-supplier-invoice.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `received`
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
| `supplier_id` | `uuid` | no | - |
| `source` | `text` | no | one of `e-invoice`, `pdf-read-by-ai`, `typed` |
| `state` | `text` | no | one of `received`, `matched`, `held`, `sent-to-accounting`; default `received` |
| `number` | `text` | no | 1 to 64 characters; the number the supplier gave; proposed |
| `issued_on` | `date` | no | proposed |
| `due_on` | `date` | no | proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `purchase_order_id` | `uuid` | yes | - |
| `receipt_id` | `uuid` | yes | the id of [`stock.transfer`](stock.md#stocktransfer); the receipt matched with the order |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; supplier invoice, e-invoice or PDF read by AI, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| foreign key to [`purchasing.purchase_order`](#purchasingpurchase_order) (`id`) | `purchase_order_id` | - |
| unique | `supplier_id`, `number` | One supplier invoice by its number in one supplier, and no second one with it |
| index | `state`, `due_on`, `id` | The bills of one state, the first due first |
| index, where `purchase_order_id is not null` | `purchase_order_id`, `issued_on`, `id` | The supplier invoice rows of one purchase order, by date, and the deletion of that record |
| index | `number`, `issued_on`, `id` | The supplier invoice rows filtered by number, by date |
| index | `issued_on`, `id` | The supplier invoice list by date, page by page |

### `purchasing.supplier_invoice_difference`

One difference found when matching a supplier invoice.

- **Entities:** [E-F7-05](../../../02-functional/f07-purchasing-and-stock/data/e-f07-05-supplier-invoice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `supplier_invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `price`, `quantity` |
| `difference_percent` | `numeric(9,6)` | yes | - |
| `difference_quantity` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.supplier_invoice`](#purchasingsupplier_invoice) (`id`), deleted with it | `supplier_invoice_id` | - |
| unique | `supplier_invoice_id`, `position` | The supplier invoice difference rows of one supplier invoice, in order |

### `purchasing.supplier_invoice_line`

One line of a supplier invoice.

- **Entities:** [E-F7-05](../../../02-functional/f07-purchasing-and-stock/data/e-f07-05-supplier-invoice.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `supplier_invoice_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line; proposed |
| `description` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1`; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; the quantity times the price, less the discount; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.supplier_invoice`](#purchasingsupplier_invoice) (`id`), deleted with it | `supplier_invoice_id` | - |
| unique | `supplier_invoice_id`, `position` | The supplier invoice line rows of one supplier invoice, in order |

### `purchasing.supplier_price`

The supplier's price of one item, with its lead time.

- **Entities:** [E-F7-01](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `supplier_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_price` | `numeric(19,4)` | no | - |
| `lead_time_days` | `integer` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`), deleted with it | `supplier_id` | - |
| unique | `supplier_id`, `position` | The supplier price rows of one supplier, in order |

### `purchasing.supplier_score`

A supplier's performance over a period.

- **Entities:** [E-F7-16](../../../02-functional/f07-purchasing-and-stock/data/e-f07-16-supplier-score.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `supplier_id` | `uuid` | no | - |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `on_time_in_full_percent` | `numeric(19,6)` | no | - |
| `rejects_percent` | `numeric(19,6)` | no | - |
| `price_variance_percent` | `numeric(19,6)` | no | - |
| `lead_time_drift_days` | `integer` | no | - |
| `score` | `smallint` | yes | 0 to 100; enough receipts |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`purchasing.supplier`](#purchasingsupplier) (`id`) | `supplier_id` | - |
| index | `supplier_id`, `id` | The supplier score rows of one supplier, the newest first, and the deletion of that record |
| index | `score`, `id` | The supplier score rows filtered by score, the newest first |

---

⬅️ [Projects](projects.md) · ⬆️ [Up](README.md) · ➡️ [RAG](rag.md)
