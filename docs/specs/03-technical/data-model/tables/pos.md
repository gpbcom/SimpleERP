🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🧾 Till

# 🧾 Till: the tables of `pos`

**Status:** ✅ specified

The 38 tables of the schema `pos`, with their columns, keys and indexes. The entities they hold are on
[Till](../services/pos.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `pos.age_check`

A recorded age check on a restricted sale.

- **Entities:** [E-F10-16](../../../02-functional/f10-point-of-sale/data/e-f10-16-age-check.md)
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
| `item_and_restriction` | `text` | no | one of `item`, `18` |
| `result` | `text` | no | one of `checked`, `refused` |
| `cashier_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `checked_at` | `timestamptz` | no | default `now()` |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `order_id` | - |
| index | `order_id`, `checked_at`, `id` | The age check rows of one order, by date, and the deletion of that record |
| index | `result`, `checked_at`, `id` | The age check rows filtered by result, by date |
| index | `checked_at`, `id` | The age check list by date, page by page |

### `pos.card_settlement`

An acquirer's settlement with gross, fees and net.

- **Entities:** [E-F10-18](../../../02-functional/f10-point-of-sale/data/e-f10-18-card-settlement.md)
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
| `gross_amount` | `numeric(19,4)` | no | gross - fees = net |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `fees` | `numeric(19,4)` | no | gross - fees = net |
| `net_amount` | `numeric(19,4)` | no | gross - fees = net |
| `status` | `text` | no | one of `matched`, `gap` |
| `acquirer` | `text` | no | 1 to 200 characters |
| `settled_on` | `date` | no | - |
| `bank_line_id` | `uuid` | yes | the id of [`accounting.bank_line`](accounting.md#accountingbank_line) |
| `till_payment_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.till_payment`](#postill_payment) (`id`) | `till_payment_id` | - |
| index, where `till_payment_id is not null` | `till_payment_id`, `settled_on`, `id` | The card settlement rows of one till payment, by date, and the deletion of that record |
| index | `settled_on`, `id` | The card settlement list by date, page by page |

### `pos.card_settlement_session`

The sessions of one card settlement, one row each.

- **Entities:** [E-F10-18](../../../02-functional/f10-point-of-sale/data/e-f10-18-card-settlement.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `card_settlement_id` | `uuid` | no | - |
| `session_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `card_settlement_id`, `session_id` | The session rows of one card settlement, each once |
| foreign key to [`pos.card_settlement`](#poscard_settlement) (`id`), deleted with it | `card_settlement_id` | - |
| foreign key to [`pos.till_session`](#postill_session) (`id`) | `session_id` | - |
| index | `session_id`, `card_settlement_id` | The card settlement rows of one session: the same link, read from the other side |

### `pos.cash_movement`

Cash moved between a till, the safe, a deposit or the collector.

- **Entities:** [E-F10-17](../../../02-functional/f10-point-of-sale/data/e-f10-17-cash-movement.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** store, date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `bag_number` | `text` | yes | 1 to 200 characters |
| `bank_line_id` | `uuid` | yes | the id of [`accounting.bank_line`](accounting.md#accountingbank_line) |
| `from_place` | `text` | no | one of `till`, `safe`, `deposit`, `collector` |
| `to_place` | `text` | no | one of `till`, `safe`, `deposit`, `collector` |
| `state` | `text` | no | one of `matched`; default `matched` |
| `till_session_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.till_session`](#postill_session) (`id`) | `till_session_id` | - |
| index, where `till_session_id is not null` | `till_session_id`, `id` | The cash movement rows of one till session, the newest first, and the deletion of that record |

### `pos.cash_movement_counted_by`

The counted by of one cash movement, one row each.

- **Entities:** [E-F10-17](../../../02-functional/f10-point-of-sale/data/e-f10-17-cash-movement.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cash_movement_id` | `uuid` | no | - |
| `counted_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `cash_movement_id`, `counted_by_id` | The counted by rows of one cash movement, each once |
| foreign key to [`pos.cash_movement`](#poscash_movement) (`id`), deleted with it | `cash_movement_id` | - |
| index | `counted_by_id`, `cash_movement_id` | The cash movement rows of one counted by: the same link, read from the other side |

### `pos.clienteling_profile`

A recognised customer's sizes, preferences, notes and wish list.

- **Entities:** [E-F10-19](../../../02-functional/f10-point-of-sale/data/e-f10-19-clienteling-profile.md)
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
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `sizes_and_preferences` | `text` | yes | 1 to 200 characters; personal data |
| `notes` | `text` | yes | 1 to 10,000 characters; no sensitive data; personal data |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `customer_id`, `id` | The clienteling profile rows of one customer, the newest first |

### `pos.clienteling_profile_wish_list`

The wish list of one clienteling profile, one row each.

- **Entities:** [E-F10-19](../../../02-functional/f10-point-of-sale/data/e-f10-19-clienteling-profile.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `clienteling_profile_id` | `uuid` | no | - |
| `wish_list_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `clienteling_profile_id`, `wish_list_id` | The wish list rows of one clienteling profile, each once |
| foreign key to [`pos.clienteling_profile`](#posclienteling_profile) (`id`), deleted with it | `clienteling_profile_id` | - |
| index | `wish_list_id`, `clienteling_profile_id` | The clienteling profile rows of one wish list: the same link, read from the other side |

### `pos.combo`

A set of choices sold at a fixed price.

- **Entities:** [E-F10-09](../../../02-functional/f10-point-of-sale/data/e-f10-09-combo.md)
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
| `price` | `numeric(19,4)` | no | fixed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `pos.combo_group`

One group of choices of a combo.

- **Entities:** [E-F10-09](../../../02-functional/f10-point-of-sale/data/e-f10-09-combo.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `combo_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.combo`](#poscombo) (`id`), deleted with it | `combo_id` | - |
| unique | `combo_id`, `position` | The combo group rows of one combo, in order |

### `pos.combo_group_choice`

One choice of a group of a combo, with its extra price.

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
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `extra_price` | `numeric(19,4)` | no | proposed |
| `combo_group_id` | `uuid` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.combo_group`](#poscombo_group) (`id`) | `combo_group_id` | - |
| index | `combo_group_id`, `id` | The combo group choice rows of one combo group, the newest first, and the deletion of that record |

### `pos.dining_table`

A floor plan and its tables.

- **Entities:** [E-F10-11](../../../02-functional/f10-point-of-sale/data/e-f10-11-floor-and-table.md)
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
| `floor` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `free`, `occupied`, `booked`; default `free` |
| `number` | `text` | no | 1 to 16 characters |
| `seats` | `smallint` | no | more than 0 |
| `shape` | `text` | no | one of `round`, `square`, `rectangle` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `floor`, `number` | One dining table by its number in one floor, and no second one with it |
| index | `number`, `id` | The dining table rows filtered by number, the newest first |

### `pos.layaway`

A parked sale or a set of items held for a customer against a deposit (D529).

- **Entities:** [E-F10-24](../../../02-functional/f10-point-of-sale/data/e-f10-24-layaway.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** layaways expiring this week

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `parked-sale`, `layaway` |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `total` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `deposit_paid_amount` | `numeric(19,4)` | yes | default `0`; at least the shop's minimum |
| `collection_on` | `date` | yes | within the holding time |
| `terms_shown` | `text` | yes | 1 to 10,000 characters |
| `terms_shown_on` | `date` | yes | - |
| `refund_amount` | `numeric(19,4)` | yes | per the terms |
| `refund_reason` | `text` | yes | 1 to 200 characters; per the terms; proposed |
| `state` | `text` | no | one of `parked`, `held`, `resumed`, `expired`, `collected`, `cancelled`, `refunded`; default `parked` |
| `pos_order_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `pos_order_id` | - |
| index, where `pos_order_id is not null` | `pos_order_id`, `collection_on`, `id` | The layaway rows of one pos order, by date, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `collection_on`, `id` | The layaway rows of one customer, by date |
| index | `state`, `collection_on`, `id` | The layaway rows filtered by state, by date |
| index | `collection_on`, `id` | The layaway list by date, page by page |

### `pos.layaway_line`

One item kept aside.

- **Entities:** [E-F10-24](../../../02-functional/f10-point-of-sale/data/e-f10-24-layaway.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `layaway_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.layaway`](#poslayaway) (`id`), deleted with it | `layaway_id` | - |
| unique | `layaway_id`, `position` | The layaway line rows of one layaway, in order |

### `pos.legal_sequence`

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

### `pos.loyalty_card`

A loyalty card, gift card or e-wallet.

- **Entities:** [E-F10-10](../../../02-functional/f10-point-of-sale/data/e-f10-10-loyalty-card-and-gift-card.md)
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
| `kind` | `text` | no | one of `loyalty`, `gift-card`, `e-wallet` |
| `code` | `text` | no | 1 to 200 characters; unique |
| `balance_points` | `numeric(19,6)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `balance_amount` | `numeric(19,4)` | yes | - |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `valid_until` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One loyalty card by its code, and no second one with it |
| index, where `customer_id is not null` | `customer_id`, `id` | The loyalty card rows of one customer, the newest first |

### `pos.point_of_sale`

A till or a group of tills with its settings.

- **Entities:** [E-F10-01](../../../02-functional/f10-point-of-sale/data/e-f10-01-point-of-sale.md)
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
| `mode` | `text` | no | one of `shop`, `restaurant`; default `shop` |
| `payment_methods` | `text[]` | no | any of `cash`, `card`, `qr`, `gift-card`, `e-wallet`, `meal-voucher` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One point of sale by its name, and no second one with it |

### `pos.point_of_sale_category`

One category of items the point of sale sells.

- **Entities:** [E-F10-01](../../../02-functional/f10-point-of-sale/data/e-f10-01-point-of-sale.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `point_of_sale_id` | `uuid` | no | - |
| `item_category_id` | `uuid` | no | the id of [`stock.item_category`](stock.md#stockitem_category) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `point_of_sale_id`, `item_category_id` | The item category rows of one point of sale, each once |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`), deleted with it | `point_of_sale_id` | - |
| index | `item_category_id`, `point_of_sale_id` | The point of sale rows of one item category: the same link, read from the other side |

### `pos.point_of_sale_pricelist`

The pricelists of one point of sale, one row each.

- **Entities:** [E-F10-01](../../../02-functional/f10-point-of-sale/data/e-f10-01-point-of-sale.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `point_of_sale_id` | `uuid` | no | - |
| `pricelist_id` | `uuid` | no | the id of [`sales.price_list`](sales.md#salesprice_list) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `point_of_sale_id`, `pricelist_id` | The pricelist rows of one point of sale, each once |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`), deleted with it | `point_of_sale_id` | - |
| index | `pricelist_id`, `point_of_sale_id` | The point of sale rows of one pricelist: the same link, read from the other side |

### `pos.pos_closure`

A daily, monthly or yearly closure.

- **Entities:** [E-F10-06](../../../02-functional/f10-point-of-sale/data/e-f10-06-closure.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Chained:** one per till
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
| `kind` | `text` | no | one of `day`, `month`, `year` |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `period_total` | `numeric(19,4)` | no | proposed |
| `perpetual_total` | `numeric(19,4)` | no | proposed |
| `state` | `text` | no | one of `active`; default `active` |
| `chain` | `text` | yes | 1 to 64 characters; the legal sequence: one per till |
| `chain_number` | `bigint` | yes | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | yes | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; daily, monthly or yearly closure report, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `chain`, `chain_number` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `starts_on`, `id` | The pos closure list by date, page by page |

### `pos.pos_closure_tax`

The total of one tax rate over the period.

- **Entities:** [E-F10-06](../../../02-functional/f10-point-of-sale/data/e-f10-06-closure.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pos_closure_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; proposed |
| `base_amount` | `numeric(19,4)` | no | proposed |
| `tax_amount` | `numeric(19,4)` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.pos_closure`](#pospos_closure) (`id`), deleted with it | `pos_closure_id` | - |
| unique | `pos_closure_id`, `position` | The pos closure tax rows of one pos closure, in order |

### `pos.pos_device`

A device of a point of sale.

- **Entities:** [E-F10-14](../../../02-functional/f10-point-of-sale/data/e-f10-14-point-of-sale-device.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `point_of_sale_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `printer`, `drawer`, `scanner`, `scale`, `terminal`, `display` |
| `connection` | `text` | no | one of `network`, `usb`, `bluetooth`; default `network` |
| `scale_approval` | `text` | yes | 1 to 200 characters |
| `scale_verified_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`), deleted with it | `point_of_sale_id` | - |
| unique | `point_of_sale_id`, `position` | The pos device rows of one point of sale, in order |

### `pos.pos_order`

A basket and its lines, from any channel.

- **Entities:** [E-F10-03](../../../02-functional/f10-point-of-sale/data/e-f10-03-point-of-sale-order.md)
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
| `number` | `text` | no | 1 to 200 characters; unique, chained |
| `channel` | `text` | no | one of `till`, `table`, `qr`, `kiosk`, `mobile`, `delivery`; default `till` |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `state` | `text` | no | one of `draft`, `paid`, `invoiced`, `refunded`; default `draft`; never edited once paid (BR-F10-04) |
| `opened_at` | `timestamptz` | no | default `now()`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `total_excl_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_tax` | `numeric(19,4)` | no | default `0`; kept in the transaction of each line; proposed |
| `total_incl_tax` | `numeric(19,4)` | no | check `total_incl_tax = total_excl_tax + total_tax`; default `0`; kept in the transaction of each line; proposed |
| `point_of_sale_id` | `uuid` | yes | - |
| `till_session_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`) | `point_of_sale_id` | - |
| foreign key to [`pos.till_session`](#postill_session) (`id`) | `till_session_id` | - |
| unique | `number` | One pos order by its number, and no second one with it |
| index, where `point_of_sale_id is not null` | `point_of_sale_id`, `opened_at`, `id` | The pos order rows of one point of sale, by date, and the deletion of that record |
| index, where `till_session_id is not null` | `till_session_id`, `opened_at`, `id` | The pos order rows of one till session, by date, and the deletion of that record |
| index, where `customer_id is not null` | `customer_id`, `opened_at`, `id` | The pos order rows of one customer, by date |
| index | `opened_at`, `id` | The pos order list by date, page by page |

### `pos.pos_order_line`

One line of an order at the till.

- **Entities:** [E-F10-03](../../../02-functional/f10-point-of-sale/data/e-f10-03-point-of-sale-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pos_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem); empty for a free line; proposed |
| `label` | `text` | no | 1 to 1,000 characters; proposed |
| `quantity` | `numeric(19,6)` | no | default `1`; proposed |
| `unit_price` | `numeric(19,4)` | no | default `0`; proposed |
| `discount_percent` | `numeric(19,6)` | no | 0 to 100; default `0`; proposed |
| `tax_rate_percent` | `numeric(19,6)` | no | 0 to 100; as it was when the line was written; proposed |
| `amount_excl_tax` | `numeric(19,4)` | no | default `0`; proposed |
| `note` | `text` | yes | 1 to 500 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`), deleted with it | `pos_order_id` | - |
| unique | `pos_order_id`, `position` | The pos order line rows of one pos order, in order |

### `pos.preparation_ticket`

An order's items on a preparation station.

- **Entities:** [E-F10-13](../../../02-functional/f10-point-of-sale/data/e-f10-13-preparation-ticket.md)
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
| `stage` | `text` | no | one of `to-prepare`, `ready`, `served`; default `to-prepare` |
| `waiting_minutes` | `integer` | no | default `0`; red when late |
| `station` | `text` | no | 1 to 64 characters; kitchen, bar, or another of the point of sale |
| `state` | `text` | no | one of `to-prepare`, `ready`, `served`; default `to-prepare` |
| `pos_order_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `pos_order_id` | - |
| index, where `pos_order_id is not null` | `pos_order_id`, `id` | The preparation ticket rows of one pos order, the newest first, and the deletion of that record |

### `pos.preparation_ticket_item`

One order line prepared at a station.

- **Entities:** [E-F10-13](../../../02-functional/f10-point-of-sale/data/e-f10-13-preparation-ticket.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `preparation_ticket_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `pos_order_line_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.preparation_ticket`](#pospreparation_ticket) (`id`), deleted with it | `preparation_ticket_id` | - |
| foreign key to [`pos.pos_order_line`](#pospos_order_line) (`id`) | `pos_order_line_id` | - |
| unique | `preparation_ticket_id`, `position` | The preparation ticket item rows of one preparation ticket, in order |
| index | `pos_order_line_id`, `id` | The preparation ticket item rows of one pos order line, the newest first, and the deletion of that record |

### `pos.price_promotion`

A price reduction and its reference price.

- **Entities:** [E-F10-08](../../../02-functional/f10-point-of-sale/data/e-f10-08-price-promotion.md)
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
| `reduction_kind` | `text` | no | one of `percent`, `price` |
| `reduction_percent` | `numeric(9,6)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `reduction_price` | `numeric(19,4)` | yes | - |
| `reference_price` | `numeric(19,4)` | no | BR-F10-08 |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The price promotion list by date, page by page |

### `pos.price_promotion_product`

The products of one price promotion, one row each.

- **Entities:** [E-F10-08](../../../02-functional/f10-point-of-sale/data/e-f10-08-price-promotion.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `price_promotion_id` | `uuid` | no | - |
| `product_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `price_promotion_id`, `product_id` | The product rows of one price promotion, each once |
| foreign key to [`pos.price_promotion`](#posprice_promotion) (`id`), deleted with it | `price_promotion_id` | - |
| index | `product_id`, `price_promotion_id` | The price promotion rows of one product: the same link, read from the other side |

### `pos.receipt`

The proof of a sale, with its signature in the chain.

- **Entities:** [E-F10-05](../../../02-functional/f10-point-of-sale/data/e-f10-05-receipt.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Chained:** one per till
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
| `order_id` | `uuid` | no | - |
| `given_as` | `text` | no | one of `none`, `paper`, `email`, `sms`, `qr`; default `none`; BR-F10-07 |
| `reprints` | `integer` | yes | default `0`; logged. Still moves after the document is frozen |
| `state` | `text` | no | one of `recorded`; default `recorded` |
| `chain` | `text` | yes | 1 to 64 characters; the legal sequence: one per till |
| `chain_number` | `bigint` | yes | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | yes | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; sale receipt, paper, email, SMS or QR, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `order_id` | - |
| unique | `chain`, `chain_number` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `order_id`, `id` | The receipt rows of one order, the newest first, and the deletion of that record |

### `pos.shelf_label`

One electronic label on a shelf: its product, position, the price it shows and whether it is up to date (D529).

- **Entities:** [E-F10-23](../../../02-functional/f10-point-of-sale/data/e-f10-23-shelf-label.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** shelf, labels in Mismatch, faulty, battery percent (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `code` | `text` | no | 1 to 200 characters; unique |
| `product_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |
| `shelf_position_id` | `uuid` | yes | the id of [`stock.location`](stock.md#stocklocation) |
| `price_shown` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `unit_price_shown` | `numeric(19,4)` | yes | - |
| `promotion_shown_id` | `uuid` | yes | - |
| `last_confirmed_at` | `timestamptz` | yes | - |
| `battery_percent` | `numeric(19,6)` | yes | 0 to 100; default `100` |
| `state` | `text` | no | one of `registered`, `linked`, `updating`, `up-to-date`, `mismatch`, `faulty`, `retired`; default `registered` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.price_promotion`](#posprice_promotion) (`id`) | `promotion_shown_id` | - |
| unique | `code` | One shelf label by its code, and no second one with it |
| index, where `promotion_shown_id is not null` | `promotion_shown_id`, `id` | The shelf label rows of one promotion shown, the newest first, and the deletion of that record |
| index, where `product_id is not null` | `product_id`, `id` | The shelf label rows of one product, the newest first |
| index | `state`, `id` | The shelf label rows filtered by state, the newest first |

### `pos.table_booking`

A table booking.

- **Entities:** [E-F10-12](../../../02-functional/f10-point-of-sale/data/e-f10-12-table-booking.md)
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
| `time` | `time` | no | - |
| `guests` | `integer` | no | - |
| `source` | `text` | no | one of `phone`, `website`, `search-engine`; default `phone` |
| `guest_name` | `text` | no | 1 to 255 characters |
| `guest_phone` | `text` | yes | 1 to 32 characters |
| `state` | `text` | no | one of `active`; default `active` |
| `dining_table_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.dining_table`](#posdining_table) (`id`) | `dining_table_id` | - |
| index, where `dining_table_id is not null` | `dining_table_id`, `id` | The table booking rows of one dining table, the newest first, and the deletion of that record |

### `pos.table_qr_code`

The table qr code the flow charts name with the words "QR" (FL-F10-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F10-21](../../../02-functional/f10-point-of-sale/data/e-f10-21-table-qr-code.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** the list S-F10-L21 sorts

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
| `table_id` | `uuid` | no | - |
| `point_of_sale_id` | `uuid` | yes | - |
| `link_url` | `text` | no | 1 to 2,048 characters; opens the QR menu of its table |
| `mode` | `text` | yes | one of `order-and-pay`, `menu-only` |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(title, ''))` and stored; computed from title and stored. Read through the function find_table_qr_code, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.dining_table`](#posdining_table) (`id`) | `table_id` | - |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`) | `point_of_sale_id` | - |
| index | `table_id`, `id` | The table qr code rows of one table, the newest first, and the deletion of that record |
| index, where `point_of_sale_id is not null` | `point_of_sale_id`, `id` | The table qr code rows of one point of sale, the newest first, and the deletion of that record |
| index | `state`, `id` | The table qr code rows filtered by state, the newest first |
| index, gin | `search` | Search of the table qr code rows by the words of title |

### `pos.takeaway_order`

An order placed online to be collected at a pickup slot, from its placing to its collection (D529).

- **Entities:** [E-F10-22](../../../02-functional/f10-point-of-sale/data/e-f10-22-takeaway-order.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** slot, orders of a slot, orders to prepare

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | no | 1 to 200 characters; unique per day |
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `pickup_slot_at` | `timestamptz` | no | within opening hours and capacity |
| `total` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `payment` | `text` | no | one of `paid-online`, `pay-at-collection`; default `paid-online` |
| `order_id` | `uuid` | yes | - |
| `refusal_or_cancel_reason` | `text` | yes | 1 to 10,000 characters |
| `state` | `text` | no | one of `placed`, `accepted`, `refused`, `in-preparation`, `ready`, `collected`, `cancelled`, `not-collected`; default `placed` |
| `placed_on` | `date` | no | proposed |
| `point_of_sale_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `order_id` | - |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`) | `point_of_sale_id` | - |
| unique | `point_of_sale_id`, `placed_on`, `number` | One takeaway order by its number in one point of sale, and no second one with it |
| index, where `order_id is not null` | `order_id`, `id` | The takeaway order rows of one order, the newest first, and the deletion of that record |
| index | `number`, `id` | The takeaway order rows filtered by number, the newest first |
| index | `customer_id`, `id` | The takeaway order rows of one customer, the newest first |
| index | `state`, `id` | The takeaway order rows filtered by state, the newest first |

### `pos.takeaway_order_line`

One item of the order.

- **Entities:** [E-F10-22](../../../02-functional/f10-point-of-sale/data/e-f10-22-takeaway-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `takeaway_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`pos.takeaway_order`](#postakeaway_order) (`id`), deleted with it | `takeaway_order_id` | - |
| unique | `takeaway_order_id`, `position` | The takeaway order line rows of one takeaway order, in order |

### `pos.tax_free_form`

A tax-free form for an export sale.

- **Entities:** [E-F10-20](../../../02-functional/f10-point-of-sale/data/e-f10-20-tax-free-form.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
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
| `sale_id` | `uuid` | no | - |
| `vat_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `status` | `text` | no | one of `issued`, `validated`, `refunded`, `expired`; default `issued` |
| `visitor_name` | `text` | no | 1 to 255 characters |
| `visitor_passport` | `text` | no | 1 to 32 characters |
| `visitor_country` | `char(2)` | no | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; tax-free form for an export sale, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.receipt`](#posreceipt) (`id`) | `sale_id` | - |
| index | `sale_id`, `id` | The tax free form rows of one sale, the newest first, and the deletion of that record |
| index | `status`, `id` | The tax free form rows filtered by status, the newest first |

### `pos.till_archive`

An archive of till data for a period.

- **Entities:** [E-F10-07](../../../02-functional/f10-point-of-sale/data/e-f10-07-till-archive.md)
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
| `starts_on` | `date` | no | at most a year |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; at most a year |
| `check` | `text` | no | one of `intact`, `broken` |
| `format` | `text` | no | 1 to 16 characters; default `csv`; an open format, with its notice in French |
| `state` | `text` | no | one of `active`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; archive of till data for a period, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The till archive list by date, page by page |

### `pos.till_event`

The log of till events for audits.

- **Entities:** [E-F10-15](../../../02-functional/f10-point-of-sale/data/e-f10-15-till-event-log.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Chained:** one per till

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `event` | `text` | no | one of `open`, `close`, `payment`, `refund`, `reprint`, `drawer`, `price-change`, `training` |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `happened_at` | `timestamptz` | no | default `now()` |
| `chain` | `text` | no | 1 to 64 characters; the legal sequence: one per till |
| `chain_number` | `bigint` | no | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | no | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `chain`, `chain_number` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `happened_at`, `id` | The till event list by date, page by page |

### `pos.till_payment`

A payment of an order.

- **Entities:** [E-F10-04](../../../02-functional/f10-point-of-sale/data/e-f10-04-till-payment.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `method` | `text` | no | one of `cash`, `card`, `qr`, `gift-card`, `e-wallet`; cash limit (BR-F10-03) |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `tip_amount` | `numeric(19,4)` | no | - |
| `terminal_reference` | `text` | yes | 1 to 200 characters |
| `pos_order_id` | `uuid` | yes | - |
| `layaway_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.pos_order`](#pospos_order) (`id`) | `pos_order_id` | - |
| foreign key to [`pos.layaway`](#poslayaway) (`id`) | `layaway_id` | - |
| index, where `pos_order_id is not null` | `pos_order_id`, `id` | The till payment rows of one pos order, the newest first, and the deletion of that record |
| index, where `layaway_id is not null` | `layaway_id`, `id` | The till payment rows of one layaway, the newest first, and the deletion of that record |

### `pos.till_session`

A till session from opening to closing.

- **Entities:** [E-F10-02](../../../02-functional/f10-point-of-sale/data/e-f10-02-till-session.md)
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
| `point_of_sale_id` | `uuid` | no | - |
| `float_amount` | `numeric(19,4)` | no | BR-F10-02 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `counted_amount` | `numeric(19,4)` | no | BR-F10-02 |
| `difference_amount` | `numeric(19,4)` | no | BR-F10-02 |
| `state` | `text` | no | one of `open`, `closing`, `closed`, `posted`; default `open` |
| `opened_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `opened_at` | `timestamptz` | no | default `now()` |
| `closed_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `closed_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`pos.point_of_sale`](#pospoint_of_sale) (`id`) | `point_of_sale_id` | - |
| index | `point_of_sale_id`, `opened_at`, `id` | The till session rows of one point of sale, by date, and the deletion of that record |
| index | `opened_at`, `id` | The till session list by date, page by page |

---

⬅️ [Plugins](plugins.md) · ⬆️ [Up](README.md) · ➡️ [Projects](projects.md)
