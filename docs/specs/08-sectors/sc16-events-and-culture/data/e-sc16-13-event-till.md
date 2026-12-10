🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-13 Event till

# 🗃️ E-SC16-13 Event till

**Status:** ✅ specified

## Purpose

A bar or shop till at the event.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| event, kind, licence | records | yes | BR-SC16-13 | - | Jazz Night, bar, temporary | no | no |

## Relations

Its table is [`pos.point_of_sale`](../../../03-technical/data-model/tables/pos.md#pospoint_of_sale).

- **Refers to:**
  [E-F6-08 Sales price list](../../../02-functional/f06-customers-and-sales/data/e-f06-08-sales-price-list.md)
  (optional), [E-F7-30 Item category](../../../02-functional/f07-purchasing-and-stock/data/e-f07-30-item-category.md)
  (optional)
- **Lists it holds:** category, pricelist
- **Referred to by:**
  [E-F10-03 Point of sale order](../../../02-functional/f10-point-of-sale/data/e-f10-03-point-of-sale-order.md),
  [E-F10-21 Table QR code](../../../02-functional/f10-point-of-sale/data/e-f10-21-table-qr-code.md),
  [E-F10-22 Takeaway order](../../../02-functional/f10-point-of-sale/data/e-f10-22-takeaway-order.md),
  [E-F10-02 Till session](../../../02-functional/f10-point-of-sale/data/e-f10-02-till-session.md),
  [E-SC17-01 Cabin](../../sc17-beauty-and-wellness/data/e-sc17-01-cabin.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : UC-SC16-12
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

- [UC-SC16-12](../use-cases/04-on-site/uc-sc16-12-run-bars-and-merchandise.md)

## Open questions

None.

---

⬅️ [E-SC16-12 Stand](e-sc16-12-stand.md) · ⬆️ [Up](README.md) · ➡️ [E-SC16-14 Safety file](e-sc16-14-safety-file.md)
