🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-33 Search basics come from public data only

# 📏 BR-F11-33 Search basics come from public data only

**Status:** ✅ specified

## Statement

The sitemap, the page titles, the descriptions and the structured data (organisation, products, opening hours, job
postings) are generated from the ERP's public data and regenerated at each publication; nothing private reaches them.

## Why

Sites must be found (D475) and built from the ERP's data (BR-F11-29). It absorbs BR-F18-20 for every edition
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Examples

| Case | Result |
|---|---|
| Opening hours of the restaurant in its structured data | passes |
| Job posting with a salary range published in F9 | passes |
| Internal cost price in structured data | fails: never included |
| A members-only page | fails: never in the sitemap (BR-F18-25) |

## Applies to

- [UC-F11-16 Manage SEO, languages and several
  websites](../use-cases/01-build-the-shop/uc-f11-16-manage-seo-languages-and-several-websites.md)
- [E-F11-01 Website](../data/e-f11-01-website.md)
- [BR-F18-20 Search basics from public data
  only](../../f18-hosted-websites-and-domains/business-rules/br-f18-20-search-basics-from-public-data-only.md): merged
  into this rule

## Exceptions

None.

## Configurable

Titles, descriptions and the pages not indexed, by marketing.

## Open questions

None.

---

⬅️ [BR-F11-32 Every address that existed redirects](br-f11-32-every-address-that-existed-redirects.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F11-34 Blog articles come from F5 posts](br-f11-34-blog-articles-come-from-f5-posts.md)
