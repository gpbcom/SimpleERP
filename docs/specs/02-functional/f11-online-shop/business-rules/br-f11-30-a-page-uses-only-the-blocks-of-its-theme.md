🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-30 A page uses only the blocks of its theme

# 📏 BR-F11-30 A page uses only the blocks of its theme

**Status:** ✅ specified

## Statement

The blocks a page can use are the available blocks that its website's active theme defines
([E-F11-29 Theme block](../data/e-f11-29-theme-block.md)). A block that the theme does not offer cannot be added, and a
page that uses a block its theme no longer offers cannot be published until that block is replaced. The theme's logo,
colours and fonts are applied to every page, and a colour pair whose text contrast is below WCAG AA (4.5:1) is refused.

## Why

Pages look like the company on every page, and a theme is the one place where the available blocks are decided
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 2). It absorbs
BR-F18-06, the identity applied consistently.

## Examples

| Case | Result |
|---|---|
| A banner block on a theme that offers it | passes |
| A gallery block on a theme without it | fails: not offered in the editor |
| A theme change that removes the map block, a page with a map | fails: that page cannot be published until the map is replaced |
| Light grey text #AAAAAA on white | fails: contrast 2.3:1, darkened and the marketing manager told |
| A block hidden in the theme but already on a page | passes: stays on that page, not offered for new ones |

## Applies to

- [UC-F11-01 Build and design the website](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)
- [UC-F11-34 Manage the themes and their
  blocks](../use-cases/01-build-the-shop/uc-f11-34-manage-the-themes-and-their-blocks.md)
- [E-F11-02 Web page](../data/e-f11-02-web-page.md), [E-F11-28 Theme](../data/e-f11-28-theme.md), [E-F11-29 Theme
  block](../data/e-f11-29-theme-block.md)
- [BR-F18-06 Identity applied
  consistently](../../f18-hosted-websites-and-domains/business-rules/br-f18-06-identity-applied-consistently.md): merged
  into this rule

## Exceptions

None.

## Configurable

The list of blocks of each theme, by marketing (UC-F11-34).

## Open questions

None.

---

⬅️ [BR-F11-29 Pages are built from the company's data](br-f11-29-pages-are-built-from-the-companys-data.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F11-31 A category holding products is not deleted before they move](br-f11-31-a-category-holding-products-is-not-deleted-before-they-move.md)
