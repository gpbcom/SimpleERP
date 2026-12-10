🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🏗️ Factory

# 🏗️ Factory

**Status:** ✅ specified

The feature factory. Schema `factory`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F19-01 Feature request](../../../02-functional/f19-feature-factory/data/e-f19-01-feature-request.md) | `feature_request` | record | closed service | - | `platform.company` | - |
| [E-F19-02 Feature specification](../../../02-functional/f19-feature-factory/data/e-f19-02-feature-specification.md) | `feature_specification` | document | closed service | - | `feature_request` | - |
| [E-F19-03 Feature subscription](../../../02-functional/f19-feature-factory/data/e-f19-03-feature-subscription.md) | `feature_subscription` | record | closed service | - | `feature_request`, `platform.company` | - |
| [E-F19-04 Generated plugin version](../../../02-functional/f19-feature-factory/data/e-f19-04-generated-plugin-version.md) | `plugin_version` | document | closed service | - | `feature_request` | Generated code, signed; apart from the store's [E-F14-03](../../../02-functional/f14-plugin-store/data/e-f14-03-plugin-version.md) |
| [E-F19-05 Feature check report](../../../02-functional/f19-feature-factory/data/e-f19-05-feature-check-report.md) | `feature_check_report` | entry | closed service | - | `plugin_version` | - |
| [E-F19-07 Feature promotion](../../../02-functional/f19-feature-factory/data/e-f19-07-feature-promotion.md) | `feature_promotion` | record | closed service | - | `feature_request` | - |
| [E-F19-08 Promotion credit](../../../02-functional/f19-feature-factory/data/e-f19-08-promotion-credit.md) | `promotion_credit` | document | closed service | - | `feature_promotion`, `platform.company` | Refs the promotion that earns the credit; the page names the promoter company only |
| [E-F19-10 Feature withdrawal](../../../02-functional/f19-feature-factory/data/e-f19-10-feature-withdrawal.md) | `feature_withdrawal` | record | closed service | - | `feature_request` | - |
| [E-F19-11 Delivery commitment](../../../02-functional/f19-feature-factory/data/e-f19-11-delivery-commitment.md) | `delivery_commitment` | record | closed service | - | `feature_request` | - |
| [E-F19-12 Feature refund](../../../02-functional/f19-feature-factory/data/e-f19-12-feature-refund.md) | `feature_refund` | document | closed service | - | `feature_subscription`, `billing.usage_invoice`, `platform.company` | - |
| [E-F19-13 Code handover](../../../02-functional/f19-feature-factory/data/e-f19-13-code-handover.md) | `code_handover` | record | closed service | - | `plugin_version` | Source archive and data export are files in object storage |
| [E-F19-14 Security and privacy review](../../../02-functional/f19-feature-factory/data/e-f19-14-security-and-privacy-review.md) | `security_review` | record | closed service | - | `plugin_version`, `legal.ai_use`, `platform.company` | - |
| [E-F19-15 Factory posting](../../../02-functional/f19-feature-factory/data/e-f19-15-factory-posting.md) | `factory_posting` | record | closed service | - | `billing.usage_invoice`, `accounting.journal_entry`, `platform.company` | Hand-off to F8; the journal entry itself lives in accounting |
| [E-F19-16 Feature defect](../../../02-functional/f19-feature-factory/data/e-f19-16-feature-defect.md) | `feature_defect` | record | closed service | - | `feature_subscription`, `plugin_version`, `feature_refund` | - |
| [E-F19-17 Catalogue change](../../../02-functional/f19-feature-factory/data/e-f19-17-catalogue-change.md) | `catalogue_change` | record | closed service | - | `feature_request` | - |
| [E-F19-18 Funding pledge](../../../02-functional/f19-feature-factory/data/e-f19-18-funding-pledge.md) | `funding_pledge` | record | closed service | - | `feature_request`, `billing.usage_invoice`, `platform.company` | - |
| [E-F19-19 Feature maintenance plan](../../../02-functional/f19-feature-factory/data/e-f19-19-feature-maintenance-plan.md) | `maintenance_plan` | record | closed service | - | `plugin_version` | - |

---

⬅️ [DevOps](devops.md) · ⬆️ [Up](README.md) · ➡️ [Gateway](gateway.md)
