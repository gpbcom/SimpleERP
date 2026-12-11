🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-29 Theme block

# 🗃️ E-F11-29 Theme block

**Status:** ✅ specified

## Purpose

One block that a theme offers to the pages of its website. The blocks a page can use are exactly the available blocks of
its website's active theme ([BR-F11-30](../business-rules/br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| theme | link to [E-F11-28 Theme](e-f11-28-theme.md) | yes | an existing theme | - | Bistro Lyon | no | no |
| name | text | yes | unique per theme | - | Opening hours | no | no |
| kind | banner, text, image, gallery, product grid, contact form, opening hours, blog list, map, call to action, footer | yes | one of the kinds | - | opening hours | no | no |
| place | anywhere, header, footer | yes | - | anywhere | footer | no | no |
| settings | list of named settings with their type | no | each setting has a name and a type | - | days and times | no | no |
| required | yes or no | yes | a required block is on every page of its place | no | yes | no | no |
| state | Available, Hidden | yes | - | Available | Available | no | no |

## Relations

Its table is [`shop.theme_block`](../../../03-technical/data-model/tables/shop.md#shoptheme_block).

```mermaid
erDiagram
  THEME ||--o{ THEME_BLOCK : offers
  WEB_PAGE }o--o{ THEME_BLOCK : uses
```

A hidden block stays on the pages that already use it and is not offered again; it is never deleted while a page uses
it.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Available : the marketing manager adds the block to the theme, UC-F11-34
  Available --> Hidden : the marketing manager hides it, UC-F11-34
  Hidden --> Available : the marketing manager shows it again, UC-F11-34
```

## Indexes and search

By theme, by kind, by state.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F11-34 Manage the themes and their
  blocks](../use-cases/01-build-the-shop/uc-f11-34-manage-the-themes-and-their-blocks.md)
- [UC-F11-01 Build and design the website](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)

## Open questions

None.

---

⬅️ [E-F11-28 Theme](e-f11-28-theme.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-30 Menu](e-f11-30-menu.md)
