🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D409 Storage choices

# 📜 D409 Storage choices

**Status:** ✅ decided

## Context

Step 19c of the technical interview, from TC-01, TC-03, TC-05, TC-08 and TC-16.

## Options

- PostgreSQL, PostgreSQL with MongoDB, or MongoDB.
- Custom fields as JSONB, real columns or rows per value.
- S3-compatible object storage or files on disk.
- Milvus Lite, standalone or pgvector on the laptop.
- Encryption: disks, per-company keys and sensitive fields, or disks only.

## Choice

Confirmed by the owner on 2026-11-12: PostgreSQL for every company database; custom fields as JSONB with typed
definitions; S3-compatible object storage, a bucket per company; Milvus standalone everywhere; encrypted disks,
per-company keys and field-level encryption of the most sensitive fields.

## Decided by

The owner, on 2026-11-12, in the specification interview.

## Consequences

The storage chapter's target design; [data model](../../../technical/data/data-model.md) follows it.

Clarified on 2026-11-12 after the review (R16, the owner's yes): Milvus is optional with the AI turned off (D22).

Completed by [D593](d593-data-in-postgresql-never-in-files.md) on 2026-12-10: no service stores its data in files, and the
closed `devops` service has its own PostgreSQL database. Completed the same day by
[D596](d596-one-data-model-enforced-by-the-repositories.md): the tables and their rules.
Completed the same day by [D597](d597-files-in-the-company-s-s3-bucket.md): the address of a file, its limits, the virus
scan and the bin, with an S3 server (Garage on the laptop) in every installation.

Revised by [D601](d601-common-storage-lib-and-no-json-in-postgresql.md) on 2026-12-10: no JSON is stored in PostgreSQL, so the custom fields are typed rows, no longer
JSONB. The rest of this decision stands.

## Related

- [Storage choices](../../../technical/data/storage.md)
- [Technical challenges](../../03-technical/challenges/README.md)

---

⬅️ [D408 Performance targets and resource profiles](d408-performance-and-profiles.md) · ⬆️ [Up](README.md) ·
➡️ [D410 API style and authentication](d410-api-style-and-auth.md)
