🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F11-01 Build the shop](README.md) › 📝 UC-F11-34 Manage the themes and their blocks

# 📝 UC-F11-34 Manage the themes and their blocks

**Status:** ✅ specified

## Summary

Marketing defines the look of a website, its theme: logo, colours, fonts and tone, with the contrast checked, and the
list of blocks that the theme offers to its pages. The blocks a page can use are those its theme defines. This is the
one theme editor of SimpleERP, for self-hosted and hosted companies; it absorbs UC-F18-02 Apply the visual identity.

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

A site that looks like the company on every page, where marketing can only place the blocks the theme was designed for.

## Trigger

Building a website; a change of brand; a new block needed.

## Frequency

At start; then a few times a year.

## Preconditions

- F11 set up for the company, with a website ([E-F11-01](../../data/e-f11-01-website.md)).
- The company's brand kit exists
  ([UC-F5-21](../../../f05-social-media/use-cases/09-brand-tests-and-return-on-investment/uc-f05-21-keep-the-brand-kit-and-asset-library.md)),
  or marketing has a logo to load.

## Postconditions

- **Succeeded:** the theme is Active, its blocks are the ones pages may use, and the preview shows the new look.
- **Failed:** the theme stays Draft, and the pages keep the previous theme.

## Main flow

1. Marketing opens Themes ([S-F11-33](../../screens/01-build-the-shop/s-f11-33-themes.md)) and starts a theme from the
   catalogue or from the brand kit.
2. They load the logo and choose the colours and the fonts; SimpleERP checks the contrast
   ([BR-F11-30](../../business-rules/br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)).
3. They choose the tone, which the AI assistant uses for the texts it drafts.
4. They choose the blocks the theme offers: each block of the list has its kind, its place and its settings, and can be
   added, hidden or shown again ([E-F11-29](../../data/e-f11-29-theme-block.md)).
5. They preview the home page on phone and desktop, then activate the theme; the previous theme becomes Retired.
6. From then on the page editor ([S-F11-01](../../screens/01-build-the-shop/s-f11-01-website-editor.md)) offers only the
   available blocks of the active theme.

## Alternative flows

- 2a. The colours are read from the logo, then adjusted.
- 4a. A block is hidden while pages use it: it stays on those pages and is not offered for new ones.
- 5a. A retired theme is reactivated: its blocks come back as they were.

## Error flows

- 2e. Text contrast below WCAG AA (4.5:1): refused, the nearest passing colour is proposed.
- 5e. The new theme lacks a block that a page uses: the pages are listed, and none of them can be published until the
  block is replaced.
- Any step: a service does not answer; the call is retried first (BR-F3-32), then the message follows the error pattern
  (D122) and what was typed stays on the screen.

## Business rules

- [BR-F11-30 A page uses only the blocks of its
  theme](../../business-rules/br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md)
- [BR-F11-01 The shop follows the country pack](../../business-rules/br-f11-01-shop-follows-the-country-pack.md)

## Entities

- [E-F11-28 Theme](../../data/e-f11-28-theme.md): created, activated, retired
- [E-F11-29 Theme block](../../data/e-f11-29-theme-block.md): created, hidden, shown
- [E-F11-02 Web page](../../data/e-f11-02-web-page.md): read, to list the pages a theme change affects

## Permissions

Marketing and communication; administrators. The owner reads.

## Notifications

The marketing manager who started a theme when pages are blocked by a theme change.

## Audit events

Each theme created, activated and retired; each block added, hidden and shown, with the person and the time.

## AI involvement

The AI assistant may propose colours from the logo and the tone of the texts; marketing decides.

## API, MCP and A2A exposure

T5 operations of F11 with the caller's rights (BR-F3-34); the MCP tool of F11; no A2A skill.

## Screens

- [S-F11-33 Themes](../../screens/01-build-the-shop/s-f11-33-themes.md)

## Flowchart

See [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor M as Marketing
  participant T as Themes
  participant E as Website editor
  M->>T: Logo, colours, fonts
  T->>T: Contrast 7.2:1, accepted
  M->>T: Hide the gallery block
  M->>T: Activate
  T-->>E: Available blocks of the theme
```

## Acceptance criteria

1. **Given** a logo with the accent #0B5 on a white background **when** marketing saves the colours **then** the
   contrast is checked and accepted at 4.5:1 or more.
2. **Given** light grey text #AAAAAA on white **when** saved **then** it is refused with 2.3:1 shown and a darker grey
   proposed.
3. **Given** a theme with the blocks banner, text and contact form **when** a page is edited **then** only those three
   blocks are offered.
4. **Given** the gallery block hidden while the "Our dishes" page uses it **when** the page is opened **then** the
   gallery stays and is not offered on other pages.
5. **Given** a new theme without the map block **when** it is activated **then** the pages with a map are listed and
   cannot be published.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

[CR-FR-069](../../../../10-country-packs/france/consumer/cr-fr-069-website-legal-notices.md);
[CR-FR-072](../../../../10-country-packs/france/consumer/cr-fr-072-web-accessibility-eaa.md).

## Related use cases

- [UC-F11-01 Build and design the website](uc-f11-01-build-and-design-the-website.md)
- [UC-F18-02 Apply the visual
  identity](../../../f18-hosted-websites-and-domains/use-cases/01-build-the-site/uc-f18-02-apply-the-visual-identity.md):
  merged into this use case

## Open questions

None.

---

⬅️ [UC-F11-16 Manage SEO, languages and several websites](uc-f11-16-manage-seo-languages-and-several-websites.md) · ⬆️ [Up](README.md) ·
➡️ [UC-F11-35 Manage the shop's categories](uc-f11-35-manage-the-shops-categories.md)
