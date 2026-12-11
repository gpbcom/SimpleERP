🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 💶 Billing

# 💶 Billing: the tables of `billing`

**Status:** ✅ specified

The 23 tables of the schema `billing`, with their columns, keys and indexes. The entities they hold are on
[Billing](../services/billing.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `billing.allocation_rule`

How costs are charged.

- **Entities:** [E-F22-09](../../../02-functional/f22-unified-cost-management/data/e-f22-09-allocation-rule.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(account_id, department_id, project_id, customer_id) = 1`, a cost goes to one account, department, project or customer

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `condition_kind` | `text` | no | one of `module`, `feature`, `provider`, `user`, `tag` |
| `condition` | `text` | no | 1 to 200 characters |
| `account_id` | `uuid` | yes | the id of [`accounting.account`](accounting.md#accountingaccount) |
| `department_id` | `uuid` | yes | the id of [`hr.department`](hr.md#hrdepartment) |
| `project_id` | `uuid` | yes | the id of [`projects.project`](projects.md#projectsproject) |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer) |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique nulls not distinct | `condition_kind`, `condition`, `account_id`, `department_id`, `project_id`, `customer_id` | The allocation rule of one condition kind and condition and account and department and project and customer: never two |

### `billing.budget_approval`

An owner's raise or one-off approval.

- **Entities:** [E-F22-08](../../../02-functional/f22-unified-cost-management/data/e-f22-08-budget-approval.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `budget_id` | `uuid` | no | - |
| `approved_by_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `amount` | `numeric(19,4)` | no | BR-F22-06 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `reason` | `text` | no | 1 to 10,000 characters; BR-F22-06 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.cost_budget`](#billingcost_budget) (`id`) | `budget_id` | - |
| index | `budget_id`, `id` | The budget approval rows of one budget, the newest first, and the deletion of that record |

### `billing.client_usage_statement`

A client's monthly platform usage and the amount re-billed by its IT provider.

- **Entities:** [E-F22-18](../../../02-functional/f22-unified-cost-management/data/e-f22-18-client-usage-statement.md)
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
| `client_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer) |
| `month` | `date` | no | check `extract(day from month) = 1` |
| `usage_id` | `uuid` | no | - |
| `billed_amount` | `numeric(19,4)` | no | by the rule |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `draft`, `sent`, `invoiced`; default `draft` |
| `rebilling_rule_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; client's monthly usage statement, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.usage_invoice`](#billingusage_invoice) (`id`) | `usage_id` | - |
| foreign key to [`billing.rebilling_rule`](#billingrebilling_rule) (`id`) | `rebilling_rule_id` | - |
| index | `usage_id`, `month`, `id` | The client usage statement rows of one usage, by date, and the deletion of that record |
| index, where `rebilling_rule_id is not null` | `rebilling_rule_id`, `month`, `id` | The client usage statement rows of one rebilling rule, by date, and the deletion of that record |
| index | `client_id`, `month`, `id` | The client usage statement rows of one client, by date |
| index | `month`, `id` | The client usage statement list by date, page by page |

### `billing.client_usage_statement_correction`

One correction of a client usage statement.

- **Entities:** [E-F22-18](../../../02-functional/f22-unified-cost-management/data/e-f22-18-client-usage-statement.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `client_usage_statement_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`billing.client_usage_statement`](#billingclient_usage_statement) (`id`), deleted with it | `client_usage_statement_id` | - |
| unique | `client_usage_statement_id`, `position` | The client usage statement correction rows of one client usage statement, in order |

### `billing.compute_machine`

A machine running local models, with what it costs per hour.

- **Entities:** [E-F22-15](../../../02-functional/f22-unified-cost-management/data/e-f22-15-compute-machine.md)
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
| `purchase_price` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `life_months` | `integer` | no | - |
| `power_watts` | `integer` | no | 0 or more |
| `electricity_price_per_kwh` | `numeric(19,6)` | no | - |
| `electricity_price` | `numeric(19,4)` | no | - |
| `cost_per_hour` | `numeric(19,4)` | no | computed |
| `state` | `text` | no | one of `in-service`, `retired`; default `in-service` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The compute machine list in the order of the name, accents and case as people expect |

### `billing.cost_alert`

A warning, stop or anomaly.

- **Entities:** [E-F22-07](../../../02-functional/f22-unified-cost-management/data/e-f22-07-cost-alert.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `kind` | `text` | no | 1 to 200 characters; BR-F22-05, BR-F22-13; proposed |
| `budget_id` | `uuid` | no | - |
| `value_percent` | `numeric(19,6)` | no | BR-F22-05, BR-F22-13 |
| `sent` | `boolean` | no | default `false`; BR-F22-05, BR-F22-13 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.cost_budget`](#billingcost_budget) (`id`) | `budget_id` | - |
| index | `budget_id`, `id` | The cost alert rows of one budget, the newest first, and the deletion of that record |

### `billing.cost_budget`

A monthly budget at one level.

- **Entities:** [E-F22-06](../../../02-functional/f22-unified-cost-management/data/e-f22-06-cost-budget.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(module_code, feature_code, connector_id, user_id) = case when level = 'company' then 0 else 1 end and case level when 'module' then module_code is not null when 'feature' then feature_code is not null when 'connector' then connector_id is not null when 'user' then user_id is not null else true end`, the target is the one the level names

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `level` | `text` | no | one of `company`, `module`, `feature`, `connector`, `user` |
| `module_code` | `text` | yes | 1 to 200 characters |
| `feature_code` | `text` | yes | 1 to 200 characters |
| `connector_id` | `uuid` | yes | the id of [`connectors.connector`](connectors.md#connectorsconnector) |
| `user_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `amount` | `numeric(19,4)` | no | BR-F22-04, BR-F22-05 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `thresholds_percent` | `integer[]` | no | 1 to 10 values; default `{80}`; the percentages that warn |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique nulls not distinct | `level`, `module_code`, `feature_code`, `connector_id`, `user_id` | The cost budget of one level and module code and feature code and connector and user: never two |

### `billing.cost_forecast`

The expected total of a period.

- **Entities:** [E-F22-11](../../../02-functional/f22-unified-cost-management/data/e-f22-11-forecast.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `low_amount <= high_amount`, the range

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `month` | `date` | no | check `extract(day from month) = 1` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `expected_amount` | `numeric(19,4)` | no | - |
| `low_amount` | `numeric(19,4)` | no | - |
| `high_amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `month`, `id` | The cost forecast list by date, page by page |

### `billing.cost_period`

A company's costs for a month.

- **Entities:** [E-F22-01](../../../02-functional/f22-unified-cost-management/data/e-f22-01-cost-period.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `month` | `date` | no | - |
| `total` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `month`, `id` | The cost period list by date, page by page |

### `billing.credit_pack`

A prepaid pack of units of one kind of paid usage, with its balance, its expiry and its automatic top-up rule (D541). It differs from the hosted quota (E-F22-05 Hosted quota): the quota is the hosted offer's monthly allowance and is never bought, while a pack is bought, drawn down and expires.

- **Entities:** [E-F22-19](../../../02-functional/f22-unified-cost-management/data/e-f22-19-credit-pack.md)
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
| `kind` | `text` | no | one of `ai`, `scraping`, `connector`, `data`; a kind of paid usage |
| `provider_id` | `uuid` | no | - |
| `units_bought` | `integer` | no | more than 0; above 0, a size of the price list |
| `units_left` | `integer` | no | 0 to the units bought |
| `price` | `numeric(19,4)` | no | from the price list (BR-F22-03) |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `valid_until` | `date` | no | after the purchase |
| `top_up_threshold_percent` | `numeric(19,6)` | yes | 1 to 50; default `10` |
| `top_up_monthly_maximum` | `integer` | yes | 0 to 5 |
| `budget_id` | `uuid` | no | - |
| `state` | `text` | no | one of `ordered`, `active`, `cancelled`, `low`, `used-up`, `expired`; default `ordered` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.paid_provider`](#billingpaid_provider) (`id`) | `provider_id` | - |
| foreign key to [`billing.cost_budget`](#billingcost_budget) (`id`) | `budget_id` | - |
| index | `provider_id`, `valid_until`, `id` | The credit pack rows of one provider, by date, and the deletion of that record |
| index | `budget_id`, `valid_until`, `id` | The credit pack rows of one budget, by date, and the deletion of that record |
| index | `kind`, `valid_until`, `id` | The credit pack rows filtered by kind, by date |
| index | `state`, `valid_until`, `id` | The credit pack rows filtered by state, by date |
| index | `valid_until`, `id` | The credit pack list by date, page by page |

### `billing.hosted_quota`

One company's allowance of one metered usage for one month in the hosted edition: how much the version of the hosted offer in force includes, how much is used, and where it stands. The metered usages are the AI tokens, the connector calls, the scraped pages and the GB of files stored (D599, points 1 and 3).

- **Entities:** [E-F22-05](../../../02-functional/f22-unified-cost-management/data/e-f22-05-hosted-quota.md)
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
| `linked_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `month` | `date` | no | check `extract(day from month) = 1`; one row per company, kind and month |
| `offer_version_id` | `uuid` | no | the id of [`support_assistant.hosted_offer`](support-assistant.md#support_assistanthosted_offer) |
| `unit_price` | `numeric(19,4)` | no | the published price list on the first day of the month |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `kind` | `text` | no | one of `ai-tokens`, `connector-calls`, `scraped-pages`, `storage-in-gb` |
| `level` | `text` | no | one of `within`, `warned`, `reached`; default `within`; warned at 80 %, reached at 100 % |
| `included_units` | `numeric(19,6)` | no | 0 or more; copied from the offer version |
| `used_units` | `numeric(19,6)` | no | 0 or more; default `0`; for storage, the average of the daily readings in GB |
| `units_billed` | `numeric(19,6)` | no | 0 or more; default `0` |
| `state` | `text` | no | one of `active`, `within`, `warned`, `reached`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `month`, `id` | The hosted quota list by date, page by page |

### `billing.invoice_match`

A provider invoice against metered costs.

- **Entities:** [E-F22-12](../../../02-functional/f22-unified-cost-management/data/e-f22-12-invoice-match.md)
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
| `gap_percent` | `numeric(19,6)` | no | BR-F22-11 |
| `state` | `text` | no | one of `matched`, `flagged`; default `matched`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `metered_amount` | `numeric(19,4)` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `billing.metered_call`

One metered paid call.

- **Entities:** [E-F22-02](../../../02-functional/f22-unified-cost-management/data/e-f22-02-metered-call-record.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Split by month** on `added_at`: It only grows, one row per paid call

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `module_code` | `text` | no | 1 to 200 characters; personal data |
| `feature_code` | `text` | no | 1 to 200 characters; personal data |
| `provider_id` | `uuid` | no | personal data |
| `cost` | `numeric(19,4)` | no | BR-F22-02; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `happened_at` | `timestamptz` | no | BR-F22-02; personal data |
| `quantity` | `numeric(19,6)` | no | 0 or more |
| `unit` | `text` | no | 1 to 200 characters; such as tokens |
| `credit_pack_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id`, `added_at` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.paid_provider`](#billingpaid_provider) (`id`) | `provider_id` | - |
| foreign key to [`billing.credit_pack`](#billingcredit_pack) (`id`) | `credit_pack_id` | - |
| index | `provider_id`, `happened_at`, `id` | The metered call rows of one provider, by date, and the deletion of that record |
| index, where `credit_pack_id is not null` | `credit_pack_id`, `happened_at`, `id` | The metered call rows of one credit pack, by date, and the deletion of that record |
| index | `happened_at`, `id` | The metered call list by date, page by page |

### `billing.paid_provider`

A provider and how it is paid.

- **Entities:** [E-F22-04](../../../02-functional/f22-unified-cost-management/data/e-f22-04-paid-provider.md)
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
| `name` | `text` | no | 1 to 200 characters; BR-F22-10; proposed |
| `kind` | `text` | no | 1 to 200 characters; BR-F22-10; proposed |
| `vault_key_name` | `text` | no | 1 to 200 characters; BR-F22-10; proposed |
| `mode` | `text` | no | one of `quota`, `own-key`; default `quota` |
| `state` | `text` | no | one of `new`, `paid`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `billing.provider_price`

A provider's prices and their dates.

- **Entities:** [E-F22-03](../../../02-functional/f22-unified-cost-management/data/e-f22-03-provider-price-list.md)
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
| `provider_id` | `uuid` | no | - |
| `unit` | `text` | no | 1 to 200 characters; BR-F22-03; proposed |
| `price` | `numeric(19,4)` | no | BR-F22-03 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `valid_from` | `date` | no | BR-F22-03 |
| `valid_to_on` | `date` | yes | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.paid_provider`](#billingpaid_provider) (`id`) | `provider_id` | - |
| index | `provider_id`, `id` | The provider price rows of one provider, the newest first, and the deletion of that record |

### `billing.rebilling_rule`

How an IT provider re-bills one client's platform costs.

- **Entities:** [E-F22-17](../../../02-functional/f22-unified-cost-management/data/e-f22-17-re-billing-rule.md)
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
| `client_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer) |
| `margin_percent` | `numeric(19,6)` | no | 0 or more; default `0` |
| `included_amount` | `numeric(19,4)` | yes | default `0` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `rounding` | `text` | no | one of `none`, `1-eur`, `5-eur`; default `none` |
| `state` | `text` | no | one of `active`, `changed`; default `active` |
| `other_company_id` | `text` | yes | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `client_id` | The rebilling rule of one client: never two |

### `billing.routing_rule`

A routing rule: for one kind of AI task, the models in order, the quality bar and the saving (D541). It differs from the savings recommendation (E-F22-16 Savings recommendation): a recommendation is advice the owner may dismiss, a rule is the setting the router follows.

- **Entities:** [E-F22-21](../../../02-functional/f22-unified-cost-management/data/e-f22-21-routing-rule.md)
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
| `task_kind` | `text` | no | 1 to 200 characters; a kind of AI task of the company |
| `quality_bar` | `numeric(19,6)` | no | 0 to 1; default `0.85` |
| `score` | `numeric(19,6)` | yes | from the last evaluation run |
| `cost_cap_per_call` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `saving_amount` | `numeric(19,4)` | yes | default `0`; computed from the metered calls |
| `evaluation_set_id` | `uuid` | no | the id of [`ai.evaluation_question`](ai.md#aievaluation_question) |
| `state` | `text` | no | one of `draft`, `testing`, `active`, `paused`, `retired`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `savings_recommendation_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.savings_recommendation`](#billingsavings_recommendation) (`id`) | `savings_recommendation_id` | - |
| unique | `task_kind` | The routing rule of one task kind: never two |
| index | `savings_recommendation_id` | The routing rule rows of one savings recommendation, and the deletion of that record |

### `billing.routing_rule_model`

One AI model of a routing rule, in order.

- **Entities:** [E-F22-21](../../../02-functional/f22-unified-cost-management/data/e-f22-21-routing-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `routing_rule_id` | `uuid` | no | - |
| `ai_model_id` | `uuid` | no | the id of [`ai.ai_model`](ai.md#aiai_model) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `routing_rule_id`, `ai_model_id` | The ai model rows of one routing rule, each once |
| foreign key to [`billing.routing_rule`](#billingrouting_rule) (`id`), deleted with it | `routing_rule_id` | - |
| index | `ai_model_id`, `routing_rule_id` | The routing rule rows of one ai model: the same link, read from the other side |

### `billing.run_estimate`

The estimate and live cost of a run.

- **Entities:** [E-F22-10](../../../02-functional/f22-unified-cost-management/data/e-f22-10-run-estimate.md)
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
| `run_type` | `text` | no | 1 to 200 characters |
| `run_ref` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `to-confirm`, `running`, `stopped`, `done`; default `to-confirm`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `estimated_amount` | `numeric(19,4)` | no | 0 or more |
| `spent_amount` | `numeric(19,4)` | no | 0 or more; default `0` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `billing.saas_subscription`

A software subscription of the company outside SimpleERP, with its seats, its price and its renewal (D541). It differs from the paid provider (E-F22-04 Paid provider): a provider is a service SimpleERP calls and meters, a subscription is a tool the company's people use.

- **Entities:** [E-F22-20](../../../02-functional/f22-unified-cost-management/data/e-f22-20-saas-subscription.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** allocation

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `tool` | `text` | no | 1 to 80 characters |
| `seats_paid` | `integer` | no | 0 or more |
| `seats_used` | `integer` | yes | 0 or more; at most the seats paid plus overuse |
| `price_per_seat` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `billing_period` | `text` | no | one of `month`, `year`; default `year`; a value of the list |
| `renewal_on` | `date` | no | in the future when created |
| `notice_on` | `date` | no | on or before the renewal date |
| `connection_id` | `uuid` | yes | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |
| `state` | `text` | no | one of `active`, `renewal-near`, `cancelled`, `ended`; default `active` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `allocation_rule_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.allocation_rule`](#billingallocation_rule) (`id`) | `allocation_rule_id` | - |
| index, where `allocation_rule_id is not null` | `allocation_rule_id`, `renewal_on`, `id` | The saas subscription rows of one allocation rule, by date, and the deletion of that record |
| index | `tool`, `renewal_on`, `id` | The saas subscription rows filtered by tool, by date |
| index | `state`, `renewal_on`, `id` | The saas subscription rows filtered by state, by date |
| index | `notice_on`, `renewal_on`, `id` | The saas subscription rows filtered by notice on, by date |
| index | `renewal_on`, `id` | The saas subscription list by date, page by page |

### `billing.savings_recommendation`

A proposed change that would lower costs, with its expected and measured saving.

- **Entities:** [E-F22-16](../../../02-functional/f22-unified-cost-management/data/e-f22-16-savings-recommendation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** feature

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `feature_code` | `text` | no | 1 to 200 characters |
| `change` | `text` | no | 1 to 200 characters |
| `expected_saving_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `quality_effect` | `text` | no | 1 to 200 characters; from the F3 evaluation |
| `measured_saving_amount` | `numeric(19,4)` | yes | - |
| `status` | `text` | no | one of `proposed`, `applied`, `dismissed`, `measured`; default `proposed` |
| `cost_budget_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`billing.cost_budget`](#billingcost_budget) (`id`) | `cost_budget_id` | - |
| index, where `cost_budget_id is not null` | `cost_budget_id`, `id` | The savings recommendation rows of one cost budget, the newest first, and the deletion of that record |
| index | `status`, `id` | The savings recommendation rows filtered by status, the newest first |

### `billing.usage_invoice`

A hosted or re-billing invoice of usage.

- **Entities:** [E-F22-13](../../../02-functional/f22-unified-cost-management/data/e-f22-13-usage-invoice.md)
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
| `customer_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer) |
| `starts_on` | `date` | no | BR-F22-09 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F22-09 |
| `amount_excl_vat` | `numeric(19,4)` | no | BR-F22-09 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `quantity` | `numeric(19,6)` | no | 0 or more |
| `unit` | `text` | no | 1 to 200 characters; such as tokens |
| `state` | `text` | no | one of `recorded`; default `recorded` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; hosted or re-billing invoice of usage, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `customer_id`, `starts_on`, `id` | The usage invoice rows of one customer, by date |
| index | `starts_on`, `id` | The usage invoice list by date, page by page |

### `billing.exchange_rate`

The rate used to convert foreign-currency costs on a day.

- **Entities:** [E-F22-14](../../../02-functional/f22-unified-cost-management/data/e-f22-14-exchange-rate.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `currency` | `text` | no | 1 to 200 characters; ISO code |
| `dated_on` | `date` | no | - |
| `rate` | `numeric(19,6)` | no | more than 0; above 0 |
| `source` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Audit](audit.md) · ⬆️ [Up](README.md) · ➡️ [Competition](competition.md)
