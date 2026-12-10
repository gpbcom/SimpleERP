🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F2-36 File setting

# 🗃️ E-F2-36 File setting

**Status:** ✅ specified

## Purpose

The company's limits on files and its virus scan: the largest document, the largest media file and whether files are
scanned ([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)). There is one per company,
created with it. It is also the page of the storage the company uses.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| document limit | whole number of megabytes (`document_limit_mb`) | yes | 1 to 100; can only be lowered from 100 | 100 | 50 | no | no |
| media limit | whole number of gigabytes (`media_limit_gb`) | yes | 1 to 5; can only be lowered from 5 | 5 | 2 | no | no |
| virus scan | on, off | yes | `off` only on the laptop profile | on | on | no | no |
| changed by | user | yes | generated | - | Marc Dubois | yes | no |
| changed at | date and time | yes | generated | creation | 2026-12-10 11:00 | no | no |

Media is a meeting recording, a video, a CAD file or an import. The 30 days of the bin and the 5 minutes of the opening
link are not settings of the company. The storage used is not stored: it is the sum of the `size` of the company's
[documents](e-f02-13-document.md), the bin included.

## Relations

Its table is [`config.file_setting`](../../../03-technical/data-model/tables/config.md#configfile_setting).

One per company ([E-F1-01 Company](../../f01-administration/data/e-f01-01-company.md)); it gives the limits that every
[E-F2-13 Document](e-f02-13-document.md) is checked against.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : the company is created with the defaults
  Active --> Active : the administrator changes a limit or the scan, UC-F2-38
```

## Indexes and search

None: one row per company.

## Retention

As the configuration versions.

## Audit

Every change, with the old and the new value.

## Import and export

With the company's configuration pack, as values.

## Used by

- [UC-F2-38 Set the file limits and the
  scan](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)
- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)

## Open questions

None.

---

⬅️ [E-F2-35 Document folder](e-f02-35-document-folder.md) · ⬆️ [Up](page-2.md)
