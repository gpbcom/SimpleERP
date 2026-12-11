🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📚 Accounting

# 📚 Accounting

**Status:** ✅ specified

Accounts, entries, banks, taxes and closings. Schema `accounting`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F7-20 Emission factor](../../../02-functional/f07-purchasing-and-stock/data/e-f07-20-emission-factor.md) | `emission_factor` | record | company | - | `stock.item` | Seeded from a published scale; the company adds its own rows |
| [E-F8-01 Account](../../../02-functional/f08-accounting/data/e-f08-01-account.md) | `account` | record | company | - | - | Chart seeded from the country pack, then edited |
| [E-F8-02 Journal](../../../02-functional/f08-accounting/data/e-f08-02-journal.md) | `journal` | setting | company | - | - | - |
| [E-F8-03 Journal entry](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md) | `journal_entry` | document | company | - | `journal`, `account`, `tax_rate`, `analytic_plan`, `sales.customer`, `purchasing.supplier` | Frozen once posted, reversed by a new entry. Lines are the ledger lines |
| [E-F8-04 Bank line](../../../02-functional/f08-accounting/data/e-f08-04-bank-line.md) | `bank_line` | record | company | - | `bank_account` | What the bank sent never changes, only the state of its reconciliation |
| [E-F8-05 Reconciliation model](../../../02-functional/f08-accounting/data/e-f08-05-reconciliation-model.md) | `reconciliation_model` | setting | company | - | - | - |
| [E-F8-06 Tax return](../../../02-functional/f08-accounting/data/e-f08-06-tax-return.md) | `tax_return` | document | company | - | - | Frozen once filed |
| [E-F8-07 Fixed asset](../../../02-functional/f08-accounting/data/e-f08-07-fixed-asset.md) | `fixed_asset` | record | company | - | - | - |
| [E-F8-08 Accounting budget](../../../02-functional/f08-accounting/data/e-f08-08-accounting-budget.md) | `accounting_budget` | record | company | - | `analytic_plan`, `account` | Overlaps [E-F8-16](../../../02-functional/f08-accounting/data/e-f08-16-budget-plan.md) budget plan |
| [E-F8-09 Expense claim](../../../02-functional/f08-accounting/data/e-f08-09-expense-claim.md) | `expense_claim` | document | company | - | `identity.user_account`, `trip` | Frozen once submitted. Category has no page |
| [E-F8-10 Fiscal period](../../../02-functional/f08-accounting/data/e-f08-10-fiscal-period.md) | `fiscal_period` | record | company | - | - | Lock dates move |
| [E-F8-11 Consolidation group](../../../02-functional/f08-accounting/data/e-f08-11-consolidation-group.md) | `consolidation_group` | setting | company | - | `platform.company` | In the database of the parent company. Members are rows (company id, ownership, mapping); their balances arrive as received balances (D599, point 4) |
| [E-F8-12 Filing partner](../../../02-functional/f08-accounting/data/e-f08-12-filing-partner.md) | `filing_partner` | setting | company | - | - | Credential is a vault handle, not an id |
| [E-F8-13 Book](../../../02-functional/f08-accounting/data/e-f08-13-book.md) | `accounting_book` | setting | company | - | - | Open, then Closed |
| [E-F8-14 Revenue schedule](../../../02-functional/f08-accounting/data/e-f08-14-revenue-schedule.md) | `revenue_schedule` | record | company | - | `sales.subscription_contract` | Merged with [E-SC14-03](../../../08-sectors/sc14-it-and-software/data/e-sc14-03-revenue-schedule.md) |
| [E-F8-15 Company card](../../../02-functional/f08-accounting/data/e-f08-15-company-card.md) | `company_card` | record | company | - | `identity.user_account`, `ai.agent` | Holder is a user or an agent |
| [E-F8-16 Budget plan](../../../02-functional/f08-accounting/data/e-f08-16-budget-plan.md) | `budget_plan` | record | company | - | - | Overlaps [E-F8-08](../../../02-functional/f08-accounting/data/e-f08-08-accounting-budget.md) |
| [E-F8-17 Client money ledger](../../../02-functional/f08-accounting/data/e-f08-17-client-money-ledger.md) | `client_money_ledger` | record | company | - | `sales.customer`, `bank_account` | Movements are journal entries. Held in a bank account of the kind client money |
| [E-F8-18 Grant](../../../02-functional/f08-accounting/data/e-f08-18-grant.md) | `grant_award` | record | company | - | `sales.customer` | Merged with [E-SC08-08](../../../08-sectors/sc08-non-profit/data/e-sc08-08-grant.md). Funder is a customer |
| [E-F8-19 Dedicated fund](../../../02-functional/f08-accounting/data/e-f08-19-dedicated-fund.md) | `dedicated_fund` | record | company | - | - | Merged with [E-SC08-14](../../../08-sectors/sc08-non-profit/data/e-sc08-14-dedicated-fund.md) |
| [E-F8-20 Volunteer contribution](../../../02-functional/f08-accounting/data/e-f08-20-volunteer-contribution.md) | `volunteer_contribution` | record | company | - | - | Hours come from F9 shifts, the rate is typed |
| [E-F8-21 Corporate tax computation](../../../02-functional/f08-accounting/data/e-f08-21-corporate-tax-computation.md) | `corporate_tax_computation` | record | company | - | `tax_return` | - |
| [E-F8-22 Annual accounts file](../../../02-functional/f08-accounting/data/e-f08-22-annual-accounts-file.md) | `annual_accounts` | document | company | - | `fiscal_period` | Frozen once approved. One per fiscal period |
| [E-F8-23 Doubtful debt provision](../../../02-functional/f08-accounting/data/e-f08-23-doubtful-debt-provision.md) | `doubtful_debt_provision` | record | company | - | `sales.invoice` | Posted as journal entries |
| [E-F8-24 Variance comment](../../../02-functional/f08-accounting/data/e-f08-24-variance-comment.md) | `variance_comment` | record | company | - | `account`, `fiscal_period` | - |
| [E-F8-25 Sustainability report](../../../02-functional/f08-accounting/data/e-f08-25-sustainability-report.md) | `sustainability_report` | document | company | - | - | Frozen once exported |
| [E-F8-26 Accountant request](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md) | `accountant_request` | record | company | - | `journal_entry` | - |
| [E-F8-27 FEC file](../../../02-functional/f08-accounting/data/e-f08-27-fec-file.md) | `fec_file` | document | company | - | `fiscal_period` | File itself is produced or imported once, then unchanged |
| [E-F8-28 Payment run](../../../02-functional/f08-accounting/data/e-f08-28-payment-run.md) | `payment_run` | document | company | - | `purchasing.supplier_invoice`, `corporate_tax_computation` | Frozen once approved. Payment orders hold the run. Merges [E-F8-32](../../../02-functional/f08-accounting/data/e-f08-32-supplier-payment.md) |
| [E-F8-29 Entry annotation](../../../02-functional/f08-accounting/data/e-f08-29-entry-annotation.md) | `entry_annotation` | record | company | - | `journal_entry` | Added to a posted entry, which stays frozen |
| [E-F8-30 Analytic plan](../../../02-functional/f08-accounting/data/e-f08-30-analytic-plan.md) | `analytic_plan` | record | company | - | - | Its analytic accounts are rows of `analytic_account` |
| [E-F8-31 Closing checklist](../../../02-functional/f08-accounting/data/e-f08-31-closing-checklist.md) | `closing_checklist` | record | company | - | `fiscal_period` | - |
| [E-F8-32 Supplier payment](../../../02-functional/f08-accounting/data/e-f08-32-supplier-payment.md) | `accounting.payment_run` | same | company | - | - | Merged into the payment run (owner answer S2-9) |
| [E-F8-33 Tax rate](../../../02-functional/f08-accounting/data/e-f08-33-tax-rate.md) | `tax_rate` | record | company | - | `account` | Seeded by the country pack, adjusted by the company |
| [E-F8-34 Loan](../../../02-functional/f08-accounting/data/e-f08-34-loan.md) | `loan` | record | company | - | `account` | Instalment entries and bank lines hold the loan |
| [E-F8-35 Remittance slip](../../../02-functional/f08-accounting/data/e-f08-35-remittance-slip.md) | `remittance_slip` | document | company | - | `bank_account`, `bank_line`, `sales.customer_payment` | Frozen once remitted; only credit status moves |
| [E-F8-36 Revaluation run](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md) | `revaluation_run` | document | company | - | `fiscal_period`, `journal_entry` | Frozen once posted |
| [E-F8-37 Cash forecast](../../../02-functional/f08-accounting/data/e-f08-37-cash-forecast.md) | `cash_forecast` | entry | company | - | - | One per night, the latest being the current one. Archived after 90 days, kept 13 months, then only its lowest point |
| [E-F8-38 Payment order](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md) | `payment_order` | document | company | - | `purchasing.supplier`, `purchasing.supplier_invoice`, `payment_run`, `bank_account` | Frozen once approved and sent |
| [E-F8-39 Entry template](../../../02-functional/f08-accounting/data/e-f08-39-entry-template.md) | `entry_template` | record | company | - | `journal`, `account` | Lines are child rows |
| [E-F8-40 Audit request](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md) | `audit_request` | record | company | - | `journal_entry`, `annual_accounts` | - |
| [E-F8-41 Lease](../../../02-functional/f08-accounting/data/e-f08-41-lease.md) | `lease` | record | company | - | `purchasing.supplier`, `accounting_book`, `fixed_asset` | - |
| [E-F8-42 Peppol participant](../../../02-functional/f08-accounting/data/e-f08-42-peppol-participant.md) | `peppol_participant` | record | company | - | `sales.customer` | Overlaps company identifier [E-F6-24](../../../02-functional/f06-customers-and-sales/data/e-f06-24-company-identifier.md) (scheme and value) |
| [E-F8-43 Trip](../../../02-functional/f08-accounting/data/e-f08-43-trip.md) | `trip` | record | company | - | `hr.employee`, `company_card` | Payment is a company card or an expense claim |
| [E-F8-44 Bank account](../../../02-functional/f08-accounting/data/e-f08-44-bank-account.md) | `bank_account` | record | company | - | `account`, `journal` | Client money is a kind of bank account. Aggregator link is a vault handle, not a column |
| [E-F8-45 Sharing consent](../../../02-functional/f08-accounting/data/e-f08-45-sharing-consent.md) | `sharing_consent` | record | company | - | `platform.company` | In the subsidiary's database: its consent to share balances with its parent (D599, point 4). Credential is a vault handle |
| [E-F8-46 Received balance](../../../02-functional/f08-accounting/data/e-f08-46-received-balance.md) | `received_balance` | record | company | - | `consolidation_group` | In the parent's database: the balance of one account of one subsidiary for one closed month. Never an entry. Stays after the subsidiary stops sharing |
| [E-F8-47 Analytic account](../../../02-functional/f08-accounting/data/e-f08-47-analytic-account.md) | `analytic_account` | record | company | - | `analytic_plan`, `analytic_account` | Code, name and parent: the accounts of a plan form a tree |
| [E-F13-25 Analytic axis](../../../02-functional/f13-payroll/data/e-f13-25-analytic-axis.md) | `analytic_axis` | line | company | `analytic_plan` | - | Its values are child rows |

## Tables that no entity page describes yet

Computed tables, which no page describes: they hold nothing a person enters.

| Table | Kind | Holds | Why |
|---|---|---|---|
| `account_balance` | computed | The total of an account per month, changed in the transaction of each posting | No statement may add up every line since the start |

---

⬆️ [Up](README.md) · ➡️ [Administration](admin.md)
