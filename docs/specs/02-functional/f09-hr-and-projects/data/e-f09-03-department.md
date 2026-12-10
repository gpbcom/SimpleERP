🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-03 Department

# 🗃️ E-F9-03 Department

**Status:** ✅ specified

## Purpose

A department with its manager.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | - | - | Works | no | no |
| parent | department | no | - | - | - | no | no |
| manager | employee | no | - | - | Marc Durand | no | no |

### Merged in: E-F3-23 Team

From [E-F3-23 Team](../../f03-assistant/data/e-f03-23-team.md), merged here (the owner's answer S2-9 of 2026-11-13).
The team the flow charts name with the words "team"
([FL-F3-08](../../f03-assistant/flows/fl-f03-08-manage-and-share-conversations.md)). The owner decided to create it
([D516](../../../06-decisions/foundations/d516-naming-rules-and-the-seven-classes-of-names.md)); what it holds waits for
the owner's confirmation.

## Relations

Its table is [`hr.department`](../../../03-technical/data-model/tables/hr.md#hrdepartment).

- **Refers to:** [E-F9-03 Department](e-f09-03-department.md) (optional),
  [E-F9-01 Employee record](e-f09-01-employee-record.md) (optional)
- **Referred to by:** [E-F3-01 Conversation](../../f03-assistant/data/e-f03-01-conversation.md),
  [E-F22-09 Allocation rule](../../f22-unified-cost-management/data/e-f22-09-allocation-rule.md),
  [E-F9-04 Activity plan](e-f09-04-activity-plan.md), [E-F9-49 Position](e-f09-49-position.md),
  [E-F9-01 Employee record](e-f09-01-employee-record.md), [E-F9-32 Live position](e-f09-32-live-position.md),
  [E-F9-39 Lunch order](e-f09-39-lunch-order.md),
  [E-F9-33 Automatic scheduling setting](e-f09-33-automatic-scheduling-setting.md),
  [E-F4-29 Note template](../../f04-meetings/data/e-f04-29-note-template.md),
  [E-F7-17 Approved catalogue](../../f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md),
  [E-F7-02 Purchase request](../../f07-purchasing-and-stock/data/e-f07-02-purchase-request.md),
  [E-F6-18 Commission plan and target](../../f06-customers-and-sales/data/e-f06-18-commission-plan-and-target.md) and 2
  others, shown on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F9-01
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F9-01](../use-cases/01-people/uc-f09-01-manage-employee-records-and-contracts.md)
- [UC-F3-08 Manage and share conversations](../../f03-assistant/use-cases/08-manage-and-share-conversations/uc-f03-08-manage-and-share-conversations.md)

## Open questions

None.

---

⬅️ [E-F9-02 Contract](e-f09-02-contract.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-04 Activity plan](e-f09-04-activity-plan.md)
