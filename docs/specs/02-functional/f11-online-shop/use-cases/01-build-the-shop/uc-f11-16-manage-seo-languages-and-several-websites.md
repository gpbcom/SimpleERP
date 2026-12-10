🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F11-01 Build the shop](README.md) › 📝 UC-F11-16 Manage SEO, languages and several websites

# 📝 UC-F11-16 Manage SEO, languages and several websites

**Status:** ✅ specified

## Summary

Titles, descriptions, sitemaps, redirects, structured data, translations and several domains, for self-hosted and hosted
companies alike ([D599](../../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point
2). It absorbs UC-F18-17 Offer the site in several languages, UC-F18-22 Redirect the old site's addresses and UC-F18-26
Set the search-engine basics.

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

Found by search engines in every language.

## Trigger

Pages and products change.

## Frequency

Weekly.

## Preconditions

F11 set up for the company.

## Postconditions

- **Succeeded:** SEO set; sites translated.
- **Failed:** duplicate content warned.

## Main flow

1. Marketing sets SEO per page on SEO and languages
   ([S-F11-16](../../screens/01-build-the-shop/s-f11-16-seo-and-languages.md)).
2. SimpleERP shows the generated titles, descriptions, sitemap and structured data per page
   ([BR-F11-33](../../business-rules/br-f11-33-search-basics-come-from-public-data-only.md)); marketing edits them and
   marks pages "not indexed".
3. Redirects keep old addresses working: marketing imports the old site's sitemap or a list, SimpleERP proposes a new
   page for each address by its words, and marketing confirms each target
   ([BR-F11-32](../../business-rules/br-f11-32-every-address-that-existed-redirects.md)).
4. They choose the languages of the website and translate pages, with the AI assistant's drafts; a machine translation
   is marked until reviewed.
5. The checks validate the sitemap, the structured data and that no old address answers "not found", with no loop.
6. They add a website on its domain.
7. At publication, the redirects, the sitemap and the structured data go live with the site and are submitted.

## Alternative flows

- 1a. AI keywords and texts.
- 3a. An address with no equivalent: the home page, flagged; or "gone" on purpose.
- 2a. The AI assistant proposes titles from the page content.
- 4a. A page is not translated: the original shows until it is.

## Error flows

- 1e. Duplicate content: warned.
- 2e. A title above its length, or invalid structured data: warned, the check names the field.
- 3e. A redirect loop, or an old address without a target: refused, and publication waits.

## Business rules

- [BR-F11-01 The shop follows the country pack](../../business-rules/br-f11-01-shop-follows-the-country-pack.md)
- [BR-F11-32 Every address that existed
  redirects](../../business-rules/br-f11-32-every-address-that-existed-redirects.md)
- [BR-F11-33 Search basics come from public data
  only](../../business-rules/br-f11-33-search-basics-come-from-public-data-only.md)

## Entities

- [E-F11-01 Website](../../data/e-f11-01-website.md)
- [E-F11-02 Web page](../../data/e-f11-02-web-page.md)
- [E-F11-31 Redirect](../../data/e-f11-31-redirect.md): created, retired

## Permissions

Marketing and communication for the shop; sales for B2B; accounting for payments; the owner reads. Administrators.

## Notifications

None.

## Audit events

SEO and redirects.

## AI involvement

The AI assistant prepares it for confirmation
([BR-F3-07](../../../f03-assistant/business-rules/br-f03-07-no-deletes-no-irreversible-acts.md)); figures come from
queries ([BR-F3-03](../../../f03-assistant/business-rules/br-f03-03-figures-come-from-queries.md)).

## API, MCP and A2A exposure

T5 operations of F11 with the caller's rights; the MCP tool of F11; no A2A skill.

## Screens

- [S-F11-16](../../screens/01-build-the-shop/s-f11-16-seo-and-languages.md)

## Flowchart

See [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor M as Marketing
  participant S as SEO and languages
  M->>S: Title, description, redirect /old-coats
  M->>S: English site
  S-->>M: Sitemap updated
```

## Acceptance criteria

1. **Given** a redirect from /old-coats to /coats **when** the old address is opened **then** it redirects.
2. **Given** two pages with the same text **when** they are checked **then** a warning shows.
3. **Given** an English website **when** it is added **then** its sitemap is generated.
4. **Given** an old address /nos-services **when** marketing maps it to /services **then** it redirects, and the check
   passes.
5. **Given** a redirect from /a to /b and /b to /a **when** saved **then** it is refused as a loop.
6. **Given** an internal cost price **when** the structured data is generated **then** it is never included.

## Non-functional notes

Pages load within 2 seconds on a phone; accessible
([CR-FR-072](../../../../10-country-packs/france/consumer/cr-fr-072-web-accessibility-eaa.md)).

## Regulatory references

None.

## Related use cases

See the flows.

## Open questions

None.

---

⬅️ [UC-F11-15 Collect and moderate reviews](../05-grow-the-shop/uc-f11-15-collect-and-moderate-reviews.md) ·
⬆️ [Up](README.md) · ➡️ [UC-F11-17 Read shop analytics](../05-grow-the-shop/uc-f11-17-read-shop-analytics.md) ·
➡️ [UC-F11-34 Manage the themes and their blocks](uc-f11-34-manage-the-themes-and-their-blocks.md)
