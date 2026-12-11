# Storage

Where SimpleERP keeps its data: the database choice (SQL or NoSQL), the databases' configuration and security, and file
and object storage. The data model itself is in [Data model](data-model.md). The company databases are not built yet.

## Today

The `devops` service keeps all its data in its own PostgreSQL database, apart from the company databases
([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). No service keeps data in a file.

- **Where.** The tables are declared in `backend/devops/src/erp_devops/storage/tables/`, one `TableBase` metadata for
  all of them, grouped by domain. Their schema is changed only by the Alembic revisions of
  `storage/migrations/versions/`, run by `storage/migrations/migrator.py`.
- **How.** `Database`, in `storage/bases/database.py`, owns the pooled asynchronous engine and the transactions. Each
  repository is a `SqlRepository` (`storage/bases/sql.py`), which runs SQLAlchemy expressions and never SQL text.
- **Rules.** The table of each entity, its columns, keys and indexes are written first in
  [The DevOps database](../../specs/03-technical/data-model/devops-database.md), and the tests of
  `tests/conventions/sql_tables/`, `sql_database/`, `sql_queries/`, `endpoint_repositories/`, `file_stores/` and
  `migration_files/` check the code against it ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).

## Target design (specified in GH-2, not built yet)

**Databases (D409).** PostgreSQL for every company database (one per company, D19): transactions, JSONB for custom
fields, row-level security as a second guard, logical replication for the event outbox and read models; self-hosted, or
a managed PostgreSQL of a European cloud in the hosted edition.

**Custom data (TC-03).** Custom fields stored in a JSONB column per record, defined and validated by typed field
definitions, with indexes generated for the fields users filter on; new custom record types as tables created by the
configuration service through migrations.

**Files (TC-16, D597).** S3-compatible object storage, one bucket per company, encrypted per company, and one shared
bucket for what companies share (the plugin packages). Every installation has an S3 server, the laptop included, where
it is Garage; the hosted edition may use a European cloud's object storage; health data on a certified profile only.
No file is kept on the disk of a service. The table that represents a file holds its address, `s3_url`, with its size
and hash, and the database refuses an address in another company's bucket; the address is never public, the service
gives a link that expires quickly once it has checked the person's rights. The largest file is 100 MB, and 5 GB for
meeting recordings, videos, CAD files and imports, sent in parts so that a cut connection resumes; the administrator can
lower both. Every file is scanned for viruses before anyone can open it (the laptop profile may turn the scan off). A
deleted document stays 30 days in a bin, then is erased; a GDPR erasure skips the bin, and a legal document is not
deleted before its legal period ends. The hosted edition meters the storage (D599, point 3). See
[D597](../../specs/06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md) and
[Files](../../specs/03-technical/data-model/README.md#files).

**Vectors (T8).** Milvus standalone on every profile, the laptop included (the owner's choice); a collection per company
and one shared, read-only collection for the law.

**Encryption.** Encrypted disks and backups everywhere; per-company keys in the vault (D240) for object storage and
backups; field-level encryption for the most sensitive fields (bank details, health data, credentials); TLS between
every service.

Decided in [D409](../../specs/06-decisions/technical/d409-storage-choices.md).

Last reviewed: 2026-12-10 (D593, D596, GH-2)
