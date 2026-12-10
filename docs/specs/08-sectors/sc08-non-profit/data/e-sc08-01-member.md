🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-01 Member

# 🗃️ E-SC08-01 Member

**Status:** ✅ specified

## Purpose

A person or body member of the association.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| contact | contact | yes | - | - | J. Martin | yes | no |
| membership period, kind | dates, kind | yes | BR-SC08-04 | year | 2026, individual | no | yes |
| consents | list | no | BR-SC08-13 | - | newsletter | yes | no |

## Relations

Its table is [`sc08.member`](../../../03-technical/data-model/tables/sc08.md#sc08member).

- **Refers to:** [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F5-10 Consent and suppression record](../../../02-functional/f05-social-media/data/e-f05-10-consent-and-suppression-record.md)
  (optional)
- **Lists it holds:** consent
- **Referred to by:** [E-SC08-03 Assembly or board meeting](e-sc08-03-assembly-or-board-meeting.md),
  [E-SC08-02 Dues payment](e-sc08-02-dues-payment.md), [E-SC08-16 Grant application](e-sc08-16-grant-application.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC08-01
```

## Indexes and search

By number, date, partner.

## Retention

While a member, then deleted:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC08-01](../use-cases/01-members-and-governance/uc-sc08-01-manage-members-and-dues.md)
- [UC-SC08-17](../use-cases/06-accounts-and-data/uc-sc08-17-communicate-with-members.md)
- [UC-SC08-18](../use-cases/06-accounts-and-data/uc-sc08-18-handle-members-data-protection-rights.md)
- [UC-SC08-19](../use-cases/06-accounts-and-data/uc-sc08-19-follow-the-association-s-dashboard.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC08-02 Dues payment](e-sc08-02-dues-payment.md)
