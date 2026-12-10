🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
📏 [Business rules](README.md) › 📏 BR-F9-47 HR lists start with the country pack and hide used values

# 📏 BR-F9-47 HR lists start with the country pack and hide used values

**Status:** ✅ specified

## Statement

Each of the four HR lists (time-off types, approval types, appraisal templates and recruitment stages) starts with the
values of the company's country pack, HR may add its own and change them, and a value that a record already uses is
hidden, never deleted; a hidden value is no longer offered for new records and stays on the records that use it.

## Why

The values of these lists are what old records point to: deleting one would break a leave balance, an appraisal or an
applicant's history. The country pack gives a company that starts today a working list. The owner's answer: "HR users
manage the four lists on one HR settings screen. Each list starts with the country pack's values. A value already used
can be hidden, not deleted"
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 6).

## Examples

| Case | Result |
|---|---|
| A company in France opens HR settings for the first time | Time-off types hold the pack's paid leave, sick leave and the other values, each with its origin "country pack" |
| HR adds "Study day" | A time-off type with the origin "company", offered at once |
| HR hides "Unpaid leave", already used by 14 requests | Hidden: not offered for a new request, and the 14 requests keep it |
| HR deletes "Study day", used by no request | Deleted |
| HR deletes "Unpaid leave", used by 14 requests | Refused: it can only be hidden |
| HR hides the last recruitment stage that ends the process | Refused: one such stage stays visible |

## Applies to

- [UC-F9-48 Manage the HR lists](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)
- [E-F9-53 Time-off type](../data/e-f09-53-time-off-type.md)
- [E-F9-54 Approval type](../data/e-f09-54-approval-type.md)
- [E-F9-55 Appraisal template](../data/e-f09-55-appraisal-template.md)
- [E-F9-56 Recruitment stage](../data/e-f09-56-recruitment-stage.md)
- [BR-F9-05 Time off follows its type](br-f09-05-time-off-follows-its-type.md)

## Exceptions

The last recruitment stage that ends the process cannot be hidden. A company with no country pack starts with empty
lists.

## Configurable

Yes: HR adds, renames, orders and hides values. The starting values come from the country pack and change only with it.

## Open questions

None.

---

⬅️ [BR-F9-46 Certificates follow a passed assessment](br-f09-46-certificates-follow-a-passed-assessment.md) ·
⬆️ [Up](README.md) ·
➡️ [BR-F9-48 A project has its own steps, each open or done](br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)
