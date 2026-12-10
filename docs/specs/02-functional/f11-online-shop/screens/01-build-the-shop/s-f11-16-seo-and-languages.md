🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F11-01 Build the shop](README.md) › 🖥️ S-F11-16 SEO and languages

# 🖥️ S-F11-16 SEO and languages

**Status:** ✅ specified

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Purpose

Manage SEO, languages and several websites, for every edition
([D599](../../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2): the
generated titles, descriptions, sitemap and structured data per page, the redirects of an old site's addresses, the
languages and their translations. It absorbs S-F18-17 Languages, S-F18-22 Redirects and S-F18-26 Search basics.

## Entry points

Online shop in the menu; the AI assistant (BR-F3-34).

## Wireframe

See the images in the flow page (D120).

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F11-01 step 4, U12 | desktop | ![FL-F11-01 step 4, U12, light](../../images/01-build-the-shop/u12-marketing/4-seo-languages-desktop-light.png) | ![FL-F11-01 step 4, U12, dark](../../images/01-build-the-shop/u12-marketing/4-seo-languages-desktop-dark.png) |
| FL-F11-01 step 4, U12 | phone | ![FL-F11-01 step 4, U12, light](../../images/01-build-the-shop/u12-marketing/4-seo-languages-phone-light.png) | ![FL-F11-01 step 4, U12, dark](../../images/01-build-the-shop/u12-marketing/4-seo-languages-phone-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f11-16-seo-and-languages-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f11-16-seo-and-languages-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f11-16-seo-and-languages-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f11-16-seo-and-languages-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f11-16-seo-and-languages-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f11-16-seo-and-languages-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f11-16-seo-and-languages-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f11-16-seo-and-languages-offline-phone-dark.png) |

## Fields and columns

As its entities.

## Actions

As its use case's main flow.

## States

- Normal: Manage SEO, languages and several websites, as the wireframe shows.
- Empty: No second language or website yet, with Add one.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern (D122).
- Read-only: placed orders for the shopper; published pages for non-editors.
- Offline: Not available offline: a back-office screen on live, shared data (D38: only today's schedule, time and
  intervention records work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F11-02 Web page](../../data/e-f11-02-web-page.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F11-02 Web page | Draft | Badge "Draft"; a new record starts here; next: Published (UC-F11-01); fields editable within the role | U07, U12 | `u07-administrator/s-f11-16-seo-and-languages-e-f11-02-web-page-draft-desktop-{light,dark}.png`, `u12-marketing/s-f11-16-seo-and-languages-e-f11-02-web-page-draft-{desktop,phone}-{light,dark}.png` |
| E-F11-02 Web page | Published | Badge "Published"; final: read-only, no next state; the history shows how it got here | U07, U12 | `u07-administrator/s-f11-16-seo-and-languages-e-f11-02-web-page-published-desktop-{light,dark}.png`, `u12-marketing/s-f11-16-seo-and-languages-e-f11-02-web-page-published-{desktop,phone}-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop; approvals and receipts also on the phone.

## Accessibility

Labelled controls; amounts and states as text.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)

## Shown in

- [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md)

## Open questions

None.

---

⬅️ [S-F11-15 Reviews](../05-grow-the-shop/s-f11-15-reviews.md) · ⬆️ [Up](README.md) ·
➡️ [S-F11-17 Shop analytics report](../05-grow-the-shop/s-f11-17-shop-analytics-report.md) ·
➡️ [S-F11-33 Themes](s-f11-33-themes.md)
