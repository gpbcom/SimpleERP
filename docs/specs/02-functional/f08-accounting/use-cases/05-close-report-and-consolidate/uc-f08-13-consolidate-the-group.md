🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
📒 [F8 Accounting](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F8-05 Close, report and consolidate](README.md) › 📝 UC-F8-13 Consolidate the group

# 📝 UC-F8-13 Consolidate the group

**Status:** ✅ specified

## Summary

The parent company consolidates the group accounts from the balances its subsidiaries share with it, with mapping,
currency translation and eliminations. Each company has its own database, so the parent never reads a subsidiary's
entries.

## Personas

- [U08 External accountant](../../../../01-users/personas/u08-external-accountant.md)
- [U13 Owner](../../../../01-users/personas/u13-owner.md)

## Goal

Group accounts consolidated without spreadsheets.

## Trigger

The group's closing.

## Frequency

Yearly or quarterly.

## Preconditions

- F8 is set up in the parent company, which holds the consolidation group
  ([E-F8-11](../../data/e-f08-11-consolidation-group.md)).
- Each subsidiary of the group has accepted to share its balances
  ([UC-F8-41](uc-f08-41-share-the-balances-with-the-parent-company.md)) and has sent the balances of the closed period.

## Postconditions

- **Succeeded:** consolidated statements produced, in the parent's database, from received balances
  ([E-F8-46](../../data/e-f08-46-received-balance.md)), which become Consolidated.
- **Failed:** unmatched intercompany balances listed, and the subsidiaries whose balances are missing for the period.

## Main flow

1. The accountant of the parent opens the consolidation
   ([S-F8-13](../../screens/05-close-report-and-consolidate/s-f08-13-consolidation.md)) and picks the group and the
   period; the screen lists, for each member, the balances received and those missing.
2. Each member's account numbers are mapped to the group chart. The parent's own balances come from its own books.
3. Foreign currencies are translated.
4. Intercompany balances are eliminated
   ([BR-F8-07](../../business-rules/br-f08-07-intercompany-mirrored-and-eliminated.md)), from the balances of the
   accounts mapped as intercompany, each with its counterparty company.
5. Consolidated statements are produced, and the received balances used become Consolidated.

## Alternative flows

- 1a. Several consolidation levels: a subsidiary that is itself a parent consolidates its own group first, and shares
  its balances with its parent as any subsidiary does.
- 1b. A subsidiary has stopped sharing: its balances up to its stop stay in the group accounts, and the later periods
  are listed as not shared.

## Error flows

- 4e. An unmatched intercompany balance: listed for correction.
- 1e. A member has sent nothing for the period: the consolidation lists it and does not guess; the accountant may
  consolidate without it, or wait.

## Business rules

- [BR-F8-07 Intercompany mirrored and eliminated](../../business-rules/br-f08-07-intercompany-mirrored-and-eliminated.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)
- [BR-F8-33 Only balances are shared with the parent, with
  consent](../../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)

## Entities

- [E-F8-11 Consolidation group](../../data/e-f08-11-consolidation-group.md)
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41
- [E-F8-46 Received balance](../../data/e-f08-46-received-balance.md): read, then Consolidated
- [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md): read in the subsidiary, through UC-F8-41

## Permissions

The accountant and the owner of the parent company. A subsidiary's users never see the group accounts unless they are
users of the parent.

## Notifications

The accountant of the parent: a member has not sent the closed period, and an intercompany gap was found.

## Audit events

Each consolidation run with its group, its period and the received balances it used, and each mapping change, with who
and when.

## AI involvement

The AI proposes, people post ([BR-F8-09](../../business-rules/br-f08-09-the-ai-proposes-people-post.md)); figures come
from queries ([BR-F3-03](../../../f03-assistant/business-rules/br-f03-03-figures-come-from-queries.md)).

## API, MCP and A2A exposure

T5 operations of F8 with the caller's rights; the MCP tool of F8; no A2A skill.

## Screens

- [S-F8-13](../../screens/05-close-report-and-consolidate/s-f08-13-consolidation.md)
- [S-F8-40](../../screens/05-close-report-and-consolidate/s-f08-40-sharing-with-the-group.md) in each subsidiary

## Flowchart

See [FL-F8-05 Close, report and consolidate](../../flows/fl-f08-05-close-report-and-consolidate.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor X as Accountant
  participant C as Consolidation
  X->>C: Group Acme, November 2026
  C->>C: Read the balances received from Acme Bâtiment and Acme Services
  C->>C: Map, translate, eliminate 10,000
  C-->>X: Consolidated statements
```

## Acceptance criteria

1. **Given** Acme Bâtiment invoicing Acme Services 10,000 EUR, shown in the balances both sent with the other as
   counterparty **when** the group is consolidated **then** the 10,000 EUR is eliminated.
2. **Given** an intercompany balance of 9,800 against 10,000 **when** it is consolidated **then** the 200 EUR gap is
   listed.
3. **Given** a subsidiary in CHF **when** it is consolidated **then** it is translated at the closing rate.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.
4. **Given** Acme Services has sent nothing for November 2026 **when** the group is consolidated **then** the screen
   lists Acme Services as missing and reads none of its entries.

## Non-functional notes

None.

## Regulatory references

None.

## Related use cases

- [UC-F8-41 Share the balances with the parent company](uc-f08-41-share-the-balances-with-the-parent-company.md)
- [UC-F7-15 Trade between group
  companies](../../../f07-purchasing-and-stock/use-cases/06-benchmark-additions/uc-f07-15-trade-between-group-companies.md)

## Open questions

None.

---

⬅️ [UC-F8-12 Submit and approve expenses](../02-purchase-to-pay/uc-f08-12-submit-and-approve-expenses.md) ·
⬆️ [Up](README.md) ·
➡️ [UC-F8-14 Work with the external accountant](../01-set-up-and-post/uc-f08-14-work-with-the-external-accountant.md)
