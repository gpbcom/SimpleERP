🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 📚 Accounting

# 📚 Accounting: the tables of `accounting`

**Status:** ✅ specified

The 88 tables of the schema `accounting`, with their columns, keys and indexes. The entities they hold are on
[Accounting](../services/accounting.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `accounting.account`

An account of the chart.

- **Entities:** [E-F8-01](../../../02-functional/f08-accounting/data/e-f08-01-account.md)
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
| `name` | `text` | no | 1 to 200 characters |
| `type` | `text` | no | one of `asset`, `liability`, `equity`, `income`, `expense` |
| `reconcilable` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | One account by its code, and no second one with it |

### `accounting.account_balance`

The total of an account per month, changed in the transaction of each posting

- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `account_id` | `uuid` | no | proposed |
| `month` | `date` | no | check `extract(day from month) = 1`; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `debit` | `numeric(19,4)` | no | default `0`; proposed |
| `credit` | `numeric(19,4)` | no | default `0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `account_id`, `month`, `currency` | The balance of one account at a month, in one read |
| index | `month`, `account_id` | The trial balance of one month |

### `accounting.accountant_request`

A question or a missing-receipt request on entries.

- **Entities:** [E-F8-26](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md)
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
| `kind` | `text` | no | one of `question`, `receipt` |
| `assignee_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `status` | `text` | no | one of `open`, `answered`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `status`, `id` | The accountant request rows filtered by status, the newest first |

### `accounting.accountant_request_entry`

The entries of one accountant request, one row each.

- **Entities:** [E-F8-26](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accountant_request_id` | `uuid` | no | - |
| `entry_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `accountant_request_id`, `entry_id` | The entry rows of one accountant request, each once |
| foreign key to [`accounting.accountant_request`](#accountingaccountant_request) (`id`), deleted with it | `accountant_request_id` | - |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `entry_id` | - |
| index | `entry_id`, `accountant_request_id` | The accountant request rows of one entry: the same link, read from the other side |

### `accounting.accountant_request_file`

One file of receipts and answers linked to entries.

- **Entities:** [E-F8-26](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** status, period

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accountant_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; receipts and answers linked to entries, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.accountant_request`](#accountingaccountant_request) (`id`), deleted with it | `accountant_request_id` | - |
| unique | `accountant_request_id`, `position` | The accountant request file rows of one accountant request, in order |

### `accounting.accounting_book`

An accounting book of a company.

- **Entities:** [E-F8-13](../../../02-functional/f08-accounting/data/e-f08-13-book.md)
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
| `framework` | `text` | no | one of `french-gaap`, `ifrs`, `management`; default `french-gaap`; CR-FR-064 |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `framework` | The accounting book of one framework: never two |

### `accounting.accounting_book_adjustment`

One entry adjusting this book.

- **Entities:** [E-F8-13](../../../02-functional/f08-accounting/data/e-f08-13-book.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accounting_book_id` | `uuid` | no | - |
| `journal_entry_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `accounting_book_id`, `journal_entry_id` | The journal entry rows of one accounting book, each once |
| foreign key to [`accounting.accounting_book`](#accountingaccounting_book) (`id`), deleted with it | `accounting_book_id` | - |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `journal_entry_id` | - |
| index | `journal_entry_id`, `accounting_book_id` | The accounting book rows of one journal entry: the same link, read from the other side |

### `accounting.accounting_budget`

A budget per analytic plan and account.

- **Entities:** [E-F8-08](../../../02-functional/f08-accounting/data/e-f08-08-accounting-budget.md)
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
| `plan_id` | `uuid` | no | - |
| `revision` | `integer` | no | default `1` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.analytic_plan`](#accountinganalytic_plan) (`id`) | `plan_id` | - |
| index | `plan_id`, `id` | The accounting budget rows of one plan, the newest first, and the deletion of that record |

### `accounting.accounting_budget_line`

The lines of one accounting budget, in order.

- **Entities:** [E-F8-08](../../../02-functional/f08-accounting/data/e-f08-08-accounting-budget.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `accounting_budget_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | yes | - |
| `starts_on` | `date` | yes | - |
| `ends_on` | `date` | yes | check `ends_on >= starts_on` |
| `amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.accounting_budget`](#accountingaccounting_budget) (`id`), deleted with it | `accounting_budget_id` | - |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `accounting_budget_id`, `position` | The accounting budget line rows of one accounting budget, in order |
| index, where `account_id is not null` | `account_id`, `id` | The accounting budget line rows of one account, the newest first, and the deletion of that record |

### `accounting.analytic_account`

One analytic account of an analytic plan (E-F8-30): a project, a site, a department or a funding, with a code, a name and a parent, so that the accounts form a tree. Journal entry lines are distributed on analytic accounts, and budgets are set on them (UC-F8-09).

- **Entities:** [E-F8-47](../../../02-functional/f08-accounting/data/e-f08-47-analytic-account.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** code is, in the plan

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `code` | `text` | no | 1 to 20 characters; unique in its plan, 1 to 20 characters |
| `name` | `text` | no | 1 to 200 characters |
| `plan_id` | `uuid` | no | - |
| `parent_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `active`, `archived`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.analytic_plan`](#accountinganalytic_plan) (`id`) | `plan_id` | - |
| foreign key to [`accounting.analytic_account`](#accountinganalytic_account) (`id`) | `parent_id` | - |
| unique | `plan_id`, `code` | One analytic account by its code in one plan, and no second one with it |
| index, where `parent_id is not null` | `parent_id`, `id` | The analytic account rows of one parent, the newest first, and the deletion of that record |
| index | `code`, `id` | The analytic account rows filtered by code, the newest first |
| index | `name collate "und-x-icu"`, `id` | The analytic account list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The analytic account rows filtered by state, the newest first |

### `accounting.analytic_axis`

The analytic axis the flow charts name with the words "analytic axis" (FL-F13-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F13-25](../../../02-functional/f13-payroll/data/e-f13-25-analytic-axis.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `analytic_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active`; active |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.analytic_plan`](#accountinganalytic_plan) (`id`), deleted with it | `analytic_plan_id` | - |
| unique | `analytic_plan_id`, `position` | The analytic axis rows of one analytic plan, in order |
| index | `name collate "und-x-icu"`, `id` | The analytic axis list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The analytic axis rows filtered by state, the newest first |

### `accounting.analytic_axis_value`

One value of an analytic axis.

- **Entities:** [E-F13-25](../../../02-functional/f13-payroll/data/e-f13-25-analytic-axis.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `analytic_axis_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.analytic_axis`](#accountinganalytic_axis) (`id`), deleted with it | `analytic_axis_id` | - |
| unique | `analytic_axis_id`, `position` | The analytic axis value rows of one analytic axis, in order |

### `accounting.analytic_plan`

The analytic plan the flow charts name with the words "Analytic plans" (FL-F8-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-30](../../../02-functional/f08-accounting/data/e-f08-30-analytic-plan.md)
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
| `mandatory` | `boolean` | no | default `false`; a line without this plan is refused when yes |
| `state` | `text` | no | one of `active`, `archived`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_analytic_plan, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `name collate "und-x-icu"`, `id` | The analytic plan list in the order of the name, accents and case as people expect |
| index | `state`, `id` | The analytic plan rows filtered by state, the newest first |
| index, gin | `search` | Search of the analytic plan rows by the words of name |

### `accounting.analytic_plan_distribution`

One share of a distribution model: the shares of a model make 100.

- **Entities:** [E-F8-30](../../../02-functional/f08-accounting/data/e-f08-30-analytic-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `analytic_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `model_name` | `text` | no | 1 to 200 characters |
| `analytic_account_id` | `uuid` | no | - |
| `share_percent` | `numeric(19,6)` | no | check `share_percent > 0 and share_percent <= 100` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.analytic_plan`](#accountinganalytic_plan) (`id`), deleted with it | `analytic_plan_id` | - |
| foreign key to [`accounting.analytic_account`](#accountinganalytic_account) (`id`) | `analytic_account_id` | - |
| unique | `analytic_plan_id`, `position` | The analytic plan distribution rows of one analytic plan, in order |
| index | `analytic_account_id`, `id` | The analytic plan distribution rows of one analytic account, the newest first, and the deletion of that record |

### `accounting.annual_accounts`

A year's annual accounts with their approval and filing.

- **Entities:** [E-F8-22](../../../02-functional/f08-accounting/data/e-f08-22-annual-accounts-file.md)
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
| `year` | `smallint` | no | 1,900 to 2,200 |
| `filing_on` | `date` | yes | filled once after the document is frozen, then never changed |
| `approved_on` | `date` | yes | within six months; the minutes are one of its documents. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `draft`, `approved`, `filed`; default `draft` |
| `fiscal_period_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.fiscal_period`](#accountingfiscal_period) (`id`) | `fiscal_period_id` | - |
| index, where `fiscal_period_id is not null` | `fiscal_period_id`, `id` | The annual accounts rows of one fiscal period, the newest first, and the deletion of that record |
| index | `year`, `id` | The annual accounts rows filtered by year, the newest first |

### `accounting.annual_accounts_document`

The documents of one annual accounts, one row per file.

- **Entities:** [E-F8-22](../../../02-functional/f08-accounting/data/e-f08-22-annual-accounts-file.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `annual_accounts_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `file_name` | `text` | no | 1 to 255 characters; proposed |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; balance sheet, income statement, notes and approval minutes, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.annual_accounts`](#accountingannual_accounts) (`id`), deleted with it | `annual_accounts_id` | - |
| unique | `annual_accounts_id`, `position` | The annual accounts document rows of one annual accounts, in order |

### `accounting.audit_request`

One request of the statutory auditor to the company: what is asked, the answer and the views of the books around it (D527).

- **Entities:** [E-F8-40](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** assignee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | no | 1 to 200 characters; unique per engagement |
| `auditor_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `request` | `text` | no | 1 to 200 characters |
| `due_on` | `date` | no | after today |
| `answer_note` | `text` | yes | 1 to 10,000 characters |
| `assigned_to_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `closed_on` | `date` | yes | set when Closed |
| `state` | `text` | no | one of `open`, `provided`, `queried`, `closed`; default `open` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `annual_accounts_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.annual_accounts`](#accountingannual_accounts) (`id`) | `annual_accounts_id` | - |
| unique | `auditor_id`, `number` | One audit request by its number in one auditor, and no second one with it |
| index, where `annual_accounts_id is not null` | `annual_accounts_id`, `due_on`, `id` | The audit request rows of one annual accounts, by date, and the deletion of that record |
| index | `state`, `due_on`, `id` | The audit request rows filtered by state, by date |
| index | `due_on`, `id` | The audit request list by date, page by page |

### `accounting.audit_request_document`

One file of documents provided to the auditor.

- **Entities:** [E-F8-40](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** auditor, state, due date, assignee

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `audit_request_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; documents provided to the auditor, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.audit_request`](#accountingaudit_request) (`id`), deleted with it | `audit_request_id` | - |
| unique | `audit_request_id`, `position` | The audit request document rows of one audit request, in order |

### `accounting.audit_request_entry`

One journal entry given to the auditor.

- **Entities:** [E-F8-40](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `audit_request_id` | `uuid` | no | - |
| `journal_entry_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `audit_request_id`, `journal_entry_id` | The journal entry rows of one audit request, each once |
| foreign key to [`accounting.audit_request`](#accountingaudit_request) (`id`), deleted with it | `audit_request_id` | - |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `journal_entry_id` | - |
| index | `journal_entry_id`, `audit_request_id` | The audit request rows of one journal entry: the same link, read from the other side |

### `accounting.bank_account`

An account of the company at a bank, or its cash, which the bank lines, the payment orders, the remittance slips and the client money ledgers name (E-F8-04, E-F8-38, E-F8-35, E-F8-17). It links the bank to a ledger account and a journal, and says how its lines arrive: through the aggregator or by statement files (UC-F8-06). A segregated account of client money is a bank account of the kind client money (BR-F8-13).

- **Entities:** [E-F8-44](../../../02-functional/f08-accounting/data/e-f08-44-bank-account.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** IBAN, IBAN is, in the company

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `bic` | `text` | yes | 1 to 200 characters; 8 or 11 characters |
| `kind` | `text` | no | one of `current`, `savings`, `cash`, `client-money`; default `current`; one of the four |
| `journal_id` | `uuid` | no | - |
| `source` | `text` | no | one of `aggregator`, `statement-files`; default `aggregator`; one of the two (CAMT.053, OFX for files) |
| `consent_ends_on` | `date` | yes | 90 or 180 days after the consent |
| `opening_balance` | `numeric(19,4)` | yes | default `0`; at the connection |
| `state` | `text` | no | one of `pending`, `connected`, `consent-expired`, `closed`; default `pending` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `name` | `text` | no | 1 to 200 characters; proposed |
| `iban_key` | `text` | no | 1 to 256 characters; the entry of the vault that holds the IBAN; proposed |
| `iban_last_digits` | `text` | no | 1 to 4 characters; proposed |
| `bank_name` | `text` | no | 1 to 200 characters; proposed |
| `account_id` | `uuid` | no | proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; proposed |
| `closed_on` | `date` | yes | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.journal`](#accountingjournal) (`id`) | `journal_id` | - |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| index | `journal_id`, `id` | The bank account rows of one journal, the newest first, and the deletion of that record |
| index | `account_id`, `id` | The bank account rows of one account, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The bank account list in the order of the name, accents and case as people expect |
| index | `bank_name`, `id` | The bank account rows filtered by bank name, the newest first |
| index | `kind`, `id` | The bank account rows filtered by kind, the newest first |
| index | `state`, `id` | The bank account rows filtered by state, the newest first |

### `accounting.bank_line`

A line of a bank statement.

- **Entities:** [E-F8-04](../../../02-functional/f08-accounting/data/e-f08-04-bank-line.md)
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
| `account_id` | `uuid` | no | - |
| `dated_on` | `date` | no | may hold personal data |
| `amount` | `numeric(19,4)` | no | may hold personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `label` | `text` | no | 1 to 200 characters; may hold personal data; proposed |
| `source` | `text` | no | one of `aggregator`, `file` |
| `state` | `text` | no | one of `to-reconcile`, `reconciled`, `in-suspense`; default `to-reconcile`; BR-F8-03 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.bank_account`](#accountingbank_account) (`id`) | `account_id` | - |
| index | `account_id`, `dated_on`, `id` | The bank line rows of one account, by date, and the deletion of that record |
| index | `dated_on`, `id` | The bank line list by date, page by page |

### `accounting.budget_plan`

A budget plan or forecast scenario.

- **Entities:** [E-F8-16](../../../02-functional/f08-accounting/data/e-f08-16-budget-plan.md)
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
| `scenario` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `accounting.budget_plan_driver`

One driver of a budget plan, with a value for each month.

- **Entities:** [E-F8-16](../../../02-functional/f08-accounting/data/e-f08-16-budget-plan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `budget_plan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | no | 1 to 200 characters |
| `month` | `date` | no | - |
| `value` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.budget_plan`](#accountingbudget_plan) (`id`), deleted with it | `budget_plan_id` | - |
| unique | `budget_plan_id`, `position` | The budget plan driver rows of one budget plan, in order |
| index | `name collate "und-x-icu"`, `id` | The budget plan driver list in the order of the name, accents and case as people expect |

### `accounting.cash_forecast`

One day's cash forecast: the opening balance, the expected receipts and payments by day and the lowest point (D527).

- **Entities:** [E-F8-37](../../../02-functional/f08-accounting/data/e-f08-37-cash-forecast.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add
- **Filtered without an index:** lowest point amount (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `as_of_on` | `date` | no | default `current_date`; today or earlier |
| `horizon_weeks` | `integer` | no | 1 to 52; default `13` |
| `opening_balance` | `numeric(19,4)` | no | sum of the bank accounts |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `lowest_point_amount` | `numeric(19,4)` | no | - |
| `floor_amount` | `numeric(19,4)` | yes | 0 or more |
| `state` | `text` | no | one of `current`, `superseded`, `archived`; default `current` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `state`, `as_of_on`, `id` | The cash forecast rows filtered by state, by date |
| index | `as_of_on`, `id` | The cash forecast list by date, page by page |

### `accounting.cash_forecast_daily_balance`

The daily balances of one cash forecast, in order.

- **Entities:** [E-F8-37](../../../02-functional/f08-accounting/data/e-f08-37-cash-forecast.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cash_forecast_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `dated_on` | `date` | yes | - |
| `amount` | `numeric(19,4)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.cash_forecast`](#accountingcash_forecast) (`id`), deleted with it | `cash_forecast_id` | - |
| unique | `cash_forecast_id`, `position` | The cash forecast daily balance rows of one cash forecast, in order |

### `accounting.cash_forecast_source`

One source of the forecast and how fresh it is.

- **Entities:** [E-F8-37](../../../02-functional/f08-accounting/data/e-f08-37-cash-forecast.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `cash_forecast_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `read_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.cash_forecast`](#accountingcash_forecast) (`id`), deleted with it | `cash_forecast_id` | - |
| unique | `cash_forecast_id`, `position` | The cash forecast source rows of one cash forecast, in order |

### `accounting.client_money_ledger`

A client's balance on a segregated account, with every movement.

- **Entities:** [E-F8-17](../../../02-functional/f08-accounting/data/e-f08-17-client-money-ledger.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** matter, register

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `client_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer); personal data |
| `matter_or_mandate_type` | `text` | yes | 1 to 64 characters |
| `matter_or_mandate_id` | `uuid` | yes | check `(matter_or_mandate_type is null) = (matter_or_mandate_id is null)` |
| `account_id` | `uuid` | no | - |
| `balance` | `numeric(19,4)` | no | 0 or more; default `0` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.bank_account`](#accountingbank_account) (`id`) | `account_id` | - |
| index | `account_id`, `id` | The client money ledger rows of one account, the newest first, and the deletion of that record |
| index | `client_id`, `id` | The client money ledger rows of one client, the newest first |

### `accounting.closing_checklist`

The closing checklist the flow charts name with the words "Closing checklist" (FL-F8-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-31](../../../02-functional/f08-accounting/data/e-f08-31-closing-checklist.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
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
| `period_id` | `uuid` | no | - |
| `kind` | `text` | no | one of `month-end`, `quarter-end`, `year-end`; one of the three |
| `run_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.fiscal_period`](#accountingfiscal_period) (`id`) | `period_id` | - |
| index | `period_id`, `id` | The closing checklist rows of one period, the newest first, and the deletion of that record |
| index | `kind`, `id` | The closing checklist rows filtered by kind, the newest first |
| index | `state`, `id` | The closing checklist rows filtered by state, the newest first |

### `accounting.closing_checklist_blocking_item`

One open item that blocks the checklist.

- **Entities:** [E-F8-31](../../../02-functional/f08-accounting/data/e-f08-31-closing-checklist.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(bank_line_id, doubtful_debt_provision_id, accountant_request_id) = 1`, an open item is one of the three

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `closing_checklist_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `bank_line_id` | `uuid` | yes | - |
| `doubtful_debt_provision_id` | `uuid` | yes | - |
| `accountant_request_id` | `uuid` | yes | - |
| `label` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.closing_checklist`](#accountingclosing_checklist) (`id`), deleted with it | `closing_checklist_id` | - |
| foreign key to [`accounting.bank_line`](#accountingbank_line) (`id`) | `bank_line_id` | - |
| foreign key to [`accounting.doubtful_debt_provision`](#accountingdoubtful_debt_provision) (`id`) | `doubtful_debt_provision_id` | - |
| foreign key to [`accounting.accountant_request`](#accountingaccountant_request) (`id`) | `accountant_request_id` | - |
| unique | `closing_checklist_id`, `position` | The closing checklist blocking item rows of one closing checklist, in order |
| index, where `bank_line_id is not null` | `bank_line_id`, `id` | The closing checklist blocking item rows of one bank line, the newest first, and the deletion of that record |
| index, where `doubtful_debt_provision_id is not null` | `doubtful_debt_provision_id`, `id` | The closing checklist blocking item rows of one doubtful debt provision, the newest first, and the deletion of that record |
| index, where `accountant_request_id is not null` | `accountant_request_id`, `id` | The closing checklist blocking item rows of one accountant request, the newest first, and the deletion of that record |

### `accounting.closing_checklist_task`

One task of the closing.

- **Entities:** [E-F8-31](../../../02-functional/f08-accounting/data/e-f08-31-closing-checklist.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `closing_checklist_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `done` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.closing_checklist`](#accountingclosing_checklist) (`id`), deleted with it | `closing_checklist_id` | - |
| unique | `closing_checklist_id`, `position` | The closing checklist task rows of one closing checklist, in order |

### `accounting.company_card`

A virtual or physical card.

- **Entities:** [E-F8-15](../../../02-functional/f08-accounting/data/e-f08-15-company-card.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(user_account_id, agent_id) = 1`, holder: one of 2 kinds of records

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `user_account_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `agent_id` | `uuid` | yes | the id of [`ai.agent`](ai.md#aiagent); personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `limit_amount` | `numeric(19,4)` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `accounting.company_card_category`

One category of spend the card may be used for.

- **Entities:** [E-F8-15](../../../02-functional/f08-accounting/data/e-f08-15-company-card.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `company_card_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `category` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.company_card`](#accountingcompany_card) (`id`), deleted with it | `company_card_id` | - |
| unique | `company_card_id`, `position` | The company card category rows of one company card, in order |

### `accounting.consolidation_group`

The group of companies the parent company consolidates, kept in the parent's database. Each company has its own database (D19), so a subsidiary is a member only by its company id: it shares the balances of its accounts, never its entries, once it has accepted (BR-F8-33, UC-F8-41). The group accounts are built from what the members sent (E-F8-46 Received balance, UC-F8-13).

- **Entities:** [E-F8-11](../../../02-functional/f08-accounting/data/e-f08-11-consolidation-group.md)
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
| `name` | `text` | no | 1 to 200 characters; unique in the parent company |
| `parent_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `group_currency` | `char(3)` | no | check `group_currency ~ '^[A-Z]{3}$'`; default `EUR`; ISO 4217 |
| `state` | `text` | no | one of `draft`, `active`, `closed`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `parent_company_id`, `name` | One consolidation group by its name in one parent company, and no second one with it |
| unique | `(true)` | One consolidation group for the whole company |

### `accounting.consolidation_group_mapping`

One account of a member, with its account of the group.

- **Entities:** [E-F8-11](../../../02-functional/f08-accounting/data/e-f08-11-consolidation-group.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `consolidation_group_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_number` | `text` | no | 1 to 64 characters |
| `group_account` | `text` | no | 1 to 64 characters |
| `intercompany` | `boolean` | no | default `false`; the balance then names its counterparty |
| `member_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.consolidation_group`](#accountingconsolidation_group) (`id`), deleted with it | `consolidation_group_id` | - |
| foreign key to [`accounting.consolidation_group_member`](#accountingconsolidation_group_member) (`id`) | `member_id` | - |
| unique | `consolidation_group_id`, `position` | The consolidation group mapping rows of one consolidation group, in order |
| index | `member_id`, `id` | The consolidation group mapping rows of one member, the newest first, and the deletion of that record |

### `accounting.consolidation_group_member`

One company of the group. Its consent is in its own database.

- **Entities:** [E-F8-11](../../../02-functional/f08-accounting/data/e-f08-11-consolidation-group.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `consolidation_group_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `member_company_id` | `text` | no | 1 to 128 characters |
| `ownership_percent` | `numeric(19,6)` | no | 0 to 100; default `100` |
| `method` | `text` | no | one of `full`, `proportional`, `equity`; default `full` |
| `local_currency` | `char(3)` | no | check `local_currency ~ '^[A-Z]{3}$'`; default `EUR` |
| `sharing` | `text` | no | one of `invited`, `sharing`, `declined`, `stopped`; default `invited`; follows the consent of the member |
| `last_month_received` | `date` | yes | check `extract(day from last_month_received) = 1` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.consolidation_group`](#accountingconsolidation_group) (`id`), deleted with it | `consolidation_group_id` | - |
| unique | `consolidation_group_id`, `position` | The consolidation group member rows of one consolidation group, in order |

### `accounting.corporate_tax_computation`

A year's corporate tax, adjustments, instalments and local business taxes.

- **Entities:** [E-F8-21](../../../02-functional/f08-accounting/data/e-f08-21-corporate-tax-computation.md)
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
| `year` | `smallint` | no | 1,900 to 2,200 |
| `tax_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `accounting_result` | `numeric(19,4)` | no | before the adjustments |
| `cfe_amount` | `numeric(19,4)` | yes | - |
| `cfe_due_on` | `date` | yes | - |
| `cvae_amount` | `numeric(19,4)` | yes | - |
| `cvae_due_on` | `date` | yes | - |
| `state` | `text` | no | one of `draft`, `filed`, `paid`; default `draft` |
| `tax_return_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.tax_return`](#accountingtax_return) (`id`) | `tax_return_id` | - |
| index, where `tax_return_id is not null` | `tax_return_id`, `id` | The corporate tax computation rows of one tax return, the newest first, and the deletion of that record |
| index | `year`, `id` | The corporate tax computation rows filtered by year, the newest first |

### `accounting.corporate_tax_computation_adjustment`

One adjustment from the accounting result to the taxable result.

- **Entities:** [E-F8-21](../../../02-functional/f08-accounting/data/e-f08-21-corporate-tax-computation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `corporate_tax_computation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.corporate_tax_computation`](#accountingcorporate_tax_computation) (`id`), deleted with it | `corporate_tax_computation_id` | - |
| unique | `corporate_tax_computation_id`, `position` | The corporate tax computation adjustment rows of one corporate tax computation, in order |

### `accounting.corporate_tax_computation_instalment`

One instalment of the tax.

- **Entities:** [E-F8-21](../../../02-functional/f08-accounting/data/e-f08-21-corporate-tax-computation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `corporate_tax_computation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `due_on` | `date` | no | - |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.corporate_tax_computation`](#accountingcorporate_tax_computation) (`id`), deleted with it | `corporate_tax_computation_id` | - |
| unique | `corporate_tax_computation_id`, `position` | The corporate tax computation instalment rows of one corporate tax computation, in order |

### `accounting.dedicated_fund`

An association's resources kept for a purpose.

- **Entities:** [E-F8-19](../../../02-functional/f08-accounting/data/e-f08-19-dedicated-fund.md)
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
| `purpose` | `text` | no | 1 to 10,000 characters |
| `balance` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `source` | `text` | no | one of `donations`, `grants` |
| `origin` | `text` | no | one of `donation`, `grant` |
| `grant_award_id` | `uuid` | yes | - |
| `received_amount` | `numeric(19,4)` | no | - |
| `used_amount` | `numeric(19,4)` | no | - |
| `left_amount` | `numeric(19,4)` | no | - |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.grant_award`](#accountinggrant_award) (`id`) | `grant_award_id` | - |
| index, where `grant_award_id is not null` | `grant_award_id`, `id` | The dedicated fund rows of one grant award, the newest first, and the deletion of that record |
| index | `purpose`, `id` | The dedicated fund rows filtered by purpose, the newest first |

### `accounting.doubtful_debt_provision`

A provision on an invoice at risk.

- **Entities:** [E-F8-23](../../../02-functional/f08-accounting/data/e-f08-23-doubtful-debt-provision.md)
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
| `invoice_id` | `uuid` | no | the id of [`sales.invoice`](sales.md#salesinvoice) |
| `reason` | `text` | no | one of `age`, `dispute`, `procedure` |
| `rate_percent` | `numeric(19,6)` | no | check `rate_percent > 0 and rate_percent <= 100` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | more than 0 |
| `reason_detail` | `text` | yes | 1 to 1,000 characters |
| `state` | `text` | no | one of `set`, `reversed`, `written-off`; default `set` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `state`, `id` | The doubtful debt provision rows filtered by state, the newest first |

### `accounting.emission_factor`

A factor turning spend or quantity into emissions, or a supplier's own figure.

- **Entities:** [E-F7-20](../../../02-functional/f07-purchasing-and-stock/data/e-f07-20-emission-factor.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(category, item_id) = 1`, one of them, and only one

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `source` | `text` | no | 1 to 200 characters |
| `method` | `text` | no | one of `factor`, `supplier-data`; default `factor` |
| `kg_co2e` | `numeric(19,6)` | no | 0 or more |
| `per` | `text` | no | one of `eur`, `unit` |
| `category` | `text` | yes | 1 to 255 characters; for the spending of one category |
| `state` | `text` | no | one of `recorded`; default `recorded` |
| `item_id` | `uuid` | yes | the id of [`stock.item`](stock.md#stockitem) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `category`, `id` | The emission factor rows filtered by category, the newest first |

### `accounting.entry_annotation`

The entry annotation the flow charts name with the words "Annotations", "annotations" (FL-F8-01, FL-F8-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-29](../../../02-functional/f08-accounting/data/e-f08-29-entry-annotation.md)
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
| `entry_id` | `uuid` | no | - |
| `text` | `text` | no | 1 to 10,000 characters; stripped, not empty |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(text, ''))` and stored; computed from text and stored. Read through the function find_entry_annotation, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `entry_id` | - |
| index | `entry_id`, `id` | The entry annotation rows of one entry, the newest first, and the deletion of that record |
| index | `text`, `id` | The entry annotation rows filtered by text, the newest first |
| index | `author_id`, `id` | The entry annotation rows of one author, the newest first |
| index | `state`, `id` | The entry annotation rows filtered by state, the newest first |
| index, gin | `search` | Search of the entry annotation rows by the words of text |

### `accounting.entry_template`

A template of an entry that repeats: its lines, its schedule, its mode and its end (D527).

- **Entities:** [E-F8-39](../../../02-functional/f08-accounting/data/e-f08-39-entry-template.md)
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
| `name` | `text` | no | 1 to 200 characters; unique per company |
| `journal_id` | `uuid` | no | - |
| `frequency` | `text` | no | one of `monthly`, `quarterly`, `yearly`; default `monthly`; one of the three |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | yes | after the start date, or a number of occurrences |
| `mode` | `text` | no | one of `draft`, `post`; default `draft`; one of the two |
| `next_due_on` | `date` | yes | computed |
| `entries_created` | `integer` | yes | 0 or more; default `0` |
| `state` | `text` | no | one of `draft`, `active`, `paused`, `ended`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.journal`](#accountingjournal) (`id`) | `journal_id` | - |
| unique | `name` | One entry template by its name, and no second one with it |
| index | `journal_id`, `next_due_on`, `id` | The entry template rows of one journal, by date, and the deletion of that record |
| index | `state`, `next_due_on`, `id` | The entry template rows filtered by state, by date |
| index | `next_due_on`, `id` | The entry template list by date, page by page |

### `accounting.entry_template_line`

The lines of one entry template, in order.

- **Entities:** [E-F8-39](../../../02-functional/f08-accounting/data/e-f08-39-entry-template.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `entry_template_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | yes | - |
| `debit_amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `credit_amount` | `numeric(19,4)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.entry_template`](#accountingentry_template) (`id`), deleted with it | `entry_template_id` | - |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `entry_template_id`, `position` | The entry template line rows of one entry template, in order |
| index, where `account_id is not null` | `account_id`, `id` | The entry template line rows of one account, the newest first, and the deletion of that record |

### `accounting.expense_claim`

An employee expense.

- **Entities:** [E-F8-09](../../../02-functional/f08-accounting/data/e-f08-09-expense-claim.md)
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
| `employee_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `category` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount_incl_tax` | `numeric(19,4)` | no | - |
| `state` | `text` | no | one of `draft`, `submitted`, `approved`, `refused`, `reimbursed`; default `draft` |
| `trip_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; receipt photo of the expense, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.trip`](#accountingtrip) (`id`) | `trip_id` | - |
| index, where `trip_id is not null` | `trip_id`, `id` | The expense claim rows of one trip, the newest first, and the deletion of that record |

### `accounting.fec_file`

The FEC file the flow charts name with the words "FEC" (FL-F1-14, FL-F21-05, FL-F8-01, FL-F8-05). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-27](../../../02-functional/f08-accounting/data/e-f08-27-fec-file.md)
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
| `fiscal_year_id` | `uuid` | no | - |
| `origin` | `text` | no | one of `produced`, `imported`; one of the two |
| `lines` | `integer` | yes | 0 or more; Filled once after the document is frozen, then never changed |
| `check` | `text` | no | one of `passed`, `refused`; the built-in FEC checker (CR-FR-005) |
| `refused_line` | `text` | yes | 1 to 200 characters; the first line in error |
| `state` | `text` | no | one of `active`; default `active` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; FEC file in the official format, produced or imported, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.fiscal_period`](#accountingfiscal_period) (`id`) | `fiscal_year_id` | - |
| index | `fiscal_year_id`, `id` | The fec file rows of one fiscal year, the newest first, and the deletion of that record |
| index | `origin`, `id` | The fec file rows filtered by origin, the newest first |
| index | `check`, `id` | The fec file rows filtered by check, the newest first |
| index | `state`, `id` | The fec file rows filtered by state, the newest first |

### `accounting.fec_file_difference`

One account whose total differs from the balance.

- **Entities:** [E-F8-27](../../../02-functional/f08-accounting/data/e-f08-27-fec-file.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `fec_file_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.fec_file`](#accountingfec_file) (`id`), deleted with it | `fec_file_id` | - |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `fec_file_id`, `position` | The fec file difference rows of one fec file, in order |
| index | `account_id`, `id` | The fec file difference rows of one account, the newest first, and the deletion of that record |

### `accounting.filing_partner`

The EDI partner that files returns.

- **Entities:** [E-F8-12](../../../02-functional/f08-accounting/data/e-f08-12-filing-partner.md)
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
| `credential_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. D240 |
| `procedures` | `text[]` | no | any of `edi-tva`, `edi-tdfc` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | The filing partner of one name: never two |

### `accounting.fiscal_period`

A fiscal year or period and its locks.

- **Entities:** [E-F8-10](../../../02-functional/f08-accounting/data/e-f08-10-fiscal-period.md)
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
| `year_starts_on` | `date` | no | - |
| `year_ends_on` | `date` | no | check `year_ends_on >= year_starts_on` |
| `locked_for_others_on` | `date` | yes | no entry up to this date, but for the accountant |
| `locked_for_all_on` | `date` | yes | - |
| `tax_locked_on` | `date` | yes | - |
| `hard_locked_on` | `date` | yes | never moved back |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `year_starts_on`, `id` | The fiscal period list by date, page by page |

### `accounting.fixed_asset`

An asset and its depreciation.

- **Entities:** [E-F8-07](../../../02-functional/f08-accounting/data/e-f08-07-fixed-asset.md)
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
| `value` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `method` | `text` | no | one of `straight-line`, `declining`, `declining-then-straight`; default `straight-line` |
| `duration_months` | `integer` | no | - |
| `state` | `text` | no | one of `running`, `disposed`, `sold`; default `running`; disposed and sold are final |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `accounting.grant_award`

A grant or subsidy with its funder, conditions and recognition.

- **Entities:** [E-F8-18](../../../02-functional/f08-accounting/data/e-f08-18-grant.md)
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
| `funder_id` | `uuid` | no | the id of [`sales.customer`](sales.md#salescustomer) |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `purpose` | `text` | no | one of `operations`, `asset` |
| `recognised_amount` | `numeric(19,4)` | yes | - |
| `deferred_amount` | `numeric(19,4)` | yes | - |
| `report_due_on` | `date` | yes | - |
| `conditions` | `text` | yes | 1 to 4,000 characters |
| `starts_on` | `date` | yes | - |
| `ends_on` | `date` | yes | - |
| `state` | `text` | no | one of `granted`, `received`, `closed`; default `granted` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; grant agreement, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `funder_id`, `id` | The grant award rows of one funder, the newest first |
| index | `state`, `id` | The grant award rows filtered by state, the newest first |

### `accounting.journal`

A journal of entries.

- **Entities:** [E-F8-02](../../../02-functional/f08-accounting/data/e-f08-02-journal.md)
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
| `code` | `text` | no | 1 to 5 characters |
| `type` | `text` | no | one of `sales`, `purchases`, `bank`, `cash`, `miscellaneous` |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `code` | The journal of one code: never two |

### `accounting.journal_entry`

A balanced accounting entry.

- **Entities:** [E-F8-03](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Chained:** one per journal and year

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `text` | yes | 1 to 200 characters; BR-F8-06. Empty until issued: the number is taken in the transaction that issues the document |
| `dated_on` | `date` | no | not in a locked period (BR-F8-02) |
| `state` | `text` | no | one of `draft`, `posted`, `reversed`; default `draft`; BR-F8-01 |
| `journal_id` | `uuid` | no | proposed |
| `label` | `text` | no | 1 to 500 characters; proposed |
| `analytic_plan_id` | `uuid` | yes | - |
| `chain` | `text` | yes | 1 to 64 characters; the legal sequence: one per journal and year |
| `chain_number` | `bigint` | yes | 1 or more; the place in the chain, without a gap |
| `previous_hash` | `bytea` | yes | check `octet_length(previous_hash) = 32`; the hash of the row before; empty for the first |
| `hash` | `bytea` | yes | check `octet_length(hash) = 32`; SHA-256 of the row and of previous_hash |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.journal`](#accountingjournal) (`id`) | `journal_id` | - |
| foreign key to [`accounting.analytic_plan`](#accountinganalytic_plan) (`id`) | `analytic_plan_id` | - |
| unique | `number` | One journal entry by its number, and no second one with it |
| unique | `chain`, `chain_number` | The last row of a legal sequence, and no two rows at one place of the chain |
| index | `journal_id`, `dated_on`, `id` | The journal entry rows of one journal, by date, and the deletion of that record |
| index, where `analytic_plan_id is not null` | `analytic_plan_id`, `dated_on`, `id` | The journal entry rows of one analytic plan, by date, and the deletion of that record |
| index | `dated_on`, `id` | The journal entry list by date, page by page |

### `accounting.journal_entry_line`

One line of the ledger: an account debited or credited.

- **Entities:** [E-F8-03](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `journal_entry_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | no | proposed |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); proposed |
| `supplier_id` | `uuid` | yes | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier); proposed |
| `tax_rate_id` | `uuid` | yes | proposed |
| `entry_dated_on` | `date` | no | the date of its entry, so that a ledger reads one index; proposed |
| `label` | `text` | no | 1 to 500 characters; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `debit` | `numeric(19,4)` | no | 0 or more; default `0`; proposed |
| `credit` | `numeric(19,4)` | no | check `credit >= 0 and (debit = 0 or credit = 0)`; default `0`; proposed |
| `reconciliation_code` | `text` | yes | 1 to 32 characters; the lines that settle each other share it. Still moves after the document is frozen; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`), deleted with it | `journal_entry_id` | - |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| foreign key to [`accounting.tax_rate`](#accountingtax_rate) (`id`) | `tax_rate_id` | - |
| unique | `journal_entry_id`, `position` | The journal entry line rows of one journal entry, in order |
| index | `account_id`, `id` | The journal entry line rows of one account, the newest first, and the deletion of that record |
| index, where `tax_rate_id is not null` | `tax_rate_id`, `id` | The journal entry line rows of one tax rate, the newest first, and the deletion of that record |

### `accounting.journal_entry_line_analytic`

The part of a ledger line charged to one analytic axis.

- **Entities:** [E-F8-03](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `journal_entry_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `analytic_axis_id` | `uuid` | no | proposed |
| `share_percent` | `numeric(19,6)` | no | check `share_percent > 0 and share_percent <= 100`; default `100`; proposed |
| `journal_entry_line_id` | `uuid` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`), deleted with it | `journal_entry_id` | - |
| foreign key to [`accounting.analytic_axis`](#accountinganalytic_axis) (`id`) | `analytic_axis_id` | - |
| foreign key to [`accounting.journal_entry_line`](#accountingjournal_entry_line) (`id`) | `journal_entry_line_id` | - |
| unique | `journal_entry_id`, `position` | The journal entry line analytic rows of one journal entry, in order |
| index | `analytic_axis_id`, `id` | The journal entry line analytic rows of one analytic axis, the newest first, and the deletion of that record |
| index | `journal_entry_line_id`, `id` | The journal entry line analytic rows of one journal entry line, the newest first, and the deletion of that record |

### `accounting.lease`

A lease of premises, a vehicle or equipment, with its payments and the way each book accounts for it (D527).

- **Entities:** [E-F8-41](../../../02-functional/f08-accounting/data/e-f08-41-lease.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** end date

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
| `lessor_id` | `uuid` | no | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `leased_asset` | `text` | no | 1 to 200 characters |
| `indexation` | `text` | yes | one of `none`, `yearly`, `by-index`; default `none`; one of the three |
| `options` | `text[]` | no | any of `renewal`, `purchase`, `termination`; default `{}` |
| `discount_rate` | `numeric(19,6)` | yes | 0 or more; required for an IFRS book |
| `deposit_amount` | `numeric(19,4)` | yes | 0 or more; default `0` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `draft`, `active`, `modified`, `ended`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `starts_on` | `date` | no | - |
| `term_months` | `integer` | no | 1 or more |
| `accounting_book_id` | `uuid` | yes | - |
| `fixed_asset_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.accounting_book`](#accountingaccounting_book) (`id`) | `accounting_book_id` | - |
| foreign key to [`accounting.fixed_asset`](#accountingfixed_asset) (`id`) | `fixed_asset_id` | - |
| unique | `name` | One lease by its name, and no second one with it |
| index, where `accounting_book_id is not null` | `accounting_book_id`, `starts_on`, `id` | The lease rows of one accounting book, by date, and the deletion of that record |
| index, where `fixed_asset_id is not null` | `fixed_asset_id`, `starts_on`, `id` | The lease rows of one fixed asset, by date, and the deletion of that record |
| index | `lessor_id`, `starts_on`, `id` | The lease rows of one lessor, by date |
| index | `state`, `starts_on`, `id` | The lease rows filtered by state, by date |
| index | `starts_on`, `id` | The lease list by date, page by page |

### `accounting.lease_payment`

The payments of one lease, in order.

- **Entities:** [E-F8-41](../../../02-functional/f08-accounting/data/e-f08-41-lease.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `lease_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `dated_on` | `date` | yes | - |
| `amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.lease`](#accountinglease) (`id`), deleted with it | `lease_id` | - |
| unique | `lease_id`, `position` | The lease payment rows of one lease, in order |

### `accounting.legal_sequence`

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

### `accounting.loan`

A loan or borrowing of the company: its terms, its repayment schedule and its balance (D527).

- **Entities:** [E-F8-34](../../../02-functional/f08-accounting/data/e-f08-34-loan.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** due date, balance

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
| `lender` | `text` | no | 1 to 200 characters |
| `amount` | `numeric(19,4)` | no | more than 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `term_months` | `integer` | no | 1 to 600 |
| `repayment_type` | `text` | no | one of `constant-instalment`, `constant-principal`, `at-maturity`; default `constant-instalment`; one of the three |
| `starts_on` | `date` | no | first due after start |
| `first_due_on` | `date` | no | first due after start |
| `state` | `text` | no | one of `draft`, `active`, `cancelled`, `repaid`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `rate_percent` | `numeric(19,6)` | no | 0 or more |
| `rate_kind` | `text` | no | one of `fixed`, `variable` |
| `account_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; loan contract PDF, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `name` | One loan by its name, and no second one with it |
| index, where `account_id is not null` | `account_id`, `id` | The loan rows of one account, the newest first, and the deletion of that record |
| index | `lender`, `id` | The loan rows filtered by lender, the newest first |
| index | `state`, `id` | The loan rows filtered by state, the newest first |

### `accounting.loan_repayment`

One repayment of the schedule.

- **Entities:** [E-F8-34](../../../02-functional/f08-accounting/data/e-f08-34-loan.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `loan_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `due_on` | `date` | no | - |
| `principal_amount` | `numeric(19,4)` | no | - |
| `interest_amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.loan`](#accountingloan) (`id`), deleted with it | `loan_id` | - |
| unique | `loan_id`, `position` | The loan repayment rows of one loan, in order |

### `accounting.payment_order`

One payment to a supplier prepared in SimpleERP: the bill, the amount, the IBAN, the approvals and the bank's answer (D527).

- **Entities:** [E-F8-38](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `awaiting-approval`, `rejected`
- **Filtered without an index:** amount (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `supplier_id` | `uuid` | no | the id of [`purchasing.supplier`](purchasing.md#purchasingsupplier) |
| `amount` | `numeric(19,4)` | no | more than 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `iban` | `text` | no | 1 to 200 characters; a checked IBAN of the supplier |
| `bank_account_id` | `uuid` | no | - |
| `execution_on` | `date` | no | a working day, not in the past |
| `bank_reference` | `text` | yes | 1 to 200 characters; set by the bank. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `draft`, `awaiting-approval`, `approved`, `sent`, `executed`, `rejected`, `cancelled`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `payment_run_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.bank_account`](#accountingbank_account) (`id`) | `bank_account_id` | - |
| foreign key to [`accounting.payment_run`](#accountingpayment_run) (`id`) | `payment_run_id` | - |
| index | `bank_account_id`, `execution_on`, `id` | The payment order rows of one bank account, by date, and the deletion of that record |
| index, where `payment_run_id is not null` | `payment_run_id`, `execution_on`, `id` | The payment order rows of one payment run, by date, and the deletion of that record |
| index | `supplier_id`, `execution_on`, `id` | The payment order rows of one supplier, by date |
| index | `state`, `execution_on`, `id` | The payment order rows filtered by state, by date |
| index | `execution_on`, `id` | The payment order list by date, page by page |

### `accounting.payment_order_approval`

One approval of the order.

- **Entities:** [E-F8-38](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payment_order_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `approved_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.payment_order`](#accountingpayment_order) (`id`), deleted with it | `payment_order_id` | - |
| unique | `payment_order_id`, `position` | The payment order approval rows of one payment order, in order |

### `accounting.payment_order_bill`

The bills of one payment order, one row each.

- **Entities:** [E-F8-38](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payment_order_id` | `uuid` | no | - |
| `bill_id` | `uuid` | no | the id of [`purchasing.supplier_invoice`](purchasing.md#purchasingsupplier_invoice) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `payment_order_id`, `bill_id` | The bill rows of one payment order, each once |
| foreign key to [`accounting.payment_order`](#accountingpayment_order) (`id`), deleted with it | `payment_order_id` | - |
| index | `bill_id`, `payment_order_id` | The payment order rows of one bill: the same link, read from the other side |

### `accounting.payment_run`

The payment run the flow charts name with the words "Payment batch", "Payment run", "SEPA file" (FL-F8-02, FL-F8-09). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-28](../../../02-functional/f08-accounting/data/e-f08-28-payment-run.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `active`, `waiting-for-a-check`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** title, supplier of its bills, payment means

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `run_on` | `date` | no | - |
| `total` | `numeric(19,4)` | no | sum of the bills less the discounts |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `early_payment_discounts_amount` | `numeric(19,4)` | yes | the discounts the bills allow, taken first |
| `payment_means` | `text` | no | one of `sepa-credit-transfer`, `cheque`, `bank-api`; the SEPA format of the country pack (CR-FR-023) |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `bank_reason` | `text` | yes | 1 to 10,000 characters; set by the bank |
| `state` | `text` | no | one of `active`, `waiting-for-a-check`, `approved`, `sent`, `paid`, `refused`; default `active` |
| `corporate_tax_computation_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; SEPA credit transfer file sent to the bank, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.corporate_tax_computation`](#accountingcorporate_tax_computation) (`id`) | `corporate_tax_computation_id` | - |
| index, where `corporate_tax_computation_id is not null` | `corporate_tax_computation_id`, `run_on`, `id` | The payment run rows of one corporate tax computation, by date, and the deletion of that record |
| index | `state`, `run_on`, `id` | The payment run rows filtered by state, by date |
| index | `run_on`, `id` | The payment run list by date, page by page |

### `accounting.payment_run_bill`

The bills of one payment run, one row each.

- **Entities:** [E-F8-28](../../../02-functional/f08-accounting/data/e-f08-28-payment-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payment_run_id` | `uuid` | no | - |
| `bill_id` | `uuid` | no | the id of [`purchasing.supplier_invoice`](purchasing.md#purchasingsupplier_invoice) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `payment_run_id`, `bill_id` | The bill rows of one payment run, each once |
| foreign key to [`accounting.payment_run`](#accountingpayment_run) (`id`), deleted with it | `payment_run_id` | - |
| index | `bill_id`, `payment_run_id` | The payment run rows of one bill: the same link, read from the other side |

### `accounting.payment_run_payment_order`

The payment orders of one payment run, one row each.

- **Entities:** [E-F8-28](../../../02-functional/f08-accounting/data/e-f08-28-payment-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payment_run_id` | `uuid` | no | - |
| `payment_order_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `payment_run_id`, `payment_order_id` | The payment order rows of one payment run, each once |
| foreign key to [`accounting.payment_run`](#accountingpayment_run) (`id`), deleted with it | `payment_run_id` | - |
| foreign key to [`accounting.payment_order`](#accountingpayment_order) (`id`) | `payment_order_id` | - |
| index | `payment_order_id`, `payment_run_id` | The payment run rows of one payment order: the same link, read from the other side |

### `accounting.payment_run_tax_instalment`

One tax payment of the run.

- **Entities:** [E-F8-28](../../../02-functional/f08-accounting/data/e-f08-28-payment-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payment_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `due_on` | `date` | no | - |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.payment_run`](#accountingpayment_run) (`id`), deleted with it | `payment_run_id` | - |
| unique | `payment_run_id`, `position` | The payment run tax instalment rows of one payment run, in order |

### `accounting.peppol_participant`

The company's own registration on Peppol and the directory entries of its counterparties (D527).

- **Entities:** [E-F8-42](../../../02-functional/f08-accounting/data/e-f08-42-peppol-participant.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** identifier

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `scheme_and_identifier` | `text` | no | 1 to 200 characters; valid for the Peppol scheme |
| `access_point` | `text` | no | 1 to 200 characters; a connected access point |
| `capabilities` | `text[]` | no | any of `invoice`, `credit-note`; default `{}`; invoice, credit note |
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; ISO 3166 |
| `directory_checked_on` | `date` | yes | not in the future |
| `own_registration` | `boolean` | no | default `false` |
| `state` | `text` | no | one of `pending`, `active`, `refused`, `suspended`, `deregistered`; default `pending` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `customer_id` | `uuid` | yes | the id of [`sales.customer`](sales.md#salescustomer); empty for the company itself |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `country`, `id` | The peppol participant rows filtered by country, the newest first |
| index | `state`, `id` | The peppol participant rows filtered by state, the newest first |

### `accounting.received_balance`

The balance of one account of one subsidiary for one closed month, received by the parent company through its API and kept in the parent's database. It is what the group accounts are built from: each subsidiary has its own database (D19), so the parent never reads its entries (BR-F8-33). Once a consolidation has used it, it stays in the group accounts even if the subsidiary stops sharing.

- **Entities:** [E-F8-46](../../../02-functional/f08-accounting/data/e-f08-46-received-balance.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** member, account

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `group_id` | `uuid` | no | - |
| `period_month` | `date` | no | check `extract(day from period_month) = 1`; a closed month of the member |
| `account_number` | `text` | no | 1 to 200 characters; a number of the member's chart |
| `account_label` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, the member's |
| `period_debit_amount` | `numeric(19,4)` | no | 0 or more |
| `period_credit_amount` | `numeric(19,4)` | no | 0 or more |
| `closing_balance` | `numeric(19,4)` | no | debit positive, credit negative |
| `received_at` | `timestamptz` | no | default `now()`; set by the parent's API |
| `state` | `text` | no | one of `received`, `superseded`, `consolidated`; default `received` |
| `member_company_id` | `text` | no | 1 to 128 characters |
| `sending_id` | `uuid` | no | one for all the accounts sent together |
| `counterparty_company_id` | `text` | yes | 1 to 128 characters; only on an account mapped as intercompany |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.consolidation_group`](#accountingconsolidation_group) (`id`) | `group_id` | - |
| index | `group_id`, `period_month`, `id` | The received balance rows of one group, by date, and the deletion of that record |
| index | `member_company_id`, `period_month`, `id` | The received balance rows of one member company, by date |
| index | `account_number`, `period_month`, `id` | The received balance rows filtered by account number, by date |
| index | `state`, `period_month`, `id` | The received balance rows filtered by state, by date |
| index | `sending_id`, `period_month`, `id` | The received balance rows of one sending, by date |
| index | `period_month`, `id` | The received balance list by date, page by page |

### `accounting.reconciliation_model`

A rule matching or writing bank lines.

- **Entities:** [E-F8-05](../../../02-functional/f08-accounting/data/e-f08-05-reconciliation-model.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `(action = 'write-an-entry') = (account_id is not null)`, an entry needs its account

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
| `action` | `text` | no | one of `match-invoices`, `write-an-entry` |
| `auto_validate` | `boolean` | no | default `false` |
| `account_id` | `uuid` | yes | the account of the entry that the rule writes |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| unique | `name` | The reconciliation model of one name: never two |
| index | `account_id` | The reconciliation model rows of one account, and the deletion of that record |

### `accounting.reconciliation_model_condition`

One condition a bank line must meet.

- **Entities:** [E-F8-05](../../../02-functional/f08-accounting/data/e-f08-05-reconciliation-model.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `reconciliation_model_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `looks_at` | `text` | no | one of `label`, `partner`, `amount` |
| `compares` | `text` | no | one of `contains`, `equals`, `pattern` |
| `value` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.reconciliation_model`](#accountingreconciliation_model) (`id`), deleted with it | `reconciliation_model_id` | - |
| unique | `reconciliation_model_id`, `position` | The reconciliation model condition rows of one reconciliation model, in order |

### `accounting.remittance_slip`

A remittance slip: a group of cheques or LCR given to one bank account, with their states until the bank credits them (D527).

- **Entities:** [E-F8-35](../../../02-functional/f08-accounting/data/e-f08-35-remittance-slip.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** date remitted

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
| `type` | `text` | no | one of `cheque-deposit`, `lcr`; default `cheque-deposit`; one of the two |
| `bank_account_id` | `uuid` | no | - |
| `total` | `numeric(19,4)` | no | sum of the items |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `remitted_on` | `date` | yes | not in the future. Filled once after the document is frozen, then never changed |
| `credited_amount` | `numeric(19,4)` | yes | default `0`; 0 up to the total. Still moves after the document is frozen |
| `bank_line_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `draft`, `remitted`, `credited`, `partly-credited`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `customer_payment_id` | `uuid` | yes | the id of [`sales.customer_payment`](sales.md#salescustomer_payment) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; bank deposit slip or LCR file, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.bank_account`](#accountingbank_account) (`id`) | `bank_account_id` | - |
| foreign key to [`accounting.bank_line`](#accountingbank_line) (`id`) | `bank_line_id` | - |
| unique | `number` | One remittance slip by its number, and no second one with it |
| index | `bank_account_id`, `id` | The remittance slip rows of one bank account, the newest first, and the deletion of that record |
| index, where `bank_line_id is not null` | `bank_line_id`, `id` | The remittance slip rows of one bank line, the newest first, and the deletion of that record |
| index | `type`, `id` | The remittance slip rows filtered by type, the newest first |
| index | `state`, `id` | The remittance slip rows filtered by state, the newest first |

### `accounting.remittance_slip_item`

One cheque or bill of the slip.

- **Entities:** [E-F8-35](../../../02-functional/f08-accounting/data/e-f08-35-remittance-slip.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `remittance_slip_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `number` | `text` | no | 1 to 200 characters |
| `drawer` | `text` | no | 1 to 200 characters |
| `bank` | `text` | no | 1 to 200 characters |
| `amount` | `numeric(19,4)` | no | - |
| `due_on` | `date` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.remittance_slip`](#accountingremittance_slip) (`id`), deleted with it | `remittance_slip_id` | - |
| unique | `remittance_slip_id`, `position` | The remittance slip item rows of one remittance slip, in order |

### `accounting.revaluation_run`

One revaluation run of a period: the items revalued, the rates and the unrealised difference (D527).

- **Entities:** [E-F8-36](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `computed`
- **Filtered without an index:** unrealised difference amount (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `period_id` | `uuid` | no | - |
| `unrealised_difference_amount` | `numeric(19,4)` | no | sum of the lines |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `entry_id` | `uuid` | yes | - |
| `reversal_entry_id` | `uuid` | yes | - |
| `state` | `text` | no | one of `computed`, `posted`, `reversed`; default `computed` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.fiscal_period`](#accountingfiscal_period) (`id`) | `period_id` | - |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `entry_id` | - |
| foreign key to [`accounting.journal_entry`](#accountingjournal_entry) (`id`) | `reversal_entry_id` | - |
| index | `period_id`, `id` | The revaluation run rows of one period, the newest first, and the deletion of that record |
| index, where `entry_id is not null` | `entry_id`, `id` | The revaluation run rows of one entry, the newest first, and the deletion of that record |
| index, where `reversal_entry_id is not null` | `reversal_entry_id`, `id` | The revaluation run rows of one reversal entry, the newest first, and the deletion of that record |
| index | `state`, `id` | The revaluation run rows filtered by state, the newest first |

### `accounting.revaluation_run_currency`

The currencies of one revaluation run, in order.

- **Entities:** [E-F8-36](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `revaluation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `currency` | `char(3)` | yes | check `currency ~ '^[A-Z]{3}$'` |
| `closing_rate` | `numeric(19,6)` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.revaluation_run`](#accountingrevaluation_run) (`id`), deleted with it | `revaluation_run_id` | - |
| unique | `revaluation_run_id`, `position` | The revaluation run currency rows of one revaluation run, in order |

### `accounting.revaluation_run_line`

One open item revalued.

- **Entities:** [E-F8-36](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `revaluation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item` | `text` | no | 1 to 200 characters; the number of the open item |
| `booked_value` | `numeric(19,4)` | no | - |
| `closing_value` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.revaluation_run`](#accountingrevaluation_run) (`id`), deleted with it | `revaluation_run_id` | - |
| unique | `revaluation_run_id`, `position` | The revaluation run line rows of one revaluation run, in order |

### `accounting.revaluation_run_override`

One rate changed by hand, with its reason.

- **Entities:** [E-F8-36](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `revaluation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `item` | `text` | no | 1 to 200 characters |
| `rate` | `numeric(19,6)` | no | more than 0 |
| `reason` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.revaluation_run`](#accountingrevaluation_run) (`id`), deleted with it | `revaluation_run_id` | - |
| unique | `revaluation_run_id`, `position` | The revaluation run override rows of one revaluation run, in order |

### `accounting.revenue_schedule`

How a contract's revenue is recognised.

- **Entities:** [E-F8-14](../../../02-functional/f08-accounting/data/e-f08-14-revenue-schedule.md)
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
| `contract_id` | `uuid` | no | the id of [`sales.subscription_contract`](sales.md#salessubscription_contract) |
| `deferred_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `subscription_id` | `uuid` | no | the id of [`sales.subscription_contract`](sales.md#salessubscription_contract) |
| `subscription_contract_id` | `uuid` | no | the id of [`sales.subscription_contract`](sales.md#salessubscription_contract) |
| `month` | `date` | no | - |
| `recognised_amount` | `numeric(19,4)` | no | - |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `month`, `id` | The revenue schedule list by date, page by page |

### `accounting.revenue_schedule_obligation`

One thing promised by the contract, with its part of the price.

- **Entities:** [E-F8-14](../../../02-functional/f08-accounting/data/e-f08-14-revenue-schedule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `revenue_schedule_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `price` | `numeric(19,4)` | no | - |
| `pattern` | `text` | no | 1 to 200 characters; when it becomes revenue |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.revenue_schedule`](#accountingrevenue_schedule) (`id`), deleted with it | `revenue_schedule_id` | - |
| unique | `revenue_schedule_id`, `position` | The revenue schedule obligation rows of one revenue schedule, in order |

### `accounting.sharing_consent`

The consent of a subsidiary to share the balances of its accounts with its parent company, kept in the subsidiary's own database (D19). It is given once by a person of the subsidiary and can be stopped at any time; it covers balances only, never entries (BR-F8-33, D599, point 4). The parent's side is the member row of E-F8-11 Consolidation group, and what it receives is E-F8-46 Received balance.

- **Entities:** [E-F8-45](../../../02-functional/f08-accounting/data/e-f08-45-sharing-consent.md)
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
| `parent_company_id` | `text` | no | the id of [`platform.company`](platform.md#platformcompany); 1 to 128 characters |
| `group_name` | `text` | no | 1 to 200 characters; as the parent named its consolidation group |
| `invited_at` | `timestamptz` | no | default `now()`; set when the parent invites |
| `decided_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `decided_at` | `timestamptz` | yes | not before the invitation |
| `stop_reason` | `text` | yes | 1 to 10,000 characters; free text, kept in the audit |
| `send_automatically` | `boolean` | no | default `true`; when yes, each closed period is sent at its closing |
| `credential_key` | `text` | yes | 1 to 256 characters; the name of the entry in the vault, never the secret. created at acceptance, never shown |
| `last_period_sent_month` | `date` | yes | check `extract(day from last_period_sent_month) = 1`; a closed period of this company |
| `last_sent_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `invited`, `active`, `declined`, `stopped`; default `invited` |
| `scope` | `text` | no | one of `account-balances`; default `account-balances`; entries, partners and documents are never shared |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `parent_company_id`, `id` | The sharing consent rows of one parent company, the newest first |
| index | `state`, `id` | The sharing consent rows filtered by state, the newest first |

### `accounting.sustainability_report`

A year's sustainability figures with their sources.

- **Entities:** [E-F8-25](../../../02-functional/f08-accounting/data/e-f08-25-sustainability-report.md)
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
| `year` | `smallint` | no | 1,900 to 2,200 |
| `status` | `text` | no | one of `draft`, `exported`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; exported sustainability report, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `year`, `id` | The sustainability report rows filtered by year, the newest first |

### `accounting.sustainability_report_figure`

The figures of one sustainability report, in order.

- **Entities:** [E-F8-25](../../../02-functional/f08-accounting/data/e-f08-25-sustainability-report.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `sustainability_report_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `name` | `text` | yes | 1 to 200 characters |
| `value` | `text` | yes | 1 to 200 characters |
| `unit` | `text` | yes | 1 to 200 characters |
| `source` | `text` | yes | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.sustainability_report`](#accountingsustainability_report) (`id`), deleted with it | `sustainability_report_id` | - |
| unique | `sustainability_report_id`, `position` | The sustainability report figure rows of one sustainability report, in order |

### `accounting.tax_rate`

The tax rate the flow charts name with the words "taxes" (FL-F8-01). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F8-33](../../../02-functional/f08-accounting/data/e-f08-33-tax-rate.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** rate (row-level security keeps PostgreSQL from using an index on a decimal number)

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
| `country` | `char(2)` | no | check `country ~ '^[A-Z]{2}$'`; a country of a country pack |
| `rate` | `numeric(19,6)` | no | the rate the country pack sets (France: CR-FR-008) |
| `treatment` | `text` | no | one of `vat-charged`, `reverse-charge`, `intra-eu`, `exempt`; one of the four |
| `legal_mention` | `text` | yes | 1 to 200 characters; the mention of the country pack (BR-F6-08, CR-FR-009) |
| `account_id` | `uuid` | yes | - |
| `valid_from` | `date` | yes | a rate change applies from its date, never to an issued document (CR-FR-008) |
| `origin` | `text` | yes | one of `country-pack`, `company`; one of the two |
| `state` | `text` | no | one of `active`; default `active` |
| `search` | `tsvector` | no | computed as `to_tsvector('simple'::regconfig, coalesce(name, ''))` and stored; computed from name and stored. Read through the function find_tax_rate, which runs as the owner of the schema on the rows of the company alone: row-level security would keep PostgreSQL from using the index; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| index, where `account_id is not null` | `account_id`, `id` | The tax rate rows of one account, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The tax rate list in the order of the name, accents and case as people expect |
| index | `country`, `id` | The tax rate rows filtered by country, the newest first |
| index | `treatment`, `id` | The tax rate rows filtered by treatment, the newest first |
| index | `origin`, `id` | The tax rate rows filtered by origin, the newest first |
| index | `state`, `id` | The tax rate rows filtered by state, the newest first |
| index, gin | `search` | Search of the tax rate rows by the words of name |

### `accounting.tax_return`

A VAT or other tax return.

- **Entities:** [E-F8-06](../../../02-functional/f08-accounting/data/e-f08-06-tax-return.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `prepared`, `validated`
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
| `kind` | `text` | no | one of `ca3`, `ca12`, `das2`, `oss`, `intrastat`, `liasse-fiscale` |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `state` | `text` | no | one of `prepared`, `validated`, `filed`, `rejected`; default `prepared`; BR-F8-04 |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; filing receipt (EDI acknowledgement) of the return, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The tax return list by date, page by page |

### `accounting.trip`

A business trip: its purpose, legs, cost, policy check and approval (D527).

- **Entities:** [E-F8-43](../../../02-functional/f08-accounting/data/e-f08-43-trip.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** total cost (row-level security keeps PostgreSQL from using an index on a decimal number)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `traveller_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `purpose` | `text` | no | 1 to 10,000 characters |
| `starts_on` | `date` | no | start before end |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; start before end |
| `total_cost` | `numeric(19,4)` | no | sum of the legs |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `approved_by_id` | `uuid` | yes | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `payment` | `text` | no | one of `company-card`, `expense-claim`; default `company-card`; one of the two |
| `state` | `text` | no | one of `draft`, `booked`, `awaiting-approval`, `approved`, `rejected`, `completed`, `cancelled`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `policy_check` | `text` | no | one of `within`, `outside` |
| `policy_reasons` | `text` | yes | 1 to 1,000 characters |
| `company_card_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.company_card`](#accountingcompany_card) (`id`) | `company_card_id` | - |
| index, where `company_card_id is not null` | `company_card_id`, `starts_on`, `id` | The trip rows of one company card, by date, and the deletion of that record |
| index | `traveller_id`, `starts_on`, `id` | The trip rows of one traveller, by date |
| index | `state`, `starts_on`, `id` | The trip rows filtered by state, by date |
| index | `policy_check`, `starts_on`, `id` | The trip rows filtered by policy check, by date |
| index | `starts_on`, `id` | The trip list by date, page by page |

### `accounting.trip_leg`

One leg of the trip, in order.

- **Entities:** [E-F8-43](../../../02-functional/f08-accounting/data/e-f08-43-trip.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `trip_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | 1 to 200 characters |
| `from_place` | `text` | yes | 1 to 200 characters |
| `to_place` | `text` | yes | 1 to 200 characters |
| `price` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`accounting.trip`](#accountingtrip) (`id`), deleted with it | `trip_id` | - |
| unique | `trip_id`, `position` | The trip leg rows of one trip, in order |

### `accounting.variance_comment`

A comment explaining an account's variance for a month.

- **Entities:** [E-F8-24](../../../02-functional/f08-accounting/data/e-f08-24-variance-comment.md)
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
| `variance_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `comment` | `text` | no | 1 to 10,000 characters |
| `status` | `text` | no | one of `draft`, `confirmed`; default `draft` |
| `account_id` | `uuid` | no | - |
| `month` | `date` | no | check `extract(day from month) = 1` |
| `variance_percent` | `numeric(19,6)` | yes | empty when the budget is zero |
| `fiscal_period_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`accounting.account`](#accountingaccount) (`id`) | `account_id` | - |
| foreign key to [`accounting.fiscal_period`](#accountingfiscal_period) (`id`) | `fiscal_period_id` | - |
| index | `account_id`, `month`, `id` | The variance comment rows of one account, by date, and the deletion of that record |
| index, where `fiscal_period_id is not null` | `fiscal_period_id`, `month`, `id` | The variance comment rows of one fiscal period, by date, and the deletion of that record |
| index | `month`, `id` | The variance comment list by date, page by page |

### `accounting.volunteer_contribution`

Volunteer time valued for the notes of the accounts.

- **Entities:** [E-F8-20](../../../02-functional/f08-accounting/data/e-f08-20-volunteer-contribution.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** year

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `period_year` | `smallint` | no | 1,900 to 2,200 |
| `hours` | `numeric(19,6)` | no | - |
| `rate_amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [The tables, schema by schema](README.md) · ⬆️ [Up](README.md) · ➡️ [Administration](admin.md)
