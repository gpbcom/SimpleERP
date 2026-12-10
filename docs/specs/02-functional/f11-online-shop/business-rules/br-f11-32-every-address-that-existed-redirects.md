🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-32 Every address that existed redirects

# 📏 BR-F11-32 Every address that existed redirects

**Status:** ✅ specified

## Statement

When a website replaces an older one, or a page or a category moves, every address that existed is redirected
permanently to its new page or the closest one. No address that existed answers "not found" after publication, and a
redirect never loops or points to itself.

## Why

Search ranking and links are kept when a site is replaced (D475). It absorbs BR-F18-16 and serves self-hosted companies
too ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2).

## Examples

| Case | Result |
|---|---|
| Old /nos-services redirected to /services | passes |
| Old address with no match redirected to the home page and flagged | passes |
| Old address answering not found after publication | fails: the publication check fails |
| A redirect loop | fails: refused |
| A deleted category address | passes: redirected to the category its products moved to |

## Applies to

- [UC-F11-16 Manage SEO, languages and several
  websites](../use-cases/01-build-the-shop/uc-f11-16-manage-seo-languages-and-several-websites.md)
- [E-F11-31 Redirect](../data/e-f11-31-redirect.md)
- [BR-F18-16 Every old address
  redirects](../../f18-hosted-websites-and-domains/business-rules/br-f18-16-every-old-address-redirects.md): merged into
  this rule
- [UC-F18-10 Connect an existing
  domain](../../f18-hosted-websites-and-domains/use-cases/03-domain-and-dns/uc-f18-10-connect-an-existing-domain.md)

## Exceptions

A page gone on purpose is a redirect of kind gone, not a missing one.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F11-31 A category holding products is not deleted before they move](br-f11-31-a-category-holding-products-is-not-deleted-before-they-move.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F11-33 Search basics come from public data only](br-f11-33-search-basics-come-from-public-data-only.md)
