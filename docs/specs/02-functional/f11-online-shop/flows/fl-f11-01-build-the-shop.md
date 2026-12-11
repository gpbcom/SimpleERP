🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 🔀 [Flows](README.md) › 🔀 FL-F11-01 Build the shop

# 🔀 FL-F11-01 Build the shop

**Status:** ✅ specified

## Summary

Covers UC-F11-01, UC-F11-02, UC-F11-03, UC-F11-16, UC-F11-34, UC-F11-35.

## Personas

- [U03 Sales](../../../01-users/personas/u03-sales.md)
- [U07 Administrator](../../../01-users/personas/u07-administrator.md)
- [U12 Marketing](../../../01-users/personas/u12-marketing.md)

## Flowchart

```mermaid
flowchart LR
  A[Design pages] --> B[Publish catalogue]
  B --> C[Prices and promotions]
  C --> D[SEO and languages]
  D --> E[Themes and blocks]
  E --> F[Shop categories]
```

## Sequence diagram

See each use case.

## Steps

| Step | Persona | Screen | Use case | What happens |
|---|---|---|---|---|
| 1 | U12, U07 | [S-F11-01](../screens/01-build-the-shop/s-f11-01-website-editor.md) | [UC-F11-01](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md) | Build and design the website |
| 2 | U12 | [S-F11-02](../screens/01-build-the-shop/s-f11-02-catalogue.md) | [UC-F11-02](../use-cases/01-build-the-shop/uc-f11-02-publish-the-catalogue.md) | Publish the catalogue |
| 3 | U12, U03 | [S-F11-03](../screens/01-build-the-shop/s-f11-03-online-prices.md) | [UC-F11-03](../use-cases/01-build-the-shop/uc-f11-03-set-online-prices-and-promotions.md) | Set online prices and promotions |
| 4 | U12, U07 | [S-F11-16](../screens/01-build-the-shop/s-f11-16-seo-and-languages.md) | [UC-F11-16](../use-cases/01-build-the-shop/uc-f11-16-manage-seo-languages-and-several-websites.md) | Manage SEO, languages and several websites |
| 5 | U12, U07 | [S-F11-33](../screens/01-build-the-shop/s-f11-33-themes.md) | [UC-F11-34](../use-cases/01-build-the-shop/uc-f11-34-manage-the-themes-and-their-blocks.md) | Manage the themes and their blocks |
| 6 | U12, U07 | [S-F11-34](../screens/01-build-the-shop/s-f11-34-shop-categories.md) | [UC-F11-35](../use-cases/01-build-the-shop/uc-f11-35-manage-the-shops-categories.md) | Manage the shop's categories |

### Entities and screens

| Entity | States in this flow | Shown at step and screen | Aggregated view |
|---|---|---|---|
| [E-F11-02 Web page](../data/e-f11-02-web-page.md) | Draft, Published, Held | 1 [S-F11-01](../screens/01-build-the-shop/s-f11-01-website-editor.md); 4 [S-F11-16](../screens/01-build-the-shop/s-f11-16-seo-and-languages.md) | Web pages |
| [E-F11-28 Theme](../data/e-f11-28-theme.md) | Draft, Active, Retired | 5 [S-F11-33](../screens/01-build-the-shop/s-f11-33-themes.md) | Themes |
| [E-F11-29 Theme block](../data/e-f11-29-theme-block.md) | Available, Hidden | 5 [S-F11-33](../screens/01-build-the-shop/s-f11-33-themes.md) | Theme blocks |
| [E-F11-30 Menu](../data/e-f11-30-menu.md) | Draft, Published | 1 [S-F11-01](../screens/01-build-the-shop/s-f11-01-website-editor.md) | Menus |
| [E-F11-31 Redirect](../data/e-f11-31-redirect.md) | Draft, Active, Retired | 4 [S-F11-16](../screens/01-build-the-shop/s-f11-16-seo-and-languages.md) | Redirects |
| [E-F11-32 Shop category](../data/e-f11-32-shop-category.md) | Visible, Hidden | 6 [S-F11-34](../screens/01-build-the-shop/s-f11-34-shop-categories.md) | Shop categories |
| [E-F11-03 Online product](../data/e-f11-03-online-product.md) | New, Published, Delivered, Complete | 2 [S-F11-02](../screens/01-build-the-shop/s-f11-02-catalogue.md) | Online products |
| [E-F6-08 Sales price list](../../f06-customers-and-sales/data/e-f06-08-sales-price-list.md) | Active | Shown elsewhere: [S-F6-10 Price lists](../../f06-customers-and-sales/screens/01-lead-to-quote/s-f06-10-price-lists.md) | Sales price lists |
| [E-F11-11 Online promotion code](../data/e-f11-11-online-promotion-code.md) | Active | 3 [S-F11-03](../screens/01-build-the-shop/s-f11-03-online-prices.md) | Online promotion codes |

## Errors

As each use case.

## Images

Every step and error, for each persona taking part, in light and dark mode (D120). Steps are numbered as in the Steps
table; E rows are the error cases.

| Step | Persona | Device | Light | Dark |
|---|---|---|---|---|
| 1 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/1-website-editor-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/1-website-editor-desktop-dark.png) |
| 1 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/1-website-editor-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/1-website-editor-phone-dark.png) |
| 1 | U07 | desktop | [light](../images/01-build-the-shop/u07-administrator/1-website-editor-desktop-light.png) | [dark](../images/01-build-the-shop/u07-administrator/1-website-editor-desktop-dark.png) |
| 2 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/2-catalogue-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/2-catalogue-desktop-dark.png) |
| 2 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/2-catalogue-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/2-catalogue-phone-dark.png) |
| 3 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/3-prices-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/3-prices-desktop-dark.png) |
| 3 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/3-prices-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/3-prices-phone-dark.png) |
| 3 | U03 | desktop | [light](../images/01-build-the-shop/u03-sales/3-prices-desktop-light.png) | [dark](../images/01-build-the-shop/u03-sales/3-prices-desktop-dark.png) |
| 3 | U03 | phone | [light](../images/01-build-the-shop/u03-sales/3-prices-phone-light.png) | [dark](../images/01-build-the-shop/u03-sales/3-prices-phone-dark.png) |
| 3 | U03 | tablet | [light](../images/01-build-the-shop/u03-sales/3-prices-tablet-light.png) | [dark](../images/01-build-the-shop/u03-sales/3-prices-tablet-dark.png) |
| 4 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/4-seo-languages-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/4-seo-languages-desktop-dark.png) |
| 4 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/4-seo-languages-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/4-seo-languages-phone-dark.png) |
| 4 | U07 | desktop | [light](../images/01-build-the-shop/u07-administrator/4-seo-languages-desktop-light.png) | [dark](../images/01-build-the-shop/u07-administrator/4-seo-languages-desktop-dark.png) |
| E1 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/e1-reduction-without-reference-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/e1-reduction-without-reference-desktop-dark.png) |
| E1 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/e1-reduction-without-reference-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/e1-reduction-without-reference-phone-dark.png) |
| 5 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/5-themes-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/5-themes-desktop-dark.png) |
| 5 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/5-themes-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/5-themes-phone-dark.png) |
| 6 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/6-shop-categories-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/6-shop-categories-desktop-dark.png) |
| 6 | U12 | phone | [light](../images/01-build-the-shop/u12-marketing/6-shop-categories-phone-light.png) | [dark](../images/01-build-the-shop/u12-marketing/6-shop-categories-phone-dark.png) |
| E1 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/e1-themes-low-contrast-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/e1-themes-low-contrast-desktop-dark.png) |
| E2 | U12 | desktop | [light](../images/01-build-the-shop/u12-marketing/e2-shop-categories-holds-products-desktop-light.png) | [dark](../images/01-build-the-shop/u12-marketing/e2-shop-categories-holds-products-desktop-dark.png) |

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [FL-F11-02 Shop and check out](fl-f11-02-shop-and-check-out.md)
