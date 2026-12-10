🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F11-01 Build the shop](README.md) › 🖥️ S-F11-33 Themes

# 🖥️ S-F11-33 Themes

**Status:** ✅ specified

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md): defines the themes and their blocks.
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md): reads and activates.
- [U13 Owner](../../../../01-users/personas/u13-owner.md): reads, on desktop and phone.

## Purpose

Define the look of a website and the list of blocks its pages may use.

## Entry points

Online shop in the menu, Themes; the Theme link of the website editor ([S-F11-01](s-f11-01-website-editor.md)); the AI
assistant (BR-F3-34).

## Wireframe

```text
+-------------------------------------------------------------------------------------------------+
| Themes   Website [shop.acme.fr v]                                                   [New theme]  |
|-------------------------------------------------------------------------------------------------|
| Bistro Lyon   Active        Logo [logo.svg]   Fonts [Inter] [Source Serif]   Tone [friendly]     |
| Colours  background #FFFFFF   text #1B1B1B (contrast 16:1 OK)   accent #0B5 (contrast 4.6:1 OK)  |
|-------------------------------------------------------------------------------------------------|
| Blocks of this theme                                                       [Add block]          |
|  Banner            anywhere   Available      Text            anywhere   Available               |
|  Contact form      anywhere   Available      Opening hours   footer     Available               |
|  Gallery           anywhere   Hidden (2 pages use it)                                [Show]     |
|-------------------------------------------------------------------------------------------------|
| [Preview phone] [Preview desktop]                              [Save draft] [Activate]          |
+-------------------------------------------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F11-01 step 5, U12 | desktop | ![FL-F11-01 step 5, U12, light](../../images/01-build-the-shop/u12-marketing/5-themes-desktop-light.png) | ![FL-F11-01 step 5, U12, dark](../../images/01-build-the-shop/u12-marketing/5-themes-desktop-dark.png) |
| FL-F11-01 step 5, U12 | phone | ![FL-F11-01 step 5, U12, light](../../images/01-build-the-shop/u12-marketing/5-themes-phone-light.png) | ![FL-F11-01 step 5, U12, dark](../../images/01-build-the-shop/u12-marketing/5-themes-phone-dark.png) |
| Error E1, U12 | desktop | ![Error E1, U12, light](../../images/01-build-the-shop/u12-marketing/e1-themes-low-contrast-desktop-light.png) | ![Error E1, U12, dark](../../images/01-build-the-shop/u12-marketing/e1-themes-low-contrast-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f11-33-themes-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f11-33-themes-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f11-33-themes-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f11-33-themes-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f11-33-themes-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f11-33-themes-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f11-33-themes-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f11-33-themes-offline-phone-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Name, website | E-F11-28 name, website | text, link | yes (marketing) | yes |
| Logo | E-F11-28 logo | image | yes | no |
| Colours with their role | E-F11-28 colours | colour, role, contrast ratio | yes | yes |
| Fonts, tone | E-F11-28 fonts, tone | choice | yes | yes |
| State | E-F11-28 state | badge: Draft, Active, Retired | no | yes |
| Block name, kind, place | E-F11-29 name, kind, place | text, choice | yes | yes |
| Block state | E-F11-29 state | badge: Available, Hidden | yes | yes |
| Pages using the block | count of E-F11-02 using it | number | no | no |

## Actions

| Action | Where | Who | Result |
|---|---|---|---|
| New theme | header | marketing | a Draft theme starts from the catalogue or the brand kit |
| Add block | blocks list | marketing | a block of a chosen kind joins the theme |
| Hide, Show | block | marketing | the block is not offered for new pages, or is offered again |
| Preview | footer | marketing, administrator | shows the home page on phone or desktop |
| Activate | footer | marketing, administrator | the theme becomes Active and the previous one Retired; pages that lack a block are listed (BR-F11-30) |

## States

- Normal: the theme with its colours, its fonts and its blocks, as the wireframe shows.
- Empty: No theme yet, with New theme and the choice of the brand kit.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern (D122); a contrast below 4.5:1 is refused with the ratio and a proposed colour; a
  theme change that leaves a page without a block lists the pages.
- Read-only: administrators and the owner read; the buttons are absent.
- Offline: Not available offline: a back-office screen on live, shared data (D38: only today's schedule, time and
  intervention records work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F11-28 Theme](../../data/e-f11-28-theme.md), [E-F11-29 Theme
block](../../data/e-f11-29-theme-block.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F11-28 Theme | Draft | Badge "Draft"; a new theme starts here; next: Active (UC-F11-34); fields editable within the role | U12, U07 | `u12-marketing/s-f11-33-themes-e-f11-28-theme-draft-{desktop,phone}-{light,dark}.png`, `u07-administrator/s-f11-33-themes-e-f11-28-theme-draft-desktop-{light,dark}.png` |
| E-F11-28 Theme | Active | Badge "Active"; the theme of the website; next: Retired (UC-F11-34) | U12, U07, U13 | `u12-marketing/s-f11-33-themes-e-f11-28-theme-active-{desktop,phone}-{light,dark}.png`, `u13-owner/s-f11-33-themes-e-f11-28-theme-active-{desktop,phone}-{light,dark}.png` |
| E-F11-28 Theme | Retired | Badge "Retired"; kept; next: Active (UC-F11-34) | U12, U07 | `u12-marketing/s-f11-33-themes-e-f11-28-theme-retired-desktop-{light,dark}.png` |
| E-F11-29 Theme block | Available | Badge "Available"; offered by the page editor; next: Hidden (UC-F11-34) | U12 | `u12-marketing/s-f11-33-themes-e-f11-29-theme-block-available-{desktop,phone}-{light,dark}.png` |
| E-F11-29 Theme block | Hidden | Badge "Hidden"; not offered for new pages; next: Available (UC-F11-34) | U12 | `u12-marketing/s-f11-33-themes-e-f11-29-theme-block-hidden-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop for editing; the owner and marketing read and reorder on the phone.

## Accessibility

Labelled controls; states, contrast ratios and counts as text; the tree and the block list can be moved with the
keyboard.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-10 Empty state](../../../../04-ux/design-system/components/c-10-empty-state.md)

## Shown in

- [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md)

## Open questions

None.

---

⬅️ [S-F11-16 SEO and languages](s-f11-16-seo-and-languages.md) · ⬆️ [Up](README.md) ·
➡️ [S-F11-34 Shop categories](s-f11-34-shop-categories.md)
