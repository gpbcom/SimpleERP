🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-32 Shop category

# 🗃️ E-F11-32 Shop category

**Status:** ✅ specified

## Purpose

A category of the shop's own tree, in which visitors browse the online products. The tree belongs to the website and is
apart from the stock categories of the items ([E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md)): the
stock categories serve the warehouse, the shop categories serve the shopper
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| website | link to [E-F11-01 Website](e-f11-01-website.md) | yes | an existing website | - | shop.acme.fr | no | no |
| name | text per language of the website | yes | 1 to 80 characters, unique among the siblings | - | Coats | no | no |
| parent | link to another Shop category of the same website | no | not itself, not one of its own descendants, 4 levels at most | none (top level) | Clothing | no | no |
| position | whole number | yes | 1 or more among the siblings | next free | 3 | no | no |
| address segment | text | yes | lower case letters, digits and hyphens, unique among the siblings | from the name | coats | no | no |
| image | image file in the company's bucket | no | SVG, PNG or JPEG, 100 MB at most (D597) | - | coats.jpg | no | no |
| description | text per language | no | up to 500 characters | - | Warm coats for winter | no | no |
| search title and description | text per language | no | 60 and 160 characters | generated | Coats - Acme | no | no |
| state | Visible, Hidden | yes | a hidden category and its sub-categories are not shown | Visible | Visible | no | no |

## Relations

Its table is [`shop.shop_category`](../../../03-technical/data-model/tables/shop.md#shopshop_category).

```mermaid
erDiagram
  WEBSITE ||--o{ SHOP_CATEGORY : holds
  SHOP_CATEGORY ||--o{ SHOP_CATEGORY : contains
  SHOP_CATEGORY }o--o{ ONLINE_PRODUCT : lists
```

An [E-F11-03 Online product](e-f11-03-online-product.md) lists the shop categories it appears in; a category holding
products is not deleted before they move
([BR-F11-31](../business-rules/br-f11-31-a-category-holding-products-is-not-deleted-before-they-move.md)).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Visible : marketing creates the category, UC-F11-35
  Visible --> Hidden : marketing hides it, UC-F11-35
  Hidden --> Visible : marketing shows it again, UC-F11-35
  Hidden --> [*] : marketing deletes it once no product is in it, UC-F11-35, BR-F11-31
```

## Indexes and search

By website, by parent, by position, by state.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F11-35 Manage the shop's categories](../use-cases/01-build-the-shop/uc-f11-35-manage-the-shops-categories.md)
- [UC-F11-02 Publish the catalogue](../use-cases/01-build-the-shop/uc-f11-02-publish-the-catalogue.md)
- [UC-F11-04 Browse and search the shop](../use-cases/02-shop-and-check-out/uc-f11-04-browse-and-search-the-shop.md)

## Open questions

None.

---

⬅️ [E-F11-31 Redirect](e-f11-31-redirect.md) · ⬆️ [Up](README.md)
