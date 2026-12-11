🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-54 Approval type

# 🗃️ E-F9-54 Approval type

**Status:** ✅ specified

## Purpose

A kind of request that needs approval, such as a remote day or a purchase, with the people who approve it and the
fields the requester fills. HR defines it, not a configurator
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 6;
[UC-F9-48](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 80 characters; unique among the company's approval types | - | Remote day | no | no |
| approvers | ordered list of approver, each a user or a role | yes | at least 1; each approves in turn; a user who is the requester is skipped | - | The requester's manager, then HR | no | no |
| fields | ordered list of field, each with a label, a kind (text, number, date, amount, file) and required or not | no | up to 20 fields; labels unique within the type | - | Day (date, required); Reason (text) | no | no |
| origin | choice | yes | country pack, company | country pack for a starting value, company for one HR adds | country pack | no | no |
| state | choice | yes | active, hidden; the lifecycle below | active | active | no | no |

## Relations

Its table is [`hr.approval_type`](../../../03-technical/data-model/tables/hr.md#hrapproval_type).

```mermaid
erDiagram
  APPROVAL_TYPE ||--o{ APPROVAL_REQUEST : "is requested as"
```

- [E-F9-14 Approval request](e-f09-14-approval-request.md): its `type` is an approval type, and its `approvers` start
  from the type's

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : HR starts from the country pack's value or adds its own, UC-F9-48
  Active --> Hidden : HR hides it, UC-F9-48
  Hidden --> Active : HR shows it again, UC-F9-48
```

A value already used is hidden, never deleted
([BR-F9-47](../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)): a hidden value
is no longer offered for new records, and the records that use it keep it. A value never used may be deleted. A change
to the approvers or the fields applies to the requests made after it, never to a request already sent.

## Indexes and search

By name, state and origin; filter "hidden".

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV export; the starting values are imported from the country pack, never from a file.

## Used by

- [UC-F9-48 Manage the HR lists](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)
- [UC-F9-13 Request approvals and order
  lunch](../use-cases/05-workplace-services/uc-f09-13-request-approvals-and-order-lunch.md)

## Open questions

None.

---

⬅️ [E-F9-53 Time-off type](e-f09-53-time-off-type.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-55 Appraisal template](e-f09-55-appraisal-template.md)
