🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🛍️ Shop

# 🛍️ Shop

**Status:** ✅ specified

The online shop. Schema `shop`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F11-01 Website](../../../02-functional/f11-online-shop/data/e-f11-01-website.md) | `website` | record | company | - | `theme` | The one website of SimpleERP, for every edition. Absorbs [E-F18-01](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-01-hosted-website.md) and [E-F18-18](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-18-search-settings.md) (D599) |
| [E-F11-02 Web page](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md) | `web_page` | record | company | - | `website` | Absorbs [E-F18-02](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-02-page.md) and [E-F18-13](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-13-blog-article.md) (D599); an article from an F5 post refers to `marketing.post` |
| [E-F11-03 Online product](../../../02-functional/f11-online-shop/data/e-f11-03-online-product.md) | `online_product` | record | company | - | `stock.item`, `website` | Its shop categories are links to `shop_category`, apart from the stock categories |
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
| [E-F11-28 Theme](../../../02-functional/f11-online-shop/data/e-f11-28-theme.md) | `theme` | record | company | - | `website` | Absorbs [E-F18-03](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-03-identity.md) Identity (D599). The logo is a file of the company's bucket |
| [E-F11-29 Theme block](../../../02-functional/f11-online-shop/data/e-f11-29-theme-block.md) | `theme_block` | line | company | `theme` | - | The blocks a page can use are those of its theme |
| [E-F11-30 Menu](../../../02-functional/f11-online-shop/data/e-f11-30-menu.md) | `menu` | record | company | - | `website` | One row per entry: the website, the place and the language are shared by the entries of one menu |
| [E-F11-31 Redirect](../../../02-functional/f11-online-shop/data/e-f11-31-redirect.md) | `redirect` | line | company | `website` | `web_page` | Absorbs [E-F18-14](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-14-redirect.md) (D599) |
| [E-F11-32 Shop category](../../../02-functional/f11-online-shop/data/e-f11-32-shop-category.md) | `shop_category` | record | company | - | `website`, `shop_category` | The shop's own tree, apart from the stock categories; a category that holds products is not deleted (BR-F11-31) |

---

⬅️ [Sales](sales.md) · ⬆️ [Up](README.md) · ➡️ [Simulation](simulation.md)
