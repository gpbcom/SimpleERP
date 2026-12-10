🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔮 Simulation

# 🔮 Simulation: the tables of `simulation`

**Status:** ✅ specified

The 24 tables of the schema `simulation`, with their columns, keys and indexes. The entities they hold are on
[Simulation](../services/simulation.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `simulation.action_proposal`

A proposal created in a capability.

- **Entities:** [E-F23-08](../../../02-functional/f23-what-if-simulation/data/e-f23-08-action-proposal.md)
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
| `scenario_id` | `uuid` | no | - |
| `capability` | `text` | no | 1 to 200 characters |
| `proposal_record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `proposal_record_id` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `draft`, `waiting`, `applied`, `refused`; default `draft`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`) | `scenario_id` | - |
| index | `scenario_id`, `id` | The action proposal rows of one scenario, the newest first, and the deletion of that record |

### `simulation.baseline_forecast`

The current forecast.

- **Entities:** [E-F23-01](../../../02-functional/f23-what-if-simulation/data/e-f23-01-baseline-forecast.md)
- **Kind:** `computed`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `computed_at` | `timestamptz` | no | default `now()`; when the row was last rebuilt; proposed |
| `horizon_months` | `integer` | no | BR-F23-02 |
| `method` | `text[]` | no | any of `history`, `open-orders`, `contracts`, `budgets`, `plans` |
| `built_on` | `date` | no | BR-F23-02 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `built_on`, `id` | The baseline forecast list by date, page by page |

### `simulation.budget_contribution`

One department's contribution to a budget round: its lines, its assumptions and its state (D542). It differs from the budget plan of the accounting (E-F8-16 Budget plan), which is the approved result: a contribution is one owner's input to it, kept as the record of who asked for what and why.

- **Entities:** [E-F23-15](../../../02-functional/f23-what-if-simulation/data/e-f23-15-budget-contribution.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`, `returned`

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `round_year` | `smallint` | no | 1,900 to 2,200; an open or closed round |
| `department_id` | `uuid` | no | the id of [`hr.department`](hr.md#hrdepartment) |
| `manager_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `envelope_amount` | `numeric(19,4)` | no | 0 or more |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `comment` | `text` | yes | 1 to 1,000 characters; up to 1,000 characters |
| `state` | `text` | no | one of `draft`, `submitted`, `returned`, `accepted`, `frozen`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `budget_plan_id` | `uuid` | yes | the id of [`accounting.budget_plan`](accounting.md#accountingbudget_plan) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `round_year`, `id` | The budget contribution rows filtered by round year, the newest first |
| index | `department_id`, `id` | The budget contribution rows of one department, the newest first |
| index | `manager_id`, `id` | The budget contribution rows of one manager, the newest first |
| index | `state`, `id` | The budget contribution rows filtered by state, the newest first |

### `simulation.budget_contribution_line`

One amount asked for, on an account or an analytic target.

- **Entities:** [E-F23-15](../../../02-functional/f23-what-if-simulation/data/e-f23-15-budget-contribution.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Check:** `num_nonnulls(account_id, analytic_target) = 1`, a line is on an account or on an analytic target

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `budget_contribution_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `account_id` | `uuid` | yes | the id of [`accounting.account`](accounting.md#accountingaccount) |
| `analytic_target` | `text` | yes | 1 to 200 characters |
| `amount` | `numeric(19,4)` | no | - |
| `assumption` | `text` | yes | 1 to 2,000 characters; never empty for a line over 10,000 EUR; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.budget_contribution`](#simulationbudget_contribution) (`id`), deleted with it | `budget_contribution_id` | - |
| unique | `budget_contribution_id`, `position` | The budget contribution line rows of one budget contribution, in order |

### `simulation.change_warning`

A real change against the baseline.

- **Entities:** [E-F23-09](../../../02-functional/f23-what-if-simulation/data/e-f23-09-change-warning.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `area` | `text` | no | 1 to 200 characters |
| `impact_amount` | `numeric(19,6)` | no | - |
| `sent` | `boolean` | no | default `false`; BR-F23-11 |
| `change` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `simulation.counter_measure`

An option to soften an impact.

- **Entities:** [E-F23-07](../../../02-functional/f23-what-if-simulation/data/e-f23-07-counter-measure.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scenario_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `option` | `text` | no | 1 to 1,000 characters |
| `effect` | `text` | no | 1 to 1,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`), deleted with it | `scenario_id` | - |
| unique | `scenario_id`, `position` | The counter measure rows of one scenario, in order |

### `simulation.driver_accuracy`

The forecast error of one driver for one closed month.

- **Entities:** [E-F23-13](../../../02-functional/f23-what-if-simulation/data/e-f23-13-driver-accuracy.md)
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
| `driver` | `text` | no | 1 to 200 characters |
| `month` | `date` | no | check `extract(day from month) = 1`; closed in F8 |
| `error_percent` | `numeric(19,6)` | no | computed |
| `recalibration` | `text` | yes | one of `proposed`, `accepted`, `refused` |
| `forecast_value` | `numeric(19,6)` | no | - |
| `actual_value` | `numeric(19,6)` | no | - |
| `state` | `text` | no | one of `measured`, `proposed`, `accepted`, `refused`; default `measured` |
| `fiscal_period_id` | `uuid` | yes | the id of [`accounting.fiscal_period`](accounting.md#accountingfiscal_period) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `driver`, `month`, `id` | The driver accuracy rows filtered by driver, by date |
| index | `month`, `id` | The driver accuracy list by date, page by page |

### `simulation.financing_option`

A loan, leasing or credit line simulated in a scenario.

- **Entities:** [E-F23-12](../../../02-functional/f23-what-if-simulation/data/e-f23-12-financing-option.md)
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
| `kind` | `text` | no | one of `loan`, `leasing`, `credit-line` |
| `amount` | `numeric(19,4)` | no | - |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `rate` | `numeric(19,6)` | no | - |
| `duration_months` | `integer` | no | - |
| `fees` | `numeric(19,4)` | yes | default `0` |
| `state` | `text` | no | one of `draft`, `simulated`, `chosen`; default `draft` |
| `scenario_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`) | `scenario_id` | - |
| index, where `scenario_id is not null` | `scenario_id`, `id` | The financing option rows of one scenario, the newest first, and the deletion of that record |
| index | `kind`, `id` | The financing option rows filtered by kind, the newest first |

### `simulation.financing_option_covenant`

One covenant of a financing option.

- **Entities:** [E-F23-12](../../../02-functional/f23-what-if-simulation/data/e-f23-12-financing-option.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `financing_option_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `ratio` | `text` | no | 1 to 200 characters |
| `limit_value` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.financing_option`](#simulationfinancing_option) (`id`), deleted with it | `financing_option_id` | - |
| unique | `financing_option_id`, `position` | The financing option covenant rows of one financing option, in order |

### `simulation.forecast_version`

One numbered version of the rolling forecast: its horizon, its totals, its assumptions and its author (D542). It differs from the baseline forecast (E-F23-01 Baseline forecast), which is the one current forecast scenarios start from: a version is the dated copy kept for comparison.

- **Entities:** [E-F23-16](../../../02-functional/f23-what-if-simulation/data/e-f23-16-forecast-version.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Filtered without an index:** publication date

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `number` | `integer` | no | next in the series |
| `horizon_months` | `integer` | no | default `12`; from the first open month |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `published_on` | `date` | yes | after the creation. Filled once after the document is frozen, then never changed |
| `state` | `text` | no | one of `draft`, `published`, `discarded`, `superseded`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `fiscal_period_id` | `uuid` | yes | the id of [`accounting.fiscal_period`](accounting.md#accountingfiscal_period) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `number`, `id` | The forecast version rows filtered by number, the newest first |
| index | `horizon_months`, `id` | The forecast version rows filtered by horizon months, the newest first |
| index | `state`, `id` | The forecast version rows filtered by state, the newest first |

### `simulation.forecast_version_assumption`

The assumption behind one line, with the reason of its change from the previous version.

- **Entities:** [E-F23-16](../../../02-functional/f23-what-if-simulation/data/e-f23-16-forecast-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `forecast_version_id` | `uuid` | no | - |
| `label` | `text` | no | 1 to 200 characters; proposed |
| `text` | `text` | no | 1 to 2,000 characters; proposed |
| `change_reason` | `text` | yes | 1 to 2,000 characters; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.forecast_version`](#simulationforecast_version) (`id`), deleted with it | `forecast_version_id` | - |
| unique | `forecast_version_id`, `label` | One assumption of one forecast version, and no second one with the same label |

### `simulation.forecast_version_total`

The total of one line in one month.

- **Entities:** [E-F23-16](../../../02-functional/f23-what-if-simulation/data/e-f23-16-forecast-version.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `forecast_version_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `month_on` | `date` | no | check `extract(day from month_on) = 1` |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `amount` | `numeric(19,4)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.forecast_version`](#simulationforecast_version) (`id`), deleted with it | `forecast_version_id` | - |
| unique | `forecast_version_id`, `position` | The forecast version total rows of one forecast version, in order |

### `simulation.goal`

A target the owner wants to reach, with the levers allowed and their bounds.

- **Entities:** [E-F23-11](../../../02-functional/f23-what-if-simulation/data/e-f23-11-goal.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** scenario

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `measure` | `text` | no | one of `margin`, `cash`, `profit`, `break-even` |
| `target_value` | `numeric(19,6)` | no | - |
| `by_on` | `date` | no | - |
| `result` | `text` | yes | 1 to 200 characters |
| `state` | `text` | no | one of `set`, `reached`, `not-reached`; default `set` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `simulation.goal_lever`

One lever allowed for a goal.

- **Entities:** [E-F23-11](../../../02-functional/f23-what-if-simulation/data/e-f23-11-goal.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `goal_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `element_record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `element_record_id` | `text` | no | 1 to 200 characters |
| `min_percent` | `numeric(19,6)` | no | - |
| `max_percent` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.goal`](#simulationgoal) (`id`), deleted with it | `goal_id` | - |
| unique | `goal_id`, `position` | The goal lever rows of one goal, in order |

### `simulation.impact_result`

An area's result against the baseline.

- **Entities:** [E-F23-05](../../../02-functional/f23-what-if-simulation/data/e-f23-05-impact-result.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `simulation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `area` | `text` | no | 1 to 200 characters |
| `measure` | `text` | no | 1 to 10,000 characters; BR-F23-05 |
| `range_low` | `numeric(19,6)` | yes | - |
| `range_high` | `numeric(19,6)` | yes | - |
| `baseline_value` | `numeric(19,6)` | no | - |
| `scenario_value` | `numeric(19,6)` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.simulation_run`](#simulationsimulation_run) (`id`), deleted with it | `simulation_run_id` | - |
| unique | `simulation_run_id`, `position` | The impact result rows of one simulation run, in order |

### `simulation.scenario`

A named set of changes.

- **Entities:** [E-F23-02](../../../02-functional/f23-what-if-simulation/data/e-f23-02-scenario.md)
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
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account) |
| `horizon_months` | `integer` | no | BR-F23-03, BR-F23-09 |
| `readers` | `text[]` | no | 200 values at most; default `{}`; BR-F23-03, BR-F23-09; proposed |
| `built_by` | `text` | no | one of `person`, `ai-assistant` |
| `name` | `text` | no | 1 to 200 characters |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `simulation.scenario_change`

One element changed.

- **Entities:** [E-F23-03](../../../02-functional/f23-what-if-simulation/data/e-f23-03-scenario-change.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scenario_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `element_record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `element_record_id` | `text` | no | 1 to 200 characters |
| `change_percent` | `numeric(19,6)` | no | BR-F23-07 |
| `starts_on` | `date` | no | BR-F23-07 |
| `range_percent` | `numeric(19,6)` | no | BR-F23-07 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`), deleted with it | `scenario_id` | - |
| unique | `scenario_id`, `position` | The scenario change rows of one scenario, in order |

### `simulation.scenario_comment`

A comment on a scenario.

- **Entities:** [E-F23-10](../../../02-functional/f23-what-if-simulation/data/e-f23-10-scenario-comment.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `scenario_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `text` | `text` | no | 1 to 10,000 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`), deleted with it | `scenario_id` | - |
| unique | `scenario_id`, `position` | The scenario comment rows of one scenario, in order |

### `simulation.sensitivity`

Inputs ranked by effect.

- **Entities:** [E-F23-06](../../../02-functional/f23-what-if-simulation/data/e-f23-06-sensitivity.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `simulation_run_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `input_record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `input_record_id` | `text` | no | 1 to 200 characters |
| `effect_percent` | `numeric(19,6)` | no | BR-F23-08 |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.simulation_run`](#simulationsimulation_run) (`id`), deleted with it | `simulation_run_id` | - |
| unique | `simulation_run_id`, `position` | The sensitivity rows of one simulation run, in order |

### `simulation.simulation_run`

One run of a scenario.

- **Entities:** [E-F23-04](../../../02-functional/f23-what-if-simulation/data/e-f23-04-simulation-run.md)
- **Kind:** `entry`
- **Database:** company
- **Service user may:** read, add

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `added_at` | `timestamptz` | no | default `now()` |
| `added_by` | `uuid` | yes | the user, the key of identity.user_account; empty when the service adds it by itself |
| `scenario_id` | `uuid` | no | - |
| `data_on` | `date` | no | BR-F23-04 |
| `draws` | `integer` | no | BR-F23-04; proposed |
| `state` | `text` | no | one of `done`, `stopped`; default `done`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`) | `scenario_id` | - |
| index | `scenario_id`, `data_on`, `id` | The simulation run rows of one scenario, by date, and the deletion of that record |
| index | `data_on`, `id` | The simulation run list by date, page by page |

### `simulation.valuation`

A valuation of the company or of a non-profit's net assets at a date: its basis, its purpose, its methods and assumptions, and its range (D542).

- **Entities:** [E-F23-17](../../../02-functional/f23-what-if-simulation/data/e-f23-17-valuation.md)
- **Kind:** `document`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Frozen:** it changes freely only while it is `draft`
- **Check:** `num_nonnulls(forecast_version_id, scenario_id) = 1`, based on: one of 2 kinds of records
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
| `forecast_version_id` | `uuid` | yes | - |
| `scenario_id` | `uuid` | yes | - |
| `purpose` | `text` | no | one of `funding-round`, `sale`, `gift`, `internal`; default `internal`; a value of the list |
| `valuation_on` | `date` | no | default `current_date`; not in the future |
| `author_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `state` | `text` | no | one of `draft`, `issued`, `discarded`, `superseded`; default `draft` |
| `owner_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `funding_round_id` | `uuid` | yes | the id of [`legal.funding_round`](legal.md#legalfunding_round) |
| `s3_url` | `text` | yes | check `s3_url ~ '^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$' and char_length(s3_url) <= 2048`; valuation exported as a document, in the bucket of the company, and no other: row-level security refuses it. Never sent to a browser: the service checks the rights, then signs a short link. Empty until the file exists |
| `file_size_bytes` | `bigint` | yes | 0 or more |
| `file_sha256` | `text` | yes | check `file_sha256 ~ '^[0-9a-f]{64}$'`; to check that the file was not changed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`simulation.forecast_version`](#simulationforecast_version) (`id`) | `forecast_version_id` | - |
| foreign key to [`simulation.scenario`](#simulationscenario) (`id`) | `scenario_id` | - |
| index, where `forecast_version_id is not null` | `forecast_version_id`, `valuation_on`, `id` | The valuation rows of one forecast version, by date, and the deletion of that record |
| index, where `scenario_id is not null` | `scenario_id`, `valuation_on`, `id` | The valuation rows of one scenario, by date, and the deletion of that record |
| index | `purpose`, `valuation_on`, `id` | The valuation rows filtered by purpose, by date |
| index | `state`, `valuation_on`, `id` | The valuation rows filtered by state, by date |
| index | `author_id`, `valuation_on`, `id` | The valuation rows of one author, by date |
| index | `valuation_on`, `id` | The valuation list by date, page by page |

### `simulation.valuation_assumption`

One assumption of a valuation with its source.

- **Entities:** [E-F23-17](../../../02-functional/f23-what-if-simulation/data/e-f23-17-valuation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `valuation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `label` | `text` | no | 1 to 200 characters |
| `value` | `numeric(19,6)` | no | - |
| `source` | `text` | no | 1 to 200 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.valuation`](#simulationvaluation) (`id`), deleted with it | `valuation_id` | - |
| unique | `valuation_id`, `position` | The valuation assumption rows of one valuation, in order |

### `simulation.valuation_method`

One method with its three values.

- **Entities:** [E-F23-17](../../../02-functional/f23-what-if-simulation/data/e-f23-17-valuation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `valuation_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `method` | `text` | no | 1 to 200 characters |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `low_value` | `numeric(19,4)` | no | - |
| `central_value` | `numeric(19,4)` | no | check `central_value >= low_value` |
| `high_value` | `numeric(19,4)` | no | check `high_value >= central_value` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`simulation.valuation`](#simulationvaluation) (`id`), deleted with it | `valuation_id` | - |
| unique | `valuation_id`, `position` | The valuation method rows of one valuation, in order |

### `simulation.sector_driver`

A driver a sector pack adds, with its formula and data source.

- **Entities:** [E-F23-14](../../../02-functional/f23-what-if-simulation/data/e-f23-14-sector-driver.md)
- **Kind:** `reference`
- **Database:** installation
- **Service user may:** read

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `pack_version` | `text` | no | 1 to 64 characters; the version of the product or of the pack that brings the row |
| `sector` | `text` | no | 1 to 200 characters; a sector pack; proposed |
| `name` | `text` | no | 1 to 200 characters |
| `formula` | `text` | no | 1 to 200 characters |
| `source` | `text` | yes | 1 to 200 characters; a record type |
| `target` | `integer` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `name`, `pack_version` | One sector driver by its pack version, and no second one with it |

---

⬅️ [Shop](shop.md) · ⬆️ [Up](README.md) · ➡️ [Stock](stock.md)
