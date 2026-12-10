🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-09 Customer account

# 🗃️ E-F11-09 Customer account

**Status:** ✅ specified

## Purpose

A customer's online account.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| contact | contact | yes | - | - | J. Martin | yes | no |
| addresses | list | no | - | - | Lyon | yes | no |
| wishlist | products | no | - | - | Kettle K2 | no | no |
| consents | list with dates | no | - | - | newsletter | yes | no |

## Relations

Its table is [`shop.customer_account`](../../../03-technical/data-model/tables/shop.md#shopcustomer_account).

- **Refers to:** [E-F5-18 Contact](../../f05-social-media/data/e-f05-18-contact.md),
  [E-F6-01 Customer record](../../f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional),
  [E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** address, consent, wishlist
- **Referred to by:** [E-F11-04 Cart](e-f11-04-cart.md), [E-F11-24 Donation](e-f11-24-donation.md),
  [E-F11-26 Online gift card](e-f11-26-online-gift-card.md),
  [E-F11-21 Pre-order and reservation](e-f11-21-pre-order-and-reservation.md),
  [E-F11-10 Product review](e-f11-10-product-review.md), [E-F11-25 Wishlist](e-f11-25-wishlist.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F11-10
```

## Indexes and search

By number, date, partner.

## Retention

While the account is active, then deleted on request or after inactivity:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F11-10](../use-cases/03-after-the-order/uc-f11-10-use-the-customer-account.md)
- [UC-F11-11](../use-cases/04-special-sales/uc-f11-11-sell-b2b-online.md)

## Open questions

None.

---

⬅️ [E-F11-08 Withdrawal request](e-f11-08-withdrawal-request.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-10 Product review](e-f11-10-product-review.md)
