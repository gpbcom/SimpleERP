🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🤖 [F25 DevOps agents (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F25-31 Reading is public, voting and following need an account

# 📏 BR-F25-31 Reading is public, voting and following need an account

**Status:** ✅ specified

## Statement

The public roadmap, the changelog and the list of declined requests are read by anyone, without signing in. Voting on a
declined request, withdrawing a vote and following a roadmap item need a signed-in account. The three public reads hold
no customer data: no company, no person, no private ticket.

## Why

The owner asked on 2026-12-10 that anyone can read what the product does and what it declines, and that only the actions
that name someone need an account
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 5). It is the one
exception to [D592](../../../06-decisions/technical/d592-caller-from-a-verified-token-never-a-header.md), which asks
every route but health for a verified caller: the three read-only routes need none.

## Examples

| Case | Result |
|---|---|
| A visitor opens the roadmap on a phone | passes: items shown, no sign-in page |
| A visitor opens the changelog | passes: every module and release listed |
| A visitor opens the declined requests | passes: reasons and vote counts shown |
| A visitor presses Vote | fails: the sign-in page opens, then the vote screen returns |
| A signed-in administrator votes | passes: counted once for the company |
| A visitor sends a write to a public route | fails: refused, no caller |
| A public route would return a company name | fails: never, the model of the feed has no such field |

## Applies to

- [UC-F25-24 Vote on declined requests](../use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [UC-F25-25 Read the public roadmap](../use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- [UC-F25-28 Follow the changelog of my
  modules](../use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- [BR-F25-17 Declined requests stay public as votes](br-f25-17-declined-requests-stay-public-as-votes.md)
- [BR-F25-18 The roadmap shows accepted tickets only](br-f25-18-the-roadmap-shows-accepted-tickets-only.md)

## Exceptions

None. Anything that is not one of the three reads asks for a verified caller.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F25-30](br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) · ⬆️ [Up](README.md)
