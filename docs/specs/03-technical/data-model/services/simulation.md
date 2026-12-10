🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔮 Simulation

# 🔮 Simulation

**Status:** ✅ specified

Forecasts, scenarios and valuations. Schema `simulation`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F23-01 Baseline forecast](../../../02-functional/f23-what-if-simulation/data/e-f23-01-baseline-forecast.md) | `baseline_forecast` | computed | company | - | - | Rebuilt from history and plans |
| [E-F23-02 Scenario](../../../02-functional/f23-what-if-simulation/data/e-f23-02-scenario.md) | `scenario` | record | company | - | - | - |
| [E-F23-03 Scenario change](../../../02-functional/f23-what-if-simulation/data/e-f23-03-scenario-change.md) | `scenario_change` | line | company | `scenario` | - | Element changed is a polymorphic id |
| [E-F23-04 Simulation run](../../../02-functional/f23-what-if-simulation/data/e-f23-04-simulation-run.md) | `simulation_run` | entry | company | - | `scenario` | Run only ends once |
| [E-F23-05 Impact result](../../../02-functional/f23-what-if-simulation/data/e-f23-05-impact-result.md) | `impact_result` | line | company | `simulation_run` | - | - |
| [E-F23-06 Sensitivity](../../../02-functional/f23-what-if-simulation/data/e-f23-06-sensitivity.md) | `sensitivity` | line | company | `simulation_run` | - | - |
| [E-F23-07 Counter-measure](../../../02-functional/f23-what-if-simulation/data/e-f23-07-counter-measure.md) | `counter_measure` | line | company | `scenario` | - | - |
| [E-F23-08 Action proposal](../../../02-functional/f23-what-if-simulation/data/e-f23-08-action-proposal.md) | `action_proposal` | record | company | - | `scenario` | Created in another capability: polymorphic id |
| [E-F23-09 Change warning](../../../02-functional/f23-what-if-simulation/data/e-f23-09-change-warning.md) | `change_warning` | entry | company | - | - | - |
| [E-F23-10 Scenario comment](../../../02-functional/f23-what-if-simulation/data/e-f23-10-scenario-comment.md) | `scenario_comment` | line | company | `scenario` | - | - |
| [E-F23-11 Goal](../../../02-functional/f23-what-if-simulation/data/e-f23-11-goal.md) | `goal` | record | company | - | - | Relations empty; likely tied to a scenario |
| [E-F23-12 Financing option](../../../02-functional/f23-what-if-simulation/data/e-f23-12-financing-option.md) | `financing_option` | record | company | - | `scenario` | Simulated in a scenario |
| [E-F23-13 Driver accuracy](../../../02-functional/f23-what-if-simulation/data/e-f23-13-driver-accuracy.md) | `driver_accuracy` | record | company | - | `accounting.fiscal_period` | Month closed in F8. Recalibration chosen by a person |
| [E-F23-14 Sector driver](../../../02-functional/f23-what-if-simulation/data/e-f23-14-sector-driver.md) | `sector_driver` | reference | installation | - | - | Shipped by a sector pack |
| [E-F23-15 Budget contribution](../../../02-functional/f23-what-if-simulation/data/e-f23-15-budget-contribution.md) | `budget_contribution` | document | company | - | `hr.department`, `accounting.budget_plan`, `accounting.account` | Frozen once the owner approves the budget |
| [E-F23-16 Forecast version](../../../02-functional/f23-what-if-simulation/data/e-f23-16-forecast-version.md) | `forecast_version` | document | company | - | `accounting.fiscal_period` | Copies the figures of the baseline forecast it was made from |
| [E-F23-17 Valuation](../../../02-functional/f23-what-if-simulation/data/e-f23-17-valuation.md) | `valuation` | document | company | - | `scenario`, `forecast_version`, `legal.funding_round` | Frozen once issued. Based on a scenario or a forecast version |

---

⬅️ [Shop](shop.md) · ⬆️ [Up](README.md) · ➡️ [Stock](stock.md)
