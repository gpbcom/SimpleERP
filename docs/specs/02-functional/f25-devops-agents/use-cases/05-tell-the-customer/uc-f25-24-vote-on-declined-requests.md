🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🤖 [F25 DevOps agents (hosted edition)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F25-05 Tell the customer](README.md) › 📝 UC-F25-24 Vote on declined requests

# 📝 UC-F25-24 Vote on declined requests

**Status:** ✅ specified

## Summary

Anyone reads the public list of declined requests, anonymised, without signing in
([D599](../../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 5). Voting
needs a signed-in account: owners and administrators of hosted companies vote, one vote per company; a request passing
the threshold is studied again.

## Personas

- [U13 Owner](../../../../01-users/personas/u13-owner.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Goal

Customers weigh in on what the product does next.

## Trigger

Browsing requests; a request declined.

## Frequency

Occasional.

## Preconditions

- Reading: none, no account is needed.
- Voting: a signed-in owner or administrator of a hosted company.

## Postconditions

- Success: vote counted.
- Failure: none.

## Main flow

1. The reader opens Public requests (S-F25-24), signed in or not.
2. They read declined requests with reasons and vote counts.
3. A signed-in owner or administrator votes (one vote per company, BR-F25-31).
4. Past the threshold, the request is studied again (BR-F25-17).

## Alternative flows

- 3a. Withdraw a vote.
- 3b. The reader is signed out and presses Vote: the sign-in page opens, and after signing in the screen returns to the
  same request.

## Error flows

- 3e. Second vote of the same company: refused.
- 3f. A signed-in employee who is neither owner nor administrator presses Vote: refused, the list stays readable.
- Any step: a service does not answer; the call is retried first (BR-F3-32), then the message follows the error pattern
  (D122) and what was typed stays on the screen.

## Business rules

- [BR-F25-17 Declined requests stay public as votes](../../business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [BR-F25-31 Reading is public, voting and following need an
  account](../../business-rules/br-f25-31-reading-is-public-voting-and-following-need-an-account.md)

## Entities

- [E-F25-14 Vote](../../data/e-f25-14-vote.md)
- [E-F25-03 USER ticket](../../data/e-f25-03-user-ticket.md)

## Permissions

Anyone reads the list, signed in or not. Voting and withdrawing a vote need a signed-in owner or administrator of a
hosted company.

## Notifications

- Voters when a request they voted for is studied again or shipped.

## Audit events

Votes.

## AI involvement

The AI assistant finds similar requests.

## API, MCP and A2A exposure

Through the API (T5) and as AI assistant tools (T6), with the caller's rights (BR-F3-34).

## Screens

- [S-F25-24 Public requests](../../screens/05-tell-the-customer/s-f25-24-public-requests.md)

## Flowchart

See [FL-F25-05 Tell the customer](../../flows/fl-f25-05-tell-the-customer.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor O as Owner
  participant P as Public requests
  participant AG as DevOps agents
  O->>P: Vote Export payslips to Silae
  P->>P: 26 votes
  P->>AG: Study again
```

## Acceptance criteria

1. **Given** a declined request **when** listed **then** no company or person name shows.
2. **Given** a second vote of the same company **when** cast **then** refused.
3. **Given** 26 votes with a threshold of 25 **when** reached **then** studied again.
4. **Given** a visitor who is not signed in **when** they open Public requests **then** the list shows with its votes
   and the Vote button leads to the sign-in page.
5. **Given** a signed-in administrator of Acme **when** they vote for "Kanban for purchases" **then** the count goes
   from 9 to 10 and no company name shows.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

None.

## Related use cases

- [UC-F25-14 Follow my request's status](uc-f25-14-follow-my-request-s-status.md)
- [UC-F25-16 Offer the feature factory for a custom need](uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)

## Open questions

None.

---

⬅️ [UC-F25-23](../02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md) · ⬆️ [Up](README.md) ·
➡️ [UC-F25-25 Read the public roadmap](../07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
