🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 💶 Billing

# 💶 Billing

**Status:** ✅ specified

What the paid services cost, and who pays. Schema `billing`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F19-09 Hosted invoice](../../../02-functional/f19-feature-factory/data/e-f19-09-hosted-invoice.md) | `billing.usage_invoice` | same | company | - | - | Invoice or credit note of the hosting; F22-13 is the hosted invoice. Confirm F22-13 covers feature lines |
| [E-F22-01 Cost period](../../../02-functional/f22-unified-cost-management/data/e-f22-01-cost-period.md) | `cost_period` | computed | company | - | - | - |
| [E-F22-02 Metered call record](../../../02-functional/f22-unified-cost-management/data/e-f22-02-metered-call-record.md) | `metered_call` | entry | company | - | `paid_provider`, `credit_pack` | - |
| [E-F22-03 Provider price list](../../../02-functional/f22-unified-cost-management/data/e-f22-03-provider-price-list.md) | `provider_price` | record | company | - | `paid_provider` | - |
| [E-F22-04 Paid provider](../../../02-functional/f22-unified-cost-management/data/e-f22-04-paid-provider.md) | `paid_provider` | record | company | - | - | - |
| [E-F22-05 Hosted quota](../../../02-functional/f22-unified-cost-management/data/e-f22-05-hosted-quota.md) | `hosted_quota` | record | company | - | - | One row per company, kind (AI tokens, connector calls, scraped pages, storage) and month; holds the offer version of [E-F20-12](../../../02-functional/f20-hosted-support-assistant/data/e-f20-12-support-plan.md) by number only, since the offer is not in the company database (D599) |
| [E-F22-06 Cost budget](../../../02-functional/f22-unified-cost-management/data/e-f22-06-cost-budget.md) | `cost_budget` | setting | company | - | - | Target is level-dependent (module, feature, project) |
| [E-F22-07 Cost alert](../../../02-functional/f22-unified-cost-management/data/e-f22-07-cost-alert.md) | `cost_alert` | entry | company | - | `cost_budget` | - |
| [E-F22-08 Budget approval](../../../02-functional/f22-unified-cost-management/data/e-f22-08-budget-approval.md) | `budget_approval` | entry | company | - | `cost_budget` | - |
| [E-F22-09 Allocation rule](../../../02-functional/f22-unified-cost-management/data/e-f22-09-allocation-rule.md) | `allocation_rule` | setting | company | - | - | - |
| [E-F22-10 Run estimate](../../../02-functional/f22-unified-cost-management/data/e-f22-10-run-estimate.md) | `run_estimate` | record | company | - | - | Run it belongs to is not named by a page |
| [E-F22-11 Forecast](../../../02-functional/f22-unified-cost-management/data/e-f22-11-forecast.md) | `cost_forecast` | computed | company | - | - | - |
| [E-F22-12 Invoice match](../../../02-functional/f22-unified-cost-management/data/e-f22-12-invoice-match.md) | `invoice_match` | record | company | - | `purchasing.supplier_invoice` | Provider invoice taken as a supplier invoice |
| [E-F22-13 Usage invoice](../../../02-functional/f22-unified-cost-management/data/e-f22-13-usage-invoice.md) | `usage_invoice` | document | company | - | - | Overlaps [E-F6-05](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md) and [E-F19-09](../../../02-functional/f19-feature-factory/data/e-f19-09-hosted-invoice.md) (hosted invoice) |
| [E-F22-14 Exchange rate](../../../02-functional/f22-unified-cost-management/data/e-f22-14-exchange-rate.md) | `exchange_rate` | reference | installation | - | - | ECB rates |
| [E-F22-15 Compute machine](../../../02-functional/f22-unified-cost-management/data/e-f22-15-compute-machine.md) | `compute_machine` | record | company | - | - | - |
| [E-F22-16 Savings recommendation](../../../02-functional/f22-unified-cost-management/data/e-f22-16-savings-recommendation.md) | `savings_recommendation` | record | company | - | `cost_budget` | - |
| [E-F22-17 Re-billing rule](../../../02-functional/f22-unified-cost-management/data/e-f22-17-re-billing-rule.md) | `rebilling_rule` | setting | company | - | `platform.company` | - |
| [E-F22-18 Client usage statement](../../../02-functional/f22-unified-cost-management/data/e-f22-18-client-usage-statement.md) | `client_usage_statement` | document | company | - | `rebilling_rule`, `usage_invoice` | - |
| [E-F22-19 Credit pack](../../../02-functional/f22-unified-cost-management/data/e-f22-19-credit-pack.md) | `credit_pack` | record | company | - | `paid_provider`, `cost_budget` | - |
| [E-F22-20 SaaS subscription](../../../02-functional/f22-unified-cost-management/data/e-f22-20-saas-subscription.md) | `saas_subscription` | record | company | - | `integrations.tool_connection`, `allocation_rule` | - |
| [E-F22-21 Routing rule](../../../02-functional/f22-unified-cost-management/data/e-f22-21-routing-rule.md) | `routing_rule` | setting | company | - | `ai.evaluation_question`, `savings_recommendation` | Models are child rows; could belong to ai |

---

⬅️ [Audit](audit.md) · ⬆️ [Up](README.md) · ➡️ [Competition](competition.md)
