🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
📒 [F8 Accounting](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F8-05 Close, report and consolidate](README.md) › 📝 UC-F8-41 Share the balances with the parent company

# 📝 UC-F8-41 Share the balances with the parent company

**Status:** ✅ specified

## Summary

A subsidiary accepts once to share the balances of its accounts with its parent company, then sends them at each
closing, and can stop at any time. The parent's database keeps the group accounts. Entries never leave the subsidiary.

## Personas

- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U13 Owner](../../../../01-users/personas/u13-owner.md)
- [U08 External accountant](../../../../01-users/personas/u08-external-accountant.md)

## Goal

The group accounts are built in the parent company from the subsidiaries' balances, each subsidiary stays in control of
what it shares, and nothing but balances leaves its database.

## Trigger

The parent company invites a subsidiary; a period is closed in a subsidiary; the subsidiary's owner decides to stop
sharing.

## Frequency

One acceptance per subsidiary; one sending per closed month; a stop is rare.

## Preconditions

- Each company has its own database ([D19](../../../../06-decisions/foundations/d19-one-database-per-company.md)).
- The parent company has a consolidation group ([E-F8-11](../../data/e-f08-11-consolidation-group.md)) with the
  subsidiary as a member.
- The accountant of the parent has mapped the subsidiary's accounts to the group chart, or will before the first
  consolidation.

## Postconditions

- **Succeeded:** the consent of the subsidiary is Active ([E-F8-45 Sharing
  consent](../../data/e-f08-45-sharing-consent.md)); the balances of each closed month are in the parent's database
  ([E-F8-46 Received balance](../../data/e-f08-46-received-balance.md)); or the consent is Stopped and what was received
  stays.
- **Failed:** nothing is shared; the subsidiary's data is unchanged and no entry has left it.

## Main flow

1. The accountant of the parent company adds the subsidiary to the group on the consolidation screen
   ([S-F8-13](../../screens/05-close-report-and-consolidate/s-f08-13-consolidation.md)); an invitation goes to the
   subsidiary's administrator.
2. The administrator of the subsidiary opens Sharing with the group
   ([S-F8-40](../../screens/05-close-report-and-consolidate/s-f08-40-sharing-with-the-group.md)) and reads who asks,
   what is shared (the number, the label, the debit, the credit and the balance of each account for each closed month)
   and what is never shared (entries, customers, suppliers, employees, documents).
3. The administrator accepts, once
   ([BR-F8-33](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)). The consent
   becomes Active and a credential is created for the sending.
4. When a month is closed in the subsidiary ([UC-F8-10](uc-f08-10-close-the-period-and-the-year.md)), its balances are
   sent through the parent's API, with a token that proves which company sends. The parent stores them as received
   balances.
5. The administrator or accounting may also send a closed month at once, and sees the last month sent.
6. The parent's accountant consolidates from the received balances
   ([UC-F8-13](uc-f08-13-consolidate-the-group.md)).
7. To stop, the administrator of the subsidiary chooses Stop sharing and confirms. The consent becomes Stopped, nothing
   new is sent, and the balances already received stay in the parent's group accounts.

## Alternative flows

- 3a. The administrator declines: the consent becomes Declined and the parent is told.
- 4a. A month is sent again after a correction before the parent used it: the new balances replace the old ones, which
  become Superseded.
- 4b. A month is sent again after a consolidation used it: the new balances are received beside the old ones and the
  parent's accountant sees the difference.
- 7a. The parent removes the subsidiary from the group: the consent becomes Stopped, with the reason.
- 4c. The subsidiary chose not to send automatically: the months are sent by hand at step 5.

## Error flows

- 4e. The parent's API does not answer: the sending is retried
  ([BR-F3-32](../../../f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)), then the subsidiary's
  administrator is told and the month stays to send.
- 4f. The month is not closed: it is not sent.
- 4g. A sending carries something other than balances, such as an entry line: the parent's API refuses it and nothing is
  stored.
- 3e. The token is no longer valid, because the consent was stopped: the sending is refused.
- Any step: a service does not answer; the call is retried first, then the message follows the error pattern
  ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)) and what the user typed stays on the screen.

## Business rules

- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-02 Lock dates](../../business-rules/br-f08-02-lock-dates.md)

## Entities

- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): created, accepted, declined, stopped
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): created at the parent, superseded
- [E-F8-11 Consolidation group](../../data/e-f08-11-consolidation-group.md): read and changed at the parent, the members

## Permissions

The administrator of the subsidiary accepts, declines and stops; its accounting sends a closed month; the owner reads.
At the parent, the accountant and the owner invite and read the received balances.

## Notifications

The subsidiary's administrator: an invitation arrives, a sending failed. The parent's accountant: a subsidiary accepted,
declined or stopped, and a closed month is missing.

## Audit events

Each invitation, acceptance, decline and stop with who and when; each sending with its month, its count of accounts and
its result; each balance superseded or consolidated.

## AI involvement

None. A consent is always a person's act: the AI assistant may open the screen and explain it, never accept or stop for
the person ([BR-F3-07](../../../f03-assistant/business-rules/br-f03-07-no-deletes-no-irreversible-acts.md)).

## API, MCP and A2A exposure

T5 operations of F8 with the caller's rights. The sending is an endpoint of the parent's API that only accepts balances
and needs a verified token
([D592](../../../../06-decisions/technical/d592-caller-from-a-verified-token-never-a-header.md)). The MCP tool of F8 may
read and never accept or stop. No A2A skill.

## Screens

- [S-F8-40](../../screens/05-close-report-and-consolidate/s-f08-40-sharing-with-the-group.md)
- [S-F8-13](../../screens/05-close-report-and-consolidate/s-f08-13-consolidation.md) at the parent

## Flowchart

See [FL-F8-05 Close, report and consolidate](../../flows/fl-f08-05-close-report-and-consolidate.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor P as Parent accountant
  actor A as Subsidiary administrator
  participant S as Subsidiary
  participant G as Parent API
  P->>G: Invite Acme Services
  G-->>A: Invitation
  A->>S: Accept, once
  S->>G: Balances of 2026-11, account 411000 14,641.80
  G-->>S: Received
  A->>S: Stop sharing on 2026-12-10
  S-->>G: Nothing more is sent, 2026-01 to 2026-11 stay
```

## Acceptance criteria

1. **Given** Acme Holding's invitation **when** the administrator of Acme Services accepts **then** the consent is
   Active and no balance is sent until a month is closed.
2. **Given** November 2026 closed in Acme Services with account 411000 at 14,641.80 EUR **when** the sending runs
   **then** Acme Holding receives that balance and no entry.
3. **Given** a sending that carries a journal entry line **when** the parent's API receives it **then** it is refused
   and nothing is stored.
4. **Given** a consent stopped on 2026-12-10 **when** December is closed **then** nothing is sent and the balances from
   2026-01 to 2026-11 stay in the group accounts.
5. **Given** October sent again before any consolidation used it **when** it is received **then** the first balances are
   Superseded.

## Non-functional notes

A sending of 500 accounts is received within 5 seconds; every change is audited.

## Regulatory references

None: the group accounts follow
[CR-FR-002](../../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md) in the
parent.

## Related use cases

- [UC-F8-13 Consolidate the group](uc-f08-13-consolidate-the-group.md)
- [UC-F8-10 Close the period and the year](uc-f08-10-close-the-period-and-the-year.md)
- [UC-F7-15 Trade between group
  companies](../../../f07-purchasing-and-stock/use-cases/06-benchmark-additions/uc-f07-15-trade-between-group-companies.md)

## Open questions

None.

---

⬅️ [UC-F8-40 Keep cash-basis books](../12-audit-leases-and-special-books/uc-f08-40-keep-cash-basis-books.md) ·
⬆️ [Up](README.md)
