🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 📦 Stock

# 📦 Stock: the tables of `stock`

**Status:** ✅ specified

The 32 tables of the schema `stock`, with their columns, keys and indexes. The entities they hold are on
[Stock](../services/stock.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `stock.carrier`

A company that transports a transfer or a shipment: its name, its connector for rates, labels and tracking (T12) and its contact. The carrier of a transfer is chosen when it is packed (UC-F7-06).

- **Entities:** [E-F7-31](../../../02-functional/f07-purchasing-and-stock/data/e-f07-31-carrier.md)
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
| `contact` | `text` | yes | 3 to 320 characters; a valid email address; personal data |
| `default` | `boolean` | no | default `false`; one default carrier at most |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `name` | `text` | no | 1 to 200 characters; unique; proposed |
| `tracking_url` | `text` | yes | 1 to 2,048 characters; proposed |
| `tool_connection_id` | `uuid` | yes | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection); empty for a carrier handled by hand |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One carrier by its name, and no second one with it |
| index | `state`, `id` | The carrier rows filtered by state, the newest first |

### `stock.delivery_note`

The delivery note the flow charts name with the words "delivery note" (FL-F7-02). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F7-22](../../../02-functional/f07-purchasing-and-stock/data/e-f07-22-delivery-note.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `expected`
- **Check:** `num_nonnulls(supplier_id, customer_id) = 1`, partner: one of 2 kinds of records
- **Check:** `num_nonnulls(purchase_order_id, sales_order_id) <= 1`, order: one of 2 kinds of records
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** order at the receipt

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | no | 1 to 200 characters; unique; one sequence per year for the delivery notes, numbered from the draft, gaps allowed (BR-F1-05) |
| `direction` | `text` | no | one of `incoming`, `outgoing`; one of the two |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `purchase_order_id` | `uuid` | yes | the id of [`purchasing.purchase_order`](purchasing.md#purchasingpurchase_order) |
| `sales_order_id` | `uuid` | yes | the id of [`sales.sales_order`](sales.md#salessales_order) |
| `delivery_on` | `date` | yes | not in the future. Filled once after the document is frozen, then never changed |
| `despatch_advice_id` | `uuid` | yes | the id of [`purchasing.edi_message`](purchasing.md#purchasingedi_message) |
| `transfer_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `expected`, `active`; default `expected` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; delivery note, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.transfer`](#stocktransfer) (`id`) | `transfer_id` | - |
| unique | `number` | One delivery note by its number, and no second one with it |
| index, where `transfer_id is not null` | `transfer_id`, `id` | The delivery note rows of one transfer, the newest first, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `id` | The delivery note rows of one customer, the newest first |
| index, where `purchase_order_id is not null` | `purchase_order_id`, `id` | The delivery note rows of one purchase order, the newest first |
| index | `direction`, `id` | The delivery note rows filtered by direction, the newest first |
| index | `state`, `id` | The delivery note rows filtered by state, the newest first |

### `stock.delivery_note_line`

One item expected, with what was scanned.

- **Entities:** [E-F7-22](../../../02-functional/f07-purchasing-and-stock/data/e-f07-22-delivery-note.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `delivery_note_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | - |
| `expected_quantity` | `numeric(19,6)` | no | 0 or more |
| `scanned_quantity` | `numeric(19,6)` | no | 0 or more; default `0` |
| `lot_id` | `uuid` | yes | - |
| `expires_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.delivery_note`](#stockdelivery_note) (`id`), deleted with it | `delivery_note_id` | - |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| unique | `delivery_note_id`, `position` | The delivery note line rows of one delivery note, in order |
| index | `item_id`, `id` | The delivery note line rows of one item, the newest first, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `id` | The delivery note line rows of one lot, the newest first, and the deletion of that record |

### `stock.demand_forecast`

The demand forecast the flow charts name with the words "Forecast", "Forecasts" (FL-F12-02, FL-F7-03, FL-F7-08). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F7-21](../../../02-functional/f07-purchasing-and-stock/data/e-f07-21-demand-forecast.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `item_id` | `uuid` | no | - |
| `location_id` | `uuid` | yes | - |
| `forecast_quantity` | `numeric(19,6)` | no | 0 or more; in the item's unit |
| `forecast_stock_out_on` | `date` | yes | computed from the stock on hand and the forecast |
| `method` | `text` | no | one of `ai-model`, `rules-only`; rules only when the history is too short |
| `explanation` | `text` | yes | 1 to 10,000 characters; what the forecast is based on |
| `state` | `text` | no | one of `active`; default `active` |
| `period_kind` | `text` | no | one of `week`, `month`, `quarter`, `season` |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `location_id` | - |
| index | `item_id`, `starts_on`, `id` | The demand forecast rows of one item, by date, and the deletion of that record |
| index, where `location_id is not null` | `location_id`, `starts_on`, `id` | The demand forecast rows of one location, by date, and the deletion of that record |
| index | `method`, `starts_on`, `id` | The demand forecast rows filtered by method, by date |
| index | `state`, `starts_on`, `id` | The demand forecast rows filtered by state, by date |
| index | `starts_on`, `id` | The demand forecast list by date, page by page |

### `stock.eco_contribution_scale`

An eco-organisation's scale per material or category, and items' packaging.

- **Entities:** [E-F7-18](../../../02-functional/f07-purchasing-and-stock/data/e-f07-18-eco-contribution-scale.md)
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
| `sector` | `text` | no | one of `packaging`, `electrical`, `furniture` |
| `year` | `smallint` | no | 1,900 to 2,200 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `sector`, `id` | The eco contribution scale rows filtered by sector, the newest first |
| index | `year`, `id` | The eco contribution scale rows filtered by year, the newest first |

### `stock.eco_contribution_scale_rate`

One rate of the scale.

- **Entities:** [E-F7-18](../../../02-functional/f07-purchasing-and-stock/data/e-f07-18-eco-contribution-scale.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `eco_contribution_scale_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `material_or_category` | `text` | no | 1 to 255 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `rate_amount` | `numeric(19,4)` | no | 0 or more |
| `per` | `text` | no | one of `kg`, `unit` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.eco_contribution_scale`](#stockeco_contribution_scale) (`id`), deleted with it | `eco_contribution_scale_id` | - |
| unique | `eco_contribution_scale_id`, `position` | The eco contribution scale rate rows of one eco contribution scale, in order |

### `stock.item`

A item in purchasing and stock.

- **Entities:** [E-F7-06](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md)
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
| `kind` | `text` | no | one of `stocked`, `consumable`, `service`, `kit`; default `stocked` |
| `tracking` | `text` | no | one of `none`, `lot`, `serial`; default `none` |
| `expiry_times` | `text[]` | no | any of `best-before`, `removal`, `alert`; default `{}` |
| `category_id` | `uuid` | no | - |
| `reference` | `text` | no | 1 to 64 characters; unique; proposed |
| `unit` | `text` | no | 1 to 16 characters; proposed |
| `purchase_unit` | `text` | yes | 1 to 16 characters; proposed |
| `purchase_unit_quantity` | `numeric(19,6)` | no | more than 0; default `1`; proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, '') \|\| ' ' \|\| coalesce(reference, ''))` and stored; computed from name, reference and stored. Read through the function find_item, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item_category`](#stockitem_category) (`id`) | `category_id` | - |
| unique | `reference` | One item by its reference, and no second one with it |
| index, gin | `search` | Search of an item by the words of its name or its reference |
| index | `name collate "und-x-icu"`, `id` | The items in the order of their name |
| index | `category_id`, `id` | The item rows of one category, the newest first, and the deletion of that record |

### `stock.item_category`

How items are grouped: the category of an item sets its costing method and valuation mode (BR-F7-07), and the stock value and the carbon of purchases are reported by category.

- **Entities:** [E-F7-30](../../../02-functional/f07-purchasing-and-stock/data/e-f07-30-item-category.md)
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
| `parent_category_id` | `uuid` | yes | - |
| `valuation_mode` | `text` | no | one of `perpetual`, `periodic`; default `perpetual`; one of the two (BR-F7-07) |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `name` | `text` | no | 1 to 200 characters; proposed |
| `costing_method` | `text` | no | one of `standard`, `average`, `first-in-first-out`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item_category`](#stockitem_category) (`id`) | `parent_category_id` | - |
| index, where `parent_category_id is not null` | `parent_category_id`, `id` | The item category rows of one parent category, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The item category list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The item category rows filtered by state, the newest first |

### `stock.item_custom_field_value`

One value of one custom field of one item. A list has one row per value.

- **Entities:** [E-F7-06](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md)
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
| `item_id` | `uuid` | no | - |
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
| foreign key to [`stock.item`](#stockitem) (`id`), deleted with it | `item_id` | - |
| unique | `item_id`, `custom_field_id`, `place` | One custom field value of one item, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `item_id` | A list of item rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `item_id` | A list of item rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `item_id` | A list of item rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `item_id` | A list of item rows filtered or sorted on a custom field, by linked record |

### `stock.item_variant`

Sizes and colours of a product.

- **Entities:** [E-SC02-03](../../../08-sectors/sc02-retail/data/e-sc02-03-product-grid.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `item_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `size` | `text` | no | 1 to 200 characters |
| `colour` | `text` | no | 1 to 200 characters |
| `barcode` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`), deleted with it | `item_id` | - |
| unique | `item_id`, `position` | The item variant rows of one item, in order |

### `stock.landed_cost`

A landed cost in purchasing and stock.

- **Entities:** [E-F7-12](../../../02-functional/f07-purchasing-and-stock/data/e-f07-12-landed-cost.md)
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
| `invoice_id` | `uuid` | no | the id of [`purchasing.supplier_invoice`](purchasing.md#purchasingsupplier_invoice) |
| `split` | `text` | no | one of `equal`, `quantity`, `value`, `weight`, `volume`; default `value` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `stock.landed_cost_receipt`

The receipts of one landed cost, one row each.

- **Entities:** [E-F7-12](../../../02-functional/f07-purchasing-and-stock/data/e-f07-12-landed-cost.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `landed_cost_id` | `uuid` | no | - |
| `receipt_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `landed_cost_id`, `receipt_id` | The receipt rows of one landed cost, each once |
| foreign key to [`stock.landed_cost`](#stocklanded_cost) (`id`), deleted with it | `landed_cost_id` | - |
| foreign key to [`stock.transfer`](#stocktransfer) (`id`) | `receipt_id` | - |
| index | `receipt_id`, `landed_cost_id` | The landed cost rows of one receipt: the same link, read from the other side |

### `stock.location`

A location in purchasing and stock.

- **Entities:** [E-F7-07](../../../02-functional/f07-purchasing-and-stock/data/e-f07-07-location.md)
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
| `warehouse_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 200 characters; unique |
| `storage_category` | `text` | yes | 1 to 200 characters; capacity |
| `removal_strategy` | `text` | yes | one of `fifo`, `lifo`, `fefo`, `closest`, `least-packages`; default `fifo` |
| `count_frequency_days` | `integer` | yes | default `0` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.warehouse`](#stockwarehouse) (`id`) | `warehouse_id` | - |
| unique | `path` | One location by its path, and no second one with it |
| index | `warehouse_id`, `id` | The location rows of one warehouse, the newest first, and the deletion of that record |

### `stock.lot`

A lot or serial in purchasing and stock.

- **Entities:** [E-F7-10](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md)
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
| `number` | `text` | no | 1 to 200 characters; unique per item |
| `item_id` | `uuid` | no | - |
| `expiry_starts_on` | `date` | yes | - |
| `expiry_ends_on` | `date` | yes | check `expiry_ends_on >= expiry_starts_on` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| unique | `item_id`, `number` | One lot by its number in one item, and no second one with it |
| index | `number`, `id` | The lot rows filtered by number, the newest first |

### `stock.packaging_deposit`

A deposit on returnable packaging for one party: what went out, what came back, and the money held or owed (D526).

- **Entities:** [E-F7-25](../../../02-functional/f07-purchasing-and-stock/data/e-f07-25-packaging-deposit.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_id, supplier_id) = 1`, party: one of 2 kinds of records
- **Filtered without an index:** quantity still out

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `packaging_type_id` | `uuid` | no | - |
| `unit_deposit_amount` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `quantity_out` | `numeric(19,6)` | no | 0 or more; default `0` |
| `quantity_returned` | `numeric(19,6)` | yes | default `0`; 0 up to out |
| `deposit_held_amount` | `numeric(19,4)` | yes | computed |
| `deposit_refunded_amount` | `numeric(19,4)` | yes | default `0`; computed |
| `direction` | `text` | no | one of `customer-deposit`, `supplier-deposit`; default `customer-deposit`; one of the two |
| `state` | `text` | no | one of `open`, `partly-returned`, `closed`, `written-off`; default `open` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `delivery_note_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `packaging_type_id` | - |
| foreign key to [`stock.delivery_note`](#stockdelivery_note) (`id`) | `delivery_note_id` | - |
| index | `packaging_type_id`, `id` | The packaging deposit rows of one packaging type, the newest first, and the deletion of that record |
| index, where `delivery_note_id is not null` | `delivery_note_id`, `id` | The packaging deposit rows of one delivery note, the newest first, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `id` | The packaging deposit rows of one customer, the newest first |
| index | `state`, `id` | The packaging deposit rows filtered by state, the newest first |

### `stock.periodic_count`

The valuation of one period's count under the periodic method: the quantities, the values and the stock variation (D526).

- **Entities:** [E-F7-24](../../../02-functional/f07-purchasing-and-stock/data/e-f07-24-periodic-count.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `counted`, `valued`, `approved`, `reversed`
- **Filtered without an index:** closing value (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `period_id` | `uuid` | no | the id of [`accounting.fiscal_period`](accounting.md#accountingfiscal_period) |
| `stock_count_id` | `uuid` | no | - |
| `opening_value` | `numeric(19,4)` | no | the previous closing value |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `purchases_amount` | `numeric(19,4)` | no | from posted supplier invoices |
| `closing_value` | `numeric(19,4)` | no | from the count and the costs |
| `stock_variation_amount` | `numeric(19,4)` | no | opening plus purchases minus closing |
| `entry_id` | `uuid` | yes | the id of [`accounting.journal_entry`](accounting.md#accountingjournal_entry) |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `counted`, `valued`, `approved`, `posted`, `reversed`; default `counted` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.stock_count`](#stockstock_count) (`id`) | `stock_count_id` | - |
| index | `stock_count_id`, `id` | The periodic count rows of one stock count, the newest first, and the deletion of that record |
| index | `period_id`, `id` | The periodic count rows of one period, the newest first |
| index | `state`, `id` | The periodic count rows filtered by state, the newest first |

### `stock.reordering_rule`

A reordering rule in purchasing and stock.

- **Entities:** [E-F7-09](../../../02-functional/f07-purchasing-and-stock/data/e-f07-09-reordering-rule.md)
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
| `item_id` | `uuid` | no | - |
| `location_id` | `uuid` | no | - |
| `trigger` | `text` | no | one of `automatic`, `manual`; default `manual`; BR-F7-02 |
| `visibility_days` | `integer` | yes | default `0` |
| `min_quantity` | `numeric(19,6)` | no | 0 or more |
| `max_quantity` | `numeric(19,6)` | no | check `max_quantity > min_quantity` |
| `multiple_quantity` | `numeric(19,6)` | no | more than 0; default `1` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `location_id` | - |
| index | `item_id`, `id` | The reordering rule rows of one item, the newest first, and the deletion of that record |
| index | `location_id`, `id` | The reordering rule rows of one location, the newest first, and the deletion of that record |

### `stock.repair_order`

A repair of a product.

- **Entities:** [E-F7-14](../../../02-functional/f07-purchasing-and-stock/data/e-f07-14-repair-order.md)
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
| `product_id` | `uuid` | no | - |
| `serial` | `text` | no | 1 to 200 characters; proposed |
| `under_warranty` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `to-do`, `in-repair`, `done`, `invoiced`; default `to-do` |
| `lot_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `product_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| index | `product_id`, `id` | The repair order rows of one product, the newest first, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `id` | The repair order rows of one lot, the newest first, and the deletion of that record |

### `stock.repair_order_labour`

One labour line of a repair order.

- **Entities:** [E-F7-14](../../../02-functional/f07-purchasing-and-stock/data/e-f07-14-repair-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `repair_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `hours` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.repair_order`](#stockrepair_order) (`id`), deleted with it | `repair_order_id` | - |
| unique | `repair_order_id`, `position` | The repair order labour rows of one repair order, in order |

### `stock.repair_order_part`

One part of a repair order.

- **Entities:** [E-F7-14](../../../02-functional/f07-purchasing-and-stock/data/e-f07-14-repair-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `repair_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | - |
| `label` | `text` | no | 1 to 200 characters |
| `quantity` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.repair_order`](#stockrepair_order) (`id`), deleted with it | `repair_order_id` | - |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| unique | `repair_order_id`, `position` | The repair order part rows of one repair order, in order |
| index, where `item_id is not null` | `item_id`, `id` | The repair order part rows of one item, the newest first, and the deletion of that record |

### `stock.route`

A route in purchasing and stock.

- **Entities:** [E-F7-08](../../../02-functional/f07-purchasing-and-stock/data/e-f07-08-route.md)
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
| `applies_to` | `text` | no | one of `item`, `category`, `warehouse`, `packaging`; default `warehouse` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The route of one name: never two |

### `stock.route_rule`

One rule that moves goods from one place to the next.

- **Entities:** [E-F7-08](../../../02-functional/f07-purchasing-and-stock/data/e-f07-08-route.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `from_location_id <> to_location_id`, a rule moves goods to another place

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `route_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `push`, `pull` |
| `from_location_id` | `uuid` | no | - |
| `to_location_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.route`](#stockroute) (`id`), deleted with it | `route_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `from_location_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `to_location_id` | - |
| unique | `route_id`, `position` | The route rule rows of one route, in order |
| index | `from_location_id`, `id` | The route rule rows of one from location, the newest first, and the deletion of that record |
| index | `to_location_id`, `id` | The route rule rows of one to location, the newest first, and the deletion of that record |

### `stock.safety_data_sheet`

A hazardous item's safety data sheet and storage class.

- **Entities:** [E-F7-19](../../../02-functional/f07-purchasing-and-stock/data/e-f07-19-safety-data-sheet.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(storage_limit is null) = (storage_limit_unit is null)`, the limit comes with its unit
- **Filtered without an index:** class, hazardous stock register

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `item_id` | `uuid` | no | - |
| `dated_on` | `date` | no | current |
| `hazard_classes` | `text[]` | no | 1 to 200 values |
| `sheet_version` | `text` | no | 1 to 32 characters; the version people read, not the version of the row |
| `storage_class` | `text` | no | 1 to 32 characters |
| `storage_limit` | `numeric(19,6)` | yes | more than 0 |
| `storage_limit_unit` | `text` | yes | 1 to 16 characters |
| `state` | `text` | no | one of `active`, `superseded`; default `active` |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; safety data sheet PDF, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| unique | `item_id`, `sheet_version` | One safety data sheet by its sheet version in one item, and no second one with it |

### `stock.slotting_proposal`

A proposal to move an item to a better storage location, with its reason and expected gain (D526).

- **Entities:** [E-F7-27](../../../02-functional/f07-purchasing-and-stock/data/e-f07-27-slotting-proposal.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** from, date of analysis

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `item_id` | `uuid` | no | - |
| `from_location_id` | `uuid` | no | - |
| `to_location_id` | `uuid` | no | - |
| `reason` | `text` | no | 1 to 10,000 characters; from the analysis |
| `expected_gain_metres_per_pick` | `numeric(19,6)` | yes | - |
| `move_task_id` | `uuid` | yes | - |
| `analysed_on` | `date` | no | default `current_date`; not in the future |
| `state` | `text` | no | one of `proposed`, `approved`, `rejected`, `postponed`, `done`; default `proposed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `from_location_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `to_location_id` | - |
| foreign key to [`stock.transfer`](#stocktransfer) (`id`) | `move_task_id` | - |
| index | `item_id`, `id` | The slotting proposal rows of one item, the newest first, and the deletion of that record |
| index | `from_location_id`, `id` | The slotting proposal rows of one from location, the newest first, and the deletion of that record |
| index | `to_location_id`, `id` | The slotting proposal rows of one to location, the newest first, and the deletion of that record |
| index, where `move_task_id is not null` | `move_task_id`, `id` | The slotting proposal rows of one move task, the newest first, and the deletion of that record |
| index | `state`, `id` | The slotting proposal rows filtered by state, the newest first |

### `stock.stock_count`

A stock count in purchasing and stock.

- **Entities:** [E-F7-11](../../../02-functional/f07-purchasing-and-stock/data/e-f07-11-stock-count.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `to-count`, `counted`, `to-approve`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `location_id` | `uuid` | no | - |
| `state` | `text` | no | one of `to-count`, `counted`, `to-approve`, `applied`; default `to-count`; BR-F7-06 |
| `counted_on` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `location_id` | - |
| index | `location_id`, `id` | The stock count rows of one location, the newest first, and the deletion of that record |

### `stock.stock_count_line`

One item counted at one place.

- **Entities:** [E-F7-11](../../../02-functional/f07-purchasing-and-stock/data/e-f07-11-stock-count.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `stock_count_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | proposed |
| `lot_id` | `uuid` | yes | proposed |
| `expected_quantity` | `numeric(19,6)` | no | proposed |
| `counted_quantity` | `numeric(19,6)` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.stock_count`](#stockstock_count) (`id`), deleted with it | `stock_count_id` | - |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| unique | `stock_count_id`, `position` | The stock count line rows of one stock count, in order |
| index | `item_id`, `id` | The stock count line rows of one item, the newest first, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `id` | The stock count line rows of one lot, the newest first, and the deletion of that record |

### `stock.stock_level`

The quantity of an item, a lot and a location now, changed in the transaction of each move

- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `item_id` | `uuid` | no | proposed |
| `location_id` | `uuid` | no | proposed |
| `lot_id` | `uuid` | yes | proposed |
| `quantity` | `numeric(19,6)` | no | default `0`; proposed |
| `reserved_quantity` | `numeric(19,6)` | no | default `0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `location_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| unique nulls not distinct | `item_id`, `location_id`, `lot_id` | The stock of one item, place and lot, read and changed in one row |
| index | `location_id`, `item_id` | What one place holds |
| index, where `lot_id is not null` | `lot_id`, `id` | The stock level rows of one lot, the newest first, and the deletion of that record |

### `stock.stock_move`

One quantity of an item that left a location and reached another. A done transfer (E-F7-04) is made of stock moves; they are never changed, and a mistake is corrected by a move in the opposite direction. The stock of an item at a location is the sum of its moves, kept ready as a computed table that no entity page describes (stock service).

- **Entities:** [E-F7-29](../../../02-functional/f07-purchasing-and-stock/data/e-f07-29-stock-move.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Filtered without an index:** serial, location

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `transfer_id` | `uuid` | no | - |
| `item_id` | `uuid` | no | - |
| `from_location_id` | `uuid` | no | - |
| `to_location_id` | `uuid` | no | - |
| `reverses_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `recorded`; default `recorded` |
| `lot_id` | `uuid` | yes | proposed |
| `quantity` | `numeric(19,6)` | no | more than 0; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_cost` | `numeric(19,4)` | no | proposed |
| `moved_at` | `timestamptz` | no | default `now()`; proposed |
| `transfer_line_id` | `uuid` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.transfer`](#stocktransfer) (`id`) | `transfer_id` | - |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `from_location_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `to_location_id` | - |
| foreign key to [`stock.stock_move`](#stockstock_move) (`id`) | `reverses_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| foreign key to [`stock.transfer_line`](#stocktransfer_line) (`id`) | `transfer_line_id` | - |
| index | `item_id`, `moved_at`, `id` | The movements of one item, by date |
| index | `transfer_id`, `moved_at`, `id` | The stock move rows of one transfer, by date, and the deletion of that record |
| index | `from_location_id`, `moved_at`, `id` | The stock move rows of one from location, by date, and the deletion of that record |
| index | `to_location_id`, `moved_at`, `id` | The stock move rows of one to location, by date, and the deletion of that record |
| index, where `reverses_id is not null` | `reverses_id`, `moved_at`, `id` | The stock move rows of one reverses, by date, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `moved_at`, `id` | The stock move rows of one lot, by date, and the deletion of that record |
| index, where `transfer_line_id is not null` | `transfer_line_id`, `moved_at`, `id` | The stock move rows of one transfer line, by date, and the deletion of that record |
| index | `moved_at`, `id` | The stock move list by date, page by page |

### `stock.stock_owner`

The owner of a quantity of an item in a location, when it is not only the company: consigned in or out (D526).

- **Entities:** [E-F7-23](../../../02-functional/f07-purchasing-and-stock/data/e-f07-23-stock-owner.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(supplier_id, customer_id) = 1`, owner record: one of 2 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `item_id` | `uuid` | no | - |
| `lot_id` | `uuid` | yes | - |
| `location_id` | `uuid` | no | - |
| `owned_by` | `text` | no | one of `supplier`, `customer`, `company`; default `supplier`; one of the three |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `quantity_received` | `numeric(19,6)` | no | more than 0 |
| `quantity_used` | `numeric(19,6)` | yes | default `0`; 0 up to received |
| `agreed_price` | `numeric(19,4)` | yes | within the agreement |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `received_on` | `date` | no | default `current_date`; not in the future |
| `state` | `text` | no | one of `held`, `used`, `settled`, `returned`; default `held` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `location_id` | - |
| index | `item_id`, `received_on`, `id` | The stock owner rows of one item, by date, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `received_on`, `id` | The stock owner rows of one lot, by date, and the deletion of that record |
| index | `location_id`, `received_on`, `id` | The stock owner rows of one location, by date, and the deletion of that record |
| index | `owner_id`, `received_on`, `id` | The stock owner rows of one owner, by date |
| index | `state`, `received_on`, `id` | The stock owner rows filtered by state, by date |
| index | `received_on`, `id` | The stock owner list by date, page by page |

### `stock.transfer`

A transfer in purchasing and stock.

- **Entities:** [E-F7-04](../../../02-functional/f07-purchasing-and-stock/data/e-f07-04-transfer.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `planned`, `in-progress`, `in-transit`
- **Check:** `num_nonnulls(supplier_id, customer_id) <= 1`, partner: one of 2 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `receipt`, `internal`, `delivery`, `return` |
| `step` | `text` | no | one of `input`, `quality`, `stock`, `pick`, `pack`, `output` |
| `from_location_id` | `uuid` | no | - |
| `to_location_id` | `uuid` | no | - |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `purchase_order_id` | `uuid` | yes | the id of [`purchasing.purchase_order`](purchasing.md#purchasingpurchase_order) |
| `batch_or_wave` | `text` | yes | 1 to 200 characters; filled once after the document is frozen, then never changed |
| `carrier_id` | `uuid` | yes | - |
| `number` | `text` | no | 1 to 64 characters; unique; proposed |
| `planned_on` | `date` | yes | proposed |
| `done_at` | `timestamptz` | yes | filled once after the document is frozen, then never changed; proposed |
| `state` | `text` | no | one of `planned`, `in-progress`, `in-transit`, `done`, `lost`, `cancelled`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `from_location_id` | - |
| foreign key to [`stock.location`](#stocklocation) (`id`) | `to_location_id` | - |
| foreign key to [`stock.carrier`](#stockcarrier) (`id`) | `carrier_id` | - |
| unique | `number` | One transfer by its number, and no second one with it |
| index | `from_location_id`, `id` | The transfer rows of one from location, the newest first, and the deletion of that record |
| index | `to_location_id`, `id` | The transfer rows of one to location, the newest first, and the deletion of that record |
| index, where `carrier_id is not null` | `carrier_id`, `id` | The transfer rows of one carrier, the newest first, and the deletion of that record |

### `stock.transfer_line`

One item asked and moved by a transfer.

- **Entities:** [E-F7-04](../../../02-functional/f07-purchasing-and-stock/data/e-f07-04-transfer.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `transfer_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | proposed |
| `lot_id` | `uuid` | yes | needed when the item is tracked; proposed |
| `planned_quantity` | `numeric(19,6)` | no | more than 0; proposed |
| `moved_quantity` | `numeric(19,6)` | no | 0 or more; default `0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`stock.transfer`](#stocktransfer) (`id`), deleted with it | `transfer_id` | - |
| foreign key to [`stock.item`](#stockitem) (`id`) | `item_id` | - |
| foreign key to [`stock.lot`](#stocklot) (`id`) | `lot_id` | - |
| unique | `transfer_id`, `position` | The transfer line rows of one transfer, in order |
| index | `item_id`, `id` | The transfer line rows of one item, the newest first, and the deletion of that record |
| index, where `lot_id is not null` | `lot_id`, `id` | The transfer line rows of one lot, the newest first, and the deletion of that record |

### `stock.warehouse`

A building or a yard that holds locations, with its address and whether it is the company's own or a third party's. The locations of E-F7-07 belong to one warehouse, the stock value is reported by warehouse (reports), and a third-party warehouse is the one of UC-F7-16.

- **Entities:** [E-F7-28](../../../02-functional/f07-purchasing-and-stock/data/e-f07-28-warehouse.md)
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
| `code` | `text` | no | 1 to 200 characters; unique in the company, short |
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `address` | `text` | no | 1 to 200 characters |
| `kind` | `text` | no | one of `own`, `third-party`; default `own`; one of the two |
| `state` | `text` | no | one of `active`, `archived`; default `active`; the lifecycle below; a warehouse with stock is not archived |
| `name` | `text` | no | 1 to 200 characters; unique; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One warehouse by its code, and no second one with it |
| unique | `name` | One warehouse by its name, and no second one with it |
| index | `kind`, `id` | The warehouse rows filtered by kind, the newest first |
| index | `state`, `id` | The warehouse rows filtered by state, the newest first |

---

⬅️ [Simulation](simulation.md) · ⬆️ [Up](README.md) · ➡️ [Plugin store](store.md)
