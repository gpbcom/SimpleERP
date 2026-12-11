🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-09 Rental

# 🗃️ E-F6-09 Rental

**Status:** ✅ specified

## Purpose

A rental of an item for a period.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| renter | customer record (E-F6-01) | yes | a customer of the company | - | Maçonnerie Roux | no | no |
| item | product with serial (E-F7-10) | yes | BR-F6-09 | - | Scaffold S-12 | no | no |
| period | dates | yes | not overlapping another rental of the item (BR-F6-09) | - | 1 to 5 Dec | no | no |
| price | amount excl. VAT | yes | the published rate of the price list for the period | computed | 240.00 EUR | no | no |
| returned on | date | when Returned | not before the pick-up | - | 2026-12-05 | no | no |
| order | order (E-F6-04) | no | an order of the same customer | - | O-2026-0090 | no | no |
| state | Booked, Picked up, Returned, Late, Cancelled | yes | the lifecycle below | Booked | Returned | no | no |

## Relations

Its table is [`sales.rental`](../../../03-technical/data-model/tables/sales.md#salesrental).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ RENTAL : rents
  LOT_OR_SERIAL ||--o{ RENTAL : rented_in
  ORDER |o--o{ RENTAL : billed_with
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-04 Order](e-f06-04-order.md)
- [E-F7-10 Lot or serial](../../f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md): the rented serial.

## Lifecycle

```mermaid
stateDiagram-v2
  state "Picked up" as PickedUp
  [*] --> Booked : the rental is booked, UC-F6-15
  Booked --> PickedUp : the item leaves, UC-F6-15
  Booked --> Cancelled : cancelled before pick-up, UC-F6-15
  PickedUp --> Returned : the item comes back in time, UC-F6-15
  PickedUp --> Late : the end of the period passes without a return, BR-F6-09
  Late --> Returned : the item comes back late and the extra days are billed, UC-F6-15
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F6-15](../use-cases/05-benchmark-additions/uc-f06-15-rent-out-equipment.md)

## Open questions

None.

---

⬅️ [E-F6-08 Sales price list](e-f06-08-sales-price-list.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-10 Rate plan and meter](e-f06-10-rate-plan-and-meter.md)
