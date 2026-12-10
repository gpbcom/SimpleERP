🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🛒 Sales

# 🛒 Sales

**Status:** ✅ specified

Customers, quotes, orders, invoices and payments. Schema `sales`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md) | `customer` | record | company | - | `price_list` | Contacts are [E-F5-18](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) rows holding the customer. Reminder profile has no page |
| [E-F6-02 Opportunity](../../../02-functional/f06-customers-and-sales/data/e-f06-02-opportunity.md) | `opportunity` | record | company | - | `customer`, `partner` | Partner holds the registration ([E-F6-23](../../../02-functional/f06-customers-and-sales/data/e-f06-23-partner.md) relations) |
| [E-F6-03 Quote](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md) | `quote` | document | company | - | `customer`, `stock.item` | Frozen once sent. Page has no customer field: assumed from the purpose |
| [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md) | `sales_order` | record | company | - | `customer`, `quote`, `frame_contract` | Progress and state change. Page has no customer field: assumed |
| [E-F6-05 Invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md) | `invoice` | document | company | - | `customer`, `sales_order` | Frozen once issued; credit note is a kind. No customer or order field: assumed. Lifecycle mixes e-invoicing |
| [E-F6-06 Customer payment](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md) | `customer_payment` | entry | company | - | `customer`, `invoice` | Refund is a new row. Matched invoices are allocation rows. No customer field: assumed |
| [E-F6-07 Subscription contract](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md) | `subscription_contract` | record | company | - | `customer`, `stock.item` | Lines are rows of a child table |
| [E-F6-08 Sales price list](../../../02-functional/f06-customers-and-sales/data/e-f06-08-sales-price-list.md) | `price_list` | record | company | - | - | - |
| [E-F6-09 Rental](../../../02-functional/f06-customers-and-sales/data/e-f06-09-rental.md) | `rental` | record | company | - | `customer`, `stock.item`, `stock.lot` | Product with serial. Page names no renter: assumed customer |
| [E-F6-10 Rate plan and meter](../../../02-functional/f06-customers-and-sales/data/e-f06-10-rate-plan-and-meter.md) | `rate_plan` | record | company | - | - | Readings are append-only rows of a child table |
| [E-F6-11 Timeline entry](../../../02-functional/f06-customers-and-sales/data/e-f06-11-timeline-entry.md) | `timeline_entry` | entry | company | - | `customer` | The shown record is a polymorphic id, not a foreign key |
| [E-F6-12 Credit limit](../../../02-functional/f06-customers-and-sales/data/e-f06-12-credit-limit.md) | `credit_limit` | record | company | - | `customer`, `sales_order` | Merged with [E-SC15-12](../../../08-sectors/sc15-wholesale-and-distribution/data/e-sc15-12-credit-limit.md). Held orders are rows holding the order |
| [E-F6-13 Public buyer setting](../../../02-functional/f06-customers-and-sales/data/e-f06-13-public-buyer-setting.md) | `public_buyer_setting` | setting | company | - | `customer` | One per public customer |
| [E-F6-14 Funder agreement](../../../02-functional/f06-customers-and-sales/data/e-f06-14-funder-agreement.md) | `funder_agreement` | record | company | - | `customer` | Beneficiary and funder both point to customers |
| [E-F6-15 Pro-forma invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-15-pro-forma-invoice.md) | `pro_forma_invoice` | document | company | - | `quote`, `sales_order` | Own PF range, never an accounting entry. Source is a quote or an order |
| [E-F6-16 Instalment plan](../../../02-functional/f06-customers-and-sales/data/e-f06-16-instalment-plan.md) | `instalment_plan` | record | company | - | `customer`, `invoice` | - |
| [E-F6-17 Invoice dispute](../../../02-functional/f06-customers-and-sales/data/e-f06-17-invoice-dispute.md) | `invoice_dispute` | record | company | - | `invoice` | - |
| [E-F6-18 Commission plan and target](../../../02-functional/f06-customers-and-sales/data/e-f06-18-commission-plan-and-target.md) | `commission_plan` | record | company | - | - | Targets and tiers are child rows |
| [E-F6-19 Commission line](../../../02-functional/f06-customers-and-sales/data/e-f06-19-commission-line.md) | `commission_line` | record | company | - | `identity.user_account`, `invoice`, `commission_plan`, `partner` | Reversals are new rows, but the statement status changes |
| [E-F6-20 Lead](../../../02-functional/f06-customers-and-sales/data/e-f06-20-lead.md) | `lead` | record | company | - | `customer`, `marketing.contact`, `marketing.post`, `marketing.social_message`, `marketing.landing_page`, `opportunity`, `partner` | Contact page also names the lead: only the lead holds the id |
| [E-F6-21 Payment reminder](../../../02-functional/f06-customers-and-sales/data/e-f06-21-payment-reminder.md) | `payment_reminder` | record | company | - | `invoice`, `customer`, `invoice_dispute`, `instalment_plan`, `formal_notice` | Paused and resumed, so not an entry |
| [E-F6-22 Formal notice](../../../02-functional/f06-customers-and-sales/data/e-f06-22-formal-notice.md) | `formal_notice` | document | company | - | `customer`, `invoice` | Sent once, then frozen. Hand-over is written once |
| [E-F6-23 Partner](../../../02-functional/f06-customers-and-sales/data/e-f06-23-partner.md) | `partner` | record | company | - | `commission_plan` | Portal user is an [E-F1-17](../../../02-functional/f01-administration/data/e-f01-17-portal-account.md) row holding the partner |
| [E-F6-24 Company identifier](../../../02-functional/f06-customers-and-sales/data/e-f06-24-company-identifier.md) | `company_identifier` | record | company | - | `customer`, `purchasing.supplier`, `partner` | Holds the company it identifies: customer, supplier or partner |
| [E-F6-25 Frame contract](../../../02-functional/f06-customers-and-sales/data/e-f06-25-frame-contract.md) | `frame_contract` | record | company | - | `customer`, `price_list`, `stock.item` | Orders hold the contract. Called-off quantity moves |
| [E-F6-26 Solvency report](../../../02-functional/f06-customers-and-sales/data/e-f06-26-solvency-report.md) | `solvency_report` | record | company | - | `customer`, `company_identifier`, `credit_limit` | Asked again on the same row when the provider fails |
| [E-F6-27 Warranty](../../../02-functional/f06-customers-and-sales/data/e-f06-27-warranty.md) | `warranty` | record | company | - | `sales_order`, `customer`, `stock.repair_order`, `invoice`, `stock.item`, `stock.delivery_note` | Order line is a child row of the order. Credit note is an invoice kind |

## Tables that no entity page describes yet

Needed by the entities above. These are assumptions (TKT-8): the entity page is written before the ticket that builds
the table.

| Table | Kind | Holds | Why |
|---|---|---|---|
| `reminder_profile` | setting | When and how unpaid invoices are reminded | [E-F6-01](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md) names it |

---

⬅️ [RAG](rag.md) · ⬆️ [Up](README.md) · ➡️ [Shop](shop.md)
