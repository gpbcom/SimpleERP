🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D596 One data model, written in the specifications and enforced by the repositories

# 📜 D596 One data model, written in the specifications and enforced by the repositories

**Status:** ✅ decided

## Context

[D409](d409-storage-choices.md) chose PostgreSQL, and [D593](d593-data-in-postgresql-never-in-files.md) forbids any
other place for the data. Neither says which tables exist. On 10 December 2026, just before the first tables are
built:

- **The entity pages describe fields for people**, over a thousand entities, and none says which service owns it, what
  its key is or what the database refuses.
- **About a hundred entities repeat another one** under a second name, because each feature and sector was written
  apart. Built as they are, they would give the same customer or the same booking two tables.
- **Nothing says where the data that companies share is kept**: the list of companies, the plugin store, the country
  packs.
- **Each ticket would choose for itself** its types, keys, indexes and history, and nothing would compare them.

## Options

- **Each ticket designs its tables.** Nothing to write now, but services that do not fit together, and changes to live
  databases later.
- **The code is the model**: the SQLAlchemy tables, and pages generated from them. Always true, but it exists only
  for what is built, so it cannot guide the next ticket.
- **The specifications hold the model, and tests compare the code with it.** The whole model is seen before it is built,
  and the code cannot drift from it.

## Choice

**The data model is in the specifications, in [Data model](../../03-technical/data-model/README.md), and the tests
hold the repositories to it**:

- **Every entity has one table, in one service**, or is marked as the same as another entity, or as kept elsewhere.
- **The same rules for every table**: its kind, its key, its common columns, its types, its history, its isolation and
  its indexes, as the data model page gives them.
- **The columns of a table are written before its code**, on the page of its database. The first is
  [the DevOps database](../../03-technical/data-model/devops-database.md).
- **Tests compare the three**: the page, the SQLAlchemy tables and the database that the migrations create. A difference
  fails the CI.
- **The repositories follow it too**: they use only their own service's tables, limit every list, and never make more
  queries because there are more rows.

## Decided by

The owner, on 10 December 2026, during phase P1: "you will read the specs and defined what the data model should look
like, you will add that to the specs and ensure the repositories enforce that. Make sure it's coherent, scalable and
optimized."

## Consequences

- **Completed by [D601](d601-common-storage-lib-and-no-json-in-postgresql.md) on 2026-12-10**: the SQLAlchemy tables and
  the migrations are in `common-storage-lib`, with one adapter per table, and no column holds JSON.
- **Completes [D409](d409-storage-choices.md) and [D593](d593-data-in-postgresql-never-in-files.md)**: which tables,
  and how they are checked.
- **The catalogue is checked now** by `tests/conventions/data_model/`, which the CI also runs when only an entity page
  or the data model changes. A new entity page without its table fails.
- **[T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) builds the DevOps database from its page**,
  with the tests that compare the page, the code and the database, for this service and every later one.
- **[T1.54](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54) builds the outbox table** as the data model
  gives it.
- **T1.29, T1.30, T1.31 and T1.55 write their tables** on the DevOps page before their code.
- Rules out: a table that no page describes, the same thing in two tables, a foreign key between two services, and a
  list kept in a JSON column.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **One installation database** holds what companies share. The company databases of
    [D19](../foundations/d19-one-database-per-company.md) do not change.
  - **The entities that repeat another one** were found by comparing their pages. The choice is in the note of each row,
    and can change until the table is built.
  - **The other assumptions** are on the pages of the data model that they concern.

## Related

- [Data model](../../03-technical/data-model/README.md): the rules and the tables.
- [D19 One database per company](../foundations/d19-one-database-per-company.md) and
  [REQ-T01-02](../../03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md):
  the isolation of the companies.
- [D25 First version targets](../foundations/d25-first-version-targets.md) and
  [D408 Performance targets and resource profiles](d408-performance-and-profiles.md): the sizes and times it is made
  for.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D595 Everything runs locally with Docker Compose, from one file with profiles](d595-everything-runs-locally-from-one-compose-file.md) · ⬆️ [Up](README.md) ·
➡️ [D597 Every file is in the S3 bucket of its company](d597-files-in-the-company-s-s3-bucket.md)
