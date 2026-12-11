🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-01 Transport order

# 🗃️ E-SC07-01 Transport order

**Status:** ✅ specified

## Purpose

A load to move.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client, lane | records | yes | - | - | Acme, Lyon to Lille | no | no |
| goods, weight, pallets | text, kg, number | yes | > 0 | - | 12 t, 26 | no | no |
| state | quoted, ordered, planned, delivered, billed | yes | - | quoted | delivered | no | no |

## Relations

Its table is [`sc07.transport_order`](../../../03-technical/data-model/tables/sc07.md#sc07transport_order).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [`sc07.lane`](../../../03-technical/data-model/tables/sc07.md#sc07lane)
- **Referred to by:** [E-SC07-13 Transport invoice line](e-sc07-13-transport-invoice-line.md),
  [E-SC07-12 Charter](e-sc07-12-charter.md), [E-SC07-05 Consignment note](e-sc07-05-consignment-note.md),
  [E-SC07-09 Dangerous goods declaration](e-sc07-09-dangerous-goods-declaration.md),
  [E-SC07-16 Proof of delivery](e-sc07-16-proof-of-delivery.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Quoted : UC-SC07-01
  Quoted --> Ordered : UC-SC07-01
  Ordered --> Planned : UC-SC07-01
  Planned --> Delivered : UC-SC07-01
  Delivered --> Billed : UC-SC07-01
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC07-01](../use-cases/01-orders-and-planning/uc-sc07-01-quote-and-take-transport-orders.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC07-02 Trip](e-sc07-02-trip.md)
