🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🏢 [T1 Companies and data isolation](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T01-02 Company stores

# 🗃️ E-T01-02 Company stores

**Status:** ✅ specified

## Purpose

Where a company's data lives: its database, its bucket (where every file of the company is, D597), its vector
collection and its key. One row per company, one column per store.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company | company ([E-T01-01](e-t01-01-company.md)) | yes | one row per company | - | C-12 | no | no |
| database | text | yes | REQ-T01-01; unique to the company, 1 to 63 characters, letters, digits and underscores | - | acme_db | no | no |
| bucket | text | yes | REQ-T01-01, [D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md); unique to the company: no other row has it, and every `s3_url` of the company names it | - | acme | no | no |
| vector collection | text | yes | REQ-T01-01; unique to the company | - | acme | no | no |
| key id | text | yes | names an entry of the secret store, never a secret | - | k-12 | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`platform.company_store`](../../data-model/tables/platform.md#platformcompany_store).

One per [E-T01-01 Company](e-t01-01-company.md). No two companies share a database, a bucket or a vector collection. A
copied or restored company gets its own bucket, and the addresses of its files are rewritten in the same operation.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T01-01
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

- [T1 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T01-01 Company](e-t01-01-company.md) · ⬆️ [Up](README.md) ·
➡️ [E-T01-03 Provider session](e-t01-03-provider-session.md)
