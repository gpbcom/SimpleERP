🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-14 Approval request

# 🗃️ E-F9-14 Approval request

**Status:** ✅ specified

## Purpose

A request needing approval.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| type | link to [E-F9-54 Approval type](e-f09-54-approval-type.md) | yes | a visible type | - | Remote day | no | no |
| requester | employee | yes | - | - | Léa Moreau | no | no |
| approvers | users | yes | start from the approvers of the type, in its order | the type's approvers | Marc Durand | no | no |
| state | to approve, approved, refused | yes | - | to approve | approved | no | no |

## Relations

Its table is [`hr.approval_request`](../../../03-technical/data-model/tables/hr.md#hrapproval_request).

- **Refers to:** [E-F9-54 Approval type](e-f09-54-approval-type.md),
  [E-F9-01 Employee record](e-f09-01-employee-record.md), [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md)
  (optional)
- **Lists it holds:** approver

- [E-F9-54 Approval type](e-f09-54-approval-type.md): the list value this record uses; a hidden value stays on the
  records that already use it

## Lifecycle

```mermaid
stateDiagram-v2
  state "To approve" as ToApprove
  [*] --> ToApprove : UC-F9-13
  ToApprove --> Approved : UC-F9-13
  ToApprove --> Refused : UC-F9-13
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

- [UC-F9-13](../use-cases/05-workplace-services/uc-f09-13-request-approvals-and-order-lunch.md)

## Open questions

None.

---

⬅️ [E-F9-13 Company vehicle](e-f09-13-company-vehicle.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-15 Visitor](e-f09-15-visitor.md)
