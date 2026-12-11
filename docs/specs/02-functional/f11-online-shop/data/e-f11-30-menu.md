🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-30 Menu

# 🗃️ E-F11-30 Menu

**Status:** ✅ specified

## Purpose

A menu of a website: the header, the footer or the phone menu, with its entries in order. The shop link, the legal pages
and the blog are entries like any other.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| website | link to [E-F11-01 Website](e-f11-01-website.md) | yes | an existing website | - | shop.acme.fr | no | no |
| place | header, footer, phone | yes | one menu per place and language | header | header | no | no |
| language | language code | yes | one of the website's languages | fr | fr | no | no |
| entry label | text | yes | 1 to 40 characters | - | Our menu | no | no |
| entry target | link to an [E-F11-02 Web page](e-f11-02-web-page.md), a shop category ([E-F11-32](e-f11-32-shop-category.md)) or an outside address | yes | an existing page or category, never a deleted one | - | /menu | no | no |
| entry position | whole number | yes | 1 or more, unique in the menu | next free | 2 | no | no |
| state | Draft, Published | yes | - | Draft | Published | no | no |

## Relations

Its table is [`shop.menu`](../../../03-technical/data-model/tables/shop.md#shopmenu).

```mermaid
erDiagram
  WEBSITE ||--o{ MENU : has
  MENU }o--o{ WEB_PAGE : links
  MENU }o--o{ SHOP_CATEGORY : links
```

The entry label, target and position repeat for each entry: each entry is one line of the menu.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : the marketing manager creates it, UC-F11-01
  Draft --> Published : the marketing manager publishes the website, UC-F11-01
  Published --> Draft : the marketing manager edits it, UC-F11-01
```

## Indexes and search

By name, by website, by state.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F11-01 Build and design the website](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)
- [UC-F18-19 Connect the online
  shop](../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-19-connect-the-online-shop.md): merged
  into UC-F11-01

## Open questions

None.

---

⬅️ [E-F11-29 Theme block](e-f11-29-theme-block.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-31 Redirect](e-f11-31-redirect.md)
