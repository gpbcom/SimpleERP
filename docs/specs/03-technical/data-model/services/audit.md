🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🧾 Audit

# 🧾 Audit

**Status:** ✅ specified

The audit trail. Schema `audit`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-20 SIEM destination](../../../02-functional/f01-administration/data/e-f01-20-siem-destination.md) | `siem_destination` | setting | company | - | - | - |
| [E-T03-01 Audit entry](../../t03-audit-trail/data/e-t03-01-audit-entry.md) | `audit_entry` | entry | company | - | - | - |
| [E-T03-02 AI action detail](../../t03-audit-trail/data/e-t03-02-ai-action-detail.md) | `ai_action_detail` | line | company | `audit_entry` | `ai.ai_model` | - |
| [E-T03-03 Chain checkpoint](../../t03-audit-trail/data/e-t03-03-chain-checkpoint.md) | `chain_checkpoint` | entry | company | - | `audit_entry` | - |

---

⬅️ [AI](ai.md) · ⬆️ [Up](README.md) · ➡️ [Billing](billing.md)
