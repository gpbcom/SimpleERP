🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-03 Quote

# 🗃️ E-F6-03 Quote

**Status:** ✅ specified

## Purpose

An offer to a customer, versioned, accepted or signed.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | unique; one sequence per kind of document and per year, numbered from the draft, gaps allowed (BR-F1-05, D599); kept by every version | sequence | D-2026-0001 | no | no |
| version | number | yes | 1 or more; a new version keeps the number | 1 | 2 | no | no |
| customer | customer record (E-F6-01) | yes | a customer of the company | - | Durand SA | no | no |
| opportunity | opportunity (E-F6-02) | no | an opportunity of the same customer | - | Boiler replacement | no | no |
| price list | sales price list (E-F6-08) | no | - | the customer's | Trade | no | no |
| lines | list of line rows | yes | at least one; the fields below | - | Labour 3 days, 20 % | no | yes |
| totals | excl. VAT, VAT per rate, incl. VAT | yes | BR-F6-08 | computed | 48,806.00 / 9,761.20 / 58,567.20 | no | no |
| valid until | date | yes | after the quote date | +30 days | 2026-12-10 | no | no |
| approved by | user | when To approve was needed | a manager (BR-F6-04) | - | Claire P. | yes | no |
| state | Draft, To approve, Sent, Accepted, Refused, Expired, Superseded | yes | the lifecycle below | Draft | Accepted | no | no |
| acceptance proof | click data or signature file | when Accepted | BR-F6-01 | - | - | yes | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| position | number | yes | 1 or more, in order | next | 1 | no | no |
| item | item (E-F7-06) | no | an item of the company | - | Labour | no | no |
| description | text | yes | - | the item's name | Labour 3 days | no | no |
| quantity | quantity | yes | more than 0 | 1 | 3 | no | no |
| unit | text | yes | a unit of the item | unit | day | no | no |
| unit price | amount excl. VAT | yes | the published price list unless changed | the price list's | 650.00 EUR | no | no |
| discount | percent | no | 0 to 100; above the threshold needs approval (BR-F6-04) | 0 | 5 % | no | no |
| VAT rate | percent | yes | a rate of the country pack | the item's | 20 % | no | no |
| optional | yes or no | yes | an option the customer may leave out (UC-F6-04) | no | no | no | no |
| line total | amount excl. VAT | yes | quantity times unit price less the discount | computed | 1,852.50 EUR | no | no |

## Relations

Its table is [`sales.quote`](../../../03-technical/data-model/tables/sales.md#salesquote).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ QUOTE : receives
  OPPORTUNITY ||--o{ QUOTE : leads_to
  QUOTE ||--|{ QUOTE_LINE : holds
  QUOTE ||--o| ORDER : becomes
  QUOTE ||--o{ PRO_FORMA_INVOICE : priced_by
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-02 Opportunity](e-f06-02-opportunity.md)
- [E-F6-04 Order](e-f06-04-order.md): the accepted quote becomes it.
- [E-F6-15 Pro-forma invoice](e-f06-15-pro-forma-invoice.md): may be made from a quote.
- [E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md): the item of a line.

## Lifecycle

```mermaid
stateDiagram-v2
  state "To approve" as ToApprove
  [*] --> Draft : the sales person creates the quote, UC-F6-03
  Draft --> ToApprove : the discount is above the threshold or the margin below the floor, BR-F6-04
  Draft --> Sent : sent by email or by a portal link, UC-F6-03
  ToApprove --> Sent : the manager approves, BR-F6-04
  ToApprove --> Draft : the manager refuses with a reason, UC-F6-03
  Sent --> Accepted : the customer accepts or signs, UC-F6-04, BR-F6-01
  Sent --> Refused : the customer refuses with a reason, UC-F6-04
  Sent --> Expired : the valid until date passes, UC-F6-04
  Sent --> Superseded : a new version is sent, UC-F6-03
  Accepted --> [*] : it becomes an order, UC-F6-05
  Refused --> [*] : the opportunity is updated, UC-F6-04
  Expired --> [*] : a new quote is made if wanted, UC-F6-04
  Superseded --> [*] : kept with its versions, UC-F6-03
```

## Indexes and search

By number, customer, date.

## Retention

Invoices and accounting documents 10 years (Code de commerce L123-22); leads 3 years after the last contact
(CNIL). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F6-03](../use-cases/01-lead-to-quote/uc-f06-03-create-and-send-a-quote.md)
- [UC-F6-04](../use-cases/02-quote-to-order/uc-f06-04-accept-or-sign-a-quote.md)
- [UC-F6-11](../use-cases/02-quote-to-order/uc-f06-11-use-the-customer-portal.md)
- [UC-F11-27 Request a quote or punch out from a buyer's system](../../f11-online-shop/use-cases/09-pre-orders-and-b2b-buying/uc-f11-27-request-a-quote-or-punch-out-from-a-buyers-system.md)

## Open questions

None.

---

⬅️ [E-F6-02 Opportunity](e-f06-02-opportunity.md) · ⬆️ [Up](README.md) · ➡️ [E-F6-04 Order](e-f06-04-order.md)
