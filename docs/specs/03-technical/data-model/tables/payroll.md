🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 💰 Payroll

# 💰 Payroll: the tables of `payroll`

**Status:** ✅ specified

The 43 tables of the schema `payroll`, with their columns, keys and indexes. The entities they hold are on
[Payroll](../services/payroll.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `payroll.contribution_payment`

Contributions paid to a collector.

- **Entities:** [E-F13-11](../../../02-functional/f13-payroll/data/e-f13-11-contribution-payment.md)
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
| `collector` | `text` | no | 1 to 200 characters; proposed |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | no | check `ends_on >= starts_on` |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The contribution payment list by date, page by page |

### `payroll.days_package`

The yearly days package of an employee and its follow-up: days worked, days of rest, days left (D532).

- **Entities:** [E-F13-29](../../../02-functional/f13-payroll/data/e-f13-29-days-package.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `reference_year` | `smallint` | no | 1,900 to 2,200; the contract's reference year |
| `package_days` | `integer` | no | 1 to 366; default `218` |
| `days_worked` | `integer` | no | default `0`; 0 to the package |
| `rest_days` | `integer` | no | 0 or more; default `0` |
| `last_month_declared` | `date` | yes | check `extract(day from last_month_declared) = 1` |
| `rest_check` | `text` | no | one of `ok`, `too-few-rest-days`; default `ok`; computed |
| `state` | `text` | no | one of `open`, `complete`, `closed`; default `open` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `employee_id`, `id` | The days package rows of one employee, the newest first |
| index | `state`, `id` | The days package rows filtered by state, the newest first |
| index | `rest_check`, `id` | The days package rows filtered by rest check, the newest first |

### `payroll.delegation_hours`

The delegation hours of one staff representative for one month: credit, hours used, hours left (D532).

- **Entities:** [E-F13-31](../../../02-functional/f13-payroll/data/e-f13-31-delegation-hours.md)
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
| `person_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `mandate` | `text` | no | 1 to 200 characters |
| `month` | `date` | no | check `extract(day from month) = 1`; an open payroll month |
| `monthly_credit_hours` | `numeric(19,6)` | no | 0 or more |
| `hours_used_hours` | `numeric(19,6)` | no | 0 or more; default `0` |
| `carry_over_hours` | `numeric(19,6)` | yes | 0 or more; default `0` |
| `held_reason` | `text` | yes | 1 to 10,000 characters; required when held; personal data |
| `state` | `text` | no | one of `recorded`, `confirmed`, `held`, `refused`, `paid`; default `recorded` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `person_id`, `month`, `id` | The delegation hours rows of one person, by date |
| index | `mandate`, `month`, `id` | The delegation hours rows filtered by mandate, by date |
| index | `state`, `month`, `id` | The delegation hours rows filtered by state, by date |
| index | `month`, `id` | The delegation hours list by date, page by page |

### `payroll.employee_benefit`

The employee benefit the flow charts name with the words "Benefits" (FL-F13-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F13-26](../../../02-functional/f13-payroll/data/e-f13-26-employee-benefit.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** blocked benefits

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `benefit` | `text` | no | 1 to 200 characters; a benefit the country pack values (BR-F13-14); proposed |
| `starts_on` | `date` | yes | end after start |
| `ends_on` | `date` | yes | check `ends_on >= starts_on`; end after start |
| `quantity` | `numeric(19,6)` | no | more than 0; above 0 |
| `value` | `numeric(19,4)` | no | from the country pack (BR-F13-14); blocked when missing; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `employer_share_amount` | `numeric(19,4)` | no | sum to the value; personal data |
| `employee_share_amount` | `numeric(19,4)` | no | sum to the value; personal data |
| `taxable_amount` | `numeric(19,4)` | yes | added to the taxable gross; personal data |
| `state` | `text` | no | one of `active`, `blocked`, `ended`; default `active` |
| `pay_profile_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `id` | The employee benefit rows of one pay profile, the newest first, and the deletion of that record |
| index | `employee_id`, `id` | The employee benefit rows of one employee, the newest first |
| index | `benefit`, `id` | The employee benefit rows filtered by benefit, the newest first |
| index | `state`, `id` | The employee benefit rows filtered by state, the newest first |

### `payroll.employee_posting`

A posting: an employee working in another country for a limited time, with its paper, its dates and its allowances (D532).

- **Entities:** [E-F13-28](../../../02-functional/f13-payroll/data/e-f13-28-posting.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `direction` | `text` | no | one of `posted-abroad`, `posted-to-france`; one of the two |
| `host_country` | `char(2)` | no | check `host_country ~ '^[A-Z]{2}$'`; an ISO country |
| `place` | `text` | yes | 1 to 200 characters |
| `starts_on` | `date` | no | before the end date |
| `ends_on` | `date` | no | after the start date |
| `paper_number` | `text` | yes | 1 to 200 characters; required to leave Draft |
| `valid_from` | `date` | yes | covers the whole posting |
| `valid_to` | `date` | yes | check `valid_to >= valid_from`; covers the whole posting |
| `host_minimum_rate_amount` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `draft`, `documented`, `active`, `ended`, `cancelled`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `employee_id`, `valid_from`, `id` | The employee posting rows of one employee, by date |
| index | `host_country`, `valid_from`, `id` | The employee posting rows filtered by host country, by date |
| index | `state`, `valid_from`, `id` | The employee posting rows filtered by state, by date |
| index | `starts_on`, `valid_from`, `id` | The employee posting rows filtered by starts on, by date |
| index | `valid_from`, `id` | The employee posting list by date, page by page |

### `payroll.employee_posting_allowance`

One monthly allowance.

- **Entities:** [E-F13-28](../../../02-functional/f13-payroll/data/e-f13-28-posting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `employee_posting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `monthly_amount` | `numeric(19,4)` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.employee_posting`](#payrollemployee_posting) (`id`), deleted with it | `employee_posting_id` | - |
| unique | `employee_posting_id`, `position` | The employee posting allowance rows of one employee posting, in order |

### `payroll.end_of_contract_file`

Final pay and documents.

- **Entities:** [E-F13-14](../../../02-functional/f13-payroll/data/e-f13-14-end-of-contract-file.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `last_day_on` | `date` | no | BR-F13-11; personal data |
| `state` | `text` | no | one of `draft`, `active`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `last_day_on`, `id` | The end of contract file list by date, page by page |

### `payroll.end_of_contract_file_document`

One document given at the end of a contract.

- **Entities:** [E-F13-14](../../../02-functional/f13-payroll/data/e-f13-14-end-of-contract-file.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `end_of_contract_file_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `work-certificate`, `unemployment-certificate`, `final-receipt` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; documents given at the end of a contract (certificate, unemployment, receipt), in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.end_of_contract_file`](#payrollend_of_contract_file) (`id`), deleted with it | `end_of_contract_file_id` | - |
| unique | `end_of_contract_file_id`, `position` | The end of contract file document rows of one end of contract file, in order |

### `payroll.garnishment`

An order to deduct part of an employee's pay for a creditor, a court or the tax office, with its ranking and what remains due.

- **Entities:** [E-F13-19](../../../02-functional/f13-payroll/data/e-f13-19-garnishment.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** active orders

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `creditor` | `text` | no | 1 to 200 characters; name and IBAN; personal data |
| `kind` | `text` | no | one of `court-order`, `maintenance-order`, `tax-notice` |
| `amount_due` | `numeric(19,4)` | no | more than 0; above 0; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `reference` | `text` | no | 1 to 200 characters |
| `received_on` | `date` | no | - |
| `priority` | `integer` | no | from the kind |
| `remaining_amount` | `numeric(19,4)` | no | computed; personal data |
| `state` | `text` | no | one of `received`, `active`, `settled`, `lifted`; default `received` |
| `pay_profile_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; garnishment notice, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `id` | The garnishment rows of one pay profile, the newest first, and the deletion of that record |
| index | `employee_id`, `id` | The garnishment rows of one employee, the newest first |
| index | `creditor`, `id` | The garnishment rows filtered by creditor, the newest first |
| index | `reference`, `id` | The garnishment rows filtered by reference, the newest first |

### `payroll.health_or_provident_scheme`

A health or provident scheme the company offers, with its insurer and the shares of the employer and the employee. The owner approved on 2026-12-10, in the interview of D599, that a scheme is a record of its own and no longer a name written on each membership. An employee joins it through E-F13-17 Scheme membership.

- **Entities:** [E-F13-32](../../../02-functional/f13-payroll/data/e-f13-32-health-or-provident-scheme.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** from date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 120 characters; up to 120 characters, unique among the establishment's schemes |
| `kind` | `text` | no | one of `health`, `provident` |
| `insurer` | `text` | no | 1 to 120 characters; up to 120 characters |
| `employer_share_amount` | `numeric(19,4)` | no | 0 or above, in the company currency |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `employee_share_amount` | `numeric(19,4)` | no | 0 or above, in the company currency |
| `starts_on` | `date` | no | - |
| `ends_on` | `date` | yes | after from; set when the scheme is stopped |
| `establishment_id` | `uuid` | no | - |
| `state` | `text` | no | one of `active`, `stopped`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.payroll_establishment`](#payrollpayroll_establishment) (`id`) | `establishment_id` | - |
| unique | `name` | One health or provident scheme by its name, and no second one with it |
| index | `establishment_id`, `id` | The health or provident scheme rows of one establishment, the newest first, and the deletion of that record |
| index | `kind`, `id` | The health or provident scheme rows filtered by kind, the newest first |
| index | `insurer`, `id` | The health or provident scheme rows filtered by insurer, the newest first |

### `payroll.leave_pay_valuation`

The comparison, for paid leave taken, of maintained pay and one tenth of the reference gross, and the amount kept.

- **Entities:** [E-F13-22](../../../02-functional/f13-payroll/data/e-f13-22-leave-pay-valuation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** reference period

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `leave_taken_id` | `uuid` | no | the id of [`hr.time_off_request`](hr.md#hrtime_off_request); personal data |
| `maintained_pay_amount` | `numeric(19,4)` | no | computed; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `one_tenth_amount` | `numeric(19,4)` | no | computed on the reference period; personal data |
| `kept_amount` | `numeric(19,4)` | no | the higher of the two (BR-F13-22); personal data |
| `paid_by` | `text` | no | one of `company`, `fund`; default `company` |
| `state` | `text` | no | one of `computed`, `paid`, `adjusted`; default `computed` |
| `pay_profile_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `id` | The leave pay valuation rows of one pay profile, the newest first, and the deletion of that record |
| index | `employee_id`, `id` | The leave pay valuation rows of one employee, the newest first |

### `payroll.pay_advance`

Money paid to an employee before the pay date out of the pay already earned, recovered on the next payslip.

- **Entities:** [E-F13-20](../../../02-functional/f13-payroll/data/e-f13-20-pay-advance.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `amount` | `numeric(19,4)` | no | at most the net earned so far (BR-F13-20); personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `asked_on` | `date` | no | paid after approved |
| `paid_on` | `date` | no | paid after approved |
| `status` | `text` | no | one of `asked`, `approved`, `refused`, `paid`, `recovered`; default `asked` |
| `pay_profile_id` | `uuid` | yes | - |
| `payslip_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| foreign key to [`payroll.payslip`](#payrollpayslip) (`id`) | `payslip_id` | - |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `id` | The pay advance rows of one pay profile, the newest first, and the deletion of that record |
| index, where `payslip_id is not null` | `payslip_id`, `id` | The pay advance rows of one payslip, the newest first, and the deletion of that record |
| index | `employee_id`, `id` | The pay advance rows of one employee, the newest first |
| index | `status`, `id` | The pay advance rows filtered by status, the newest first |

### `payroll.pay_correction`

A correction of a past period.

- **Entities:** [E-F13-10](../../../02-functional/f13-payroll/data/e-f13-10-correction.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `starts_on` | `date` | no | BR-F13-02; personal data |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F13-02; personal data |
| `item` | `text` | no | 1 to 200 characters; BR-F13-02; personal data; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `difference_amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The pay correction list by date, page by page |

### `payroll.pay_input`

A time, leave or expense input.

- **Entities:** [E-F13-03](../../../02-functional/f13-payroll/data/e-f13-03-pay-input.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `starts_on` | `date` | no | BR-F13-03; personal data |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F13-03; personal data |
| `kind` | `text` | no | 1 to 200 characters; BR-F13-03; personal data; proposed |
| `quantity` | `numeric(19,6)` | no | - |
| `unit` | `text` | no | 1 to 16 characters; hours, days, or the currency |
| `state` | `text` | no | one of `open`, `complete`, `closed`, `late`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The pay input list by date, page by page |

### `payroll.pay_profile`

An employee's pay elements.

- **Entities:** [E-F13-02](../../../02-functional/f13-payroll/data/e-f13-02-employee-pay-profile.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `classification` | `text` | no | 1 to 200 characters; personal data |
| `base_amount` | `numeric(19,4)` | no | BR-F13-04; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `checked`, `complete`; default `checked` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `payroll.pay_run`

A period's pay run.

- **Entities:** [E-F13-06](../../../02-functional/f13-payroll/data/e-f13-06-pay-run.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `to-approve`, `approved`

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
| `establishment_id` | `uuid` | no | - |
| `state` | `text` | no | one of `draft`, `to-approve`, `approved`, `paid`; default `draft`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.payroll_establishment`](#payrollpayroll_establishment) (`id`) | `establishment_id` | - |
| index | `establishment_id`, `starts_on`, `id` | The pay run rows of one establishment, by date, and the deletion of that record |
| index | `starts_on`, `id` | The pay run list by date, page by page |

### `payroll.pay_run_anomaly`

One anomaly found before the pay.

- **Entities:** [E-F13-06](../../../02-functional/f13-payroll/data/e-f13-06-pay-run.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pay_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee) |
| `text` | `text` | no | 1 to 2,000 characters |
| `settled` | `boolean` | no | default `false` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.pay_run`](#payrollpay_run) (`id`), deleted with it | `pay_run_id` | - |
| unique | `pay_run_id`, `position` | The pay run anomaly rows of one pay run, in order |

### `payroll.pay_simulation`

The pay simulation the flow charts name with the words "Simulations" (FL-F13-04). The owner decided to create it (D516); its fields are derived from the specifications and confirmed by the owner (D572).

- **Entities:** [E-F13-27](../../../02-functional/f13-payroll/data/e-f13-27-pay-simulation.md)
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
| `title` | `text` | no | 1 to 200 characters |
| `direction` | `text` | no | one of `gross-to-net`, `net-to-gross`; default `gross-to-net` |
| `gross_or_net_wished_amount` | `numeric(19,4)` | no | more than 0; above 0 |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `hours` | `numeric(19,6)` | no | - |
| `classification` | `text` | no | 1 to 200 characters |
| `period_month` | `date` | no | check `extract(day from period_month) = 1`; rates exist for the period (BR-F13-02) |
| `net_amount` | `numeric(19,4)` | no | computed with the rates of the period |
| `contributions_amount` | `numeric(19,4)` | no | computed with the rates of the period |
| `employer_cost` | `numeric(19,4)` | no | computed with the rates of the period |
| `approximate` | `boolean` | no | default `false`; yes when a rule is missing for the period |
| `state` | `text` | no | one of `active`; default `active`; active |
| `payroll_rate_set_id` | `uuid` | yes | the id of [`payroll.payroll_rate_set`](#payrollpayroll_rate_set) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `title collate "und-x-icu"`, `id` | The pay simulation list in the order of the title, accents and case as people expect |
| index | `classification`, `period_month`, `id` | The pay simulation rows filtered by classification, by date |
| index | `state`, `period_month`, `id` | The pay simulation rows filtered by state, by date |
| index | `period_month`, `id` | The pay simulation list by date, page by page |

### `payroll.pay_simulation_comparison`

One simulation compared with.

- **Entities:** [E-F13-27](../../../02-functional/f13-payroll/data/e-f13-27-pay-simulation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pay_simulation_id` | `uuid` | no | - |
| `compared_with_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `pay_simulation_id`, `compared_with_id` | The compared with rows of one pay simulation, each once |
| foreign key to [`payroll.pay_simulation`](#payrollpay_simulation) (`id`), deleted with it | `pay_simulation_id` | - |
| foreign key to [`payroll.pay_simulation`](#payrollpay_simulation) (`id`) | `compared_with_id` | - |
| index | `compared_with_id`, `pay_simulation_id` | The pay simulation rows of one compared with: the same link, read from the other side |

### `payroll.pay_simulation_shared_with`

The shared with of one pay simulation, one row each.

- **Entities:** [E-F13-27](../../../02-functional/f13-payroll/data/e-f13-27-pay-simulation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `pay_simulation_id` | `uuid` | no | - |
| `shared_with_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `pay_simulation_id`, `shared_with_id` | The shared with rows of one pay simulation, each once |
| foreign key to [`payroll.pay_simulation`](#payrollpay_simulation) (`id`), deleted with it | `pay_simulation_id` | - |
| index | `shared_with_id`, `pay_simulation_id` | The pay simulation rows of one shared with: the same link, read from the other side |

### `payroll.pay_transfer`

A SEPA transfer of net pay.

- **Entities:** [E-F13-08](../../../02-functional/f13-payroll/data/e-f13-08-pay-transfer.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `held`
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
| `run_id` | `uuid` | no | personal data |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `amount` | `numeric(19,4)` | no | personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `sent`, `held`; default `sent` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; SEPA transfer file of net pay, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_run`](#payrollpay_run) (`id`) | `run_id` | - |
| index | `run_id`, `id` | The pay transfer rows of one run, the newest first, and the deletion of that record |

### `payroll.payroll_cost_allocation`

The split of a pay run's cost by site, project and analytic axis, for analysis and for the F8 entries.

- **Entities:** [E-F13-24](../../../02-functional/f13-payroll/data/e-f13-24-payroll-cost-allocation.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `computed`
- **Filtered without an index:** run, site, project, totals per month, year

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `pay_run_id` | `uuid` | no | - |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `axis_id` | `uuid` | no | the id of [`accounting.analytic_axis`](accounting.md#accountinganalytic_axis) |
| `value` | `text` | no | 1 to 200 characters; an analytic axis of F8 |
| `share` | `numeric(19,6)` | no | sums to 100 % per employee |
| `cost` | `numeric(19,4)` | no | gross plus employer contributions times share; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `computed`, `posted`; default `computed` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_run`](#payrollpay_run) (`id`) | `pay_run_id` | - |
| index | `pay_run_id`, `id` | The payroll cost allocation rows of one pay run, the newest first, and the deletion of that record |
| index | `axis_id`, `id` | The payroll cost allocation rows of one axis, the newest first |

### `payroll.payroll_entry`

An accounting entry of payroll.

- **Entities:** [E-F13-12](../../../02-functional/f13-payroll/data/e-f13-12-payroll-entry.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** from its first row on

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `run_id` | `uuid` | no | - |
| `account_id` | `uuid` | no | the id of [`accounting.account`](accounting.md#accountingaccount) |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `state` | `text` | no | one of `recorded`; default `recorded` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_run`](#payrollpay_run) (`id`) | `run_id` | - |
| index | `run_id`, `id` | The payroll entry rows of one run, the newest first, and the deletion of that record |

### `payroll.payroll_establishment`

An establishment's payroll settings.

- **Entities:** [E-F13-01](../../../02-functional/f13-payroll/data/e-f13-01-payroll-establishment.md)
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
| `establishment_id` | `uuid` | no | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `siret` | `text` | no | 1 to 200 characters; proposed |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `establishment_id` | The payroll establishment of one establishment: never two |

### `payroll.payroll_establishment_account`

The accounts of one payroll establishment, one row each.

- **Entities:** [E-F13-01](../../../02-functional/f13-payroll/data/e-f13-01-payroll-establishment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payroll_establishment_id` | `uuid` | no | - |
| `account_id` | `uuid` | no | the id of [`accounting.account`](accounting.md#accountingaccount) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `payroll_establishment_id`, `account_id` | The account rows of one payroll establishment, each once |
| foreign key to [`payroll.payroll_establishment`](#payrollpayroll_establishment) (`id`), deleted with it | `payroll_establishment_id` | - |
| index | `account_id`, `payroll_establishment_id` | The payroll establishment rows of one account: the same link, read from the other side |

### `payroll.payroll_establishment_agreement`

The agreements of one payroll establishment, one row each.

- **Entities:** [E-F13-01](../../../02-functional/f13-payroll/data/e-f13-01-payroll-establishment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payroll_establishment_id` | `uuid` | no | - |
| `agreement_id` | `uuid` | no | the id of [`payroll.agreement_family`](#payrollagreement_family) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `payroll_establishment_id`, `agreement_id` | The agreement rows of one payroll establishment, each once |
| foreign key to [`payroll.payroll_establishment`](#payrollpayroll_establishment) (`id`), deleted with it | `payroll_establishment_id` | - |
| index | `agreement_id`, `payroll_establishment_id` | The payroll establishment rows of one agreement: the same link, read from the other side |

### `payroll.payroll_handover`

One month's handover of pay inputs to an outside payroll firm and what the firm returned (D532).

- **Entities:** [E-F13-30](../../../02-functional/f13-payroll/data/e-f13-30-payroll-handover.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** number of differences

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `month` | `date` | no | check `extract(day from month) = 1`; an open payroll month |
| `firm_id` | `uuid` | no | the id of [`integrations.tool_connection`](integrations.md#integrationstool_connection) |
| `employees` | `integer` | no | 1 or more |
| `frozen_at` | `timestamptz` | yes | set at the freeze |
| `sent_at` | `timestamptz` | yes | after the freeze |
| `acknowledged_at` | `timestamptz` | yes | from the firm |
| `returned_net_total` | `numeric(19,4)` | yes | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `differences` | `integer` | yes | 0 or more; default `0` |
| `tolerance_amount` | `numeric(19,4)` | no | 0 or more |
| `state` | `text` | no | one of `draft`, `frozen`, `sent`, `returned`, `approved`, `closed`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `payroll_establishment_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.payroll_establishment`](#payrollpayroll_establishment) (`id`) | `payroll_establishment_id` | - |
| index, where `payroll_establishment_id is not null` | `payroll_establishment_id`, `month`, `id` | The payroll handover rows of one payroll establishment, by date, and the deletion of that record |
| index | `firm_id`, `month`, `id` | The payroll handover rows of one firm, by date |
| index | `state`, `month`, `id` | The payroll handover rows filtered by state, by date |
| index | `month`, `id` | The payroll handover list by date, page by page |

### `payroll.payroll_handover_file`

One file of file sent to the payroll firm and the files it returned.

- **Entities:** [E-F13-30](../../../02-functional/f13-payroll/data/e-f13-30-payroll-handover.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** month, firm, state, number of differences

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payroll_handover_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `s3_url` | `text` | no | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; file sent to the payroll firm and the files it returned, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link |
| `file_size_bytes` | `bigint` | no | 0 or more |
| `file_sha256` | `text` | no | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.payroll_handover`](#payrollpayroll_handover) (`id`), deleted with it | `payroll_handover_id` | - |
| unique | `payroll_handover_id`, `position` | The payroll handover file rows of one payroll handover, in order |

### `payroll.payslip`

A clarified payslip.

- **Entities:** [E-F13-07](../../../02-functional/f13-payroll/data/e-f13-07-payslip.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `starts_on` | `date` | no | BR-F13-08; personal data |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F13-08; personal data |
| `net_amount` | `numeric(19,4)` | no | BR-F13-08; personal data |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `net_social_amount` | `numeric(19,4)` | no | BR-F13-08; personal data |
| `delivery` | `text` | no | one of `digital`, `paper`; default `digital` |
| `state` | `text` | no | one of `published`, `available`; default `published` |
| `pay_run_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; clarified payslip, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_run`](#payrollpay_run) (`id`) | `pay_run_id` | - |
| index, where `pay_run_id is not null` | `pay_run_id`, `starts_on`, `id` | The payslip rows of one pay run, by date, and the deletion of that record |
| index | `starts_on`, `id` | The payslip list by date, page by page |

### `payroll.payslip_line`

A computed line.

- **Entities:** [E-F13-04](../../../02-functional/f13-payroll/data/e-f13-04-payslip-line.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `payslip_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `base_amount` | `numeric(19,4)` | yes | proposed |
| `rate_percent` | `numeric(19,6)` | yes | proposed |
| `employee_amount` | `numeric(19,4)` | no | default `0`; proposed |
| `employer_amount` | `numeric(19,4)` | no | default `0`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.payslip`](#payrollpayslip) (`id`), deleted with it | `payslip_id` | - |
| unique | `payslip_id`, `position` | The payslip line rows of one payslip, in order |

### `payroll.profit_sharing_year`

One year of profit-sharing: the reserve computed from the accounts, its split between employees and each employee's choice to be paid or to invest.

- **Entities:** [E-F13-21](../../../02-functional/f13-payroll/data/e-f13-21-profit-sharing-year.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `least(salary_percent, time_worked_percent, equal_share_percent) >= 0 and salary_percent + time_worked_percent + equal_share_percent = 100`, the three keys make 100

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `year` | `integer` | no | a closed financial year in F8 |
| `reserve_amount` | `numeric(19,4)` | no | the legal formula |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `employee_share_amount` | `numeric(19,4)` | no | within the individual ceiling; personal data |
| `choice_deadline_on` | `date` | no | after the shares are announced |
| `salary_percent` | `numeric(19,6)` | no | default `0` |
| `time_worked_percent` | `numeric(19,6)` | no | default `0` |
| `equal_share_percent` | `numeric(19,6)` | no | default `0` |
| `state` | `text` | no | one of `computed`, `announced`, `settled`; default `computed` |
| `fiscal_period_id` | `uuid` | yes | the id of [`accounting.fiscal_period`](accounting.md#accountingfiscal_period) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `year`, `id` | The profit sharing year rows filtered by year, the newest first |

### `payroll.profit_sharing_year_employee`

The share and the choice of one employee.

- **Entities:** [E-F13-21](../../../02-functional/f13-payroll/data/e-f13-21-profit-sharing-year.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `profit_sharing_year_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `share_amount` | `numeric(19,4)` | no | personal data |
| `choice` | `text` | no | one of `paid`, `invested`; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.profit_sharing_year`](#payrollprofit_sharing_year) (`id`), deleted with it | `profit_sharing_year_id` | - |
| unique | `profit_sharing_year_id`, `position` | The profit sharing year employee rows of one profit sharing year, in order |

### `payroll.scheme_membership`

An employee's membership of a health or provident scheme, or the exemption from it, with its proof and dates.

- **Entities:** [E-F13-17](../../../02-functional/f13-payroll/data/e-f13-17-scheme-membership.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(s3_url, file_size_bytes, file_sha256) in (0, 3)`, the address, the size and the hash of a file come together
- **Filtered without an index:** exemption proof lapsing

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `scheme_id` | `uuid` | no | - |
| `status` | `text` | no | one of `enrolled`, `exempted`, `ended`; default `enrolled` |
| `exemption_reason` | `text` | yes | 1 to 200 characters; the country pack's list; personal data; proposed |
| `starts_on` | `date` | yes | to after from |
| `ends_on` | `date` | yes | check `ends_on >= starts_on`; to after from |
| `employee_share_amount` | `numeric(19,4)` | no | sum is the scheme's price |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `employer_share_amount` | `numeric(19,4)` | no | sum is the scheme's price |
| `kind` | `text` | no | one of `health`, `provident`; read from the scheme |
| `pay_profile_id` | `uuid` | yes | - |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; proof of exemption from a scheme, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.health_or_provident_scheme`](#payrollhealth_or_provident_scheme) (`id`) | `scheme_id` | - |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| index | `scheme_id`, `starts_on`, `id` | The scheme membership rows of one scheme, by date, and the deletion of that record |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `starts_on`, `id` | The scheme membership rows of one pay profile, by date, and the deletion of that record |
| index | `employee_id`, `starts_on`, `id` | The scheme membership rows of one employee, by date |
| index | `status`, `starts_on`, `id` | The scheme membership rows filtered by status, by date |
| index | `starts_on`, `id` | The scheme membership list by date, page by page |

### `payroll.sick_leave`

An absence with allowances.

- **Entities:** [E-F13-13](../../../02-functional/f13-payroll/data/e-f13-13-sick-leave.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `starts_on` | `date` | no | personal data |
| `ends_on` | `date` | no | personal data |
| `allowances_amount` | `numeric(19,4)` | yes | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `top_up_amount` | `numeric(19,4)` | yes | - |
| `state` | `text` | no | one of `new`, `paid`; default `new` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The sick leave list by date, page by page |

### `payroll.social_declaration`

A monthly or event declaration.

- **Entities:** [E-F13-09](../../../02-functional/f13-payroll/data/e-f13-09-social-declaration.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `late`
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
| `starts_on` | `date` | no | BR-F13-09 |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; BR-F13-09 |
| `kind` | `text` | no | 1 to 200 characters; BR-F13-09; proposed |
| `due_on` | `date` | no | BR-F13-09 |
| `state` | `text` | no | one of `draft`, `accepted`, `filed`, `returned`, `late`, `rejected`; default `draft` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; monthly or event social declaration, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `starts_on`, `id` | The social declaration list by date, page by page |

### `payroll.social_declaration_return`

One return of the authority.

- **Entities:** [E-F13-09](../../../02-functional/f13-payroll/data/e-f13-09-social-declaration.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `social_declaration_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `code` | `text` | yes | 1 to 200 characters |
| `text` | `text` | no | 1 to 5,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.social_declaration`](#payrollsocial_declaration) (`id`), deleted with it | `social_declaration_id` | - |
| unique | `social_declaration_id`, `position` | The social declaration return rows of one social declaration, in order |

### `payroll.special_pay_regime`

The pay regime of an employee whose contract follows its own rules: apprentice, intern, company officer, intermittent performer or farm worker under the MSA.

- **Entities:** [E-F13-18](../../../02-functional/f13-payroll/data/e-f13-18-special-pay-regime.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `regime` | `text` | no | one of `apprentice`, `intern`, `officer`, `performer`, `farm-worker` |
| `grid_position` | `text` | yes | 1 to 200 characters; age band and contract year |
| `collector` | `text` | no | 1 to 200 characters; from the regime; proposed |
| `training_body` | `text` | yes | 1 to 10,000 characters; name and SIRET |
| `starts_on` | `date` | no | inside the contract |
| `ends_on` | `date` | no | check `ends_on >= starts_on`; inside the contract |
| `state` | `text` | no | one of `active`, `changed`, `ended`; default `active` |
| `pay_profile_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`payroll.pay_profile`](#payrollpay_profile) (`id`) | `pay_profile_id` | - |
| index, where `pay_profile_id is not null` | `pay_profile_id`, `id` | The special pay regime rows of one pay profile, the newest first, and the deletion of that record |
| index | `regime`, `id` | The special pay regime rows filtered by regime, the newest first |
| index | `employee_id`, `id` | The special pay regime rows of one employee, the newest first |
| index | `collector`, `id` | The special pay regime rows filtered by collector, the newest first |

### `payroll.withholding_rate`

An employee's tax rate.

- **Entities:** [E-F13-05](../../../02-functional/f13-payroll/data/e-f13-05-withholding-rate.md)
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
| `employee_id` | `uuid` | no | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `rate` | `numeric(19,6)` | no | BR-F13-06; personal data |
| `received_on` | `date` | no | BR-F13-06; personal data |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `received_on`, `id` | The withholding rate list by date, page by page |

### `payroll.yearly_payroll_report`

A yearly payroll report.

- **Entities:** [E-F13-15](../../../02-functional/f13-payroll/data/e-f13-15-yearly-payroll-report.md)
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
| `year` | `smallint` | no | 1,900 to 2,200 |
| `kind` | `text` | no | 1 to 200 characters; proposed |
| `state` | `text` | no | one of `checked`, `filed`; default `checked` |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; yearly payroll report, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `payroll.agreement_family`

A family of collective agreements with its dated rule sets: classification grid, minimums, bonuses, working-time limits and funds, read from the country pack.

- **Entities:** [E-F13-23](../../../02-functional/f13-payroll/data/e-f13-23-agreement-family.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `name` | `text` | no | 1 to 200 characters; unique |
| `code` | `text` | no | 1 to 200 characters; the agreement's official number |
| `funds` | `text[]` | no | 200 values at most; default `{}`; proposed |
| `valid_from` | `date` | no | one set per period |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name` | One agreement family by its name, and no second one with it |

### `payroll.agreement_family_grid_line`

The minimum pay of one classification.

- **Entities:** [E-F13-23](../../../02-functional/f13-payroll/data/e-f13-23-agreement-family.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `agreement_family_id` | `uuid` | no | - |
| `classification` | `text` | no | 1 to 200 characters; proposed |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `minimum_pay` | `numeric(19,4)` | no | proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.agreement_family`](#payrollagreement_family) (`id`), deleted with it | `agreement_family_id` | - |
| unique | `agreement_family_id`, `classification` | One grid line of one agreement family, and no second one with the same classification |

### `payroll.agreement_family_rule`

One dated rule of an agreement family.

- **Entities:** [E-F13-23](../../../02-functional/f13-payroll/data/e-f13-23-agreement-family.md)
- **Kind:** `line`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `agreement_family_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `valid_from` | `date` | no | - |
| `country_rule_id` | `uuid` | yes | the id of [`legal.country_rule`](legal.md#legalcountry_rule) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`payroll.agreement_family`](#payrollagreement_family) (`id`), deleted with it | `agreement_family_id` | - |
| unique | `agreement_family_id`, `position` | The agreement family rule rows of one agreement family, in order |

### `payroll.payroll_rate_set`

Rates and ceilings for a period.

- **Entities:** [E-F13-16](../../../02-functional/f13-payroll/data/e-f13-16-rate-set.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `country_pack_id` | `uuid` | no | the id of [`legal.country_pack`](legal.md#legalcountry_pack) |
| `starts_on` | `date` | no | BR-F13-01 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

---

⬅️ [Onboarding](onboarding.md) · ⬆️ [Up](README.md) · ➡️ [Platform](platform.md)
