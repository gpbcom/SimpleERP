🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F11-01 Website

# 🗃️ E-F11-01 Website

**Status:** ✅ specified

## Purpose

A website of the company, whatever its edition: it is the one website entity of SimpleERP. In the hosted edition the
closed hosting service reuses it through the public API
([D388](../../../06-decisions/vision/d388-hosted-edition-open-core.md)) and adds the domain, the certificates, the
mailboxes, the publication checks, the backups and the uptime of [F18](../../f18-hosted-websites-and-domains/README.md).
It absorbs E-F18-01 Hosted website and E-F18-18 Search settings
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, domain | text | yes | unique domain | - | shop.acme.fr | no | no |
| languages | list | yes | - | fr | fr, en | no | no |
| mode | B2C, B2B | yes | - | B2C | B2C | no | no |
| checkout | account, guest, both | yes | BR-F11-08 | both | both | no | no |
| theme | link to the active [E-F11-28 Theme](e-f11-28-theme.md) | yes | one active theme | the first theme | Bistro Lyon | no | no |
| publication | never published, live | yes | set by the publication of UC-F11-01 | never published | live | no | no |
| preview address | web address | no | filled by the hosted edition only, BR-F18-03 | - | https://preview-acme.example/ | no | no |
| live version | whole number | no | filled by the hosted edition only | - | 12 | no | no |
| sitemap | on, off | yes | BR-F11-33 | on | on | no | no |
| structured data | list of organisation, products, opening hours, job postings | yes | public data only (BR-F11-33) | all | organisation, opening hours | no | no |
| page titles and descriptions | text per page, 60 and 160 characters | no | generated, then edited | generated | Winter menu, Bistro Lyon | no | no |
| pages not indexed | list of [E-F11-02 Web page](e-f11-02-web-page.md) | no | a thank-you or members-only page | - | /thank-you | no | no |

## Relations

Its table is [`shop.website`](../../../03-technical/data-model/tables/shop.md#shopwebsite).

- **Refers to:** [E-F11-28 Theme](e-f11-28-theme.md)
- **Referred to by:** [E-F11-27 Country price list](e-f11-27-country-price-list.md), [E-F11-30 Menu](e-f11-30-menu.md),
  [E-F11-03 Online product](e-f11-03-online-product.md), [E-F11-06 Payment provider](e-f11-06-payment-provider.md),
  [E-F11-32 Shop category](e-f11-32-shop-category.md), [E-F11-28 Theme](e-f11-28-theme.md),
  [E-F11-02 Web page](e-f11-02-web-page.md),
  [E-F18-22 Accessibility statement](../../f18-hosted-websites-and-domains/data/e-f18-22-accessibility-statement.md),
  [E-F18-11 Audience figure](../../f18-hosted-websites-and-domains/data/e-f18-11-audience-figure.md),
  [E-F18-10 Publication check report](../../f18-hosted-websites-and-domains/data/e-f18-10-publication-check-report.md),
  [E-F18-21 Visit](../../f18-hosted-websites-and-domains/data/e-f18-21-visit.md),
  [E-F18-12 Uptime event](../../f18-hosted-websites-and-domains/data/e-f18-12-uptime-event.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : marketing creates the website, UC-F11-16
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
- [E-F18-01 Hosted website](../../f18-hosted-websites-and-domains/data/e-f18-01-hosted-website.md) and [E-F18-18 Search
  settings](../../f18-hosted-websites-and-domains/data/e-f18-18-search-settings.md): merged into this page

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F11-02 Web page](e-f11-02-web-page.md)
