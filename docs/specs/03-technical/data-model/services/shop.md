🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🛍️ Shop

# 🛍️ Shop

**Status:** ✅ specified

The online shop. Schema `shop`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F11-01 Website](../../../02-functional/f11-online-shop/data/e-f11-01-website.md) | `website` | record | company | - | - | Distinct from [E-F18-01](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-01-hosted-website.md) hosted website: it holds the shop settings of a site |
| [E-F11-02 Web page](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md) | `web_page` | record | company | - | `website` | - |
| [E-F11-03 Online product](../../../02-functional/f11-online-shop/data/e-f11-03-online-product.md) | `online_product` | record | company | - | `stock.item`, `website` | - |
| [E-F11-04 Cart](../../../02-functional/f11-online-shop/data/e-f11-04-cart.md) | `cart` | record | company | - | `customer_account` | - |
| [E-F11-05 Checkout](../../../02-functional/f11-online-shop/data/e-f11-05-checkout.md) | `checkout` | document | company | - | `sales.sales_order`, `delivery_method`, `legal_page` | - |
| [E-F11-06 Payment provider](../../../02-functional/f11-online-shop/data/e-f11-06-payment-provider.md) | `payment_provider` | setting | company | - | `website`, `connectors.credential` | Key is a vault reference, never stored |
| [E-F11-07 Delivery method](../../../02-functional/f11-online-shop/data/e-f11-07-delivery-method.md) | `delivery_method` | setting | company | - | - | - |
| [E-F11-08 Withdrawal request](../../../02-functional/f11-online-shop/data/e-f11-08-withdrawal-request.md) | `withdrawal_request` | record | company | - | `sales.sales_order` | - |
| [E-F11-09 Customer account](../../../02-functional/f11-online-shop/data/e-f11-09-customer-account.md) | `customer_account` | record | company | - | `sales.customer` | - |
| [E-F11-10 Product review](../../../02-functional/f11-online-shop/data/e-f11-10-product-review.md) | `product_review` | record | company | - | `online_product`, `customer_account` | - |
| [E-F11-11 Online promotion code](../../../02-functional/f11-online-shop/data/e-f11-11-online-promotion-code.md) | `promotion_code` | record | company | - | - | - |
| [E-F11-12 Cart reminder](../../../02-functional/f11-online-shop/data/e-f11-12-cart-reminder.md) | `cart_reminder` | entry | company | - | `cart` | - |
| [E-F11-13 Channel listing](../../../02-functional/f11-online-shop/data/e-f11-13-channel-listing.md) | `channel_listing` | record | company | - | `connectors.connector`, `online_product` | - |
| [E-F11-14 Legal page](../../../02-functional/f11-online-shop/data/e-f11-14-legal-page.md) | `legal_page` | document | company | - | - | Versioned: each version frozen |
| [E-F11-15 Tracker consent](../../../02-functional/f11-online-shop/data/e-f11-15-tracker-consent.md) | `tracker_consent` | entry | company | - | - | - |
| [E-F11-16 Fraud check](../../../02-functional/f11-online-shop/data/e-f11-16-fraud-check.md) | `fraud_check` | record | company | - | `checkout` | - |
| [E-F11-17 Chargeback](../../../02-functional/f11-online-shop/data/e-f11-17-chargeback.md) | `chargeback` | record | company | - | `sales.customer_payment` | - |
| [E-F11-18 Product content](../../../02-functional/f11-online-shop/data/e-f11-18-product-content.md) | `product_content` | record | company | - | `online_product` | - |
| [E-F11-19 Product feed](../../../02-functional/f11-online-shop/data/e-f11-19-product-feed.md) | `product_feed` | record | company | - | - | - |
| [E-F11-20 Product safety information](../../../02-functional/f11-online-shop/data/e-f11-20-product-safety-information.md) | `product_safety_information` | record | company | - | `online_product` | One per online product |
| [E-F11-21 Pre-order and reservation](../../../02-functional/f11-online-shop/data/e-f11-21-pre-order-and-reservation.md) | `preorder` | record | company | - | `online_product`, `customer_account` | - |
| [E-F11-22 Punch-out session](../../../02-functional/f11-online-shop/data/e-f11-22-punch-out-session.md) | `punchout_session` | record | company | - | `sales.customer` | Order comes back as an F6 order |
| [E-F11-23 Store fulfilment](../../../02-functional/f11-online-shop/data/e-f11-23-store-fulfilment.md) | `store_fulfilment` | record | company | - | `checkout`, `stock.location` | Store is called a warehouse on the page; Location assumed |
| [E-F11-24 Donation](../../../02-functional/f11-online-shop/data/e-f11-24-donation.md) | `donation` | record | company | - | `checkout`, `customer_account`, `accounting.dedicated_fund` | - |
| [E-F11-25 Wishlist](../../../02-functional/f11-online-shop/data/e-f11-25-wishlist.md) | `wishlist` | record | company | - | `customer_account` | - |
| [E-F11-27 Country price list](../../../02-functional/f11-online-shop/data/e-f11-27-country-price-list.md) | `country_price_list` | setting | company | - | `website`, `accounting.tax_rate`, `delivery_method` | - |

---

⬅️ [Sales](sales.md) · ⬆️ [Up](README.md) · ➡️ [Simulation](simulation.md)
