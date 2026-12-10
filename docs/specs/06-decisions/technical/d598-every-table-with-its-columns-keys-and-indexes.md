🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D598 Every table with its columns, keys and indexes

# 📜 D598 Every table with its columns, keys and indexes

**Status:** ✅ decided

## Context

[D596](d596-one-data-model-enforced-by-the-repositories.md) gave every entity its table, and left the columns to the
ticket that builds it. The owner then asked to see the whole model, with the links between the tables and the indexes.
Writing it showed what the entity pages did not say: the type of 603 fields, the steps of 3 documents, and links that a
page assumed without naming them.

## Options

- **Columns written ticket by ticket**, as D596 said. Each gap is then met while building, when it is the most
  expensive.
- **The whole model now**, generated from the entity pages and from the answers to their gaps, and tried on PostgreSQL.

## Choice

**The whole model is written now**, in an interactive page that shows each table with its columns, keys, indexes and
links:

- **It is generated**, from the entity pages, the catalogue of D596 and the answers to the gaps, then written as one
  page per schema in [the tables](../../03-technical/data-model/tables/README.md) and as the
  [interactive page](../../03-technical/data-model/data-model.html). From then on, the table pages are the source: a
  ticket changes the page of its table, and the interactive page is drawn again from the table pages.
- **Each gap has its answer**: from the specifications when they give it, from the rules of the data model when the
  question is technical, and from the owner otherwise.
- **What goes beyond the specifications is marked as proposed** on the page, and stays so until the ticket that builds
  the table confirms it.
- **The generated schema is valid PostgreSQL 18.** It is loaded, then tried on the isolation of the companies, the
  frozen documents, the files and the speed of the lists.

## Decided by

The owner, on 10 December 2026, during phase P1: "I want a full data model for all the SimpleERP project. I want to
represent the joint between the table and the indexes as well." They asked to fill the gaps the same day, accepted the
recommendations on the 44 questions that no page answered, and approved the model at the end of the interview.

## Consequences

- **The lifecycle of every entity page draws the states of its table**, and a state that no column holds says where it
  is read. A document sent back to be corrected changes again, and what a later step writes on a frozen document or on
  its lines (a quantity received, a signature, a return of an authority) is named column by column.
- **Completed by [D601](d601-common-storage-lib-and-no-json-in-postgresql.md) on 2026-12-10**: the model has no JSON
  column.
- **Completes [D596](d596-one-data-model-enforced-by-the-repositories.md)**: a ticket no longer writes its columns from
  nothing. It starts from the table of the model, and changes the model first when it needs something else.
- **The DevOps database keeps its own page**, which
  [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) builds.
- **Row-level security reaches the DevOps tables that hold a company** with
  [T1.56](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-56), after T1.53, whose approved plan does not
  change.
- **The installation database is confirmed**: it was an assumption of D596.
- Rules out: a table built with columns that the model does not have.

## Related

- [Data model](../../03-technical/data-model/README.md)
- [D597 Every file is in the S3 bucket of its company](d597-files-in-the-company-s-s3-bucket.md)
- [D599 The owner's answers of 2026-12-10 on the remaining
  gaps](../foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md)

---

⬅️ [D597 Every file is in the S3 bucket of its company](d597-files-in-the-company-s-s3-bucket.md) · ⬆️ [Up](README.md) · ➡️ [D600 One layout for the `api` layer](d600-one-layout-for-the-api-layer.md)
