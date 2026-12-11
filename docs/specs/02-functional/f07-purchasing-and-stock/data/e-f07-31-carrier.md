🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📦 [F7 Purchasing and stock](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F7-31 Carrier

# 🗃️ E-F7-31 Carrier

**Status:** ✅ specified

## Purpose

A company that transports a transfer or a shipment: its name, its connector for rates, labels and tracking
([T12](../../../03-technical/t12-connectors-and-scrapers/README.md)) and its contact. The carrier of a transfer is
chosen when it is packed ([UC-F7-06](../use-cases/04-pick-pack-and-ship/uc-f07-06-pick-pack-and-ship.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the company | - | Colissimo | no | no |
| connector | connector of T12 | no | a connector set up for the company; none for a carrier handled by hand | - | Colissimo | no | no |
| contact | email | no | a valid email address | - | pro@carrier.example | yes | no |
| default | yes or no | yes | one default carrier at most | no | yes | no | no |
| state | Active, Archived | yes | the lifecycle below | Active | Active | no | no |

## Relations

Its table is [`stock.carrier`](../../../03-technical/data-model/tables/stock.md#stockcarrier).

```mermaid
erDiagram
  CARRIER ||--o{ TRANSFER : transports
```

- [E-F7-04 Transfer](e-f07-04-transfer.md): a delivery or a return names its carrier.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : created, UC-F7-06
  Active --> Archived : no longer used, UC-F7-06
  Archived --> Active : used again, UC-F7-06
```

## Indexes and search

By name, default and state.

## Retention

Kept as long as a transfer refers to it; an Archived carrier is kept.

## Audit

Every change, with who and when.

## Import and export

CSV export of carriers; no import, a connector is set up on its page.

## Used by

- [UC-F7-06 Pick, pack and ship](../use-cases/04-pick-pack-and-ship/uc-f07-06-pick-pack-and-ship.md)

## Open questions

None.

---

⬅️ [E-F7-30 Item category](e-f07-30-item-category.md) · ⬆️ [Up](README.md)
