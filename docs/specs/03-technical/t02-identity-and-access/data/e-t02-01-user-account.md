🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🔐 [T2 Identity and access engine](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T02-01 User account

# 🗃️ E-T02-01 User account

**Status:** ✅ specified

## Purpose

A person who signs in.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| id, email, company, roles, factors | records | yes | REQ-T02-01 | - | U-9, a@acme.example, Acme, sales, passkey | yes | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`identity.user_account`](../../data-model/tables/identity.md#identityuser_account).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
  (optional), [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md) (optional),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional),
  [E-F1-02 Company site](../../../02-functional/f01-administration/data/e-f01-02-company-site.md) (optional)
- **Lists it holds:** role
- **Referred to by:**
  [E-F8-26 Accountant request](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md),
  [E-F8-40 Audit request](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md),
  [E-F8-44 Bank account](../../../02-functional/f08-accounting/data/e-f08-44-bank-account.md),
  [E-F8-37 Cash forecast](../../../02-functional/f08-accounting/data/e-f08-37-cash-forecast.md),
  [E-F8-31 Closing checklist](../../../02-functional/f08-accounting/data/e-f08-31-closing-checklist.md),
  [E-F8-15 Company card](../../../02-functional/f08-accounting/data/e-f08-15-company-card.md),
  [E-F8-29 Entry annotation](../../../02-functional/f08-accounting/data/e-f08-29-entry-annotation.md),
  [E-F8-39 Entry template](../../../02-functional/f08-accounting/data/e-f08-39-entry-template.md),
  [E-F8-09 Expense claim](../../../02-functional/f08-accounting/data/e-f08-09-expense-claim.md),
  [E-F8-41 Lease](../../../02-functional/f08-accounting/data/e-f08-41-lease.md),
  [E-F8-34 Loan](../../../02-functional/f08-accounting/data/e-f08-34-loan.md),
  [E-F8-38 Payment order](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md) and 322 others, shown on
  the [interactive page](../../data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T02-01
```

## Indexes and search

By company and id.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change (T3).

## Import and export

With the company's export (T1).

## Used by

- [T2 requirements](../requirements/README.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-T02-02 Role and policy](e-t02-02-role-and-policy.md)
