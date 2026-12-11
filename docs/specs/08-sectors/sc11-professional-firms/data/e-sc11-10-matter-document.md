🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-10 Matter document

# 🗃️ E-SC11-10 Matter document

**Status:** ✅ specified

## Purpose

A document and its versions.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| matter, title, version | records | yes | BR-SC11-10 | - | M-221, contract, v4 | no | no |
| signed | yes, no | yes | - | no | yes | no | no |

## Relations

Its table is [`config.stored_document`](../../../03-technical/data-model/tables/config.md#configstored_document).

- **Refers to:**
  [E-F2-35 Document folder](../../../02-functional/f02-no-code-configuration/data/e-f02-35-document-folder.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md)
- **Referred to by:**
  [E-F2-14 Signature request](../../../02-functional/f02-no-code-configuration/data/e-f02-14-signature-request.md),
  [E-F9-31 Attribute reading](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md),
  [E-F15-03 Document check](../../../02-functional/f15-legal-assistant/data/e-f15-03-document-check.md),
  [E-SC08-13 Temporary bar](../../sc08-non-profit/data/e-sc08-13-temporary-bar.md),
  [E-SC17-08 Safety record](../../sc17-beauty-and-wellness/data/e-sc17-08-safety-record.md),
  [E-SC18-07 Medical certificate](../../sc18-sports-and-fitness/data/e-sc18-07-medical-certificate.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : UC-SC11-10
  Draft --> Signed : UC-SC11-09
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC11-09](../use-cases/02-matters-and-documents/uc-sc11-09-manage-documents-with-versions-and-e-signature.md)
- [UC-SC11-10](../use-cases/02-matters-and-documents/uc-sc11-10-exchange-securely-with-the-client-in-the-portal.md)
- [UC-SC11-12](../use-cases/04-deadlines-and-filings/uc-sc11-12-prepare-client-filings-and-their-evidence.md)

## Open questions

None.

---

⬅️ [E-SC11-09 Deadline](e-sc11-09-deadline.md) · ⬆️ [Up](README.md) · ➡️ [E-SC11-11 Filing](e-sc11-11-filing.md)
