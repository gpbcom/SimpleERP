# Storage

Where SimpleERP keeps its data: the database choice (SQL or NoSQL), the databases' configuration and security, and file
and object storage. The data model itself is in [Data model](data-model.md). The company databases are not built yet.

## Today

The `devops` service keeps all its data in its own PostgreSQL database, apart from the company databases
([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). No service keeps data in a file,
and no column, migration or query holds JSON ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

- **Where.** The tables, the database settings and the migrations are in the storage library
  `backend/shared/common-storage-lib/` (package `common_storage_lib`), which every service's storage layer may import:
  - the tables are in `tables/`, one `TableBase` metadata for all of them, grouped by domain (`tables/devops/`,
    `tables/outbox/`, `tables/source/`);
  - the settings are in `conf/databases.yaml`, read by `database/settings.py`: the common connection values (host, port,
    pool size and timeouts) and, per database, its owner, service and loader users, and the secret store keys of their
    passwords. A password is read from the secret store, never from the file;
  - the migrations are in `migrations/<schema>/versions/`, one folder per schema, applied by `database/migrator.py`.
    The schema changes only by those revisions.
- **How.** `Database`, in `database/database.py`, owns the pooled asynchronous engine and the transactions. A service
  subclasses it, and its startup job, `service/jobs/database_job.py`, opens it. Each repository is a `SqlRepository`
  of its service, which runs SQLAlchemy expressions and never SQL text. Every table has an adapter in `adapters/`, the
  only place that knows both the table and its model: `adapters/<domain>/` holds one per entity, and a repository
  writes with `_add(adapter.to_rows(...))` and reads with `_records`, then `to_model`.
- **Typed value rows.** A free-form document (a custom field set, a copied record) is not stored as JSON. Each value
  is one row of a child table of its parent, keyed by the parent's keys and its **path**, the JSON Pointer of the value
  from the document root (`/fields/0/name`). The row holds a `kind` (`text`, `number`, `boolean`, `date`, `null`,
  `empty-list` or `empty-object`) and one value column of that kind, `text_value`, `number_value`, `boolean_value` or
  `date_value`, and nothing else. Two check constraints enforce that the kind and its column agree. A list or an object
  has no row of its own, only its items' rows, so an empty one is one row of its empty kind. `ValueColumns` in
  `columns/value.py` gives those columns to every value table.
- **Rules.** The table of each entity, its columns, keys and indexes are written first in
  [The DevOps database](../../specs/03-technical/data-model/devops-database.md), and the tests of
  `tests/conventions/sql_tables/`, `sql_database/`, `sql_queries/`, `endpoint_repositories/`, `file_stores/` and
  `migration_files/` check the code against it ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
  The tests `storage_json`, `storage_declarations`, `storage_adapters` and `storage_imports` check that the library is
  the only place that declares tables and that every table has its adapter ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

## Target design (specified in GH-2, not built yet)

**Databases (D409).** PostgreSQL for every company database (one per company, D19): transactions, typed value rows for
custom fields (no JSON, [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)), row-level security as a second guard, logical replication for the event outbox and read models; self-hosted, or
a managed PostgreSQL of a European cloud in the hosted edition.

**Custom data (TC-03).** Custom fields stored as typed value rows, one per value, never in a JSON column ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)), defined and validated by typed field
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

Last reviewed: 2026-12-11 (D593, D596, D601, GH-2)
