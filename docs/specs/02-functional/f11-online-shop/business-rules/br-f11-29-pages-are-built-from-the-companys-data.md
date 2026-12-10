🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-29 Pages are built from the company's data

# 📏 BR-F11-29 Pages are built from the company's data

**Status:** ✅ specified

## Statement

Products, services, contact details, sites, openings and the legal identity shown on a page come from the ERP; a change
in the ERP updates the preview of the page, never the published page without a publication. This holds for a self-hosted
and a hosted website alike.

## Why

One editor serves every company
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2). It absorbs
BR-F18-02, which said the same for hosted sites, and keeps what visitors see in step with the ERP without a surprise on
the live site.

## Examples

| Case | Result |
|---|---|
| New phone number in F1 | preview updated, live site on the next publication |
| A product withdrawn from sale | its page leaves the preview, the live page stays until publication |
| A page typed by hand | passes: not tied to the company's data |

## Applies to

- [UC-F11-01 Build and design the website](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)
- [UC-F18-03 Generate pages from the ERP's
  data](../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-03-generate-pages-from-the-erp-s-data.md):
  merged into UC-F11-01
- [BR-F18-02 Built from the ERP's
  data](../../f18-hosted-websites-and-domains/business-rules/br-f18-02-built-from-erp-data.md): merged into this rule

## Exceptions

None.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F11-28 VAT follows the customer's country under OSS](br-f11-28-vat-follows-the-customers-country-under-oss.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F11-30 A page uses only the blocks of its theme](br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)
