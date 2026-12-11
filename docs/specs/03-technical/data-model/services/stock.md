🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📦 Stock

# 📦 Stock

**Status:** ✅ specified

Items, locations, lots and movements. Schema `stock`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F7-04 Transfer](../../../02-functional/f07-purchasing-and-stock/data/e-f07-04-transfer.md) | `transfer` | document | company | - | `item`, `lot`, `location`, `carrier`, `purchasing.supplier`, `sales.customer` | Frozen once done. Lines are child rows; each line moved becomes a stock move |
| [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) | `item` | record | company | - | `item_category` | Sold, bought and stocked: one table |
| [E-F7-07 Location](../../../02-functional/f07-purchasing-and-stock/data/e-f07-07-location.md) | `location` | record | company | - | `warehouse` | Belongs to a warehouse |
| [E-F7-08 Route](../../../02-functional/f07-purchasing-and-stock/data/e-f07-08-route.md) | `route` | setting | company | - | - | - |
| [E-F7-09 Reordering rule](../../../02-functional/f07-purchasing-and-stock/data/e-f07-09-reordering-rule.md) | `reordering_rule` | record | company | - | `item`, `location` | - |
| [E-F7-10 Lot or serial](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md) | `lot` | record | company | - | `item` | Moves are the stock moves of transfers |
| [E-F7-11 Stock count](../../../02-functional/f07-purchasing-and-stock/data/e-f07-11-stock-count.md) | `stock_count` | document | company | - | `location`, `item` | Frozen once applied. Lines are child rows |
| [E-F7-12 Landed cost](../../../02-functional/f07-purchasing-and-stock/data/e-f07-12-landed-cost.md) | `landed_cost` | record | company | - | `purchasing.supplier_invoice`, `transfer` | Only state is Active: no freeze point stated |
| [E-F7-14 Repair order](../../../02-functional/f07-purchasing-and-stock/data/e-f07-14-repair-order.md) | `repair_order` | record | company | - | `item`, `lot` | Warranty holds the repair order |
| [E-F7-18 Eco-contribution scale](../../../02-functional/f07-purchasing-and-stock/data/e-f07-18-eco-contribution-scale.md) | `eco_contribution_scale` | record | company | - | - | Seeded from a published scale; the company adds its own rows |
| [E-F7-19 Safety data sheet](../../../02-functional/f07-purchasing-and-stock/data/e-f07-19-safety-data-sheet.md) | `safety_data_sheet` | record | company | - | `item` | One current per item; older ones superseded |
| [E-F7-21 Demand forecast](../../../02-functional/f07-purchasing-and-stock/data/e-f07-21-demand-forecast.md) | `demand_forecast` | computed | company | - | `item`, `location` | - |
| [E-F7-22 Delivery note](../../../02-functional/f07-purchasing-and-stock/data/e-f07-22-delivery-note.md) | `delivery_note` | document | company | - | `purchasing.supplier`, `sales.customer`, `purchasing.purchase_order`, `sales.sales_order`, `transfer`, `item`, `lot`, `purchasing.edi_message` | Overlaps transfer. Partner and order are polymorphic: supplier or customer |
| [E-F7-23 Stock owner](../../../02-functional/f07-purchasing-and-stock/data/e-f07-23-stock-owner.md) | `stock_owner` | record | company | - | `item`, `lot`, `location`, `purchasing.supplier`, `sales.customer` | Consigned goods. Owner is a supplier or a customer |
| [E-F7-24 Periodic count](../../../02-functional/f07-purchasing-and-stock/data/e-f07-24-periodic-count.md) | `periodic_count` | document | company | - | `accounting.fiscal_period`, `stock_count`, `accounting.journal_entry` | Frozen once posted; a late invoice reverses it |
| [E-F7-25 Packaging deposit](../../../02-functional/f07-purchasing-and-stock/data/e-f07-25-packaging-deposit.md) | `packaging_deposit` | record | company | - | `sales.customer`, `purchasing.supplier`, `item`, `delivery_note` | Party is a customer or a supplier |
| [E-F7-27 Slotting proposal](../../../02-functional/f07-purchasing-and-stock/data/e-f07-27-slotting-proposal.md) | `slotting_proposal` | record | company | - | `item`, `location`, `transfer` | From and to location both hold a location |
| [E-F7-28 Warehouse](../../../02-functional/f07-purchasing-and-stock/data/e-f07-28-warehouse.md) | `warehouse` | record | company | - | - | A building that holds locations |
| [E-F7-29 Stock move](../../../02-functional/f07-purchasing-and-stock/data/e-f07-29-stock-move.md) | `stock_move` | entry | company | - | `transfer`, `item`, `lot`, `location` | Never changed: a correction is a move in the opposite direction |
| [E-F7-30 Item category](../../../02-functional/f07-purchasing-and-stock/data/e-f07-30-item-category.md) | `item_category` | record | company | - | `item_category` | Holds the costing method and the valuation mode |
| [E-F7-31 Carrier](../../../02-functional/f07-purchasing-and-stock/data/e-f07-31-carrier.md) | `carrier` | record | company | - | - | Who transports a transfer |

## Tables that no entity page describes yet

Needed by the entities above. These are assumptions (TKT-8): the entity page is written before the ticket that builds
the table.

| Table | Kind | Holds | Why |
|---|---|---|---|
| `stock_level` | computed | The quantity of an item, a lot and a location now, changed in the transaction of each move | No list may add up every move since the start |

---

⬅️ [Simulation](simulation.md) · ⬆️ [Up](README.md) · ➡️ [Plugin store](store.md)
