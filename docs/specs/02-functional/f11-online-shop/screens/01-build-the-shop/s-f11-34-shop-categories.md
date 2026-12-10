🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛍️ [F11 Online shop (plugin)](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F11-01 Build the shop](README.md) › 🖥️ S-F11-34 Shop categories

# 🖥️ S-F11-34 Shop categories

**Status:** ✅ specified

## Personas

- [U12 Marketing](../../../../01-users/personas/u12-marketing.md): builds and orders the tree.
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md): reads.
- [U03 Sales](../../../../01-users/personas/u03-sales.md): reads.

## Purpose

Manage the shop's own tree of categories and the products in it, apart from the stock categories.

## Entry points

Online shop in the menu, Categories; the Categories link of the catalogue ([S-F11-02](s-f11-02-catalogue.md)); the AI
assistant (BR-F3-34).

## Wireframe

```text
+-------------------------------------------------------------------------------------------------+
| Shop categories   Website [shop.acme.fr v]                                      [New category]   |
|-------------------------------------------------------------------------------------------------|
| Tree (drag to move or to order)               | Clothing                                 Visible    |
|  v Clothing (84)                              | Name  [Clothing]   Address [clothing]              |
|     > Coats (12)         Visible              | Parent [none]      Position [1]                    |
|     > Shirts (30)        Visible              | Image [clothing.jpg]  Search title [Clothing]      |
|  v Kitchen (40)                               | Products 84 (incl. sub-categories)  [Move products]|
|     > Kettles (9)        Hidden               |                                                    |
| Stock categories are not shown here.          | [Hide] [Delete]  Delete is refused while it holds  |
|                                               | products or sub-categories.                        |
+-------------------------------------------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F11-01 step 6, U12 | desktop | ![FL-F11-01 step 6, U12, light](../../images/01-build-the-shop/u12-marketing/6-shop-categories-desktop-light.png) | ![FL-F11-01 step 6, U12, dark](../../images/01-build-the-shop/u12-marketing/6-shop-categories-desktop-dark.png) |
| FL-F11-01 step 6, U12 | phone | ![FL-F11-01 step 6, U12, light](../../images/01-build-the-shop/u12-marketing/6-shop-categories-phone-light.png) | ![FL-F11-01 step 6, U12, dark](../../images/01-build-the-shop/u12-marketing/6-shop-categories-phone-dark.png) |
| Error E2, U12 | desktop | ![Error E2, U12, light](../../images/01-build-the-shop/u12-marketing/e2-shop-categories-holds-products-desktop-light.png) | ![Error E2, U12, dark](../../images/01-build-the-shop/u12-marketing/e2-shop-categories-holds-products-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f11-34-shop-categories-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f11-34-shop-categories-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f11-34-shop-categories-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f11-34-shop-categories-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f11-34-shop-categories-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f11-34-shop-categories-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f11-34-shop-categories-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f11-34-shop-categories-offline-phone-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Tree | E-F11-32 parent, position | tree with counts | drag (marketing) | yes |
| Name | E-F11-32 name per language | text | yes | yes |
| Address segment | E-F11-32 address segment | text | yes | yes |
| Parent, position | E-F11-32 parent, position | link, number | yes | yes |
| Image | E-F11-32 image | image | yes | no |
| Search title and description | E-F11-32 search title, description | text | yes | no |
| State | E-F11-32 state | badge: Visible, Hidden | yes | yes |
| Products | count of E-F11-03 in the category | number | no | no |

## Actions

| Action | Where | Who | Result |
|---|---|---|---|
| New category | header | marketing | a Visible category is added under the chosen parent |
| Drag | tree | marketing | moves or reorders a category with its sub-categories |
| Hide, Show | detail | marketing | the category and its sub-categories leave the menus, or come back |
| Move products | detail | marketing | moves the products and sub-categories to another category in one action |
| Delete | detail | marketing | deletes an empty category; refused while it holds products or sub-categories (BR-F11-31) |

## States

- Normal: the tree of the website with counts, and the detail of the chosen category.
- Empty: No category yet, with New category.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern (D122); a delete of a category holding 12 products is refused with Move products
  offered; a loop or a fifth level is refused.
- Read-only: sales and administrators read; the buttons are absent.
- Offline: Not available offline: a back-office screen on live, shared data (D38: only today's schedule, time and
  intervention records work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F11-32 Shop category](../../data/e-f11-32-shop-category.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F11-32 Shop category | Visible | Badge "Visible"; shown in the shop's menus; next: Hidden (UC-F11-35); a delete is allowed only when empty (BR-F11-31) | U12, U07, U03 | `u12-marketing/s-f11-34-shop-categories-e-f11-32-shop-category-visible-{desktop,phone}-{light,dark}.png`, `u07-administrator/s-f11-34-shop-categories-e-f11-32-shop-category-visible-desktop-{light,dark}.png` |
| E-F11-32 Shop category | Hidden | Badge "Hidden"; not shown with its sub-categories; next: Visible (UC-F11-35) | U12 | `u12-marketing/s-f11-34-shop-categories-e-f11-32-shop-category-hidden-{desktop,phone}-{light,dark}.png` |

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

⬅️ [S-F11-33 Themes](s-f11-33-themes.md) · ⬆️ [Up](README.md)
