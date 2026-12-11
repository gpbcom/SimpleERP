🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🛡️ [F1 Administration](../README.md) ›
📏 [Business rules](README.md) › 📏 BR-F1-37 An account is reduced one year after the person left

# 📏 BR-F1-37 An account is reduced one year after the person left

**Status:** ✅ specified

## Statement

One year after a user was deactivated, a nightly job reduces the account: the e-mail, the preferences and the sign-in
history are erased, and only the name stays, on the records the person signed, for as long as the law keeps them. A
reduced account cannot be reactivated.

## Why

The account of a leaver is kept at first, so that the history stays whole and a return is easy (BR-F1-21). Personal data
must not be kept longer than needed (GDPR, Article 5(1)(e)), while the records the person signed must keep their name
for their legal period. The owner's answer: "Reduced after 1 year"
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 12;
[D75](../../../06-decisions/f01-administration/d75-leavers-personal-data.md)).

## Examples

| Case | Result |
|---|---|
| Luc was deactivated on 30 November 2026 | On 30 November 2027 his account is reduced: e-mail, language, density and sign-in history are erased |
| A quote Luc signed in 2026 | Still shows "Luc Bernard" as its signer |
| Luc is reactivated after 8 months | He is active again; the year starts again at his next deactivation |
| Luc's account was reduced; the administrator opens it | The page is read-only, with no "Reactivate" button |
| Luc comes back after reduction | A new invitation creates a new account (UC-F1-03); the old name stays on the old records |
| Marie's e-mail was erased by the reduction | The address can be used again by another account (BR-F1-07) |

## Applies to

- [UC-F1-05 Deactivate and offboard a user](../use-cases/03-user-lifecycle/uc-f01-05-deactivate-and-offboard-a-user.md)
- [E-F1-03 User](../data/e-f01-03-user.md)
- [Data retention](../../../05-non-functional/data-retention.md)

## Exceptions

- **The former-employee access** ([E-F1-05](../data/e-f01-05-former-employee-access.md)) keeps the address it needs
  until its own end date, so that payslips and HR papers stay available
  ([Q12](../../../07-questions/q12-payslip-availability-period.md)); the address is erased then. This is an assumption
  of the most conservative kind (TKT-8): the access is a separate record, with its own retention.
- A record that the law keeps with the person's identity is not changed: only the name of the account remains on it.
- A GDPR erasure request is handled as before and may reduce the account earlier
  ([CR-FR-051](../../../10-country-packs/france/data-protection/cr-fr-051-access-and-erasure.md)).

## Configurable

No. The year is the owner's decision
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 12), the same for
every company.

## Open questions

None.

---

⬅️ [BR-F1-36 Acting as a user needs consent and is audited](br-f01-36-acting-as-a-user-needs-consent-and-is-audited.md) ·
⬆️ [Up](README.md)
