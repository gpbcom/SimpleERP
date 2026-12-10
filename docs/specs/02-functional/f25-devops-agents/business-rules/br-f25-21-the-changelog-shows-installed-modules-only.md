🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🤖 [F25 DevOps agents (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F25-21 The changelog shows installed modules only

# 📏 BR-F25-21 The changelog shows installed modules only

**Status:** ✅ specified

## Statement

The changelog shows an entry only for a module the company has installed; an entry for a module the company does not
have is never shown, counted or summarised for that company. This is the signed-in view: the public changelog, read
without signing in, belongs to no company and lists every module
([BR-F25-31](br-f25-31-reading-is-public-voting-and-following-need-an-account.md)).

## Why

Release notes of modules a company does not use are noise and may reveal products it has not bought. The owner asked for
a customer-facing changelog ([D544](../../../06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md)).

## Examples

| Case | Result |
|---|---|
| A payroll entry, payroll installed | shown |
| A manufacturing entry, manufacturing not installed | not shown |
| A module installed after the release | older entries shown, marked as before installation |
| A module removed | its entries leave the list and stay in the history |
| The AI assistant asked about a module not installed | it says the module is not installed |

## Applies to

- [UC-F25-28](../use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- [BR-F25-09 The customer is told in plain words](br-f25-09-customer-told-in-plain-words.md)

## Exceptions

The public changelog read by a signed-out reader lists every module, since it names no company.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F25-20](br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F25-22 A contract gives each role its own files](br-f25-22-a-contract-gives-each-role-its-own-files.md)
