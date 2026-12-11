🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-31 A category holding products is not deleted before they move

# 📏 BR-F11-31 A category holding products is not deleted before they move

**Status:** ✅ specified

## Statement

A shop category that holds online products, or sub-categories, cannot be deleted. Marketing first moves its products and
its sub-categories to another category of the same website, or hides the category instead. The screen offers the move in
one action. Deleting a shop category never changes the stock categories of the items.

## Why

A product that loses its category disappears from the shop's tree and from the links that point to it. Moving first
keeps every product findable and keeps the address of the category from answering "not found" (BR-F11-32).

## Examples

| Case | Result |
|---|---|
| Delete "Coats" holding 12 products | fails: refused, 12 products to move first |
| Move the 12 products to "Clothing", then delete "Coats" | passes: the old address is redirected to "Clothing" |
| Delete an empty category with no sub-category | passes |
| Delete "Clothing" holding 3 sub-categories | fails: refused, move the sub-categories first |
| Hide "Coats" instead | passes: the products stay in it, shown nowhere in the tree |

## Applies to

- [UC-F11-35 Manage the shop's categories](../use-cases/01-build-the-shop/uc-f11-35-manage-the-shops-categories.md)
- [E-F11-32 Shop category](../data/e-f11-32-shop-category.md)
- [E-F11-03 Online product](../data/e-f11-03-online-product.md)

## Exceptions

None.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F11-30 A page uses only the blocks of its theme](br-f11-30-a-page-uses-only-the-blocks-of-its-theme.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F11-32 Every address that existed redirects](br-f11-32-every-address-that-existed-redirects.md)
