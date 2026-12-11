🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-31 Redirect

# 🗃️ E-F11-31 Redirect

**Status:** ✅ specified

## Purpose

A permanent redirect from an address that existed to the page that replaces it, for a website of any edition. It
absorbs E-F18-14, so that a self-hosted company replacing its site has the same tool as a hosted one
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| website | link to [E-F11-01 Website](e-f11-01-website.md) | yes | an existing website | - | shop.acme.fr | no | no |
| from | path | yes | unique per website | - | /nos-services | no | no |
| to | path or link to an [E-F11-02 Web page](e-f11-02-web-page.md) | yes | not itself, no loop | home page | /services | no | no |
| kind | moved, gone | yes | - | moved | moved | no | no |
| hits | whole number | no | counted at each use | 0 | 112 | no | no |
| state | Draft, Active, Retired | yes | - | Draft | Active | no | no |

## Relations

Its table is [`shop.redirect`](../../../03-technical/data-model/tables/shop.md#shopredirect).

```mermaid
erDiagram
  WEBSITE ||--o{ REDIRECT : answers
  REDIRECT }o--o| WEB_PAGE : targets
```

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : the marketing manager imports or adds it, UC-F11-16
  Draft --> Active : the website is published, UC-F11-16
  Active --> Retired : the marketing manager retires it, UC-F11-16
```

## Indexes and search

By website, by from address, by state.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F11-16 Manage SEO, languages and several
  websites](../use-cases/01-build-the-shop/uc-f11-16-manage-seo-languages-and-several-websites.md)
- [UC-F18-22 Redirect the old site's
  addresses](../../f18-hosted-websites-and-domains/use-cases/03-domain-and-dns/uc-f18-22-redirect-the-old-sites-addresses.md):
  merged into UC-F11-16
- [UC-F18-10 Connect an existing
  domain](../../f18-hosted-websites-and-domains/use-cases/03-domain-and-dns/uc-f18-10-connect-an-existing-domain.md):
  hosting uses the redirects of the website

## Open questions

None.

---

⬅️ [E-F11-30 Menu](e-f11-30-menu.md) · ⬆️ [Up](README.md) ·
➡️ [E-F11-32 Shop category](e-f11-32-shop-category.md)
