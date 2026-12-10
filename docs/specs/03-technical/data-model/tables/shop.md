🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🛍️ Shop

# 🛍️ Shop: the tables of `shop`

**Status:** ✅ specified

The 60 tables of the schema `shop`, with their columns, keys and indexes. The entities they hold are on
[Shop](../services/shop.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `shop.cart`

A visitor's or customer's cart.

- **Entities:** [E-F11-04](../../../02-functional/f11-online-shop/data/e-f11-04-cart.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_account_id, guest_email) <= 1`, a customer, a guest, or nobody yet

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `state` | `text` | no | one of `open`, `abandoned`, `ordered`; default `open` |
| `guest_email` | `text` | yes | 1 to 320 characters |
| `customer_account_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `customer_account_id` | - |
| index, where `customer_account_id is not null` | `customer_account_id`, `id` | The cart rows of one customer account, the newest first, and the deletion of that record |

### `shop.cart_line`

One item of the cart.

- **Entities:** [E-F11-04](../../../02-functional/f11-online-shop/data/e-f11-04-cart.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cart_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |
| `quantity` | `numeric(19,6)` | no | more than 0; default `1` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.cart`](#shopcart) (`id`), deleted with it | `cart_id` | - |
| unique | `cart_id`, `position` | The cart line rows of one cart, in order |

### `shop.cart_reminder`

A reminder sent for an abandoned cart.

- **Entities:** [E-F11-12](../../../02-functional/f11-online-shop/data/e-f11-12-cart-reminder.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `cart_id` | `uuid` | no | - |
| `sent_time` | `time` | no | - |
| `result` | `text` | yes | one of `recovered`, `ignored` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.cart`](#shopcart) (`id`) | `cart_id` | - |
| index | `cart_id`, `id` | The cart reminder rows of one cart, the newest first, and the deletion of that record |

### `shop.channel_listing`

A product listed on a marketplace or shop platform.

- **Entities:** [E-F11-13](../../../02-functional/f11-online-shop/data/e-f11-13-channel-listing.md)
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
| `channel_id` | `uuid` | no | the id of [`connectors.connector`](connectors.md#connectorsconnector) |
| `product_id` | `uuid` | no | - |
| `price` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `stock_sync_time` | `time` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `product_id` | - |
| index | `product_id`, `id` | The channel listing rows of one product, the newest first, and the deletion of that record |

### `shop.chargeback`

A disputed card payment and its evidence.

- **Entities:** [E-F11-17](../../../02-functional/f11-online-shop/data/e-f11-17-chargeback.md)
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
| `payment_id` | `uuid` | no | the id of [`sales.customer_payment`](sales.md#salescustomer_payment) |
| `reason` | `text` | no | 1 to 10,000 characters |
| `deadline_on` | `date` | no | - |
| `result` | `text` | yes | one of `won`, `lost` |
| `state` | `text` | no | one of `received`, `won`, `lost`; default `received` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `deadline_on`, `id` | The chargeback list by date, page by page |

### `shop.chargeback_evidence`

The evidence of one chargeback, one row per file.

- **Entities:** [E-F11-17](../../../02-functional/f11-online-shop/data/e-f11-17-chargeback.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `chargeback_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; chargeback evidence files, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.chargeback`](#shopchargeback) (`id`), deleted with it | `chargeback_id` | - |
| unique | `chargeback_id`, `position` | The chargeback evidence rows of one chargeback, in order |

### `shop.checkout`

The choices of an order placed online.

- **Entities:** [E-F11-05](../../../02-functional/f11-online-shop/data/e-f11-05-checkout.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on
- **Check:** `num_nulls(delivery_recipient_name, delivery_line_1, delivery_postal_code, delivery_city, delivery_country) in (0, 5)`, the whole address, or none at a pickup point

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `terms_version` | `text` | no | 1 to 200 characters; BR-F11-15 |
| `order_id` | `uuid` | no | the id of [`sales.sales_order`](sales.md#salessales_order) |
| `pickup_point` | `text` | yes | 1 to 255 characters |
| `state` | `text` | no | one of `recorded`; default `recorded` |
| `delivery_method_id` | `uuid` | yes | - |
| `legal_page_id` | `uuid` | yes | - |
| `delivery_recipient_name` | `text` | yes | 1 to 200 characters; proposed |
| `delivery_line_1` | `text` | yes | 1 to 200 characters; proposed |
| `delivery_line_2` | `text` | yes | 1 to 200 characters; proposed |
| `delivery_postal_code` | `text` | yes | 1 to 20 characters; proposed |
| `delivery_city` | `text` | yes | 1 to 200 characters; proposed |
| `delivery_country` | `char(2)` | yes | check `delivery_country ~ '^[A-Z]{2}$'`; ISO 3166; proposed |
| `billing_recipient_name` | `text` | no | 1 to 200 characters; proposed |
| `billing_line_1` | `text` | no | 1 to 200 characters; proposed |
| `billing_line_2` | `text` | yes | 1 to 200 characters; proposed |
| `billing_postal_code` | `text` | no | 1 to 20 characters; proposed |
| `billing_city` | `text` | no | 1 to 200 characters; proposed |
| `billing_country` | `char(2)` | no | check `billing_country ~ '^[A-Z]{2}$'`; ISO 3166; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.delivery_method`](#shopdelivery_method) (`id`) | `delivery_method_id` | - |
| foreign key to [`shop.legal_page`](#shoplegal_page) (`id`) | `legal_page_id` | - |
| index, where `delivery_method_id is not null` | `delivery_method_id`, `id` | The checkout rows of one delivery method, the newest first, and the deletion of that record |
| index, where `legal_page_id is not null` | `legal_page_id`, `id` | The checkout rows of one legal page, the newest first, and the deletion of that record |

### `shop.country_price_list`

The prices, currency, VAT, delivery and payment methods of the shop in one country (D530).

- **Entities:** [E-F11-27](../../../02-functional/f11-online-shop/data/e-f11-27-country-price-list.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** countries paused

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; unique per shop |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'` |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'` |
| `price_rule` | `text` | no | one of `converted`, `fixed-by-product`; default `converted` |
| `rounding` | `text` | yes | 1 to 200 characters |
| `vat_rate` | `numeric(19,6)` | no | from the tax rates |
| `duties_collected` | `text` | no | one of `at-checkout`, `by-the-carrier`, `not-applicable`; default `not-applicable` |
| `state` | `text` | no | one of `draft`, `active`, `suspended`, `retired`; default `draft` |
| `website_id` | `uuid` | yes | - |
| `tax_rate_id` | `uuid` | yes | the id of [`accounting.tax_rate`](accounting.md#accountingtax_rate) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| unique nulls not distinct | `website_id`, `country` | The country price list of one website and country: never two |

### `shop.country_price_list_delivery_method`

The delivery methods of one country price list, one row each.

- **Entities:** [E-F11-27](../../../02-functional/f11-online-shop/data/e-f11-27-country-price-list.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `country_price_list_id` | `uuid` | no | - |
| `delivery_method_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `country_price_list_id`, `delivery_method_id` | The delivery method rows of one country price list, each once |
| foreign key to [`shop.country_price_list`](#shopcountry_price_list) (`id`), deleted with it | `country_price_list_id` | - |
| foreign key to [`shop.delivery_method`](#shopdelivery_method) (`id`) | `delivery_method_id` | - |
| index | `delivery_method_id`, `country_price_list_id` | The country price list rows of one delivery method: the same link, read from the other side |

### `shop.customer_account`

A customer's online account.

- **Entities:** [E-F11-09](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md)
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
| `contact_id` | `uuid` | no | the id of [`marketing.contact`](marketing.md#marketingcontact); personal data |
| `state` | `text` | no | one of `active`; default `active` |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index, where `customer_id is not null` | `customer_id`, `id` | The customer account rows of one customer, the newest first |

### `shop.customer_account_address`

One address of a customer account.

- **Entities:** [E-F11-09](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_account_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `recipient_name` | `text` | no | 1 to 200 characters; personal data |
| `line_1` | `text` | no | 1 to 200 characters; personal data |
| `line_2` | `text` | yes | 1 to 200 characters; personal data |
| `postal_code` | `text` | no | 1 to 200 characters; personal data |
| `city` | `text` | no | 1 to 200 characters; personal data |
| `country` | `char(2)` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`), deleted with it | `customer_account_id` | - |
| unique | `customer_account_id`, `position` | The customer account address rows of one customer account, in order |

### `shop.customer_account_consent`

The consents of one customer account, in order.

- **Entities:** [E-F11-09](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_account_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters; personal data |
| `dated_on` | `date` | yes | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`), deleted with it | `customer_account_id` | - |
| unique | `customer_account_id`, `position` | The customer account consent rows of one customer account, in order |

### `shop.customer_account_wishlist`

The wishlist of one customer account, one row each.

- **Entities:** [E-F11-09](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `customer_account_id` | `uuid` | no | - |
| `wishlist_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `customer_account_id`, `wishlist_id` | The wishlist rows of one customer account, each once |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`), deleted with it | `customer_account_id` | - |
| index | `wishlist_id`, `customer_account_id` | The customer account rows of one wishlist: the same link, read from the other side |

### `shop.delivery_method`

A way to deliver online orders.

- **Entities:** [E-F11-07](../../../02-functional/f11-online-shop/data/e-f11-07-delivery-method.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(price = 'fixed') = (fixed_price is not null)`, a fixed price is given, the others are computed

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
| `carrier` | `text` | no | 1 to 200 characters |
| `price` | `text` | no | one of `fixed`, `rules`, `carrier-rate` |
| `zones` | `char(2)[]` | yes | 1 to 250 values; the countries served; all when empty |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `fixed_price` | `numeric(19,4)` | yes | 0 or more |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The delivery method of one name: never two |

### `shop.delivery_method_price_rule`

One price by the amount or the weight of the order, in order.

- **Entities:** [E-F11-07](../../../02-functional/f11-online-shop/data/e-f11-07-delivery-method.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `delivery_method_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `from_order_amount` | `numeric(19,4)` | yes | 0 or more |
| `from_weight_kg` | `numeric(19,6)` | yes | 0 or more |
| `price_amount` | `numeric(19,4)` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.delivery_method`](#shopdelivery_method) (`id`), deleted with it | `delivery_method_id` | - |
| unique | `delivery_method_id`, `position` | The delivery method price rule rows of one delivery method, in order |

### `shop.donation`

A gift made at checkout to a stated beneficiary, with its receipt and its payment to the beneficiary (D530).

- **Entities:** [E-F11-24](../../../02-functional/f11-online-shop/data/e-f11-24-donation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `customer_account_id is not null or donor_name is not null`, an account, or a name
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** campaign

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
| `beneficiary` | `text` | no | 1 to 200 characters; from the campaign |
| `amount` | `numeric(19,4)` | no | more than 0; above 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `kind` | `text` | no | one of `preset`, `free-amount`, `round-up`; default `preset` |
| `passed_on_at_on` | `date` | yes | - |
| `state` | `text` | no | one of `pledged`, `paid`, `removed`, `receipted`, `passed-on`, `refunded`; default `pledged` |
| `receipt_number` | `text` | yes | 1 to 200 characters |
| `customer_account_id` | `uuid` | yes | - |
| `donor_name` | `text` | yes | 1 to 200 characters |
| `donor_address` | `text` | yes | 1 to 1,000 characters; needed for a receipt |
| `dedicated_fund_id` | `uuid` | yes | the id of [`accounting.dedicated_fund`](accounting.md#accountingdedicated_fund) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; donation tax receipt, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.checkout`](#shopcheckout) (`id`) | `order_id` | - |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `customer_account_id` | - |
| index | `order_id`, `id` | The donation rows of one order, the newest first, and the deletion of that record |
| index, where `customer_account_id is not null` | `customer_account_id`, `id` | The donation rows of one customer account, the newest first, and the deletion of that record |
| index | `donor_name`, `id` | The donation rows filtered by donor name, the newest first |
| index | `beneficiary`, `id` | The donation rows filtered by beneficiary, the newest first |
| index | `state`, `id` | The donation rows filtered by state, the newest first |

### `shop.fraud_check`

An order's fraud score, signals and decision.

- **Entities:** [E-F11-16](../../../02-functional/f11-online-shop/data/e-f11-16-fraud-check.md)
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
| `order_id` | `uuid` | no | - |
| `three_d_secure` | `text` | yes | 1 to 200 characters |
| `decision` | `text` | no | one of `accepted`, `held`, `cancelled` |
| `score` | `smallint` | no | 0 to 100 |
| `level` | `text` | no | one of `low`, `medium`, `high` |
| `state` | `text` | no | one of `accepted`, `held`; default `accepted` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.checkout`](#shopcheckout) (`id`) | `order_id` | - |
| index | `order_id`, `id` | The fraud check rows of one order, the newest first, and the deletion of that record |
| index | `level`, `id` | The fraud check rows filtered by level, the newest first |

### `shop.fraud_check_signal`

One signal of a fraud check.

- **Entities:** [E-F11-16](../../../02-functional/f11-online-shop/data/e-f11-16-fraud-check.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `fraud_check_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `signal` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.fraud_check`](#shopfraud_check) (`id`), deleted with it | `fraud_check_id` | - |
| unique | `fraud_check_id`, `position` | The fraud check signal rows of one fraud check, in order |

### `shop.legal_page`

A versioned legal page.

- **Entities:** [E-F11-14](../../../02-functional/f11-online-shop/data/e-f11-14-legal-page.md)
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
| `kind` | `text` | no | one of `legal-notices`, `terms`, `privacy`, `cookies` |
| `page_version_on` | `date` | no | BR-F11-15 |
| `document_check_id` | `uuid` | yes | the id of [`legal.document_check`](legal.md#legaldocument_check) |
| `page_version` | `integer` | no | 1 or more |
| `state` | `text` | no | one of `draft`, `active`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; legal notices, terms, privacy or cookies text, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `page_version_on`, `id` | The legal page list by date, page by page |

### `shop.menu`

A menu of a website: the header, the footer or the phone menu, with its entries in order. The shop link, the legal pages and the blog are entries like any other.

- **Entities:** [E-F11-30](../../../02-functional/f11-online-shop/data/e-f11-30-menu.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** name

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `website_id` | `uuid` | no | - |
| `place` | `text` | no | one of `header`, `footer`, `phone`; default `header`; one menu per place and language |
| `state` | `text` | no | one of `draft`, `published`; default `draft` |
| `language` | `text` | no | 1 to 16 characters; default `fr` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| index | `website_id`, `id` | The menu rows of one website, the newest first, and the deletion of that record |
| index | `state`, `id` | The menu rows filtered by state, the newest first |

### `shop.menu_entry`

One entry of the menu, in order.

- **Entities:** [E-F11-30](../../../02-functional/f11-online-shop/data/e-f11-30-menu.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(web_page_id, shop_category_id, outside_url) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `menu_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 40 characters |
| `web_page_id` | `uuid` | yes | - |
| `shop_category_id` | `uuid` | yes | - |
| `outside_url` | `text` | yes | 1 to 2,048 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.menu`](#shopmenu) (`id`), deleted with it | `menu_id` | - |
| foreign key to [`shop.web_page`](#shopweb_page) (`id`) | `web_page_id` | - |
| foreign key to [`shop.shop_category`](#shopshop_category) (`id`) | `shop_category_id` | - |
| unique | `menu_id`, `position` | The menu entry rows of one menu, in order |
| index, where `web_page_id is not null` | `web_page_id`, `id` | The menu entry rows of one web page, the newest first, and the deletion of that record |
| index, where `shop_category_id is not null` | `shop_category_id`, `id` | The menu entry rows of one shop category, the newest first, and the deletion of that record |

### `shop.online_gift_card`

A gift card sold online and spent online or at a till, with its single balance (D530). It is the online sale and delivery side of the card that E-F10-10 Loyalty card and gift card holds for the tills; the balance is the same value.

- **Entities:** [E-F11-26](../../../02-functional/f11-online-shop/data/e-f11-26-online-gift-card.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_account_id, buyer_name) = 1`, one of them, and only one
- **Filtered without an index:** recipient, cards expiring this month

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `code` | `text` | no | 1 to 200 characters; random, unique |
| `amount_sold` | `numeric(19,4)` | no | within the amounts offered |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `balance` | `numeric(19,4)` | no | 0 to amount sold |
| `recipient_email` | `text` | no | 3 to 320 characters; personal data |
| `valid_until` | `date` | no | per the legal rules |
| `wrong_tries` | `integer` | no | default `0`; locks at 5 |
| `state` | `text` | no | one of `issued`, `active`, `partly-used`, `used`, `expired`, `cancelled`; default `issued` |
| `message` | `text` | yes | 1 to 1,000 characters |
| `deliver_on` | `date` | yes | - |
| `buyer_name` | `text` | yes | 1 to 255 characters; a buyer without an account |
| `loyalty_card_id` | `uuid` | yes | the id of [`pos.loyalty_card`](pos.md#posloyalty_card) |
| `customer_account_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `customer_account_id` | - |
| unique | `code` | One online gift card by its code, and no second one with it |
| index, where `customer_account_id is not null` | `customer_account_id`, `valid_until`, `id` | The online gift card rows of one customer account, by date, and the deletion of that record |
| index | `buyer_name`, `valid_until`, `id` | The online gift card rows filtered by buyer name, by date |
| index | `state`, `valid_until`, `id` | The online gift card rows filtered by state, by date |
| index | `valid_until`, `id` | The online gift card list by date, page by page |

### `shop.online_product`

A product as sold online.

- **Entities:** [E-F11-03](../../../02-functional/f11-online-shop/data/e-f11-03-online-product.md)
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
| `selling_on_order` | `boolean` | no | default `false`; BR-F11-06 |
| `kind` | `text` | no | one of `goods`, `subscription`, `rental`, `digital`; default `goods` |
| `ribbons` | `text[]` | no | 0 to 200 values; default `{}` |
| `state` | `text` | no | one of `new`, `published`, `delivered`, `complete`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `shop.online_product_shop_category`

The shop categories of one online product, one row each.

- **Entities:** [E-F11-03](../../../02-functional/f11-online-shop/data/e-f11-03-online-product.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_product_id` | `uuid` | no | - |
| `shop_category_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `online_product_id`, `shop_category_id` | The shop category rows of one online product, each once |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`), deleted with it | `online_product_id` | - |
| foreign key to [`shop.shop_category`](#shopshop_category) (`id`) | `shop_category_id` | - |
| index | `shop_category_id`, `online_product_id` | The online product rows of one shop category: the same link, read from the other side |

### `shop.online_product_website`

The websites of one online product, one row each.

- **Entities:** [E-F11-03](../../../02-functional/f11-online-shop/data/e-f11-03-online-product.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `online_product_id` | `uuid` | no | - |
| `website_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `online_product_id`, `website_id` | The website rows of one online product, each once |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`), deleted with it | `online_product_id` | - |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| index | `website_id`, `online_product_id` | The online product rows of one website: the same link, read from the other side |

### `shop.payment_provider`

A payment provider of a website.

- **Entities:** [E-F11-06](../../../02-functional/f11-online-shop/data/e-f11-06-payment-provider.md)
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
| `provider` | `text` | no | 1 to 200 characters |
| `key_reference_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. BR-F11-14 |
| `mode` | `text` | no | one of `test`, `live`; default `test` |
| `state` | `text` | no | one of `active`; default `active` |
| `website_id` | `uuid` | yes | - |
| `credential_id` | `uuid` | yes | the id of [`connectors.credential`](connectors.md#connectorscredential) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| unique nulls not distinct | `website_id`, `provider` | The payment provider of one website and provider: never two |

### `shop.preorder`

A pre-order with its date and payment, or a back-in-stock reservation.

- **Entities:** [E-F11-21](../../../02-functional/f11-online-shop/data/e-f11-21-pre-order-and-reservation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(customer_account_id, shopper_email) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `kind` | `text` | no | one of `pre-order`, `reservation` |
| `product_id` | `uuid` | no | - |
| `status` | `text` | no | one of `open`, `held`, `shipped`, `cancelled`, `released`; default `open` |
| `available_on` | `date` | yes | - |
| `payment` | `text` | no | one of `full`, `deposit`, `at-shipping` |
| `deposit_percent` | `numeric(19,6)` | yes | check `deposit_percent > 0 and deposit_percent <= 100` |
| `shopper_email` | `text` | yes | 1 to 320 characters |
| `customer_account_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `product_id` | - |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `customer_account_id` | - |
| index | `product_id`, `id` | The preorder rows of one product, the newest first, and the deletion of that record |
| index, where `customer_account_id is not null` | `customer_account_id`, `id` | The preorder rows of one customer account, the newest first, and the deletion of that record |
| index | `status`, `id` | The preorder rows filtered by status, the newest first |

### `shop.product_content`

A product's attributes, media and texts per channel and language.

- **Entities:** [E-F11-18](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** completeness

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
| `state` | `text` | no | one of `draft`, `complete`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `product_id` | - |
| index | `product_id`, `id` | The product content rows of one product, the newest first, and the deletion of that record |

### `shop.product_content_attribute`

One attribute of a product.

- **Entities:** [E-F11-18](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_content_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `value` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_content`](#shopproduct_content) (`id`), deleted with it | `product_content_id` | - |
| unique | `product_content_id`, `position` | The product content attribute rows of one product content, in order |

### `shop.product_content_completeness`

How complete the content is for one channel.

- **Entities:** [E-F11-18](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_content_id` | `uuid` | no | - |
| `channel` | `text` | no | 1 to 40 characters; proposed |
| `percent` | `numeric(9,6)` | no | 0 to 100; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_content`](#shopproduct_content) (`id`), deleted with it | `product_content_id` | - |
| unique | `product_content_id`, `channel` | One completeness of one product content, and no second one with the same channel |

### `shop.product_content_media`

One file of images and videos of the product.

- **Entities:** [E-F11-18](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** completeness

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_content_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; images and videos of the product, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_content`](#shopproduct_content) (`id`), deleted with it | `product_content_id` | - |
| unique | `product_content_id`, `position` | The product content media rows of one product content, in order |

### `shop.product_content_translation`

The texts of the product in one language.

- **Entities:** [E-F11-18](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_content_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `title` | `text` | no | 1 to 200 characters; proposed |
| `description` | `text` | yes | 1 to 20,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_content`](#shopproduct_content) (`id`), deleted with it | `product_content_id` | - |
| unique | `product_content_id`, `language` | One translation of one product content, and no second one with the same language |

### `shop.product_feed`

A feed of products to a comparator.

- **Entities:** [E-F11-19](../../../02-functional/f11-online-shop/data/e-f11-19-product-feed.md)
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
| `destination` | `text` | no | 1 to 200 characters |
| `last_refresh_on` | `date` | yes | - |
| `refused` | `integer` | yes | - |
| `state` | `text` | no | one of `active`, `paused`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `destination`, `id` | The product feed rows filtered by destination, the newest first |

### `shop.product_feed_filter`

One filter of the products of the feed.

- **Entities:** [E-F11-19](../../../02-functional/f11-online-shop/data/e-f11-19-product-feed.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_feed_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `field` | `text` | no | 1 to 200 characters; proposed |
| `operator` | `text` | no | 1 to 40 characters; proposed |
| `value` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_feed`](#shopproduct_feed) (`id`), deleted with it | `product_feed_id` | - |
| unique | `product_feed_id`, `position` | The product feed filter rows of one product feed, in order |

### `shop.product_feed_mapping`

One attribute of a product sent to a field of the comparator.

- **Entities:** [E-F11-19](../../../02-functional/f11-online-shop/data/e-f11-19-product-feed.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_feed_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `product_attribute` | `text` | no | 1 to 200 characters |
| `feed_field` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_feed`](#shopproduct_feed) (`id`), deleted with it | `product_feed_id` | - |
| unique | `product_feed_id`, `position` | The product feed mapping rows of one product feed, in order |

### `shop.product_review`

A customer review of a product.

- **Entities:** [E-F11-10](../../../02-functional/f11-online-shop/data/e-f11-10-product-review.md)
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
| `rating` | `smallint` | no | 1 to 5 |
| `text` | `text` | no | 1 to 10,000 characters |
| `state` | `text` | no | one of `to-check`, `published`, `rejected`; default `to-check`; BR-F11-09 |
| `date_time` | `time` | no | shown |
| `customer_account_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `product_id` | - |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `customer_account_id` | - |
| index | `product_id`, `id` | The product review rows of one product, the newest first, and the deletion of that record |
| index, where `customer_account_id is not null` | `customer_account_id`, `id` | The product review rows of one customer account, the newest first, and the deletion of that record |
| index | `date_time`, `id` | The product review rows filtered by date time, the newest first |

### `shop.product_safety_information`

What a listing must show for product safety.

- **Entities:** [E-F11-20](../../../02-functional/f11-online-shop/data/e-f11-20-product-safety-information.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(eu_responsible_name is null) = (eu_responsible_address is null)`, the name comes with the address
- **Filtered without an index:** product

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `identifiers` | `text[]` | no | any of `type`, `batch`, `model`; default `{}` |
| `manufacturer_name` | `text` | no | 1 to 255 characters |
| `manufacturer_address` | `text` | no | 1 to 1,000 characters |
| `eu_responsible_name` | `text` | yes | 1 to 255 characters |
| `eu_responsible_address` | `text` | yes | 1 to 1,000 characters |
| `state` | `text` | no | one of `active`; default `active` |
| `online_product_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `online_product_id` | - |
| index, where `online_product_id is not null` | `online_product_id`, `id` | The product safety information rows of one online product, the newest first, and the deletion of that record |

### `shop.product_safety_information_image`

One file of warning images per language.

- **Entities:** [E-F11-20](../../../02-functional/f11-online-shop/data/e-f11-20-product-safety-information.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** product

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_safety_information_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; warning images per language, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_safety_information`](#shopproduct_safety_information) (`id`), deleted with it | `product_safety_information_id` | - |
| unique | `product_safety_information_id`, `position` | The product safety information image rows of one product safety information, in order |

### `shop.product_safety_information_warning`

One warning, in one language.

- **Entities:** [E-F11-20](../../../02-functional/f11-online-shop/data/e-f11-20-product-safety-information.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `product_safety_information_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `language` | `text` | no | 1 to 10 characters |
| `text` | `text` | no | 1 to 2,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.product_safety_information`](#shopproduct_safety_information) (`id`), deleted with it | `product_safety_information_id` | - |
| unique | `product_safety_information_id`, `position` | The product safety information warning rows of one product safety information, in order |

### `shop.promotion_code`

A code that unlocks a reduction online.

- **Entities:** [E-F11-11](../../../02-functional/f11-online-shop/data/e-f11-11-online-promotion-code.md)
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
| `code` | `text` | no | 1 to 200 characters; unique |
| `reduction_kind` | `text` | no | one of `percent`, `amount` |
| `reduction_value` | `numeric(19,6)` | no | - |
| `valid_from` | `date` | yes | proposed |
| `valid_to` | `date` | yes | check `valid_to >= valid_from`; proposed |
| `maximum_uses` | `integer` | yes | more than 0 |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One promotion code by its code, and no second one with it |

### `shop.punchout_session`

A buyer's session from their purchasing system.

- **Entities:** [E-F11-22](../../../02-functional/f11-online-shop/data/e-f11-22-punch-out-session.md)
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
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer) |
| `protocol` | `text` | no | one of `cxml`, `oci` |
| `status` | `text` | no | one of `open`, `returned`, `expired`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `customer_id`, `id` | The punchout session rows of one customer, the newest first |

### `shop.punchout_session_line`

One line of a punch-out cart.

- **Entities:** [E-F11-22](../../../02-functional/f11-online-shop/data/e-f11-22-punch-out-session.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `punchout_session_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `online_product_id` | `uuid` | no | - |
| `quantity` | `numeric(19,6)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `price` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.punchout_session`](#shoppunchout_session) (`id`), deleted with it | `punchout_session_id` | - |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `online_product_id` | - |
| unique | `punchout_session_id`, `position` | The punchout session line rows of one punchout session, in order |
| index | `online_product_id`, `id` | The punchout session line rows of one online product, the newest first, and the deletion of that record |

### `shop.redirect`

A permanent redirect from an address that existed to the page that replaces it, for a website of any edition. It absorbs E-F18-14, so that a self-hosted company replacing its site has the same tool as a hosted one (D599, point 2).

- **Entities:** [E-F11-31](../../../02-functional/f11-online-shop/data/e-f11-31-redirect.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(to_path, to_page_id) = case kind when 'gone' then 0 else 1 end`, a path or a page when moved, nothing when gone
- **Check:** `to_path is distinct from from_path`, never to itself
- **Filtered without an index:** from address

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `website_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `moved`, `gone`; default `moved` |
| `hits` | `integer` | yes | default `0`; counted at each use |
| `state` | `text` | no | one of `draft`, `active`, `retired`; default `draft` |
| `from_path` | `text` | no | 1 to 2,048 characters |
| `to_path` | `text` | yes | 1 to 2,048 characters |
| `to_page_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`), deleted with it | `website_id` | - |
| foreign key to [`shop.web_page`](#shopweb_page) (`id`) | `to_page_id` | - |
| unique | `website_id`, `position` | The redirect rows of one website, in order |
| index, where `to_page_id is not null` | `to_page_id`, `id` | The redirect rows of one to page, the newest first, and the deletion of that record |
| index | `state`, `id` | The redirect rows filtered by state, the newest first |

### `shop.shop_category`

A category of the shop's own tree, in which visitors browse the online products. The tree belongs to the website and is apart from the stock categories of the items (E-F7-06 Item): the stock categories serve the warehouse, the shop categories serve the shopper (D599, point 2).

- **Entities:** [E-F11-32](../../../02-functional/f11-online-shop/data/e-f11-32-shop-category.md)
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
| `website_id` | `uuid` | no | - |
| `parent_id` | `uuid` | yes | - |
| `position` | `integer` | no | 1 or more; among the siblings |
| `address_segment` | `text` | no | 1 to 200 characters; lower case letters, digits and hyphens, unique among the siblings |
| `state` | `text` | no | one of `visible`, `hidden`; default `visible`; a hidden category and its sub-categories are not shown |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the image of the category, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `parent_id` | - |
| unique | `address_segment` | One shop category by its address segment, and no second one with it |
| index | `website_id`, `id` | The shop category rows of one website, the newest first, and the deletion of that record |
| index, where `parent_id is not null` | `parent_id`, `id` | The shop category rows of one parent, the newest first, and the deletion of that record |
| index | `position`, `id` | The shop category rows filtered by position, the newest first |
| index | `state`, `id` | The shop category rows filtered by state, the newest first |

### `shop.shop_category_translation`

The texts of one shop category in one language.

- **Entities:** [E-F11-32](../../../02-functional/f11-online-shop/data/e-f11-32-shop-category.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `shop_category_id` | `uuid` | no | - |
| `language` | `text` | no | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; proposed |
| `name` | `text` | no | 1 to 80 characters; unique among the siblings; proposed |
| `description` | `text` | yes | 1 to 500 characters; up to 500 characters; proposed |
| `search_title` | `text` | yes | 1 to 60 characters; proposed |
| `search_description` | `text` | yes | 1 to 160 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.shop_category`](#shopshop_category) (`id`), deleted with it | `shop_category_id` | - |
| unique | `shop_category_id`, `language` | One translation of one shop category, and no second one with the same language |
| unique | `name` | One shop category translation by its name, and no second one with it |

### `shop.store_fulfilment`

An online order assigned to a store for picking.

- **Entities:** [E-F11-23](../../../02-functional/f11-online-shop/data/e-f11-23-store-fulfilment.md)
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
| `order_id` | `uuid` | no | - |
| `store_id` | `uuid` | no | the id of [`stock.warehouse`](stock.md#stockwarehouse) |
| `deadline_at` | `timestamptz` | no | - |
| `status` | `text` | no | one of `assigned`, `picked`, `shipped`, `reassigned`; default `assigned` |
| `location_id` | `uuid` | yes | the id of [`stock.location`](stock.md#stocklocation) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.checkout`](#shopcheckout) (`id`) | `order_id` | - |
| index | `order_id`, `id` | The store fulfilment rows of one order, the newest first, and the deletion of that record |
| index | `store_id`, `id` | The store fulfilment rows of one store, the newest first |

### `shop.theme`

The look of a website: its logo, colours, fonts and tone, and the list of blocks its pages may use (E-F11-29 Theme block). It is the one theme and identity of a website, for self-hosted and hosted companies: it absorbs the hosted site's identity of E-F18-03 (D599, point 2).

- **Entities:** [E-F11-28](../../../02-functional/f11-online-shop/data/e-f11-28-theme.md)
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
| `name` | `text` | no | 1 to 200 characters; unique per website |
| `website_id` | `uuid` | no | - |
| `tone` | `text` | yes | one of `formal`, `friendly`, `neutral`; default `neutral` |
| `state` | `text` | no | one of `draft`, `active`, `retired`; default `draft`; one Active theme per website |
| `heading_font` | `text` | no | 1 to 64 characters; default `Inter`; a font of the catalogue |
| `body_font` | `text` | no | 1 to 64 characters; default `Inter`; a font of the catalogue |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; the logo of the website, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| unique | `website_id`, `name` | One theme by its name in one website, and no second one with it |
| index | `state`, `id` | The theme rows filtered by state, the newest first |
| index | `name collate "und-x-icu"`, `id` | The theme list in the order of the name, accents and case as people expect |

### `shop.theme_block`

One block that a theme offers to the pages of its website. The blocks a page can use are exactly the available blocks of its website's active theme (BR-F11-30).

- **Entities:** [E-F11-29](../../../02-functional/f11-online-shop/data/e-f11-29-theme-block.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `theme_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters; unique per theme |
| `kind` | `text` | no | one of `banner`, `text`, `image`, `gallery`, `product-grid`, `contact-form`, `opening-hours`, `blog-list`, `map`, `call-to-action`, `footer`; one of the kinds |
| `place` | `text` | no | one of `anywhere`, `header`, `footer`; default `anywhere` |
| `settings` | `text[]` | no | 200 values at most; default `{}`; each setting has a name and a type |
| `required` | `boolean` | no | default `false`; a required block is on every page of its place |
| `state` | `text` | no | one of `available`, `hidden`; default `available` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.theme`](#shoptheme) (`id`), deleted with it | `theme_id` | - |
| unique | `theme_id`, `name` | One theme block by its name in one theme, and no second one with it |
| unique | `theme_id`, `position` | The theme block rows of one theme, in order |
| index | `kind`, `id` | The theme block rows filtered by kind, the newest first |
| index | `state`, `id` | The theme block rows filtered by state, the newest first |

### `shop.theme_colour`

One of the 2 to 8 colours.

- **Entities:** [E-F11-28](../../../02-functional/f11-online-shop/data/e-f11-28-theme.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `theme_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `value` | `text` | no | check `value ~ '^#[0-9A-F]{6}$'` |
| `role` | `text` | no | one of `background`, `text`, `accent` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.theme`](#shoptheme) (`id`), deleted with it | `theme_id` | - |
| unique | `theme_id`, `position` | The theme colour rows of one theme, in order |

### `shop.tracker_consent`

A visitor's consent choices.

- **Entities:** [E-F11-15](../../../02-functional/f11-online-shop/data/e-f11-15-tracker-consent.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `visitor` | `text` | no | 1 to 200 characters; personal data |
| `date_time` | `time` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `date_time`, `id` | The tracker consent rows filtered by date time, the newest first |

### `shop.tracker_consent_choice`

One category of trackers the visitor accepted.

- **Entities:** [E-F11-15](../../../02-functional/f11-online-shop/data/e-f11-15-tracker-consent.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `tracker_consent_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `category` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.tracker_consent`](#shoptracker_consent) (`id`), deleted with it | `tracker_consent_id` | - |
| unique | `tracker_consent_id`, `position` | The tracker consent choice rows of one tracker consent, in order |

### `shop.web_page`

A page of a website: a page of text and blocks, a blog article, or a page generated from the company's data. It absorbs E-F18-02 Page and E-F18-13 Blog article, so that one editor serves self-hosted and hosted companies (D599, point 2).

- **Entities:** [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md)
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
| `title` | `text` | no | 1 to 200 characters; unique url per site |
| `url` | `text` | no | 1 to 200 characters |
| `website_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `page`, `article`; default `page`; an article has a date and tags |
| `source` | `text` | no | one of `typed`, `company-data`, `f5-post`, `sector-template`; default `typed`; BR-F11-29, BR-F11-34 |
| `ai_label` | `boolean` | no | default `false`; taken from the post |
| `published_on` | `date` | yes | - |
| `state` | `text` | no | one of `draft`, `published`, `held`; default `draft`; Held when a mandatory item is missing (UC-F18-25) |
| `language` | `text` | no | 1 to 16 characters; default `fr` |
| `post_id` | `uuid` | yes | the id of [`marketing.post`](marketing.md#marketingpost); only for an article made from a post |
| `excerpt` | `text` | yes | 1 to 1,000 characters |
| `tags` | `text[]` | no | 0 to 200 values; default `{}` |
| `seo_title` | `text` | yes | 1 to 60 characters |
| `seo_description` | `text` | yes | 1 to 160 characters |
| `indexed` | `boolean` | no | default `true`; by the search engines |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.website`](#shopwebsite) (`id`) | `website_id` | - |
| unique | `website_id`, `url` | One web page by its url in one website, and no second one with it |

### `shop.web_page_block`

One block of the page, in order.

- **Entities:** [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `web_page_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `theme_block_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.web_page`](#shopweb_page) (`id`), deleted with it | `web_page_id` | - |
| foreign key to [`shop.theme_block`](#shoptheme_block) (`id`) | `theme_block_id` | - |
| unique | `web_page_id`, `position` | The web page block rows of one web page, in order |
| index | `theme_block_id`, `id` | The web page block rows of one theme block, the newest first, and the deletion of that record |

### `shop.web_page_block_value`

One value of the content of one web page block, so that the document is built back exactly.

- **Entities:** [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `case kind when 'text' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and text_value is not null when 'number' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and number_value is not null when 'yes-no' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and yes_value is not null when 'date' then num_nonnulls(text_value, number_value, yes_value, date_value) = 1 and date_value is not null else num_nonnulls(text_value, number_value, yes_value, date_value) = 0 end`, the value is in the column of its kind, and a null or an empty list has none

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `web_page_block_id` | `uuid` | no | - |
| `path` | `text` | no | 1 to 500 characters; the place of the value in the document, such as lines/0/name; proposed |
| `kind` | `text` | no | one of `text`, `number`, `yes-no`, `date`, `null`, `empty-list`, `empty-object`; proposed |
| `text_value` | `text` | yes | 100,000 characters at most; proposed |
| `number_value` | `numeric` | yes | proposed |
| `yes_value` | `boolean` | yes | proposed |
| `date_value` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.web_page_block`](#shopweb_page_block) (`id`), deleted with it | `web_page_block_id` | - |
| unique | `web_page_block_id`, `path` | One value of one web page block, and no second one with the same path |

### `shop.web_page_image`

One file of an image of a page or an article, one row per file.

- **Entities:** [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `web_page_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; an image of a page or an article, one row per file, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`shop.web_page`](#shopweb_page) (`id`), deleted with it | `web_page_id` | - |
| unique | `web_page_id`, `position` | The web page image rows of one web page, in order |

### `shop.website`

A website of the company, whatever its edition: it is the one website entity of SimpleERP. In the hosted edition the closed hosting service reuses it through the public API (D388) and adds the domain, the certificates, the mailboxes, the publication checks, the backups and the uptime of F18. It absorbs E-F18-01 Hosted website and E-F18-18 Search settings (D599, point 2).

- **Entities:** [E-F11-01](../../../02-functional/f11-online-shop/data/e-f11-01-website.md)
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
| `name` | `text` | no | 1 to 200 characters; unique domain |
| `domain` | `text` | no | 1 to 200 characters |
| `languages` | `text[]` | no | 1 to 200 values |
| `mode` | `text` | no | one of `b2c`, `b2b`; default `b2c` |
| `checkout` | `text` | no | one of `account`, `guest`, `both`; default `both`; BR-F11-08 |
| `theme_id` | `uuid` | no | - |
| `publication` | `text` | no | one of `never-published`, `live`; default `never-published`; set by the publication of UC-F11-01 |
| `preview_address` | `text` | yes | 1 to 2,048 characters; filled by the hosted edition only, BR-F18-03 |
| `live_version` | `integer` | yes | filled by the hosted edition only |
| `sitemap` | `boolean` | no | default `true`; BR-F11-33 |
| `structured_data` | `text[]` | no | any of `organisation`, `products`, `opening-hours`, `job-postings`; default `{}` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.theme`](#shoptheme) (`id`) | `theme_id` | - |
| unique | `domain` | One website by its domain, and no second one with it |
| index | `theme_id`, `id` | The website rows of one theme, the newest first, and the deletion of that record |

### `shop.wishlist`

A list of products a shopper likes, private unless they share it (D530).

- **Entities:** [E-F11-25](../../../02-functional/f11-online-shop/data/e-f11-25-wishlist.md)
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
| `owner_id` | `uuid` | no | personal data |
| `name` | `text` | no | 1 to 60 characters; up to 60 characters |
| `share_link` | `text` | yes | 1 to 200 characters; random, not guessable |
| `first_name_shown` | `text` | yes | 1 to 200 characters; personal data |
| `state` | `text` | no | one of `private`, `shared`, `archived`; default `private` |
| `alerts` | `text[]` | no | any of `price-drop`, `back-in-stock`; default `{}` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`shop.customer_account`](#shopcustomer_account) (`id`) | `owner_id` | - |
| index | `owner_id`, `id` | The wishlist rows of one owner, the newest first, and the deletion of that record |
| index | `state`, `id` | The wishlist rows filtered by state, the newest first |

### `shop.wishlist_product`

The products of one wishlist, one row each.

- **Entities:** [E-F11-25](../../../02-functional/f11-online-shop/data/e-f11-25-wishlist.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `wishlist_id` | `uuid` | no | - |
| `product_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `wishlist_id`, `product_id` | The product rows of one wishlist, each once |
| foreign key to [`shop.wishlist`](#shopwishlist) (`id`), deleted with it | `wishlist_id` | - |
| foreign key to [`shop.online_product`](#shoponline_product) (`id`) | `product_id` | - |
| index | `product_id`, `wishlist_id` | The wishlist rows of one product: the same link, read from the other side |

### `shop.withdrawal_request`

A consumer's withdrawal.

- **Entities:** [E-F11-08](../../../02-functional/f11-online-shop/data/e-f11-08-withdrawal-request.md)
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
| `order_id` | `uuid` | no | the id of [`sales.sales_order`](sales.md#salessales_order) |
| `received_time` | `time` | no | within the period |
| `state` | `text` | no | one of `received`, `acknowledged`, `returned`, `refunded`; default `received` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `shop.withdrawal_request_item`

The items of one withdrawal request, one row each.

- **Entities:** [E-F11-08](../../../02-functional/f11-online-shop/data/e-f11-08-withdrawal-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `withdrawal_request_id` | `uuid` | no | - |
| `item_id` | `uuid` | no | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `withdrawal_request_id`, `item_id` | The item rows of one withdrawal request, each once |
| foreign key to [`shop.withdrawal_request`](#shopwithdrawal_request) (`id`), deleted with it | `withdrawal_request_id` | - |
| index | `item_id`, `withdrawal_request_id` | The withdrawal request rows of one item: the same link, read from the other side |

---

⬅️ [Sales](sales.md) · ⬆️ [Up](README.md) · ➡️ [Simulation](simulation.md)
