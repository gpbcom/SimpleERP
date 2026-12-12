🏠 [Specs](../../README.md) › ⚙️ [Technical capabilities](../README.md) › 🗃️ Data model

# 🗃️ Data model

**Status:** ✅ specified

Where each piece of data of SimpleERP is stored, in what shape, and what the database itself refuses
([D596](../../06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)). The entity pages say what a
thing is for its users. These pages say which table holds it.

| Page | Holds |
|---|---|
| [The DevOps database](devops-database.md) | The first database to be built: every table with its columns, keys and indexes |
| [Tables by service](services/README.md) | Every entity of F1 to F25 and T1 to T13, with its table, its kind and its links |
| [Tables by sector](sectors/README.md) | The same for the sectors SC01 to SC20 |
| [The tables, schema by schema](tables/README.md) | Every other table, with its columns, keys, indexes and what is frozen |
| [Interactive page](data-model.html) | The same tables with the links between them, to download and open in a browser |

Every table has its columns ([D598](../../06-decisions/technical/d598-every-table-with-its-columns-keys-and-indexes.md)).
A ticket that needs another column, key or index changes the page of its table first.

## Databases

| Database | One per | Holds |
|---|---|---|
| Company | Company ([D19](../../06-decisions/foundations/d19-one-database-per-company.md)) | Everything the company records, its users and its settings |
| Installation | Installation of SimpleERP | What companies share: the list of companies and where their data is, the plugin store, the country packs and the other `reference` tables |
| DevOps | Publisher | Customer requests, agent runs and vulnerability cases |
| Closed service | Closed service ([D447](../../06-decisions/vision/d447-country-pack-updates-free-hosted-only-named.md)) | What the websites, the feature factory and the support assistant of the hosted edition keep |

```mermaid
flowchart LR
  S[Services] --> I[(Installation)]
  S --> A[(Company A)]
  S --> B[(Company B)]
  A -. "ids only" .-> I
  B -. "ids only" .-> I
  C[Closed services] --> D[(DevOps)]
  C --> E[(One per closed service)]
  C -- "public API" --> S
```

In a database, **each service has its own schema**, and reads and writes no other. A schema is created when the company
activates its module or its sector, so a company holds only the tables it uses.

## Rules

### One home for each thing

- **One entity, one table.** When two pages describe the same thing, one owns the table and the other is `same`.
- **A list of records is a child table**: the lines of an invoice, the contacts of a customer.
- **No JSON is stored**, in any column ([D601](../../06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).
  The tables of T1.53 and T1.54 still have five such columns, which
  [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57) removes.
- **The tables are declared once, in `common-storage-lib`**, from T1.57 on, with one adapter each that converts its rows
  to the model and back.
- **Inside a schema, a link is a foreign key. Across schemas, it is the id only**, checked through the API of the
  service that owns it. Nothing is copied from another service, except what a document must keep as it was (the
  customer's name and address on an issued invoice).
- **A link to one of several kinds of records** has one column per kind, and a constraint that exactly one is filled.
  When the records are in other services, it is a pair: the record type and the id.

### Keys

- **What SimpleERP creates has a `uuid` key of version 7**: it can be made anywhere, offline included, and new rows go
  to the end of the index.
- **What another system names for ever keeps that name as its key**: a GitHub number, a run, an advisory.
- **A record that exists once per pair has the pair as its key**: the vote of a company on a request.
- **A company's id is `text` everywhere**, `platform.company` included: `CompanyId` takes any text.
- **The number a person reads** (an invoice number) is a column with a unique constraint, never the key. A legal
  sequence without gaps takes its next number in the transaction that issues the document.

### Columns

Every `record`, `document` and `setting` of a company database has these columns, before its own:

| Column | Type | Holds |
|---|---|---|
| `id` | `uuid` | The key |
| `company_id` | `text` | The company, as `CompanyId` writes it, for the second guard of [REQ-T01-02](../t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md) |
| `created_at`, `created_by` | `timestamptz`, `uuid` | When and by whom |
| `changed_at`, `changed_by` | `timestamptz`, `uuid` | The last change |
| `version` | `integer` | Goes up at each change: a change made on an old version is refused |

The custom fields are not a column: each value is one typed row of `<table>_custom_field_value`, beside its record
([D601](../../06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

A `line` has the key, the company and the position in its parent. An `entry` has the key, the company, and when and by
whom it was added.

| Value | Type |
|---|---|
| Text | `text`, with a constraint on its length |
| Choice | `text`, with a constraint on its values. No PostgreSQL enum: a value cannot be removed from one |
| Amount | `numeric(19,4)`, beside its currency in `char(3)`. Never a floating-point number |
| Quantity, rate | `numeric(19,6)` |
| Moment, day | `timestamptz` in UTC, `date` |
| Duration, size | An integer with its unit in the name: `delay_days`, `width_px` |
| Short list of plain values, always read whole | An array |
| Text in several languages | A translation table: the language, the text |
| Free-form document | A child table with one typed row per value: its path, its type, its value. Never `json` or `jsonb` |
| File | Its address, its size and its hash: see [Files](#files) |

A column is never empty unless the entity page says the field is optional. Every database is created in UTF-8 with the
built-in locale `C.UTF-8`: ids and codes sort the same everywhere, and accented letters change case as they should. A
list sorted by a name for people names the collation of their language. The models refuse the NUL character, which
PostgreSQL cannot store, from T1.53 on.

### Kinds

| Kind | Its rows | What the database enforces |
|---|---|---|
| `record` | Are kept up to date | The common columns |
| `document` | Are drafted, then frozen | Once issued, a trigger refuses any change but its later states (sent, paid) and the columns its page names (the amount paid, the signature). A correction is a new document, but for the states a document is sent back in to be corrected (returned, rejected, held) |
| `line` | Belong to one parent | A foreign key that deletes them with the parent, and the parent's freeze. A later step may still fill the columns its page names (the quantity received, the signature) or add a line that records it (a return of an authority) |
| `entry` | Say what happened | The service may add and read them, never change or delete them |
| `setting` | Say how the company works | A unique constraint on what the setting is about |
| `reference` | Come with the product or a pack | Read-only, with the version of the pack. Never in a company database |
| `computed` | Come from other rows | Can be emptied and rebuilt. No foreign key points to them |
| `same` | Are those of another entity | The table of that entity |
| `external` | Are not in PostgreSQL | Nothing: GitHub, the object storage or the vector store holds them |

- **Current state and past are apart.** A record whose past is shown has a second table, `<table>_history`, with every
  version. Both are written in one transaction, so no list reads the past to find the present.
- **Legal records are chained**: each row of a legal entry or document holds the hash of the one before, in one chain
  per legal sequence (a journal, a till). The last hash and the next number are read under the same lock
  ([TC-05](../challenges/tc-05-inalterable-and-certified-records.md)).
- **Personal data that must be erased while the record stays** is in a table apart, referenced by its id.
- **Deletion follows the [retention](../../05-non-functional/data-retention.md)** of each entity. The owner's user
  deletes the entries whose time is over, since the service cannot.

### Isolation

- **Two database users per service**, the same in every company database: the owner runs the migrations and the
  deletions of the retention, and the service works with its own limited user. No user of one service can open the
  schema of another. The DevOps database has a third one, which loads the source data.
- **Row-level security on every table with a `company_id`**, in every database: each transaction says which company it
  works for, and the database hides every other row. Three exceptions: the list of companies, read to find a company's
  database; the outbox, whose relay publishes for every company; and
  [the DevOps database](devops-database.md#two-schemas-three-users), which works for the publisher.
- **In a company database, no index starts with `company_id`**, since all its rows are of one company. In a database
  that companies share, the indexes of a company's lists start with it.
- **In a shared database, every table whose rows belong to a company has its `company_id`**, the tables below it
  included. The catalogue names the company on the parent only.
- **A shared database that names a record of a company also names the company**: an id alone does not say in which
  database to look.
- **A sector never needs the tables of another sector**: a company may have one without the other.

### Files

A file is in the S3 bucket of its company, never in a table nor on the disk of a service
([D597](../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)). The table of an artifact that is kept
(a video, a recording, a written text, an invoice, a quote) has three more columns:

| Column | Type | Holds |
|---|---|---|
| `s3_url` | `text` | The address of the file, `s3://<bucket>/<key>`, 2,048 characters at most |
| `file_size_bytes` | `bigint` | Its size |
| `file_sha256` | `text` | Its hash, to prove that the file has not changed |

- **The three are filled together, or empty**: they are empty until the file exists and has passed its virus scan
  ([BR-F2-34](../../02-functional/f02-no-code-configuration/business-rules/br-f02-34-no-file-is-opened-before-it-is-scanned.md)).
  They can still be filled once on a document that is already frozen, since its PDF is made after it is issued.
- **The database refuses a file of another company.** Each transaction names the bucket of its company, read from
  [E-T01-02 Company stores](../t01-companies-and-data-isolation/data/e-t01-02-company-stores.md), where a bucket belongs
  to one company only. An address in another bucket, or a transaction that names no bucket, is refused.
- **Several files for one record are rows of a child table**, one file per row.
- **What companies share** (a plugin package, a country pack) is in the shared bucket, with the same check.
- **The address is not a link that opens the file.** The service checks the rights, then gives a link that expires
  ([BR-F2-36](../../02-functional/f02-no-code-configuration/business-rules/br-f02-36-a-file-stays-in-the-bucket-of-its-company.md)).
- **A copied or restored company has its own bucket**: the same operation copies the files and rewrites the addresses.

### Speed and scale

The targets are 250 users at once and a million documents for a company
([D25](../../06-decisions/foundations/d25-first-version-targets.md)), and 95 % of the API calls within 300 ms
([D408](../../06-decisions/technical/d408-performance-and-profiles.md)).

- **Each foreign key and each filter or sort of a list has its index**, and each index names the query it serves. The
  index of a list read page by page ends with the key, so that the order is always the same.
- **A list is read page by page, from the last row seen.** An offset is only for an API that already has one.
- **A total that a screen shows is kept, not added up**: the stock of an item and the balance of an account change in
  the transaction of each movement.
- **A wide or rare column is in a table apart** (an image, a long document), so that a list does not read it.
- **The custom fields are found through the index of their typed value**: the field, then the value.
- **Search by words** uses a full-text index of PostgreSQL, in the service that owns the data.
- **A table is split by month** when it only grows and is expected to pass 50 million rows, or when its retention
  deletes it month by month: then a month is dropped at once. The date is then part of its primary key and of each
  unique constraint, as PostgreSQL asks.
- **A pooler in transaction mode stands before PostgreSQL**, since a connection serves one database only. Each company
  database has a small maximum, idle connections are closed quickly, and the server has a total limit.
- **A migration never blocks**: it gives up when it waits too long for a lock and tries again later, it builds an index
  concurrently, outside a transaction, and it removes a column one release after the code stops using it. It runs
  company by company, and a failure stops only that company.

## The outbox, in every schema

Each service that publishes events has the table `outbox_event` in its own schema, so that an event is added in the
transaction of the change it announces
([D593](../../06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). It is built by
[T1.54](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54).

| Column | Type | Empty | Rule |
|---|---|---|---|
| `sequence` | `bigint` | no | given by the database, the order of writing |
| `event_id` | `text` | no | the id of the event |
| `event_type` | `text` | no | 1 character or more |
| `company_id` | `text` | no | the company of the event |
| `occurred_at` | `timestamptz` | no | - |
| `published_at` | `timestamptz` | yes | empty until published |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `sequence` | Marking a batch as published |
| unique | `event_id` | An event is added once |
| index, where `published_at is null` | `sequence` | The next batch to publish |
| index, where `published_at is not null` | `published_at` | Deleting the old published events |

The payload of an event is one typed row per value in `outbox_event_value`
([D601](../../06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)). T1.57 replaced the JSON
payload of `outbox_event` with these rows.

| Column | Type | Empty | Rule |
|---|---|---|---|
| `event_id` | `text` | no | the event of the value |
| `path` | `text` | no | the JSON Pointer of the value from the root of the payload, `""` for the root |
| `kind` | `text` | no | `boolean`, `date`, `empty-list`, `empty-object`, `null`, `number` or `text` |
| `text_value` | `text` | yes | set for a `text` value only |
| `number_value` | `numeric` | yes | set for a `number` value only |
| `boolean_value` | `boolean` | yes | set for a `boolean` value only |
| `date_value` | `timestamptz` | yes | set for a `date` value only |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `event_id`, `path` | One value at a path of an event |
| foreign key, on delete cascade | `event_id` | The values go with their event, deleted with `outbox_event.event_id` |

- **One relay publishes at a time**: it takes a lock in the transaction of each batch, since a longer one would not hold
  through the pooler, and another relay takes over when it stops. So no event leaves twice unless a relay fails, and the
  events of a record leave in the order they were written.
- **Nothing checks this table yet.** The tests of T1.54 compare it with the one the code creates.
- **The table stays small**: a published event is deleted after 7 days.

## How the repositories are held to it

| Check | Fails when | From |
|---|---|---|
| The catalogue | An entity has no table or two, an `entry` has a state that changes, a link leads nowhere, to another sector or to an unnamed company, or an index names a column that does not exist | Now: `tests/conventions/data_model/` |
| The code against these pages | A SQLAlchemy table differs from its page: a column, a type, a constraint, a key or an index | [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53), and every service after it |
| The database against the code | The migrations, run on an empty PostgreSQL, give something else than the SQLAlchemy tables | T1.53 |
| The rights | The service's user can change or delete an `entry`, or open another schema | T1.53 |
| The queries | A repository writes its SQL as text, returns a list without a limit (but the rows of one parent), or makes more queries when there are more rows | T1.53 |

In a service, the SQLAlchemy tables are in `storage/tables/` and the migrations in `storage/migrations/`. A repository
uses only its own service's tables, and takes and returns the models of `erp_models`
([D593](../../06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).

## Assumptions

The most conservative option, where no specification answers (TKT-8):

- **The installation database.** The specifications give each company its database, and name no place for what companies
  share. Without one, 5,000 companies would hold 5,000 copies of the country packs, and nothing would say where a
  company's database is.
- **The 50 million rows** that call for a split by month, and **the 7 days** that a published event is kept.
- **The entities that two pages describe.** Where a page did not say that it repeats another, the two were compared and
  the choice is in the note of its row.
- **The tables that no entity page describes** (the stock movement, the bank account and others) are listed on the
  page of their service. Each needs its entity page before it is built.

---

⬅️ [Maps and geodata](../t13-maps-and-geodata/README.md) · ⬆️ [Up](../README.md) · ➡️ [The DevOps database](devops-database.md)
