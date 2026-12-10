🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D597 Every file is in the S3 bucket of its company

# 📜 D597 Every file is in the S3 bucket of its company

**Status:** ✅ decided

## Context

[D409](d409-storage-choices.md) chose an S3-compatible object storage with a bucket per company, and
[D593](d593-data-in-postgresql-never-in-files.md) puts every other piece of data in PostgreSQL. On 10 December 2026,
five points were still open:

- **How a table names its file**: the data model said "its key in the object storage", with no rule that stops a key
  from leading to another company.
- **The size of a file**: only the company's logo had a limit.
- **Viruses**: no page mentioned them, although files arrive from portals, job applications, e-mails and web forms.
- **Deleted files**: no page said whether a document can be recovered.
- **The laptop**: whether a small installation could keep its files on disk.

## Options

- **The address:** the whole address in the table, checked by the database, or a key that each service completes.
- **The size:** 100 MB with 5 GB for media, 25 MB with 1 GB, or no limit.
- **Viruses:** scan every file, only those from outside, or none.
- **Deletion:** a bin for 30 days, erased at once, or a bin whose delay each company sets.
- **Small installations:** an S3 server everywhere, or files on disk for the laptop.

## Choice

**A file is in the S3 bucket of its company, and the table that represents it holds its address, `s3_url`**:

- **Every table of an artifact that is kept has `s3_url`**, with the size and the hash of the file: a video, a
  recording, a written text, an invoice, a quote. The three are empty until the file exists, and filled together.
- **The bucket is the company's own**, and the database refuses an address in any other bucket. What companies share
  (the plugin packages) is in a shared bucket.
- **The address is never public.** The service checks the rights of the person, then gives a link that expires quickly.
- **Every installation has an S3 server**, the laptop included, where it is Garage. No file is kept on the disk of a
  service.
- **The largest file is 100 MB, and 5 GB for media**: meeting recordings, videos, CAD files and imports. A large file is
  sent in parts, so that a cut connection resumes. The administrator can lower both limits.
- **Every file is scanned for viruses, and nobody can open it before.** An infected file is blocked and the
  administrator is told. The laptop profile may turn the scan off, since it needs 1 to 2 GB of memory.
- **A deleted document stays 30 days in a bin**, where its owner or the administrator can restore it. It is then erased.
  An erasure asked under the GDPR skips the bin. An issued invoice, a payslip or any other legal document cannot be
  deleted before its legal period ends.

## Decided by

The owner, on 10 December 2026, during phase P1. First: "In the data models representing artifacts (Examples : video,
text, binvoice, quotes) and that willbe registored, you wil add an s3_url field as the artifact will be in a S3 bucket
(MUST BE ISOLATED PER COMPANY AS WELL)." The owner then approved the list of tables, and chose the size, the scan and
the bin in the interview of the same day.

## Consequences

- **Completes [D409](d409-storage-choices.md)**: the address, the limits, the scan and the bin. Keeping files on disk,
  one of its options, is ruled out for every profile.
- **A received file waits in quarantine**, and its table gets the address only once the scan is clean. So no table needs
  the state of a scan to keep a file closed.
- **[Files](../../03-technical/data-model/README.md#files)** gives the columns and what the database refuses.
- **A copied or restored company gets its own bucket**, so its addresses are rewritten in the same operation.
- **The DevOps screenshots follow later.** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) keeps
  them in PostgreSQL, as its approved plan says, and
  [T1.56](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-56) moves them to S3.
- **The hosted edition meters the storage** ([D599](../foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md),
  point 3).
- Rules out: a file in a database column (but for the DevOps screenshots until T1.56), a file on the disk of a service,
  a public address, and a bucket that two companies share.

## Related

- [F2 No-code configuration](../../02-functional/f02-no-code-configuration/README.md): the documents workspace, its bin
  and its settings.
- [Data model](../../03-technical/data-model/README.md)
- [Storage](../../../technical/data/storage.md)
- [D595 Everything runs locally with Docker Compose](d595-everything-runs-locally-from-one-compose-file.md)

---

⬅️ [D596 One data model, written in the specifications and enforced by the repositories](d596-one-data-model-enforced-by-the-repositories.md) ·
⬆️ [Up](README.md) · ➡️ [D598 Every table with its columns, keys and indexes](d598-every-table-with-its-columns-keys-and-indexes.md)
