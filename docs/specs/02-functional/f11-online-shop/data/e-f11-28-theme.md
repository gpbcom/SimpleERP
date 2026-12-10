🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-28 Theme

# 🗃️ E-F11-28 Theme

**Status:** ✅ specified

## Purpose

The look of a website: its logo, colours, fonts and tone, and the list of blocks its pages may use
([E-F11-29 Theme block](e-f11-29-theme-block.md)). It is the one theme and identity of a website, for self-hosted and
hosted companies: it absorbs the hosted site's identity of E-F18-03
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique per website | - | Bistro Lyon | no | no |
| website | link to [E-F11-01 Website](e-f11-01-website.md) | yes | an existing website | - | shop.acme.fr | no | no |
| logo | image file in the company's bucket | no | SVG or PNG, 100 MB at most (D597) | - | logo.svg | no | no |
| colours | list of 2 to 8 colours, each with a role (background, text, accent) | yes | text on its background has a contrast of 4.5:1 or more (BR-F11-30) | from the logo | #0B5 accent, #FFFFFF background | no | no |
| heading font, body font | two fonts of the fonts catalogue | yes | in the catalogue | Inter | Inter, Source Serif | no | no |
| tone | formal, friendly, neutral | no | - | neutral | friendly | no | no |
| state | Draft, Active, Retired | yes | one Active theme per website | Draft | Active | no | no |

## Relations

Its table is [`shop.theme`](../../../03-technical/data-model/tables/shop.md#shoptheme).

```mermaid
erDiagram
  WEBSITE ||--o{ THEME : has
  THEME ||--o{ THEME_BLOCK : offers
  THEME ||--o{ MENU : places
```

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : the marketing manager starts a theme, UC-F11-34
  Draft --> Active : the marketing manager activates it and the pages use it, UC-F11-34
  Active --> Retired : another theme is activated, UC-F11-34
  Retired --> Active : the marketing manager reactivates it, UC-F11-34
```

## Indexes and search

By website, by state, by name.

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
- [UC-F18-02 Apply the visual
  identity](../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-02-apply-the-visual-identity.md):
  merged into UC-F11-34

## Open questions

None.

---

⬅️ [E-F11-27 Country price list](e-f11-27-country-price-list.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-29 Theme block](e-f11-29-theme-block.md)
