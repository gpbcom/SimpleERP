🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F11-01 Build the shop](README.md) › 📝 UC-F11-01 Build and design the website

# 📝 UC-F11-01 Build and design the website

**Status:** ✅ specified

## Summary

Pages from blocks, themes, menus, headers and footers, an AI configurator and AI texts, forms, content by visitor. This
is the one website editor of SimpleERP, for self-hosted and hosted companies
([D599](../../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2): it also
builds pages from the company's data, the contact and legal pages, the blog fed by F5 posts and the link to the shop. In
the hosted edition, [F18](../../../f18-hosted-websites-and-domains/README.md) reuses it through the public API and adds
the domain, the certificates, the mailboxes, the publication checks and the backups. It absorbs UC-F18-01, UC-F18-03,
UC-F18-19 and UC-F18-21.

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)
- [U13 Owner](../../../../01-users/personas/u13-owner.md), who builds a first site with the guide

## Goal

A website that looks like the company, without a developer.

## Trigger

Building or changing the website.

## Frequency

At start; then weekly changes.

## Preconditions

F11 set up for the company.

## Postconditions

- **Succeeded:** pages published.
- **Failed:** broken links listed before publishing.

## Main flow

1. Marketing starts from the AI configurator, which asks about the business and the pages wanted, or from a theme
   ([UC-F11-34](uc-f11-34-manage-the-themes-and-their-blocks.md)) on the website editor
   ([S-F11-01](../../screens/01-build-the-shop/s-f11-01-website-editor.md)).
2. They drag blocks and edit texts and images, using the brand kit,
   [UC-F5-21](../../../f05-social-media/use-cases/09-brand-tests-and-return-on-investment/uc-f05-21-keep-the-brand-kit-and-asset-library.md).
3. They preview on phone and desktop.
4. Pages are generated from the company's data: products, services, about, sites, team and openings
   ([BR-F11-29](../../business-rules/br-f11-29-pages-are-built-from-the-companys-data.md)); marketing edits their texts.
5. They add the contact page, the legal pages
   ([UC-F11-19](../06-channels-and-legal/uc-f11-19-publish-the-legal-pages.md)), the menus (header, footer, phone) and,
   when the shop is on, the shop link in a menu or a product block on the home page.
6. A post published in F5 becomes a blog article on the preview, with its AI label
   ([BR-F11-34](../../business-rules/br-f11-34-blog-articles-come-from-f5-posts.md)); marketing may also write one in
   the editor.
7. They publish; broken links are listed first. In the hosted edition the private preview, the automatic checks and the
   owner's approval of F18 come before the live site.

## Alternative flows

- 2a. Content shown by country or source.
- 1a. A sector template offers its pages
  ([UC-F18-25](../../../f18-hosted-websites-and-domains/use-cases/06-content-and-search/uc-f18-25-use-a-sector-page-template.md)).
- 4a. A change in the ERP updates the preview only; the live site changes at the next publication.

## Error flows

- 4e. Company data missing, such as an address: the guide asks for it, and the page is listed as incomplete.
- 4f. A page that uses a block its theme does not offer: it cannot be published
  ([BR-F11-30](../../business-rules/br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)).
- 6e. An image without alternative text: the accessibility check fails.
- 7e. A page with a broken link: listed before publishing.

## Business rules

- [BR-F11-01 The shop follows the country pack](../../business-rules/br-f11-01-shop-follows-the-country-pack.md)
- [BR-F11-29 Pages are built from the company's
  data](../../business-rules/br-f11-29-pages-are-built-from-the-companys-data.md)
- [BR-F11-30 A page uses only the blocks of its
  theme](../../business-rules/br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)
- [BR-F11-34 Blog articles come from F5 posts](../../business-rules/br-f11-34-blog-articles-come-from-f5-posts.md)

## Entities

- [E-F11-01 Website](../../data/e-f11-01-website.md)
- [E-F11-02 Web page](../../data/e-f11-02-web-page.md)
- [E-F11-28 Theme](../../data/e-f11-28-theme.md) and [E-F11-29 Theme block](../../data/e-f11-29-theme-block.md): read
- [E-F11-30 Menu](../../data/e-f11-30-menu.md): created, changed

## Permissions

Marketing and communication for the shop; sales for B2B; accounting for payments; the owner reads and, in the hosted
edition, builds a first site with the guide. Administrators.

## Notifications

None.

## Audit events

Pages published.

## AI involvement

AI texts and layouts as drafts.

## API, MCP and A2A exposure

T5 operations of F11 with the caller's rights; the MCP tool of F11; no A2A skill.

## Screens

- [S-F11-01](../../screens/01-build-the-shop/s-f11-01-website-editor.md)

## Flowchart

See [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor M as Marketing
  participant E as Website editor
  participant A as AI assistant (F3)
  M->>E: Theme, home page
  E->>A: Draft texts
  M->>E: Preview phone, publish
```

## Acceptance criteria

1. **Given** the example shop chain's new home page **when** it is previewed on a phone **then** the phone layout shows.
2. **Given** a link to a deleted page **when** publish is asked **then** it is listed first.
3. **Given** AI-drafted text **when** it is published **then** it was reviewed by marketing.
4. **Given** the restaurant example company **when** the guide ends **then** a preview shows its services, sites and
   contact, built from the company's data.
5. **Given** no address in F1 **when** building **then** the guide asks for it.
6. **Given** a new phone number in F1 **when** it is saved **then** only the preview changes, and the live site at the
   next publication.
7. **Given** the F5 post "Winter menu" published **when** the preview is built **then** a blog article shows with its AI
   label.
8. **Given** the shop on **when** marketing enables the shop link **then** the menu shows it and a product block can be
   put on the home page.

## Non-functional notes

Pages load within 2 seconds on a phone; accessible
([CR-FR-072](../../../../10-country-packs/france/consumer/cr-fr-072-web-accessibility-eaa.md)).

## Regulatory references

[CR-FR-069](../../../../10-country-packs/france/consumer/cr-fr-069-website-legal-notices.md);
[CR-FR-072](../../../../10-country-packs/france/consumer/cr-fr-072-web-accessibility-eaa.md).

## Related use cases

See the flows.

- [UC-F11-34 Manage the themes and their blocks](uc-f11-34-manage-the-themes-and-their-blocks.md)
- [UC-F18-01 Build the site with the
  guide](../../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-01-build-the-site-with-the-guide.md),
  [UC-F18-03](../../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-03-generate-pages-from-the-erp-s-data.md),
  [UC-F18-19](../../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-19-connect-the-online-shop.md)
  and
  [UC-F18-21](../../../f18-hosted-websites-and-domains/use-cases/06-content-and-search/uc-f18-21-publish-a-blog-fed-by-f5-posts.md):
  merged into this use case

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [UC-F11-02 Publish the catalogue](uc-f11-02-publish-the-catalogue.md)
