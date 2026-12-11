🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-02 Web page

# 🗃️ E-F11-02 Web page

**Status:** ✅ specified

## Purpose

A page of a website: a page of text and blocks, a blog article, or a page generated from the company's data. It absorbs
E-F18-02 Page and E-F18-13 Blog article, so that one editor serves self-hosted and hosted companies
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| title, url | text | yes | unique url per site | - | /about | no | no |
| website | link to [E-F11-01 Website](e-f11-01-website.md) | yes | an existing website | - | shop.acme.fr | no | no |
| kind | page, article | yes | an article has a date and tags | page | article | no | no |
| language | language code | yes | one of the website's languages | fr | fr | no | no |
| source | typed, company data, F5 post, sector template | yes | BR-F11-29, BR-F11-34 | typed | F5 post | no | no |
| blocks | list of [E-F11-29 Theme block](e-f11-29-theme-block.md) | yes | only the available blocks of the website's theme (BR-F11-30) | - | banner, text | no | no |
| post | link to an F5 post | no | only for an article from a post | - | post 418 | no | no |
| AI label | yes or no | yes | taken from the post | no | yes | no | no |
| excerpt and tags | text and list | no | for an article | - | Winter menu, [menu] | no | no |
| published on | date | when published | - | - | 2026-11-12 | no | no |
| SEO | title, description, index | no | - | index | - | no | no |
| state | Draft, Published, Held | yes | Held when a mandatory item is missing (UC-F18-25) | Draft | Published | no | no |

## Relations

Its table is [`shop.web_page`](../../../03-technical/data-model/tables/shop.md#shopweb_page).

- **Refers to:** [E-F11-01 Website](e-f11-01-website.md), [E-F5-01 Post](../../f05-social-media/data/e-f05-01-post.md)
  (optional), [E-F11-29 Theme block](e-f11-29-theme-block.md) (optional)
- **Lists it holds:** block, image
- **Referred to by:** [E-F11-30 Menu](e-f11-30-menu.md), [E-F11-31 Redirect](e-f11-31-redirect.md),
  [E-F18-23 Page audience](../../f18-hosted-websites-and-domains/data/e-f18-23-page-audience.md),
  [E-F18-20 Page test](../../f18-hosted-websites-and-domains/data/e-f18-20-page-test.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : marketing creates the page or the company's data generates it, UC-F11-01
  Draft --> Published : marketing publishes the website, UC-F11-01
  Published --> Held : a mandatory item of the sector template is missing, UC-F18-25
  Held --> Published : the missing item is given, UC-F18-25
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F11-01](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)
- [UC-F11-16](../use-cases/01-build-the-shop/uc-f11-16-manage-seo-languages-and-several-websites.md)
- [E-F18-02 Page](../../f18-hosted-websites-and-domains/data/e-f18-02-page.md) and [E-F18-13 Blog
  article](../../f18-hosted-websites-and-domains/data/e-f18-13-blog-article.md): merged into this page
- [UC-F18-25 Use a sector page
  template](../../f18-hosted-websites-and-domains/use-cases/06-content-and-search/uc-f18-25-use-a-sector-page-template.md)

## Open questions

None.

---

⬅️ [E-F11-01 Website](e-f11-01-website.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-03 Online product](e-f11-03-online-product.md)
