🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F20-04 Govern the AI assistant](README.md) › 📝 UC-F20-33 Publish a new version of the hosted offer

# 📝 UC-F20-33 Publish a new version of the hosted offer

**Status:** ✅ specified

## Summary

The publisher (the SimpleERP hosting engineer) publishes a new version of the single hosted offer: its price, its
included quotas of AI, connectors, scraping and storage, its support times and its start date. Every hosted company is
told 30 days before it applies, and the version in force is never changed.

## Personas

- [U48 Hosting engineer](../../../../01-users/personas/u48-hosting-engineer.md), who publishes
- [U13 Owner](../../../../01-users/personas/u13-owner.md), who is told
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md), who is told

## Goal

The offer changes in the open: no customer meets a new price or a smaller quota without notice.

## Trigger

The publisher decides a new price, quota or time; or corrects a version.

## Frequency

A few times a year.

## Preconditions

- A version of the offer is in force ([E-F20-12](../../data/e-f20-12-support-plan.md)).
- The publisher has the right to publish the offer (hosting engineer).

## Postconditions

- **Succeeded:** a new version is Announced with its start date; every hosted company has been told; at the start date
  it becomes In force and the previous one Ended.
- **Failed:** nothing is published, the draft stays on the screen.

## Main flow

1. The hosting engineer opens Offer versions
   ([S-F20-33](../../screens/04-govern-the-assistant/s-f20-33-offer-versions.md)) and chooses New version; the form
   starts from the version in force.
2. They change the price, the included quotas (AI tokens, connector calls, scraped pages, storage in GB), the prices of
   the extra units and of an extra GB, the support times, the calls and the start date.
3. SimpleERP checks that the start date is at least 30 days away
   ([BR-F20-24](../../business-rules/br-f20-24-a-new-version-of-the-offer-applies-after-its-notice.md)) and shows what
   changes against the version in force.
4. The engineer publishes. The version becomes Announced and is audited.
5. The owner and the administrators of every hosted company are told, with what changes and the date.
6. On the start date the version becomes In force, the previous one Ended, and the next month's quotas of every company
   follow it ([E-F22-05](../../../f22-unified-cost-management/data/e-f22-05-hosted-quota.md)).

## Alternative flows

- 3a. The change is in the customer's favour (a lower price, a bigger quota): the start date may be today.
- 4a. An Announced version is wrong: the engineer publishes a newer version before it starts; the wrong one is marked
  Ended without ever being in force, and the customers are told again.

## Error flows

- 3e. Start date less than 30 days away and the change is not in the customer's favour: refused, the form shows the
  earliest date.
- 2e. A quota or price missing: refused, the field is named.
- Any step: a service does not answer; the call is retried first (BR-F3-32), then the message follows the error pattern
  (D122) and what was typed stays on the screen.

## Business rules

- [BR-F20-24 A new version of the offer applies after its
  notice](../../business-rules/br-f20-24-a-new-version-of-the-offer-applies-after-its-notice.md)
- [BR-F20-11 Response times of the hosted offer](../../business-rules/br-f20-11-response-times-per-plan.md)
- [BR-F22-09 Hosted: quota, then
  units](../../../f22-unified-cost-management/business-rules/br-f22-09-hosted-quota-then-units.md)

## Entities

- [E-F20-12 Hosted offer](../../data/e-f20-12-support-plan.md): created, then its state moves with the dates
- [E-F22-05 Hosted quota](../../../f22-unified-cost-management/data/e-f22-05-hosted-quota.md): read at each month's
  start

## Permissions

The hosting engineer publishes. The owner and the administrators of a hosted company read and are told.

## Notifications

- The owner and the administrators of every hosted company: when a version is published, with what changes, and the
  day it applies; again 7 days before it starts.

## Audit events

Each version published, the publisher, the day, the version it follows, and each state change.

## AI involvement

None. The AI assistant may answer "what does the offer include" from the version in force.

## API, MCP and A2A exposure

Through the API (T5) and as AI assistant tools (T6), with the caller's rights (BR-F3-34).

## Screens

- [S-F20-33 Offer versions](../../screens/04-govern-the-assistant/s-f20-33-offer-versions.md)

## Flowchart

See [FL-F20-04 Govern the AI assistant](../../flows/fl-f20-04-govern-the-assistant.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor E as Hosting engineer
  participant S as Offer versions
  actor O as Owner
  E->>S: New version 4, starts 2027-01-15
  S->>S: 31 days, accepted
  S-->>O: Notice: what changes, from 2027-01-15
  S->>S: 2027-01-15: version 4 in force
```

## Acceptance criteria

1. **Given** version 3 in force **when** the engineer publishes version 4 on 2026-12-15 to start on 2027-01-15 **then**
   version 4 is Announced and every owner and administrator is told.
2. **Given** a start date on 2026-12-30 and a higher price **when** published **then** it is refused with 2027-01-14 as
   the earliest date.
3. **Given** a bigger storage quota **when** it starts the day it is published **then** it is accepted.
4. **Given** 2027-01-15 **when** the day arrives **then** version 4 is In force and version 3 Ended.
5. **Given** version 3 in force **when** the engineer tries to change its price **then** it is refused: a change is a
   new version.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

Support rules of the France country pack: [CR-FR-199 Notifying a personal data
breach](../../../../10-country-packs/france/data-protection/cr-fr-199-personal-data-breach-notification.md), [CR-FR-049
Processors and transfers outside the
EU](../../../../10-country-packs/france/data-protection/cr-fr-049-processors-and-transfers.md).

## Related use cases

- [UC-F20-19 See the hosted offer and its times](uc-f20-19-choose-a-support-plan-and-see-its-times.md)
- [UC-F20-24 Credit missed service-level
  targets](../06-after-an-incident/uc-f20-24-credit-missed-service-level-targets.md)

## Open questions

None.

---

⬅️ [UC-F20-20 Export a support conversation](uc-f20-20-export-a-support-conversation.md) · ⬆️ [Up](README.md)
