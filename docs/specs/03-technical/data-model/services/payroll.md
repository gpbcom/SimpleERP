🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 💰 Payroll

# 💰 Payroll

**Status:** ✅ specified

Payslips, pay runs and declarations. Schema `payroll`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F13-01 Payroll establishment](../../../02-functional/f13-payroll/data/e-f13-01-payroll-establishment.md) | `payroll_establishment` | setting | company | - | `platform.company_site`, `payroll.agreement_family`, `accounting.account` | - |
| [E-F13-02 Employee pay profile](../../../02-functional/f13-payroll/data/e-f13-02-employee-pay-profile.md) | `pay_profile` | record | company | - | `hr.employee` | - |
| [E-F13-03 Pay input](../../../02-functional/f13-payroll/data/e-f13-03-pay-input.md) | `pay_input` | record | company | - | `hr.employee` | - |
| [E-F13-04 Payslip line](../../../02-functional/f13-payroll/data/e-f13-04-payslip-line.md) | `payslip_line` | line | company | `payslip` | - | - |
| [E-F13-05 Withholding rate](../../../02-functional/f13-payroll/data/e-f13-05-withholding-rate.md) | `withholding_rate` | record | company | - | `hr.employee` | - |
| [E-F13-06 Pay run](../../../02-functional/f13-payroll/data/e-f13-06-pay-run.md) | `pay_run` | record | company | - | `payroll_establishment` | - |
| [E-F13-07 Payslip](../../../02-functional/f13-payroll/data/e-f13-07-payslip.md) | `payslip` | document | company | - | `hr.employee`, `pay_run` | - |
| [E-F13-08 Pay transfer](../../../02-functional/f13-payroll/data/e-f13-08-pay-transfer.md) | `pay_transfer` | document | company | - | `pay_run`, `hr.employee` | - |
| [E-F13-09 Social declaration](../../../02-functional/f13-payroll/data/e-f13-09-social-declaration.md) | `social_declaration` | document | company | - | - | - |
| [E-F13-10 Correction](../../../02-functional/f13-payroll/data/e-f13-10-correction.md) | `pay_correction` | entry | company | - | `hr.employee` | - |
| [E-F13-11 Contribution payment](../../../02-functional/f13-payroll/data/e-f13-11-contribution-payment.md) | `contribution_payment` | record | company | - | - | - |
| [E-F13-12 Payroll entry](../../../02-functional/f13-payroll/data/e-f13-12-payroll-entry.md) | `payroll_entry` | document | company | - | `pay_run`, `accounting.account` | Staging entry for accounting; not [E-F8-03](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md), which is the posted journal entry |
| [E-F13-13 Sick leave](../../../02-functional/f13-payroll/data/e-f13-13-sick-leave.md) | `sick_leave` | record | company | - | `hr.employee` | - |
| [E-F13-14 End-of-contract file](../../../02-functional/f13-payroll/data/e-f13-14-end-of-contract-file.md) | `end_of_contract_file` | document | company | - | `hr.employee` | - |
| [E-F13-15 Yearly payroll report](../../../02-functional/f13-payroll/data/e-f13-15-yearly-payroll-report.md) | `yearly_payroll_report` | document | company | - | - | - |
| [E-F13-16 Rate set](../../../02-functional/f13-payroll/data/e-f13-16-rate-set.md) | `payroll_rate_set` | reference | installation | - | - | Rates and ceilings from the country pack |
| [E-F13-17 Scheme membership](../../../02-functional/f13-payroll/data/e-f13-17-scheme-membership.md) | `scheme_membership` | record | company | - | `pay_profile`, `health_or_provident_scheme` | The scheme is [E-F13-32](../../../02-functional/f13-payroll/data/e-f13-32-health-or-provident-scheme.md) |
| [E-F13-18 Special pay regime](../../../02-functional/f13-payroll/data/e-f13-18-special-pay-regime.md) | `special_pay_regime` | record | company | - | `pay_profile` | - |
| [E-F13-19 Garnishment](../../../02-functional/f13-payroll/data/e-f13-19-garnishment.md) | `garnishment` | record | company | - | `pay_profile` | - |
| [E-F13-20 Pay advance](../../../02-functional/f13-payroll/data/e-f13-20-pay-advance.md) | `pay_advance` | record | company | - | `pay_profile`, `payslip` | - |
| [E-F13-21 Profit-sharing year](../../../02-functional/f13-payroll/data/e-f13-21-profit-sharing-year.md) | `profit_sharing_year` | record | company | - | `accounting.fiscal_period` | - |
| [E-F13-22 Leave pay valuation](../../../02-functional/f13-payroll/data/e-f13-22-leave-pay-valuation.md) | `leave_pay_valuation` | record | company | - | `pay_profile`, `hr.time_off_request` | - |
| [E-F13-23 Agreement family](../../../02-functional/f13-payroll/data/e-f13-23-agreement-family.md) | `agreement_family` | reference | installation | - | - | Read from the country pack |
| [E-F13-24 Payroll cost allocation](../../../02-functional/f13-payroll/data/e-f13-24-payroll-cost-allocation.md) | `payroll_cost_allocation` | document | company | - | `pay_run`, `hr.employee`, `accounting.analytic_axis` | Frozen once posted |
| [E-F13-26 Employee benefit](../../../02-functional/f13-payroll/data/e-f13-26-employee-benefit.md) | `employee_benefit` | record | company | - | `pay_profile` | - |
| [E-F13-27 Pay simulation](../../../02-functional/f13-payroll/data/e-f13-27-pay-simulation.md) | `pay_simulation` | record | company | - | `payroll.payroll_rate_set` | - |
| [E-F13-28 Posting](../../../02-functional/f13-payroll/data/e-f13-28-posting.md) | `employee_posting` | record | company | - | `hr.employee` | - |
| [E-F13-29 Days package](../../../02-functional/f13-payroll/data/e-f13-29-days-package.md) | `days_package` | record | company | - | `hr.employee` | - |
| [E-F13-30 Payroll handover](../../../02-functional/f13-payroll/data/e-f13-30-payroll-handover.md) | `payroll_handover` | record | company | - | `payroll_establishment`, `integrations.tool_connection` | - |
| [E-F13-31 Delegation hours](../../../02-functional/f13-payroll/data/e-f13-31-delegation-hours.md) | `delegation_hours` | record | company | - | `hr.employee` | - |
| [E-F13-32 Health or provident scheme](../../../02-functional/f13-payroll/data/e-f13-32-health-or-provident-scheme.md) | `health_or_provident_scheme` | record | company | - | `payroll_establishment` | Its memberships link to it; stopped, never deleted once it has members |

---

⬅️ [Onboarding](onboarding.md) · ⬆️ [Up](README.md) · ➡️ [Platform](platform.md)
