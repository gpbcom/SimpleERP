🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
👥 [F9 HR and projects](../../README.md) › 📝 [Use cases](../README.md) › 📝 [Use cases: FL-F9-15](README.md) ›
📝 UC-F9-48 Manage the HR lists

# 📝 UC-F9-48 Manage the HR lists

**Status:** ✅ specified

## Summary

HR manages four lists on one HR settings screen: the time-off types, the approval types, the appraisal templates and the
recruitment stages. Each list starts with the values of the country pack, HR adds its own, and a value already used is
hidden, never deleted
([BR-F9-47](../../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)).

## Personas

- [U06 Human resources](../../../../01-users/personas/u06-hr.md), who manages the lists

## Goal

The values people choose from in HR forms are the company's own, and old records never lose the value they used.

## Trigger

HR opens HR settings, or a company starts with HR and finds the lists already filled by its country pack.

## Frequency

At set-up, then a few times a year.

## Preconditions

- The company has a country pack, or accepts empty lists
  ([BR-F9-47](../../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)).
- HR may change HR settings ([E-F1-06 Role](../../../f01-administration/data/e-f01-06-role.md)).

## Postconditions

- **Succeeded:** the lists hold the values HR chose, and the forms offer the visible ones.
- **Failed:** nothing changed, and the message says which value is used or which rule refused it.

## Main flow

1. HR opens HR settings ([S-F9-45](../../screens/15-work-location-headcount-and-learning/s-f09-45-hr-settings.md)) and
   picks a list: time-off types, approval types, appraisal templates or recruitment stages.
2. The list shows the country pack's values with the origin "country pack", and the company's own with "company".
3. HR adds a value with its fields: for a time-off type its unit, whether it is paid, and whether it needs an
   allocation, an approval or a document ([E-F9-53](../../data/e-f09-53-time-off-type.md)); for an approval type its
   approvers and its fields ([E-F9-54](../../data/e-f09-54-approval-type.md)); for an appraisal template its questions
   and its rhythm ([E-F9-55](../../data/e-f09-55-appraisal-template.md)); for a recruitment stage its order and whether
   it ends the process ([E-F9-56](../../data/e-f09-56-recruitment-stage.md)).
4. HR saves, and the value is offered at once in the forms that use the list.
5. HR changes a value, or reorders the stages, and saves; records already made keep what they had.
6. HR hides a value that is no longer wanted: it is no longer offered, and the records that use it keep it.

## Alternative flows

- 3a. HR copies a country pack value to change one detail: the copy is a company value, and the pack's one stays.
- 6a. HR shows a hidden value again: it is offered again.
- 6b. A value used by no record is deleted instead of hidden, when HR asks.

## Error flows

- 6e. HR deletes a value that a record uses: refused, with the number of records, and "Hide" offered
  ([BR-F9-47](../../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)).
- 6f. HR hides the last recruitment stage that ends the process: refused.
- 3e. Two values of one list share a name, an approval type has no approver, or an appraisal template has no question:
  refused, with the field named.
- Any step: a service does not answer; the call is retried first
  ([BR-F3-32](../../../f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)), then the message follows the
  error pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)) and the lists stay as they were.

## Business rules

- [BR-F9-47 HR lists start with the country pack and hide used
  values](../../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)
- [BR-F9-05 Time off follows its type](../../business-rules/br-f09-05-time-off-follows-its-type.md)
- [BR-F9-11 Candidate data has a term](../../business-rules/br-f09-11-candidate-data-has-a-term.md)

## Entities

- [E-F9-53 Time-off type](../../data/e-f09-53-time-off-type.md): created, changed, hidden, shown, deleted when unused
- [E-F9-54 Approval type](../../data/e-f09-54-approval-type.md): created, changed, hidden, shown, deleted when unused
- [E-F9-55 Appraisal template](../../data/e-f09-55-appraisal-template.md): created, changed, hidden, shown, deleted when
  unused
- [E-F9-56 Recruitment stage](../../data/e-f09-56-recruitment-stage.md): created, changed, ordered, hidden, shown,
  deleted when unused

## Permissions

HR changes the four lists. A manager and an employee choose from the visible values in the forms and never see the
settings. An administrator may read the settings.

## Notifications

None: a change to a list is read by people the next time they open a form. HR sees an error at once.

## Audit events

Each value created, changed, hidden, shown or deleted, with the old and the new value, who and when.

## AI involvement

The AI assistant may suggest the questions of an appraisal template, flagged as AI
([BR-F9-12](../../business-rules/br-f09-12-ai-calls-say-they-are-ai.md)); HR reviews and saves them, and it never hides
or deletes a value.

## API, MCP and A2A exposure

T5 operations on the four lists with the caller's rights; read access for the forms that offer the values; no A2A skill.

## Screens

- [S-F9-45 HR settings](../../screens/15-work-location-headcount-and-learning/s-f09-45-hr-settings.md)

## Flowchart

See [FL-F9-15 Work location, headcount, careers and
learning](../../flows/fl-f09-15-work-location-headcount-and-learning.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor H as HR
  participant S as HR settings
  participant F as HR forms
  H->>S: Open the time-off types
  S-->>H: Paid leave, sick leave (country pack)
  H->>S: Add Study day, in days, paid, no allocation
  S->>F: Study day is offered
  H->>S: Hide Unpaid leave, used by 14 requests
  S-->>H: Hidden, the 14 requests keep it
```

## Acceptance criteria

1. **Given** a new French company **when** HR opens the time-off types **then** the values of the country pack are
   listed with the origin "country pack".
2. **Given** a time-off type "Study day" in days, paid, with no allocation **when** HR saves it **then** an employee
   can request it and no balance is asked.
3. **Given** "Unpaid leave" used by 14 requests **when** HR deletes it **then** it is refused, and **when** HR hides it
   **then** the 14 requests keep it and no new request can choose it.
4. **Given** an approval type with no approver **when** HR saves it **then** it is refused.
5. **Given** three recruitment stages, one of which ends the process **when** HR hides that one **then** it is refused.

## Non-functional notes

A list of up to 200 values opens in less than a second.

## Regulatory references

The values the country pack starts with come from it
([CR-FR-044 Paid leave](../../../../10-country-packs/france/labour/cr-fr-044-paid-leave.md) for France); no article is
cited here.

## Related use cases

- [UC-F9-09 Request and approve time off](../03-time/uc-f09-09-request-and-approve-time-off.md)
- [UC-F9-13 Request approvals and order lunch](../05-workplace-services/uc-f09-13-request-approvals-and-order-lunch.md)
- [UC-F9-11 Run appraisals and track skills](../04-grow/uc-f09-11-run-appraisals-and-track-skills.md)
- [UC-F9-06 Run the applicant pipeline](../02-recruit/uc-f09-06-run-the-applicant-pipeline.md)

## Open questions

None.

---

⬅️ [UC-F9-47 Publish and sell online courses](uc-f09-47-publish-and-sell-online-courses.md) · ⬆️ [Up](README.md) ·
➡️ [UC-F9-49 Set the steps of a project's tasks](uc-f09-49-set-the-steps-of-a-projects-tasks.md)
