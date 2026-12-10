🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F11-01 Build the shop](README.md) › 📝 UC-F11-35 Manage the shop's categories

# 📝 UC-F11-35 Manage the shop's categories

**Status:** ✅ specified

## Summary

Marketing manages the shop's own tree of categories: it creates, renames, moves, orders, hides and deletes categories
and puts online products in them. The tree is apart from the stock categories of the items, which serve the warehouse. A
category that holds products cannot be deleted without moving them.

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

Shoppers find products in a tree built for them, without touching the warehouse's own categories.

## Trigger

Building the catalogue; a range changes; a category is no longer wanted.

## Frequency

At start; then weekly changes.

## Preconditions

- F11 set up for the company, with a website ([E-F11-01](../../data/e-f11-01-website.md)).
- Online products exist, or the tree is built first ([UC-F11-02](uc-f11-02-publish-the-catalogue.md)).

## Postconditions

- **Succeeded:** the tree is saved and shown in the shop, and every moved or deleted address redirects.
- **Failed:** nothing changes and the message names the category and its products.

## Main flow

1. Marketing opens Shop categories ([S-F11-34](../../screens/01-build-the-shop/s-f11-34-shop-categories.md)), which
   shows the tree of the website.
2. They add a category with its name per language, its parent and its image, and drag it to its place in the order.
3. They put online products in it from the catalogue ([UC-F11-02](uc-f11-02-publish-the-catalogue.md)); a product may be
   in several categories.
4. They hide a category that is not ready: it and its sub-categories leave the shop's menus, and the products stay in
   it.
5. To remove a category, they move its products and sub-categories to another category in one action, then delete it
   ([BR-F11-31](../../business-rules/br-f11-31-a-category-holding-products-is-not-deleted-before-they-move.md)).
6. The address of the deleted or moved category is redirected
   ([BR-F11-32](../../business-rules/br-f11-32-every-address-that-existed-redirects.md)); the category is audited.

## Alternative flows

- 2a. A category is moved under another: its sub-categories follow, up to 4 levels.
- 4a. The company keeps a stock category that has no shop category: nothing changes for the shop.
- 5a. Marketing hides the category instead of deleting it.

## Error flows

- 5e. The category holds 12 products: deleting is refused and the screen offers Move products.
- 2e. A category under one of its own sub-categories, or a fifth level: refused.
- 2f. Two sibling categories with the same name: refused.
- Any step: a service does not answer; the call is retried first (BR-F3-32), then the message follows the error pattern
  (D122) and what was typed stays on the screen.

## Business rules

- [BR-F11-31 A category holding products is not deleted before they
  move](../../business-rules/br-f11-31-a-category-holding-products-is-not-deleted-before-they-move.md)
- [BR-F11-32 Every address that existed
  redirects](../../business-rules/br-f11-32-every-address-that-existed-redirects.md)

## Entities

- [E-F11-32 Shop category](../../data/e-f11-32-shop-category.md): created, changed, hidden, deleted
- [E-F11-03 Online product](../../data/e-f11-03-online-product.md): changed, its shop categories
- [E-F11-31 Redirect](../../data/e-f11-31-redirect.md): created, for a moved or deleted category

## Permissions

Marketing and communication; administrators. Sales reads.

## Notifications

None.

## Audit events

Each category created, renamed, moved, hidden, deleted, and each product move, with the person and the time.

## AI involvement

The AI assistant may propose a category for a product from its description; marketing confirms.

## API, MCP and A2A exposure

T5 operations of F11 with the caller's rights (BR-F3-34); the MCP tool of F11; no A2A skill.

## Screens

- [S-F11-34 Shop categories](../../screens/01-build-the-shop/s-f11-34-shop-categories.md)

## Flowchart

See [FL-F11-01 Build the shop](../../flows/fl-f11-01-build-the-shop.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor M as Marketing
  participant C as Shop categories
  participant R as Redirects
  M->>C: Delete Coats
  C-->>M: Refused, 12 products
  M->>C: Move 12 products to Clothing
  M->>C: Delete Coats
  C->>R: /coats to /clothing
```

## Acceptance criteria

1. **Given** the category "Coats" with 12 products **when** marketing deletes it **then** it is refused and the screen
   offers to move the 12 products.
2. **Given** the 12 products moved to "Clothing" **when** "Coats" is deleted **then** it is deleted and /coats redirects
   to /clothing.
3. **Given** "Clothing" hidden **when** a visitor opens the shop **then** "Clothing" and its sub-categories do not show.
4. **Given** a stock category "Textiles" of the items **when** the shop's tree is edited **then** the stock category is
   unchanged.
5. **Given** a category dragged under its own sub-category **when** saved **then** it is refused.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

[CR-FR-069](../../../../10-country-packs/france/consumer/cr-fr-069-website-legal-notices.md);
[CR-FR-072](../../../../10-country-packs/france/consumer/cr-fr-072-web-accessibility-eaa.md).

## Related use cases

- [UC-F11-02 Publish the catalogue](uc-f11-02-publish-the-catalogue.md)
- [UC-F11-04 Browse and search the shop](../02-shop-and-check-out/uc-f11-04-browse-and-search-the-shop.md)

## Open questions

None.

---

⬅️ [UC-F11-34 Manage the themes and their blocks](uc-f11-34-manage-the-themes-and-their-blocks.md) · ⬆️ [Up](README.md)
