🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🧾 Till

# 🧾 Till

**Status:** ✅ specified

Tills, receipts and cards. Schema `pos`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F10-01 Point of sale](../../../02-functional/f10-point-of-sale/data/e-f10-01-point-of-sale.md) | `point_of_sale` | record | company | - | `sales.price_list` | - |
| [E-F10-02 Till session](../../../02-functional/f10-point-of-sale/data/e-f10-02-till-session.md) | `till_session` | record | company | - | `point_of_sale` | - |
| [E-F10-03 Point of sale order](../../../02-functional/f10-point-of-sale/data/e-f10-03-point-of-sale-order.md) | `pos_order` | document | company | - | `point_of_sale`, `till_session`, `sales.customer` | Never edited once paid |
| [E-F10-04 Till payment](../../../02-functional/f10-point-of-sale/data/e-f10-04-till-payment.md) | `till_payment` | entry | company | - | `pos_order`, `layaway` | - |
| [E-F10-05 Receipt](../../../02-functional/f10-point-of-sale/data/e-f10-05-receipt.md) | `receipt` | document | company | - | `pos_order` | Signature chained |
| [E-F10-06 Closure](../../../02-functional/f10-point-of-sale/data/e-f10-06-closure.md) | `pos_closure` | document | company | - | - | Signature chained |
| [E-F10-07 Till archive](../../../02-functional/f10-point-of-sale/data/e-f10-07-till-archive.md) | `till_archive` | document | company | - | - | Archive file is in object storage, the row holds period, format and check |
| [E-F10-08 Price promotion](../../../02-functional/f10-point-of-sale/data/e-f10-08-price-promotion.md) | `price_promotion` | record | company | - | `stock.item` | - |
| [E-F10-09 Combo](../../../02-functional/f10-point-of-sale/data/e-f10-09-combo.md) | `combo` | record | company | - | - | - |
| [E-F10-10 Loyalty card and gift card](../../../02-functional/f10-point-of-sale/data/e-f10-10-loyalty-card-and-gift-card.md) | `loyalty_card` | record | company | - | `sales.customer` | Also the code and the balance of an online gift card |
| [E-F10-11 Floor and table](../../../02-functional/f10-point-of-sale/data/e-f10-11-floor-and-table.md) | `dining_table` | record | company | - | - | Floor is a column of the table |
| [E-F10-12 Table booking](../../../02-functional/f10-point-of-sale/data/e-f10-12-table-booking.md) | `table_booking` | record | company | - | `dining_table` | - |
| [E-F10-13 Preparation ticket](../../../02-functional/f10-point-of-sale/data/e-f10-13-preparation-ticket.md) | `preparation_ticket` | record | company | - | `pos_order` | - |
| [E-F10-14 Point of sale device](../../../02-functional/f10-point-of-sale/data/e-f10-14-point-of-sale-device.md) | `pos_device` | line | company | `point_of_sale` | - | - |
| [E-F10-15 Till event log](../../../02-functional/f10-point-of-sale/data/e-f10-15-till-event-log.md) | `till_event` | entry | company | - | - | Signature chained |
| [E-F10-16 Age check](../../../02-functional/f10-point-of-sale/data/e-f10-16-age-check.md) | `age_check` | entry | company | - | `pos_order`, `stock.item` | - |
| [E-F10-17 Cash movement](../../../02-functional/f10-point-of-sale/data/e-f10-17-cash-movement.md) | `cash_movement` | record | company | - | `till_session`, `accounting.bank_line` | - |
| [E-F10-18 Card settlement](../../../02-functional/f10-point-of-sale/data/e-f10-18-card-settlement.md) | `card_settlement` | record | company | - | `accounting.bank_line`, `till_payment`, `till_session` | - |
| [E-F10-19 Clienteling profile](../../../02-functional/f10-point-of-sale/data/e-f10-19-clienteling-profile.md) | `clienteling_profile` | record | company | - | `sales.customer` | - |
| [E-F10-20 Tax-free form](../../../02-functional/f10-point-of-sale/data/e-f10-20-tax-free-form.md) | `tax_free_form` | document | company | - | `receipt` | - |
| [E-F10-21 Table QR code](../../../02-functional/f10-point-of-sale/data/e-f10-21-table-qr-code.md) | `table_qr_code` | record | company | - | `dining_table`, `point_of_sale` | - |
| [E-F10-22 Takeaway order](../../../02-functional/f10-point-of-sale/data/e-f10-22-takeaway-order.md) | `takeaway_order` | record | company | - | `point_of_sale`, `pos_order`, `sales.customer` | Page also lists [E-F11-09](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md); a plugin does not point to another plugin, so the core customer is used |
| [E-F10-23 Shelf label](../../../02-functional/f10-point-of-sale/data/e-f10-23-shelf-label.md) | `shelf_label` | record | company | - | `stock.item`, `stock.location`, `price_promotion` | - |
| [E-F10-24 Layaway](../../../02-functional/f10-point-of-sale/data/e-f10-24-layaway.md) | `layaway` | record | company | - | `sales.customer`, `pos_order` | - |
| [E-F11-26 Online gift card](../../../02-functional/f11-online-shop/data/e-f11-26-online-gift-card.md) | `shop.online_gift_card` | record | company | - | `pos.loyalty_card`, `customer_account` | The sale and the delivery. The code and the balance are on the card, so that a till takes it too. The buyer may have no account |

---

⬅️ [Plugins](plugins.md) · ⬆️ [Up](README.md) · ➡️ [Projects](projects.md)
