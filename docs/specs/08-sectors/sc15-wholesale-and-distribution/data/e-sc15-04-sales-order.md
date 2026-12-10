🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-04 Sales order

# 🗃️ E-SC15-04 Sales order

**Status:** ✅ specified

## Purpose

An order from any channel.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, channel, lines | records | yes | BR-SC15-05 | - | Bistro Group, rep, 14 | no | no |
| state | held, confirmed, partly shipped, shipped | yes | BR-SC15-07 | confirmed | partly shipped | no | no |

## Relations

Its table is [`sales.sales_order`](../../../03-technical/data-model/tables/sales.md#salessales_order).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F6-25 Frame contract](../../../02-functional/f06-customers-and-sales/data/e-f06-25-frame-contract.md) (optional),
  [E-F6-03 Quote](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md) (optional),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** line
- **Referred to by:** [E-F5-12 Event ticket](../../../02-functional/f05-social-media/data/e-f05-12-event-ticket.md),
  [E-F5-22 Referral](../../../02-functional/f05-social-media/data/e-f05-22-referral.md),
  [E-F6-12 Credit limit](../../../02-functional/f06-customers-and-sales/data/e-f06-12-credit-limit.md),
  [E-F6-05 Invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md),
  [E-F6-15 Pro-forma invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-15-pro-forma-invoice.md),
  [E-F6-09 Rental](../../../02-functional/f06-customers-and-sales/data/e-f06-09-rental.md),
  [E-F6-27 Warranty](../../../02-functional/f06-customers-and-sales/data/e-f06-27-warranty.md),
  [E-SC02-14 Furniture order](../../sc02-retail/data/e-sc02-14-furniture-order.md),
  [E-SC05-17 Proof](../../sc05-manufacturing/data/e-sc05-17-proof.md), [E-SC15-14 Pallet](e-sc15-14-pallet.md),
  [E-SC15-05 Pick wave](e-sc15-05-pick-wave.md), [E-SC15-07 Return authorisation](e-sc15-07-return-authorisation.md) and
  4 others, shown on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  state "Partly shipped" as PartlyShipped
  [*] --> Confirmed : UC-SC15-04
  Confirmed --> PartlyShipped : BR-SC15-05
  PartlyShipped --> Shipped : UC-SC15-04
  Confirmed --> Held : UC-SC15-04
  Held --> Confirmed : UC-SC15-04
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC15-04](../use-cases/02-orders/uc-sc15-04-take-orders-by-edi-from-retailers.md)
- [UC-SC15-05](../use-cases/02-orders/uc-sc15-05-take-orders-on-the-road-offline.md)
- [UC-SC15-06](../use-cases/02-orders/uc-sc15-06-handle-back-orders-and-partial-deliveries.md)
- [UC-SC15-07](../use-cases/02-orders/uc-sc15-07-drop-ship-from-suppliers.md)
- [UC-SC15-15](../use-cases/05-sales-force-and-performance/uc-sc15-15-follow-margins-per-customer-product-and-rep.md)
- [UC-SC15-18](../use-cases/02-orders/uc-sc15-18-give-customers-a-b2b-portal-and-catalogue.md)
- [UC-SC15-20](../use-cases/05-sales-force-and-performance/uc-sc15-20-ask-the-assistant.md)

## Open questions

None.

---

⬅️ [E-SC15-03 Yearly agreement](e-sc15-03-yearly-agreement.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-05 Pick wave](e-sc15-05-pick-wave.md)
