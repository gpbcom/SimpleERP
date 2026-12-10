🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🏭 Manufacturing

# 🏭 Manufacturing: the tables of `manufacturing`

**Status:** ✅ specified

The 50 tables of the schema `manufacturing`, with their columns, keys and indexes. The entities they hold are on
[Manufacturing](../services/manufacturing.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `manufacturing.bill_of_materials`

What a product is made of.

- **Entities:** [E-F12-01](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `kind` | `text` | no | one of `manufacture`, `kit`, `subcontract`; default `manufacture` |
| `by_products` | `text[]` | no | any of `product`, `quantity`; default `{}` |
| `state` | `text` | no | one of `draft`, `approved`, `retired`; default `draft`; BR-F12-02 |
| `bill_version` | `integer` | no | 1 or more; the version people read, not the version of the row |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `product_id`, `bill_version` | One bill of materials by its bill version in one product, and no second one with it |

### `manufacturing.bill_of_materials_custom_field_value`

One value of one custom field of one bill of materials. A list has one row per value.

- **Entities:** [E-F12-01](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md)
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
| `bill_of_materials_id` | `uuid` | no | - |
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
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`), deleted with it | `bill_of_materials_id` | - |
| unique | `bill_of_materials_id`, `custom_field_id`, `place` | One custom field value of one bill of materials, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `bill_of_materials_id` | A list of bill of materials rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `bill_of_materials_id` | A list of bill of materials rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `bill_of_materials_id` | A list of bill of materials rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `bill_of_materials_id` | A list of bill of materials rows filtered or sorted on a custom field, by linked record |

### `manufacturing.bill_of_materials_line`

One component.

- **Entities:** [E-F12-01](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bill_of_materials_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `component_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0 |
| `unit` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`), deleted with it | `bill_of_materials_id` | - |
| unique | `bill_of_materials_id`, `position` | The bill of materials line rows of one bill of materials, in order |

### `manufacturing.cad_document`

A drawing, model or specification kept in the file store, linked by reference and revision to a product, a bill of materials or a routing step (D531).

- **Entities:** [E-F12-30](../../../02-functional/f12-manufacturing/data/e-f12-30-cad-document.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(released_by_id is null) = (released_on is null)`, the person and the moment come together
- **Check:** `num_nonnulls(item_id, bill_of_materials_id, routing_operation_id) >= 1`, linked to one of them at least
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** linked object, revisions waiting for review

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `reference` | `text` | no | 1 to 200 characters; unique with the revision |
| `revision` | `text` | no | 1 to 200 characters |
| `file_link` | `text` | no | 1 to 200 characters |
| `format` | `text` | no | one of `step`, `pdf`, `dwg`, `other` |
| `change_reason_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `draft`, `in-review`, `released`, `superseded`, `withdrawn`; default `draft` |
| `released_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `released_on` | `date` | yes | - |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `bill_of_materials_id` | `uuid` | yes | - |
| `routing_operation_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; drawing, 3D model or specification (step, pdf, dwg), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.engineering_change`](#manufacturingengineering_change) (`id`) | `change_reason_id` | - |
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`) | `bill_of_materials_id` | - |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`) | `routing_operation_id` | - |
| unique | `reference`, `revision` | One cad document by its revision in one reference, and no second one with it |
| index, where `change_reason_id is not null` | `change_reason_id`, `id` | The cad document rows of one change reason, the newest first, and the deletion of that record |
| index, where `bill_of_materials_id is not null` | `bill_of_materials_id`, `id` | The cad document rows of one bill of materials, the newest first, and the deletion of that record |
| index, where `routing_operation_id is not null` | `routing_operation_id`, `id` | The cad document rows of one routing operation, the newest first, and the deletion of that record |
| index | `revision`, `id` | The cad document rows filtered by revision, the newest first |
| index | `state`, `id` | The cad document rows filtered by state, the newest first |

### `manufacturing.calibration`

A measuring instrument's calibration interval, results and certificates.

- **Entities:** [E-F12-16](../../../02-functional/f12-manufacturing/data/e-f12-16-calibration.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** due date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `instrument_id` | `uuid` | no | - |
| `interval_months` | `integer` | no | - |
| `result` | `text` | no | one of `within`, `out-of-tolerance` |
| `next_due_on` | `date` | no | - |
| `state` | `text` | no | one of `blocked`; default `blocked` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; calibration certificate, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.equipment`](#manufacturingequipment) (`id`) | `instrument_id` | - |
| index | `instrument_id`, `id` | The calibration rows of one instrument, the newest first, and the deletion of that record |

### `manufacturing.component_consumption`

A lot or serial consumed by an order.

- **Entities:** [E-F12-06](../../../02-functional/f12-manufacturing/data/e-f12-06-component-consumption.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `order_id` | `uuid` | no | - |
| `component_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `lot_id` | `uuid` | no | the id of [`stock.lot`](stock.md#stocklot) |
| `quantity` | `numeric(19,6)` | no | 0 or more; stock >= 0 (BR-F12-05) |
| `finished_lot_id` | `uuid` | no | the id of [`stock.lot`](stock.md#stocklot) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `order_id` | - |
| index | `order_id`, `id` | The component consumption rows of one order, the newest first, and the deletion of that record |

### `manufacturing.control_chart`

A control point's measures, limits and signals.

- **Entities:** [E-F12-20](../../../02-functional/f12-manufacturing/data/e-f12-20-control-chart.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `lower_limit <= mean and mean <= upper_limit`, the mean is between the limits

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `control_point_id` | `uuid` | no | - |
| `lower_limit` | `numeric(19,6)` | no | - |
| `mean` | `numeric(19,6)` | no | - |
| `upper_limit` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.quality_control_point`](#manufacturingquality_control_point) (`id`) | `control_point_id` | - |
| index | `control_point_id`, `id` | The control chart rows of one control point, the newest first, and the deletion of that record |

### `manufacturing.control_chart_signal`

One point out of the limits, with its cause.

- **Entities:** [E-F12-20](../../../02-functional/f12-manufacturing/data/e-f12-20-control-chart.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `control_chart_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `value` | `numeric(19,6)` | no | - |
| `cause` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.control_chart`](#manufacturingcontrol_chart) (`id`), deleted with it | `control_chart_id` | - |
| unique | `control_chart_id`, `position` | The control chart signal rows of one control chart, in order |

### `manufacturing.energy_reading`

Energy used by a work centre in a period and its allocation.

- **Entities:** [E-F12-23](../../../02-functional/f12-manufacturing/data/e-f12-23-energy-reading.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Filtered without an index:** centre

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `work_centre_id` | `uuid` | no | - |
| `period_on` | `date` | no | - |
| `energy_kwh` | `numeric(19,6)` | no | - |
| `method` | `text` | no | one of `meter`, `estimated` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| index | `work_centre_id`, `period_on`, `id` | The energy reading rows of one work centre, by date, and the deletion of that record |
| index | `period_on`, `id` | The energy reading list by date, page by page |

### `manufacturing.engineering_change`

A reviewed change to a product, BoM or routing.

- **Entities:** [E-F12-11](../../../02-functional/f12-manufacturing/data/e-f12-11-engineering-change.md)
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
| `reference` | `text` | no | 1 to 200 characters; unique |
| `object` | `text` | no | one of `product`, `bom`, `routing` |
| `from_version` | `text` | no | 1 to 64 characters |
| `to_version` | `text` | no | 1 to 64 characters |
| `state` | `text` | no | one of `active`; default `active` |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `bill_of_materials_id` | `uuid` | yes | - |
| `routing_operation_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`) | `bill_of_materials_id` | - |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`) | `routing_operation_id` | - |
| unique | `reference` | One engineering change by its reference, and no second one with it |
| index, where `bill_of_materials_id is not null` | `bill_of_materials_id`, `id` | The engineering change rows of one bill of materials, the newest first, and the deletion of that record |
| index, where `routing_operation_id is not null` | `routing_operation_id`, `id` | The engineering change rows of one routing operation, the newest first, and the deletion of that record |

### `manufacturing.engineering_change_approval`

One person who must approve the change.

- **Entities:** [E-F12-11](../../../02-functional/f12-manufacturing/data/e-f12-11-engineering-change.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `engineering_change_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `approver_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `approved_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.engineering_change`](#manufacturingengineering_change) (`id`), deleted with it | `engineering_change_id` | - |
| unique | `engineering_change_id`, `position` | The engineering change approval rows of one engineering change, in order |

### `manufacturing.equipment`

A machine or tool, with its checks.

- **Entities:** [E-F12-09](../../../02-functional/f12-manufacturing/data/e-f12-09-equipment.md)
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
| `name` | `text` | no | 1 to 200 characters; unique serial |
| `serial` | `text` | no | 1 to 200 characters |
| `work_centre_id` | `uuid` | yes | - |
| `check_period_months` | `integer` | yes | more than 0 |
| `next_check_on` | `date` | yes | - |
| `declaration_reference` | `text` | yes | 1 to 255 characters; the declaration of conformity |
| `manual_reference` | `text` | yes | 1 to 255 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| unique | `serial` | One equipment by its serial, and no second one with it |
| index, where `work_centre_id is not null` | `work_centre_id`, `id` | The equipment rows of one work centre, the newest first, and the deletion of that record |

### `manufacturing.equipment_custom_field_value`

One value of one custom field of one equipment. A list has one row per value.

- **Entities:** [E-F12-09](../../../02-functional/f12-manufacturing/data/e-f12-09-equipment.md)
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
| `equipment_id` | `uuid` | no | - |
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
| foreign key to [`manufacturing.equipment`](#manufacturingequipment) (`id`), deleted with it | `equipment_id` | - |
| unique | `equipment_id`, `custom_field_id`, `place` | One custom field value of one equipment, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `equipment_id` | A list of equipment rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `equipment_id` | A list of equipment rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `equipment_id` | A list of equipment rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `equipment_id` | A list of equipment rows filtered or sorted on a custom field, by linked record |

### `manufacturing.fmea_line`

A failure mode with its ratings and actions.

- **Entities:** [E-F12-19](../../../02-functional/f12-manufacturing/data/e-f12-19-fmea-line.md)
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
| `product_or_step` | `text` | no | 1 to 200 characters |
| `mode` | `text` | no | 1 to 200 characters |
| `effect` | `text` | no | 1 to 200 characters |
| `cause` | `text` | no | 1 to 10,000 characters |
| `action_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `action_on` | `date` | yes | - |
| `action_status` | `text` | yes | one of `to-do`, `done`; proposed |
| `severity` | `smallint` | no | 1 to 10 |
| `occurrence` | `smallint` | no | 1 to 10 |
| `detection` | `smallint` | no | 1 to 10 |
| `priority` | `smallint` | no | check `priority = severity * occurrence * detection` |
| `state` | `text` | no | one of `open`, `done`; default `open` |
| `bill_of_materials_id` | `uuid` | yes | - |
| `routing_operation_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`) | `bill_of_materials_id` | - |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`) | `routing_operation_id` | - |
| index, where `bill_of_materials_id is not null` | `bill_of_materials_id`, `id` | The fmea line rows of one bill of materials, the newest first, and the deletion of that record |
| index, where `routing_operation_id is not null` | `routing_operation_id`, `id` | The fmea line rows of one routing operation, the newest first, and the deletion of that record |
| index | `priority`, `id` | The fmea line rows filtered by priority, the newest first |

### `manufacturing.kanban_card`

A card for one container of an item at a point of use, which triggers its replenishment (D531).

- **Entities:** [E-F12-31](../../../02-functional/f12-manufacturing/data/e-f12-31-kanban-card.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** cards waiting longest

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
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `location_id` | `uuid` | no | the id of [`stock.location`](stock.md#stocklocation) |
| `container_size` | `integer` | no | more than 0; above 0 |
| `source` | `text` | no | one of `production-order`, `purchase-request`, `transfer` |
| `last_replenishment` | `text` | yes | 1 to 200 characters |
| `emptied_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `full`, `empty`, `replenishing`, `suspended`, `retired`; default `full` |
| `reordering_rule_id` | `uuid` | yes | the id of [`stock.reordering_rule`](stock.md#stockreordering_rule) |
| `manufacturing_order_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `manufacturing_order_id` | - |
| unique | `number` | One kanban card by its number, and no second one with it |
| index, where `manufacturing_order_id is not null` | `manufacturing_order_id`, `id` | The kanban card rows of one manufacturing order, the newest first, and the deletion of that record |
| index | `item_id`, `id` | The kanban card rows of one item, the newest first |
| index | `location_id`, `id` | The kanban card rows of one location, the newest first |
| index | `state`, `id` | The kanban card rows filtered by state, the newest first |

### `manufacturing.machine_signal`

A count, time or stop from a machine.

- **Entities:** [E-F12-13](../../../02-functional/f12-manufacturing/data/e-f12-13-machine-signal.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: Raw signals are kept 13 months, and machines send them without end

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `work_centre_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `count`, `cycle`, `stop`, `start` |
| `value` | `integer` | yes | - |
| `reason` | `text` | yes | 1 to 10,000 characters |
| `happened_at` | `timestamptz` | no | BR-F12-08 |
| `source` | `text` | no | 1 to 200 characters; BR-F12-08; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| index | `work_centre_id`, `happened_at`, `id` | The machine signal rows of one work centre, by date, and the deletion of that record |
| index | `happened_at`, `id` | The machine signal list by date, page by page |

### `manufacturing.maintenance_request`

Preventive or corrective work on equipment.

- **Entities:** [E-F12-10](../../../02-functional/f12-manufacturing/data/e-f12-10-maintenance-request.md)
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
| `equipment_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `preventive`, `corrective`, `legal-check`; default `corrective` |
| `planned_on` | `date` | yes | BR-F12-10 |
| `done_on` | `date` | yes | BR-F12-10 |
| `result` | `text` | yes | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.equipment`](#manufacturingequipment) (`id`) | `equipment_id` | - |
| index | `equipment_id`, `id` | The maintenance request rows of one equipment, the newest first, and the deletion of that record |

### `manufacturing.maintenance_request_file`

One file of maintenance result report.

- **Entities:** [E-F12-10](../../../02-functional/f12-manufacturing/data/e-f12-10-maintenance-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `maintenance_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; maintenance result report, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.maintenance_request`](#manufacturingmaintenance_request) (`id`), deleted with it | `maintenance_request_id` | - |
| unique | `maintenance_request_id`, `position` | The maintenance request file rows of one maintenance request, in order |

### `manufacturing.manufacturing_order`

An order to make a quantity of a product or, of the kind unbuild, rework or repair, to take finished goods apart, rework a defect or repair a customer's item (UC-F12-11): the parts and the work are recorded, the recovered parts return to stock with their lots (BR-F12-04), an unknown lot is asked, and a customer repair closes with an invoice proposed (F6). The unbuild order the flow charts name "Unbuild" is this entity of the kind unbuild, not a separate one (E-F12-29, D573).

- **Entities:** [E-F12-04](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(lot_number, serial_number) <= 1`, a lot or a serial
- **Filtered without an index:** date, lot, serial

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `reference` | `text` | no | 1 to 200 characters; unique |
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0; > 0 |
| `kind` | `text` | no | one of `make`, `unbuild`, `rework`, `repair`, `subcontract`; default `make`; unbuild, rework and repair are opened by UC-F12-11 |
| `source_order_id` | `uuid` | yes | - |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); may hold personal data |
| `work` | `text` | yes | 1 to 200 characters |
| `under_guarantee` | `boolean` | no | default `false`; for a repair |
| `invoice_id` | `uuid` | yes | the id of [`sales.invoice`](sales.md#salesinvoice) |
| `state` | `text` | no | one of `draft`, `confirmed`, `in-progress`, `done`, `cancelled`; default `draft`; BR-F12-03 |
| `bill_version` | `integer` | yes | 1 or more; the version of the bill when the order was confirmed |
| `routing_version` | `integer` | yes | 1 or more; the version of the routing when the order was confirmed |
| `lot_number` | `text` | yes | 1 to 64 characters |
| `serial_number` | `text` | yes | 1 to 64 characters |
| `bill_of_materials_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `source_order_id` | - |
| foreign key to [`manufacturing.bill_of_materials`](#manufacturingbill_of_materials) (`id`) | `bill_of_materials_id` | - |
| unique | `reference` | One manufacturing order by its reference, and no second one with it |
| index, where `source_order_id is not null` | `source_order_id`, `id` | The manufacturing order rows of one source order, the newest first, and the deletion of that record |
| index, where `bill_of_materials_id is not null` | `bill_of_materials_id`, `id` | The manufacturing order rows of one bill of materials, the newest first, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `id` | The manufacturing order rows of one customer, the newest first |
| index | `kind`, `id` | The manufacturing order rows filtered by kind, the newest first |

### `manufacturing.manufacturing_order_part`

One part of a repair or a dismantling.

- **Entities:** [E-F12-04](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `manufacturing_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `action` | `text` | no | 1 to 200 characters |
| `lot_id` | `uuid` | yes | the id of [`stock.lot`](stock.md#stocklot) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`), deleted with it | `manufacturing_order_id` | - |
| unique | `manufacturing_order_id`, `position` | The manufacturing order part rows of one manufacturing order, in order |

### `manufacturing.master_plan_line`

Planned production of a product per period.

- **Entities:** [E-F12-12](../../../02-functional/f12-manufacturing/data/e-f12-12-master-plan-line.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `period_week` | `date` | no | check `extract(isodow from period_week) = 1` |
| `forecast` | `integer` | no | 0 or more; default `0`; >= 0 |
| `planned` | `integer` | no | 0 or more; >= 0 |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `period_week`, `id` | The master plan line list by date, page by page |

### `manufacturing.master_plan_line_proposal`

One manufacturing order proposed by the line.

- **Entities:** [E-F12-12](../../../02-functional/f12-manufacturing/data/e-f12-12-master-plan-line.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `master_plan_line_id` | `uuid` | no | - |
| `manufacturing_order_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `master_plan_line_id`, `manufacturing_order_id` | The manufacturing order rows of one master plan line, each once |
| foreign key to [`manufacturing.master_plan_line`](#manufacturingmaster_plan_line) (`id`), deleted with it | `master_plan_line_id` | - |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `manufacturing_order_id` | - |
| index | `manufacturing_order_id`, `master_plan_line_id` | The master plan line rows of one manufacturing order: the same link, read from the other side |

### `manufacturing.mps_line`

A product's planned production in one week of the master production schedule, firmed against capacity and released as production orders (D531). It takes its quantities from the plan line of the same product and period (E-F12-12 Master plan line).

- **Entities:** [E-F12-32](../../../02-functional/f12-manufacturing/data/e-f12-32-mps-line.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** weeks over capacity

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `week` | `date` | no | check `extract(isodow from week) = 1`; unique pair with the product |
| `forecast` | `integer` | no | 0 or more; default `0`; >= 0 |
| `firm_orders` | `integer` | no | 0 or more; default `0`; >= 0 |
| `planned_production` | `integer` | no | 0 or more; >= 0 |
| `available_to_promise` | `integer` | no | computed |
| `load_hours` | `numeric(19,6)` | no | computed from the routing |
| `note_on_over_capacity` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `draft`, `firm`, `released`, `closed`, `cancelled`; default `draft` |
| `master_plan_line_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.master_plan_line`](#manufacturingmaster_plan_line) (`id`) | `master_plan_line_id` | - |
| unique | `product_id`, `week` | One mps line by its week in one product, and no second one with it |
| index, where `master_plan_line_id is not null` | `master_plan_line_id`, `week`, `id` | The mps line rows of one master plan line, by date, and the deletion of that record |
| index | `state`, `week`, `id` | The mps line rows filtered by state, by date |
| index | `week`, `id` | The mps line list by date, page by page |

### `manufacturing.non_conformity`

A defect found and its handling.

- **Entities:** [E-F12-08](../../../02-functional/f12-manufacturing/data/e-f12-08-non-conformity.md)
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
| `reference` | `text` | no | 1 to 200 characters; unique |
| `order_id` | `uuid` | no | - |
| `lot_id` | `uuid` | no | the id of [`stock.lot`](stock.md#stocklot) |
| `cause` | `text` | yes | 1 to 10,000 characters |
| `action` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `open`, `in-progress`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `order_id` | - |
| unique | `reference` | One non conformity by its reference, and no second one with it |
| index | `order_id`, `id` | The non conformity rows of one order, the newest first, and the deletion of that record |

### `manufacturing.product_compliance_file`

The compliance documents of a product.

- **Entities:** [E-F12-14](../../../02-functional/f12-manufacturing/data/e-f12-14-product-compliance-file.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `documents` | `text[]` | no | any of `declaration`, `technical-file`, `manual`; default `{}`; BR-F12-13 |
| `substances` | `text[]` | yes | 0 to 200 values |
| `notifications` | `text[]` | yes | 0 to 200 values |
| `state` | `text` | no | one of `incomplete`, `complete`; default `incomplete` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `manufacturing.product_compliance_file_document`

One file of compliance documents of a product (declaration, technical file, manual).

- **Entities:** [E-F12-14](../../../02-functional/f12-manufacturing/data/e-f12-14-product-compliance-file.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_compliance_file_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; compliance documents of a product (declaration, technical file, manual), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.product_compliance_file`](#manufacturingproduct_compliance_file) (`id`), deleted with it | `product_compliance_file_id` | - |
| unique | `product_compliance_file_id`, `position` | The product compliance file document rows of one product compliance file, in order |

### `manufacturing.product_passport`

A product's digital passport with its fields and sources.

- **Entities:** [E-F12-24](../../../02-functional/f12-manufacturing/data/e-f12-24-product-passport.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `identifier` | `text` | no | 1 to 200 characters |
| `passport_version` | `integer` | no | - |
| `state` | `text` | no | one of `draft`, `published`, `superseded`; default `draft` |
| `product_compliance_file_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; digital product passport, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.product_compliance_file`](#manufacturingproduct_compliance_file) (`id`) | `product_compliance_file_id` | - |
| index, where `product_compliance_file_id is not null` | `product_compliance_file_id`, `id` | The product passport rows of one product compliance file, the newest first, and the deletion of that record |
| index | `product_id`, `id` | The product passport rows of one product, the newest first |

### `manufacturing.product_passport_field`

The fields of one product passport, in order.

- **Entities:** [E-F12-24](../../../02-functional/f12-manufacturing/data/e-f12-24-product-passport.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_passport_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `value` | `text` | yes | 1 to 200 characters |
| `source` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.product_passport`](#manufacturingproduct_passport) (`id`), deleted with it | `product_passport_id` | - |
| unique | `product_passport_id`, `position` | The product passport field rows of one product passport, in order |

### `manufacturing.qualification_requirement`

The qualifications a work centre requires.

- **Entities:** [E-F12-17](../../../02-functional/f12-manufacturing/data/e-f12-17-qualification-requirement.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** centre

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_centre_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`), deleted with it | `work_centre_id` | - |
| unique | `work_centre_id`, `position` | The qualification requirement rows of one work centre, in order |

### `manufacturing.qualification_requirement_qualification`

The qualifications of one qualification requirement, one row each.

- **Entities:** [E-F12-17](../../../02-functional/f12-manufacturing/data/e-f12-17-qualification-requirement.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `qualification_requirement_id` | `uuid` | no | - |
| `qualification_id` | `uuid` | no | the id of [`hr.qualification_type`](hr.md#hrqualification_type) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `qualification_requirement_id`, `qualification_id` | The qualification rows of one qualification requirement, each once |
| foreign key to [`manufacturing.qualification_requirement`](#manufacturingqualification_requirement) (`id`), deleted with it | `qualification_requirement_id` | - |
| index | `qualification_id`, `qualification_requirement_id` | The qualification requirement rows of one qualification: the same link, read from the other side |

### `manufacturing.quality_control_point`

A check to run at an operation.

- **Entities:** [E-F12-07](../../../02-functional/f12-manufacturing/data/e-f12-07-quality-control-point.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `tolerance_min <= tolerance_max`, the least before the most
- **Check:** `kind <> 'measure' or num_nonnulls(tolerance_min, tolerance_max) >= 1`, a measure has a limit

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `operation_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `pass-fail`, `measure`, `photo`, `instructions`; default `pass-fail` |
| `mandatory` | `boolean` | no | default `true`; BR-F12-06 |
| `tolerance_min` | `numeric(19,6)` | yes | - |
| `tolerance_max` | `numeric(19,6)` | yes | - |
| `tolerance_unit` | `text` | yes | 1 to 16 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`) | `operation_id` | - |
| index | `operation_id`, `id` | The quality control point rows of one operation, the newest first, and the deletion of that record |

### `manufacturing.recipe`

Ingredients with tolerances, steps, yield, allergens and best-before, for batch production.

- **Entities:** [E-F12-25](../../../02-functional/f12-manufacturing/data/e-f12-25-recipe.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `reference_quantity` | `numeric(19,6)` | no | - |
| `yield_kg` | `numeric(19,6)` | no | - |
| `allergens` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `best_before_days` | `integer` | no | - |
| `version` | `integer` | no | default `1` |
| `yield_percent` | `numeric(19,6)` | no | BR-SC06-04 |
| `cost` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `recipe_version` | `integer` | no | 1 or more; the version people read, not the version of the row |
| `state` | `text` | no | one of `draft`, `approved`, `superseded`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `product_id`, `recipe_version` | One recipe by its recipe version in one product, and no second one with it |

### `manufacturing.recipe_ingredient`

One ingredient of the recipe.

- **Entities:** [E-F12-25](../../../02-functional/f12-manufacturing/data/e-f12-25-recipe.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `recipe_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | - |
| `unit` | `text` | no | 1 to 200 characters |
| `tolerance_percent` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.recipe`](#manufacturingrecipe) (`id`), deleted with it | `recipe_id` | - |
| unique | `recipe_id`, `position` | The recipe ingredient rows of one recipe, in order |

### `manufacturing.recipe_step`

One step of the recipe, in order.

- **Entities:** [E-F12-25](../../../02-functional/f12-manufacturing/data/e-f12-25-recipe.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `recipe_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `text` | `text` | no | 1 to 5,000 characters |
| `duration_minutes` | `integer` | yes | more than 0 |
| `temperature_celsius` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.recipe`](#manufacturingrecipe) (`id`), deleted with it | `recipe_id` | - |
| unique | `recipe_id`, `position` | The recipe step rows of one recipe, in order |

### `manufacturing.routing_operation`

One step of a routing.

- **Entities:** [E-F12-03](../../../02-functional/f12-manufacturing/data/e-f12-03-routing-operation.md)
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
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `sequence` | `integer` | no | - |
| `work_centre_id` | `uuid` | no | - |
| `time_per_unit_minutes` | `numeric(19,6)` | no | 0 or more |
| `instructions` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| index | `work_centre_id`, `id` | The routing operation rows of one work centre, the newest first, and the deletion of that record |

### `manufacturing.routing_operation_file`

One file of operation instructions (text or files such as K2-op20.pdf).

- **Entities:** [E-F12-03](../../../02-functional/f12-manufacturing/data/e-f12-03-routing-operation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `routing_operation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; operation instructions (text or files such as K2-op20.pdf), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`), deleted with it | `routing_operation_id` | - |
| unique | `routing_operation_id`, `position` | The routing operation file rows of one routing operation, in order |

### `manufacturing.safety_register`

The safety register the flow charts name with the words "Safety register" (FL-F12-07). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F12-27](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** checks by equipment, date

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
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `title collate "und-x-icu"`, `id` | The safety register list in the order of the title, accents and case as people expect |
| index, where `site_id is not null` | `site_id`, `id` | The safety register rows of one site, the newest first |
| index | `state`, `id` | The safety register rows filtered by state, the newest first |

### `manufacturing.safety_register_check`

One check of one piece of equipment, with its report.

- **Entities:** [E-F12-27](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `safety_register_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `equipment_id` | `uuid` | no | - |
| `checked_on` | `date` | no | - |
| `checked_by` | `text` | no | 1 to 200 characters; a qualified person or body |
| `result` | `text` | no | 1 to 200 characters |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; external check reports of the safety register, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.safety_register`](#manufacturingsafety_register) (`id`), deleted with it | `safety_register_id` | - |
| foreign key to [`manufacturing.equipment`](#manufacturingequipment) (`id`) | `equipment_id` | - |
| unique | `safety_register_id`, `position` | The safety register check rows of one safety register, in order |
| index | `equipment_id`, `id` | The safety register check rows of one equipment, the newest first, and the deletion of that record |

### `manufacturing.schedule_slot`

An operation placed on a work centre at a time.

- **Entities:** [E-F12-18](../../../02-functional/f12-manufacturing/data/e-f12-18-schedule-slot.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** centre

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `work_order_id` | `uuid` | no | - |
| `work_centre_id` | `uuid` | no | - |
| `starts_at` | `timestamptz` | no | within calendar |
| `ends_at` | `timestamptz` | no | within calendar |
| `late_by_days` | `integer` | yes | - |
| `state` | `text` | no | one of `planned`, `published`, `done`; default `planned` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_order`](#manufacturingwork_order) (`id`) | `work_order_id` | - |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| index | `work_order_id`, `starts_at`, `id` | The schedule slot rows of one work order, by date, and the deletion of that record |
| index | `work_centre_id`, `starts_at`, `id` | The schedule slot rows of one work centre, by date, and the deletion of that record |
| index | `starts_at`, `id` | The schedule slot list by date, page by page |

### `manufacturing.shop_floor_terminal`

The shop-floor terminal the flow charts name with the words "Shop-floor tablet" (FL-F12-03). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F12-28](../../../02-functional/f12-manufacturing/data/e-f12-28-shop-floor-terminal.md)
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
| `work_centre_id` | `uuid` | no | - |
| `signed_in_operator_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `current_operation_id` | `uuid` | yes | - |
| `shift_loaded_at` | `timestamptz` | yes | - |
| `connection` | `text` | no | one of `online`, `offline`; default `online` |
| `records_waiting` | `integer` | no | default `0`; 0 or above; sent in order, BR-F12-21 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `work_centre_id` | - |
| foreign key to [`manufacturing.work_order`](#manufacturingwork_order) (`id`) | `current_operation_id` | - |
| index | `work_centre_id`, `id` | The shop floor terminal rows of one work centre, the newest first, and the deletion of that record |
| index, where `current_operation_id is not null` | `current_operation_id`, `id` | The shop floor terminal rows of one current operation, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The shop floor terminal list in the order of the name, accents and case as people expect |
| index | `connection`, `id` | The shop floor terminal rows filtered by connection, the newest first |
| index | `state`, `id` | The shop floor terminal rows filtered by state, the newest first |

### `manufacturing.tool`

A tool, mould, die or fixture with its life limit, count and services (D531).

- **Entities:** [E-F12-33](../../../02-functional/f12-manufacturing/data/e-f12-33-tool.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** count against the limit, tools near their limit

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `reference` | `text` | no | 1 to 200 characters; unique |
| `kind` | `text` | no | one of `mould`, `die`, `jig`, `fixture` |
| `life_limit` | `text` | no | one of `shots`, `cycles`; above 0 |
| `count` | `integer` | no | default `0`; 0 or above |
| `warning_at_percent` | `numeric(19,6)` | no | 1 to 100; default `90` |
| `mounted_on_id` | `uuid` | yes | - |
| `service_interval_months` | `integer` | yes | - |
| `last_refurbished_on` | `date` | yes | - |
| `state` | `text` | no | one of `available`, `in-use`, `blocked`, `in-maintenance`, `retired`; default `available` |
| `life_limit_count` | `integer` | no | more than 0; in shots or in cycles, as the life limit says |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`) | `mounted_on_id` | - |
| unique | `reference` | One tool by its reference, and no second one with it |
| index, where `mounted_on_id is not null` | `mounted_on_id`, `id` | The tool rows of one mounted on, the newest first, and the deletion of that record |
| index | `kind`, `id` | The tool rows filtered by kind, the newest first |
| index | `state`, `id` | The tool rows filtered by state, the newest first |

### `manufacturing.waste_register_line`

A waste leaving a site.

- **Entities:** [E-F12-15](../../../02-functional/f12-manufacturing/data/e-f12-15-waste-register-line.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `dated_on` | `date` | no | - |
| `site_id` | `uuid` | no | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `waste_code` | `text` | no | 1 to 200 characters; BR-F12-14 |
| `quantity_kg` | `numeric(19,6)` | no | BR-F12-14 |
| `carrier_id` | `uuid` | no | the id of [`sales.partner`](sales.md#salespartner) |
| `destination_id` | `uuid` | no | the id of [`sales.partner`](sales.md#salespartner) |
| `treatment` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `dated_on`, `id` | The waste register line list by date, page by page |

### `manufacturing.wip_valuation`

The month-end value of open orders.

- **Entities:** [E-F12-21](../../../02-functional/f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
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
| `dated_on` | `date` | no | - |
| `total` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `entry_id` | `uuid` | yes | the id of [`accounting.journal_entry`](accounting.md#accountingjournal_entry) |
| `state` | `text` | no | one of `draft`, `posted`, `reversed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `manufacturing.wip_valuation_order`

The value of one open order.

- **Entities:** [E-F12-21](../../../02-functional/f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `wip_valuation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `manufacturing_order_id` | `uuid` | no | - |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.wip_valuation`](#manufacturingwip_valuation) (`id`), deleted with it | `wip_valuation_id` | - |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`) | `manufacturing_order_id` | - |
| unique | `wip_valuation_id`, `position` | The wip valuation order rows of one wip valuation, in order |
| index | `manufacturing_order_id`, `id` | The wip valuation order rows of one manufacturing order, the newest first, and the deletion of that record |

### `manufacturing.work_centre`

Where operations are done.

- **Entities:** [E-F12-02](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md)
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
| `name` | `text` | no | 1 to 200 characters; unique per site |
| `site_id` | `uuid` | no | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `cost_per_hour` | `numeric(19,4)` | no | 0 or more; >= 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `units_per_hour` | `numeric(19,6)` | yes | more than 0 |
| `hours_per_day` | `numeric(19,6)` | no | check `hours_per_day > 0 and hours_per_day <= 24` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `site_id`, `name` | One work centre by its name in one site, and no second one with it |

### `manufacturing.work_centre_custom_field_value`

One value of one custom field of one work centre. A list has one row per value.

- **Entities:** [E-F12-02](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md)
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
| `work_centre_id` | `uuid` | no | - |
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
| foreign key to [`manufacturing.work_centre`](#manufacturingwork_centre) (`id`), deleted with it | `work_centre_id` | - |
| unique | `work_centre_id`, `custom_field_id`, `place` | One custom field value of one work centre, and no second one with the same custom field and place |
| index, where `number_key is not null` | `custom_field_id`, `number_key`, `work_centre_id` | A list of work centre rows filtered or sorted on a custom field, by number |
| index, where `text_key is not null` | `custom_field_id`, `text_key`, `work_centre_id` | A list of work centre rows filtered or sorted on a custom field, by text |
| index, where `date_value is not null` | `custom_field_id`, `date_value`, `work_centre_id` | A list of work centre rows filtered or sorted on a custom field, by date |
| index, where `record_value is not null` | `custom_field_id`, `record_value`, `work_centre_id` | A list of work centre rows filtered or sorted on a custom field, by linked record |

### `manufacturing.work_instruction_version`

An operation's instruction version and its acknowledgements.

- **Entities:** [E-F12-22](../../../02-functional/f12-manufacturing/data/e-f12-22-work-instruction-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** operation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `routing_operation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `content_text` | `text` | no | 1 to 10,000 characters |
| `version_number` | `integer` | no | 1 or more |
| `version_on` | `date` | no | - |
| `state` | `text` | no | one of `draft`, `published`, `superseded`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`), deleted with it | `routing_operation_id` | - |
| unique | `routing_operation_id`, `position` | The work instruction version rows of one routing operation, in order |

### `manufacturing.work_instruction_version_acknowledgement`

One operator's acknowledgement of the instruction.

- **Entities:** [E-F12-22](../../../02-functional/f12-manufacturing/data/e-f12-22-work-instruction-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_instruction_version_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `operator_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `acknowledged_at` | `timestamptz` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.work_instruction_version`](#manufacturingwork_instruction_version) (`id`), deleted with it | `work_instruction_version_id` | - |
| unique | `work_instruction_version_id`, `position` | The work instruction version acknowledgement rows of one work instruction version, in order |

### `manufacturing.work_instruction_version_file`

One file of versioned work instruction with text, images and video.

- **Entities:** [E-F12-22](../../../02-functional/f12-manufacturing/data/e-f12-22-work-instruction-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** operation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `work_instruction_version_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; versioned work instruction with text, images and video, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`manufacturing.work_instruction_version`](#manufacturingwork_instruction_version) (`id`), deleted with it | `work_instruction_version_id` | - |
| unique | `work_instruction_version_id`, `position` | The work instruction version file rows of one work instruction version, in order |

### `manufacturing.work_order`

One operation of a manufacturing order, as worked.

- **Entities:** [E-F12-05](../../../02-functional/f12-manufacturing/data/e-f12-05-work-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `manufacturing_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `operation_id` | `uuid` | no | - |
| `operator_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `source` | `text` | no | one of `manual`, `machine`; default `manual`; BR-F12-08 |
| `good_quantity` | `numeric(19,6)` | no | 0 or more; default `0` |
| `scrap_quantity` | `numeric(19,6)` | no | 0 or more; default `0` |
| `started_at` | `timestamptz` | yes | - |
| `ended_at` | `timestamptz` | yes | check `ended_at >= started_at` |
| `pause_minutes` | `integer` | no | 0 or more; default `0` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`manufacturing.manufacturing_order`](#manufacturingmanufacturing_order) (`id`), deleted with it | `manufacturing_order_id` | - |
| foreign key to [`manufacturing.routing_operation`](#manufacturingrouting_operation) (`id`) | `operation_id` | - |
| unique | `manufacturing_order_id`, `position` | The work order rows of one manufacturing order, in order |
| index | `operation_id`, `id` | The work order rows of one operation, the newest first, and the deletion of that record |

---

⬅️ [Legal](legal.md) · ⬆️ [Up](README.md) · ➡️ [Maps](maps.md)
