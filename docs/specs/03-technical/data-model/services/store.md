🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🏬 Plugin store

# 🏬 Plugin store

**Status:** ✅ specified

The plugin store: listings, versions, licences and payouts. Schema `store`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F14-01 Store listing](../../../02-functional/f14-plugin-store/data/e-f14-01-store-listing.md) | `store_listing` | record | installation | - | - | Plugin or sector pack |
| [E-F14-03 Plugin version](../../../02-functional/f14-plugin-store/data/e-f14-03-plugin-version.md) | `plugin_version` | document | installation | - | `store_listing` | Frozen once signed. [E-T04-02](../../t04-plugin-runtime/data/e-t04-02-plugin-package.md) Plugin package repeats it (plugin, version, signature) |
| [E-F14-04 Plugin price plan](../../../02-functional/f14-plugin-store/data/e-f14-04-plugin-price-plan.md) | `plugin_price_plan` | record | installation | - | `store_listing` | - |
| [E-F14-05 Plugin licence](../../../02-functional/f14-plugin-store/data/e-f14-05-plugin-licence.md) | `plugin_licence` | record | installation | - | `platform.company`, `plugin_price_plan` | Accounting record kept 10 years |
| [E-F14-06 Plugin review](../../../02-functional/f14-plugin-store/data/e-f14-06-plugin-review.md) | `plugin_review` | record | installation | - | `store_listing`, `platform.company` | - |
| [E-F14-07 Plugin check report](../../../02-functional/f14-plugin-store/data/e-f14-07-plugin-check-report.md) | `plugin_check_report` | entry | installation | - | `plugin_version` | Also attached to a theme version by [E-F14-25](../../../02-functional/f14-plugin-store/data/e-f14-25-theme.md) |
| [E-F14-08 Payout](../../../02-functional/f14-plugin-store/data/e-f14-08-payout.md) | `payout` | document | installation | - | `identity.user_account`, `platform.company` | Publisher is a user ([E-F1-03](../../../02-functional/f01-administration/data/e-f01-03-user.md)) in [E-F14-22](../../../02-functional/f14-plugin-store/data/e-f14-22-test-instance.md). Kept 10 years |
| [E-F14-09 Seller report](../../../02-functional/f14-plugin-store/data/e-f14-09-seller-report.md) | `seller_report` | document | installation | - | - | Yearly, kept 10 years. Sellers are child rows |
| [E-F14-10 Private store](../../../02-functional/f14-plugin-store/data/e-f14-10-private-store.md) | `private_store` | record | installation | - | `store_listing`, `platform.company` | Plugins and client companies are join tables |
| [E-F14-11 Plugin withdrawal](../../../02-functional/f14-plugin-store/data/e-f14-11-plugin-withdrawal.md) | `plugin_withdrawal` | entry | installation | - | `store_listing` | - |
| [E-F14-12 Refund](../../../02-functional/f14-plugin-store/data/e-f14-12-refund.md) | `refund` | document | installation | - | `plugin_licence` | Purchase is read as the licence. Kept 10 years |
| [E-F14-13 Usage metric](../../../02-functional/f14-plugin-store/data/e-f14-13-usage-metric.md) | `usage_metric` | computed | installation | - | `store_listing` | - |
| [E-F14-14 Software bill of materials](../../../02-functional/f14-plugin-store/data/e-f14-14-software-bill-of-materials.md) | `software_bom` | line | installation | `plugin_version` | - | Components are child rows. One per plugin version |
| [E-F14-15 End-of-life notice](../../../02-functional/f14-plugin-store/data/e-f14-15-end-of-life-notice.md) | `end_of_life_notice` | record | installation | - | `store_listing` | - |
| [E-F14-16 Maintainer transfer](../../../02-functional/f14-plugin-store/data/e-f14-16-maintainer-transfer.md) | `maintainer_transfer` | record | installation | - | `store_listing`, `plugin_version`, `plugin_security_review` | Consents are child rows |
| [E-F14-17 Rollout](../../../02-functional/f14-plugin-store/data/e-f14-17-rollout.md) | `rollout` | record | installation | - | `plugin_version` | Stages are child rows |
| [E-F14-18 Listing translation](../../../02-functional/f14-plugin-store/data/e-f14-18-listing-translation.md) | `listing_translation` | line | installation | `store_listing` | - | - |
| [E-F14-19 Support terms](../../../02-functional/f14-plugin-store/data/e-f14-19-support-terms.md) | `support_terms` | line | installation | `plugin_price_plan` | - | One per paid plan |
| [E-F14-21 Plugin security review](../../../02-functional/f14-plugin-store/data/e-f14-21-plugin-security-review.md) | `plugin_security_review` | document | installation | - | `plugin_version`, `plugin_check_report`, `software_bom` | Frozen once signed |
| [E-F14-22 Test instance](../../../02-functional/f14-plugin-store/data/e-f14-22-test-instance.md) | `test_instance` | record | installation | - | `store_listing`, `plugin_version`, `identity.user_account`, `platform.company` | User is the publisher |
| [E-F14-23 Trial](../../../02-functional/f14-plugin-store/data/e-f14-23-trial.md) | `trial` | record | installation | - | `store_listing`, `platform.company`, `plugin_price_plan` | Installation points back to it |
| [E-F14-24 Partner listing](../../../02-functional/f14-plugin-store/data/e-f14-24-partner-listing.md) | `partner_listing` | record | installation | - | `sales.partner`, `platform.company` | Leads it receives point to it |
| [E-F14-25 Theme](../../../02-functional/f14-plugin-store/data/e-f14-25-theme.md) | `theme` | record | installation | - | `store_listing`, `plugin_price_plan` | Page says it is a store listing; kept apart for its tokens and accessibility result |
| [E-T04-02 Plugin package](../../t04-plugin-runtime/data/e-t04-02-plugin-package.md) | `store.plugin_version` | same | installation | - | - | Signed plugin version: same as plugin version |

---

⬅️ [Stock](stock.md) · ⬆️ [Up](README.md) · ➡️ [Support](support.md)
