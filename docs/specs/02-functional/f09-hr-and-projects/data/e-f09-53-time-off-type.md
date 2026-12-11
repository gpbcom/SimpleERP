🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-53 Time-off type

# 🗃️ E-F9-53 Time-off type

**Status:** ✅ specified

## Purpose

A kind of time off HR offers, such as paid leave or sick leave, with its unit and what it needs. It is one of the four
HR lists that HR manages on one settings screen
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 6;
[UC-F9-48](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 80 characters; unique among the company's time-off types | - | Paid leave | no | no |
| unit | choice | yes | days, half-days, hours | days | days | no | no |
| paid | yes or no | yes | - | yes | yes | no | no |
| needs an allocation | yes or no | yes | yes: a request is refused when the employee's balance of this type is too low, [BR-F9-05](../business-rules/br-f09-05-time-off-follows-its-type.md) | yes | yes | no | no |
| needs an approval | yes or no | yes | no: the request is approved on submission | yes | yes | no | no |
| needs a document | yes or no | yes | yes: the request cannot be submitted without a file, such as a medical certificate | no | no | no | no |
| origin | choice | yes | country pack, company | country pack for a starting value, company for one HR adds | country pack | no | no |
| state | choice | yes | active, hidden; the lifecycle below | active | active | no | no |

## Relations

Its table is [`hr.time_off_type`](../../../03-technical/data-model/tables/hr.md#hrtime_off_type).

```mermaid
erDiagram
  TIME_OFF_TYPE ||--o{ TIME_OFF_ALLOCATION : "is granted as"
  TIME_OFF_TYPE ||--o{ TIME_OFF_REQUEST : "is asked as"
```

- [E-F9-08 Time-off allocation](e-f09-08-time-off-allocation.md): its `type` is a time-off type
- [E-F9-09 Time-off request](e-f09-09-time-off-request.md): its `type` is a time-off type

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : HR starts from the country pack's value or adds its own, UC-F9-48
  Active --> Hidden : HR hides it, UC-F9-48
  Hidden --> Active : HR shows it again, UC-F9-48
```

A value already used is hidden, never deleted
([BR-F9-47](../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)): a hidden value
is no longer offered for new records, and the records that use it keep it. A value never used may be deleted.

## Indexes and search

By name, unit, state and origin; filter "hidden" and "used by no request".

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV export; the starting values are imported from the country pack, never from a file.

## Used by

- [UC-F9-48 Manage the HR lists](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)
- [UC-F9-09 Request and approve time off](../use-cases/03-time/uc-f09-09-request-and-approve-time-off.md)

## Open questions

None.

---

⬅️ [E-F9-52 Online course](e-f09-52-online-course.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-54 Approval type](e-f09-54-approval-type.md)
