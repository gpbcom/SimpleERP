🏠 [Specs](../../README.md) › ⚙️ [Technical capabilities](../README.md) › 🗃️ [Data model](README.md) ›
🗃️ The DevOps database

# 🗃️ The DevOps database

**Status:** ✅ specified, built by T1.53, T1.55 and T1.57

Every table of the `devops` database: its columns, its rules, its keys and the query each index serves. It follows the
[rules of the data model](README.md#rules), and it is the source that the code is checked against
([D596](../../06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).

- **How to change it.** A ticket that adds or changes a table writes it here first, then its SQLAlchemy table and its
  migration. The three must say the same thing, or the tests fail.
- **How to read a column.** `Empty` says whether the value may be missing. `Rule` is a constraint of the database, not
  only a check of the code.
- **How to read an index.** PostgreSQL reads an index in both directions, so one index serves oldest first and newest
  first.

## Two schemas, three users

| Schema | Holds | Service user | Loader user |
|---|---|---|---|
| `devops` | What the service writes | The rights given with each table | None |
| `source` | The data of the hosted companies, from which the masked copies are made | Read | Read, add, change, delete |

The owner's user creates the tables, runs the migrations and deletes what its retention ends, and nothing else uses it.
The history and audit tables give the service no right to change a row. The service works for the publisher, across
companies, so its tables hold a `company_id` without row-level security.

## Diagram

The main tables. The history tables and the parts of a masked copy are left out.

```mermaid
erDiagram
  USER_TICKET ||--o{ REQUEST : "reported by"
  REQUEST ||--o| REQUEST_SCREENSHOT : shows
  USER_TICKET ||--o| TRIAGE : "ranked by"
  USER_TICKET ||--o{ REQUEST_VOTE : receives
  USER_TICKET ||--o{ REQUEST_COMMENT : receives
  USER_TICKET ||--o{ REQUEST_RATING : receives
  USER_TICKET ||--o{ REQUEST_OFFER_CHOICE : receives
  USER_TICKET ||--o{ REQUEST_NOTICE : "told by"
  USER_TICKET ||--o{ REQUEST_WEBHOOK : "told by"
  AGENT_RUN ||--o{ AGENT_RUN_READ : read
  AGENT_RUN ||--o{ AGENT_RUN_WRITE : wrote
  REQUEST_BUDGET ||--o{ BUDGET_NOTICE : warns
  VULNERABILITY_CASE ||--o{ VULNERABILITY_NOTICE : tells
```

## Tables

### `devops.user_ticket`

One USER ticket of GitHub, with the status its reporters see now. It is the parent of everything customers say about
the request, so deleting it deletes them all: it is deleted only when no other company has a row on it.

- **Entities:** [E-F25-03](../../02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md),
  [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `number` | `integer` | no | 1 or more, GitHub's issue number |
| `github_id` | `bigint` | no | GitHub's own id of the issue |
| `title` | `text` | yes | 1 to 200 characters |
| `status` | `text` | no | one of `received`, `studied`, `planned`, `shipped`, `declined`, default `received` |
| `release` | `text` | yes | like `3.4.0` |
| `reason` | `text` | yes | 1 to 500 characters |
| `status_changed_at` | `timestamptz` | yes | empty until the first change |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `number` | One request and its status |
| unique | `github_id` | GitHub names a ticket once |
| index | `status`, `status_changed_at` descending, `number` | The public list of the declined requests, the last declined first, page by page |
| index, where `status = 'planned'` | `release` | The tickets that a published release ships |

### `devops.user_ticket_history`

Every status a ticket has had, the current one included.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `ticket_number` | `integer` | no | - |
| `status` | `text` | no | one of `received`, `studied`, `planned`, `shipped`, `declined` |
| `release` | `text` | yes | like `3.4.0` |
| `reason` | `text` | yes | 1 to 500 characters |
| `title` | `text` | yes | 1 to 200 characters |
| `changed_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `ticket_number`, `changed_at` | The past of one request, oldest first |

### `devops.request`

One submission of a customer and how far it is filed. Several submissions may share one ticket.

- **Entities:** [E-F25-01](../../02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md),
  [E-F25-02](../../02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `submission_id` | `text` | no | 1 to 64 letters, digits or hyphens, given by the sender |
| `company_id` | `text` | no | 1 to 128 characters |
| `reporter` | `text` | no | not empty, personal data |
| `kind` | `text` | no | one of `bug`, `feature` |
| `text` | `text` | no | not empty, may hold personal data |
| `examples` | `text[]` | no | default `{}` |
| `security` | `boolean` | no | default `false` |
| `company_sectors` | `text[]` | no | default `{}`, each like `SC01` |
| `route` | `text` | no | one of `public-issue`, `private-advisory`, `person` |
| `feature_number` | `integer` | yes | 1 or more |
| `ticket_number` | `integer` | yes | - |
| `advisory_id` | `text` | yes | not empty |
| `filed` | `boolean` | no | default `false` |
| `linked_to_feature` | `boolean` | no | default `false`, whether the ticket is a sub-issue of the feature |
| `created_at` | `timestamptz` | no | default `now()` |
| `changed_at` | `timestamptz` | no | default `now()` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `submission_id` | One submission, and the same one sent twice |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `ticket_number`, `company_id` | The reporters of a ticket, and whether a company is one of them |
| index | `company_id`, `changed_at`, `submission_id` | One company's requests, the last changed first |
| index | `changed_at`, `submission_id` | Every request, the last changed first |
| index, where `not filed` | `submission_id` | The submissions still to file |
| index, where `feature_number is not null` | `feature_number` | The submissions of one USER feature |

### `devops.request_screenshot`

The masked screenshot of a submission, apart so that no list reads an image.

- **Entities:** [E-F25-01](../../02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `submission_id` | `text` | no | - |
| `png` | `bytea` | no | 5 MiB at most, stored uncompressed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `submission_id` | The image of one submission |
| foreign key to `devops.request`, deleted with it | `submission_id` | - |

### `devops.request_screenshot_region`

One rectangle painted over in a screenshot.

- **Entities:** [E-F25-01](../../02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `submission_id` | `text` | no | - |
| `position` | `smallint` | no | 0 or more |
| `x_px` | `integer` | no | 0 or more |
| `y_px` | `integer` | no | 0 or more |
| `width_px` | `integer` | no | 1 or more |
| `height_px` | `integer` | no | 1 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `submission_id`, `position` | The regions of one image, in order |
| foreign key to `devops.request_screenshot`, deleted with it | `submission_id` | - |

### `devops.request_notice`

One message to a reporter or to a company that voted.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `reporter` | `text` | yes | not empty, personal data, empty for a company that voted |
| `channel` | `text` | no | one of `app`, `email` |
| `kind` | `text` | no | one of `factory-offer`, `shipped`, `status-changed`, `studied-again` |
| `status` | `text` | no | one of `received`, `studied`, `planned`, `shipped`, `declined` |
| `release` | `text` | yes | like `3.4.0` |
| `reason` | `text` | yes | 1 to 500 characters |
| `text` | `text` | no | 1 to 2,000 characters |
| `ai_disclosed` | `boolean` | no | default `true` |
| `factory_link` | `text` | yes | not empty |
| `created_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `company_id`, `channel`, `created_at`, `id` | One company's notices, newest first, page by page |
| index | `ticket_number`, `company_id`, `kind`, `created_at` | The last offer made to a company on a request |

### `devops.request_webhook`

One change of status told to the reporting company's webhook.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `event` | `text` | no | one of `request-status-changed` |
| `status` | `text` | no | one of `received`, `studied`, `planned`, `shipped`, `declined` |
| `release` | `text` | yes | like `3.4.0` |
| `reason` | `text` | yes | 1 to 500 characters |
| `occurred_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `ticket_number`, `occurred_at` | The webhooks of one request |
| index | `company_id` | The deletion of one company's data |

### `devops.request_comment`

One comment that a company leaves on its own request.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `text` | `text` | no | 1 to 2,000 characters, may hold personal data |
| `created_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `ticket_number`, `company_id`, `created_at` | A company's comments on one request, in order |
| index | `company_id` | The deletion of one company's data |

### `devops.request_rating`

The rating a company gives to a shipped request. A new rating replaces the last one.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `rating` | `smallint` | no | 1 to 5 |
| `rated_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `ticket_number`, `company_id` | One rating per company and request |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `company_id` | The deletion of one company's data |

### `devops.request_offer_choice`

What a company answered to the offer of the feature factory, once.

- **Entities:** [E-F25-09](../../02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `choice` | `text` | no | one of `accepted`, `declined` |
| `chosen_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `ticket_number`, `company_id` | One choice per company and request: a second one is refused |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index | `company_id` | The deletion of one company's data |

### `devops.request_vote`

Where a company's vote on a request stands.

- **Entities:** [E-F25-14](../../02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `state` | `text` | no | one of `counted`, `withdrawn` |
| `voted_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `ticket_number`, `company_id` | One vote per company: two votes sent at once count once |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index, where `state = 'counted'` | `ticket_number`, `voted_at` | The counted votes of the requests of a page, in one query |
| index | `company_id`, `voted_at`, `ticket_number` | One company's votes by date, page by page, and their deletion |

### `devops.request_vote_history`

Every vote and every withdrawal. A company's own list shows only where each vote stands, so it reads
`devops.request_vote`.

- **Entities:** [E-F25-14](../../02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `ticket_number` | `integer` | no | - |
| `company_id` | `text` | no | 1 to 128 characters |
| `state` | `text` | no | one of `counted`, `withdrawn` |
| `voted_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.request_vote`, deleted with it | `ticket_number`, `company_id` | - |
| index | `ticket_number`, `company_id`, `voted_at` | The past of one vote, and its deletion with the request |

### `devops.triage`

The severity, the rank and the target times of a ticket, and whether they are kept.

- **Entities:** [E-F25-11](../../02-functional/f25-devops-agents/data/e-f25-11-triage.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.55](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `ticket_number` | `integer` | no | - |
| `severity` | `text` | no | one of `critical`, `high`, `normal`, `low`, default `normal` |
| `priority` | `integer` | no | 1 or more |
| `acknowledge_by` | `timestamptz` | yes | - |
| `resolve_by` | `timestamptz` | yes | - |
| `resolve_at_next_release` | `boolean` | no | default `true`, and true exactly when `resolve_by` is empty |
| `stage` | `text` | no | one of `triaged`, `acknowledged`, `resolved`, default `triaged` |
| `state` | `text` | no | one of `on-time`, `late`, default `on-time` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `ticket_number` | The triage of one ticket |
| foreign key to `devops.user_ticket`, deleted with it | `ticket_number` | - |
| index, where `stage <> 'resolved'` | `priority` | The open tickets, by rank |

### `devops.agent_run`

One run of the agents, with what it cost. It stays when its request is deleted, so it has no foreign key to the ticket.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | 1 to 128 letters, digits, `.`, `_`, `:` or `-` |
| `repository` | `text` | no | 1 to 256 characters, like `owner/name` |
| `request_number` | `integer` | no | 1 or more |
| `workflow` | `text` | no | 1 to 128 characters, no space |
| `customer_ref` | `text` | yes | 1 to 128 characters, no space |
| `started_at` | `timestamptz` | no | - |
| `ended_at` | `timestamptz` | no | not before `started_at` |
| `turns` | `integer` | no | 0 or more |
| `input_tokens` | `bigint` | no | 0 or more |
| `output_tokens` | `bigint` | no | 0 or more |
| `cost_usd` | `numeric` | no | 0 or more, every decimal kept |
| `requested_at` | `timestamptz` | yes | - |
| `user_ticket_at` | `timestamptz` | yes | - |
| `released_at` | `timestamptz` | yes | - |
| `approved_first_time` | `boolean` | yes | - |
| `first_candidate_passed` | `boolean` | yes | - |
| `revision` | `boolean` | yes | - |
| `candidates_rejected` | `integer` | no | 0 or more, default `0` |
| `spec_checks_run` | `integer` | no | 0 or more, default `0` |
| `spec_checks_passed` | `integer` | no | from 0 to `spec_checks_run`, default `0` |
| `work_kind` | `text` | yes | one of `bug`, `feature` |
| `recorded_at` | `timestamptz` | no | default `now()` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id` | One run, and the same one sent twice |
| index | `request_number`, `recorded_at`, `run_id` | The runs and the cost of a request, in the order they were recorded |
| index | `started_at` | The quality of a period |

### `devops.agent_run_request`

When each request last had a run, changed in the transaction that adds a run, so that the list of costs reads only its
page.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add, change
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `request_number` | `integer` | no | 1 or more |
| `last_started_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `request_number` | The row to change when a run is added |
| index | `last_started_at`, `request_number` | The requests with their costs, the last run first, page by page |

### `devops.agent_run_read`

One thing a run read, by its reference, never its content.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `position` | `integer` | no | 0 or more |
| `target` | `text` | no | one of `masked-copy`, `repository`, `specs` |
| `reference` | `text` | no | 1 to 512 characters, no space |
| `customer_ref` | `text` | yes | 1 to 128 characters, no space |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `position` | What a run read, in order |
| foreign key to `devops.agent_run` | `run_id` | - |

### `devops.agent_run_write`

One thing a run wrote, by its reference, never its content.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `position` | `integer` | no | 0 or more |
| `kind` | `text` | no | one of `branch`, `comment`, `issue`, `pull-request` |
| `reference` | `text` | no | 1 to 512 characters, no space |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `position` | What a run wrote, in order |
| foreign key to `devops.agent_run` | `run_id` | - |

### `devops.agent_right`

Whether the agents hold a permission on a repository. Its past is in the audit trail.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add, change
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `repository` | `text` | no | 1 to 256 characters, like `owner/name` |
| `permission` | `text` | no | one of `contents`, `deploy`, `issues`, `masked-copy-read`, `merge`, `pull_requests`, `remove-approval-label`, `set-ready` |
| `granted` | `boolean` | no | - |
| `changed_by` | `text` | no | one of `maintainer`, `hosting-engineer` |
| `changed_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `repository`, `permission` | One right, and the rights of a repository |

### `devops.audit_entry`

One line of the audit trail. It keeps the number and the run it names even when they are gone, so it has no foreign key.
[T1.55](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55) adds what a deletion needs: its kind, and how many
records were deleted.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `entry_id` | `uuid` | no | default `uuidv7()`, shown as 32 hexadecimal digits |
| `at` | `timestamptz` | no | - |
| `kind` | `text` | no | one of `run-recorded`, `read`, `write`, `right-changed`, `right-refused` |
| `decision` | `text` | no | one of `allowed`, `refused`, default `allowed` |
| `repository` | `text` | yes | 1 to 256 characters, like `owner/name` |
| `request_number` | `integer` | yes | 1 or more |
| `run_id` | `text` | yes | 1 to 128 characters, no space |
| `subject` | `text` | yes | 1 to 512 characters |
| `actor` | `text` | yes | one of `maintainer`, `hosting-engineer` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `entry_id` | One entry |
| index | `at`, `entry_id` | The trail of a period, oldest first |
| index | `kind`, `at`, `entry_id` | The entries of one kind |
| index, where `request_number is not null` | `request_number`, `at`, `entry_id` | The entries of one request |
| index, where `run_id is not null` | `run_id`, `at`, `entry_id` | The entries of one run |

### `devops.request_budget`

The budget set on a request now.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add, change
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `request_number` | `integer` | no | 1 or more |
| `amount_eur` | `numeric(12,2)` | no | 0.01 or more |
| `set_by` | `text` | no | 1 to 128 characters, no space |
| `set_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `request_number` | The budget of one request, and the budgets page by page |

### `devops.request_budget_history`

Every budget a request has had, the current one included.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `request_number` | `integer` | no | - |
| `amount_eur` | `numeric(12,2)` | no | 0.01 or more |
| `set_by` | `text` | no | 1 to 128 characters, no space |
| `set_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.request_budget` | `request_number` | - |
| index | `request_number`, `set_at`, `id` | The past budgets of a request, oldest first |

### `devops.budget_notice`

One warning that a request neared or reached its budget.

- **Entities:** [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `request_number` | `integer` | no | - |
| `kind` | `text` | no | one of `reached`, `warning` |
| `threshold_pct` | `smallint` | no | 1 to 100 |
| `amount_eur` | `numeric(12,2)` | no | 0.01 or more |
| `spent_eur` | `numeric(12,2)` | no | 0 or more |
| `raised_at` | `timestamptz` | no | - |
| `recipients` | `text` | no | not empty |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `request_number`, `kind`, `threshold_pct`, `amount_eur` | A threshold warns once for each amount |
| foreign key to `devops.request_budget` | `request_number` | - |
| index | `raised_at`, `request_number`, `kind`, `threshold_pct`, `amount_eur` | Every notice, newest first, page by page |

### `devops.vulnerability_case`

One reported vulnerability, as it stands. There are few, so its lists need no index.

- **Entities:** [E-F25-12](../../02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- **Service user may:** read, add, change
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `advisory` | `text` | no | GitHub's id of the private advisory |
| `state` | `text` | no | one of `reported`, `confirmed`, `fixed`, `disclosed`, `closed` |
| `severity` | `text` | no | one of `critical`, `high`, `medium`, `low` |
| `exploited` | `boolean` | no | default `false` |
| `reported_at` | `timestamptz` | no | - |
| `confirmed_at` | `timestamptz` | yes | - |
| `exploited_at` | `timestamptz` | yes | - |
| `early_warning_sent_at` | `timestamptz` | yes | - |
| `notification_sent_at` | `timestamptz` | yes | - |
| `final_report_sent_at` | `timestamptz` | yes | - |
| `fix_released_at` | `timestamptz` | yes | - |
| `disclosed_at` | `timestamptz` | yes | - |
| `closed_at` | `timestamptz` | yes | - |
| `fix` | `text` | yes | like `3.4.0` |
| `failing_test` | `text` | yes | not empty |
| `changed_at` | `timestamptz` | no | - |
| `changed_by` | `text` | no | not empty |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `advisory` | One case |

### `devops.vulnerability_case_history`

Every version of a case, the current one included.

- **Entities:** [E-F25-12](../../02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `advisory` | `text` | no | - |
| `state` | `text` | no | one of `reported`, `confirmed`, `fixed`, `disclosed`, `closed` |
| `severity` | `text` | no | one of `critical`, `high`, `medium`, `low` |
| `exploited` | `boolean` | no | default `false` |
| `reported_at` | `timestamptz` | no | - |
| `confirmed_at` | `timestamptz` | yes | - |
| `exploited_at` | `timestamptz` | yes | - |
| `early_warning_sent_at` | `timestamptz` | yes | - |
| `notification_sent_at` | `timestamptz` | yes | - |
| `final_report_sent_at` | `timestamptz` | yes | - |
| `fix_released_at` | `timestamptz` | yes | - |
| `disclosed_at` | `timestamptz` | yes | - |
| `closed_at` | `timestamptz` | yes | - |
| `fix` | `text` | yes | like `3.4.0` |
| `failing_test` | `text` | yes | not empty |
| `changed_at` | `timestamptz` | no | - |
| `changed_by` | `text` | no | not empty |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.vulnerability_case` | `advisory` | - |
| index | `advisory`, `changed_at` | The past of one case, oldest first |

### `devops.vulnerability_notice`

One message about a case, or one deadline that nears.

- **Entities:** [E-F25-12](../../02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `advisory` | `text` | no | - |
| `kind` | `text` | no | one of `closed`, `deadline-near`, `disclosed`, `fixed` |
| `audience` | `text` | no | one of `maintainers`, `reporter` |
| `deadline` | `text` | yes | one of `disclosure`, `early-warning`, `final-report`, `notification` |
| `due_at` | `timestamptz` | yes | set with `deadline` |
| `created_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| foreign key to `devops.vulnerability_case` | `advisory` | - |
| unique, where `kind = 'deadline-near'` | `advisory`, `deadline` | A deadline alerts once, even when two copies of the service check it |
| index | `advisory`, `created_at` | The notices of one case |

### `devops.masked_copy`

The masked copy of a company made for one run. Its content is in four tables, so that a tool reads only the part it
asks for.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, change, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | 1 to 128 characters |
| `company_id` | `text` | no | 1 to 128 characters |
| `country` | `text` | no | two capital letters |
| `state` | `text` | no | one of `failed`, `held-for-person`, `ready`, `refreshing` |
| `record_types` | `text[]` | no | default `{}`, each not empty: a type without a record is kept too |
| `refreshed_at` | `timestamptz` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id` | The copy of one run |
| index | `company_id` | The copies of a company, and their deletion |

### `devops.masked_copy_record`

One masked business record. Its fields depend on its type, so its values are in `devops.masked_copy_record_value`.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `record_type` | `text` | no | not empty |
| `position` | `integer` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `record_type`, `position` | The records of one type, page by page |
| foreign key to `devops.masked_copy`, deleted with it | `run_id` | - |

### `devops.masked_copy_record_value`

One typed value of the content of a masked business record. Its path is a JSON Pointer from the root of the record, and an empty list, an empty object and a null each have their own kind.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `record_type` | `text` | no | - |
| `position` | `integer` | no | - |
| `path` | `text` | no | - |
| `kind` | `text` | no | one of `boolean`, `date`, `empty-list`, `empty-object`, `null`, `number`, `text` |
| `text_value` | `text` | yes | set for the kind `text` only |
| `number_value` | `numeric` | yes | set for the kind `number` only |
| `boolean_value` | `boolean` | yes | set for the kind `boolean` only |
| `date_value` | `timestamptz` | yes | set for the kind `date` only |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `record_type`, `position`, `path` | The values of one record |
| foreign key to `devops.masked_copy_record`, deleted with it | `run_id`, `record_type`, `position` | - |

### `devops.masked_copy_log`

One masked log line.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `position` | `integer` | no | 0 or more |
| `line` | `text` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `position` | The log lines, page by page |
| foreign key to `devops.masked_copy`, deleted with it | `run_id` | - |

### `devops.masked_copy_event`

One masked event. Its values are in `devops.masked_copy_event_value`.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `position` | `integer` | no | 0 or more |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `position` | The events, page by page |
| foreign key to `devops.masked_copy`, deleted with it | `run_id` | - |

### `devops.masked_copy_event_value`

One typed value of a masked event. Its path is a JSON Pointer from the root of the event, and an empty list, an empty object and a null each have their own kind.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `position` | `integer` | no | - |
| `path` | `text` | no | - |
| `kind` | `text` | no | one of `boolean`, `date`, `empty-list`, `empty-object`, `null`, `number`, `text` |
| `text_value` | `text` | yes | set for the kind `text` only |
| `number_value` | `numeric` | yes | set for the kind `number` only |
| `boolean_value` | `boolean` | yes | set for the kind `boolean` only |
| `date_value` | `timestamptz` | yes | set for the kind `date` only |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `position`, `path` | The values of one event |
| foreign key to `devops.masked_copy_event`, deleted with it | `run_id`, `position` | - |

### `devops.masked_copy_metric`

One measure of the company.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read, add, delete
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `run_id` | `text` | no | - |
| `name` | `text` | no | not empty |
| `value` | `double precision` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `run_id`, `name` | The measures of a copy |
| foreign key to `devops.masked_copy`, deleted with it | `run_id` | - |

### `devops.copy_read`

One read of a masked copy, served or refused. It is part of the audit trail and outlives the copy, so it has no
foreign key.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md),
  [E-F25-10](../../02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- **Service user may:** read, add
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()` |
| `run_id` | `text` | no | 1 to 512 characters: a refused read may name any run, and a longer name is cut |
| `company_id` | `text` | no | 1 to 128 characters |
| `tool` | `text` | no | not empty |
| `outcome` | `text` | no | one of `refused`, `served` |
| `read_at` | `timestamptz` | no | - |
| `reason` | `text` | yes | not empty |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | - |
| index | `run_id`, `read_at`, `id` | The reads of one run |
| index | `company_id`, `read_at`, `id` | Who read a company's copies |

### `source.company_source`

The identity of the data of one hosted company, as the hosting side loads it. Only the loader's user writes it. Its document is in `source.company_source_value` and its sectors in `source.company_source_sector`.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read
- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters |
| `country` | `text` | yes | a plain column that the adapter derives from the document |
| `loaded_at` | `timestamptz` | no | default `now()` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `company_id` | One company's data and its country |

### `source.company_source_value`

One typed value of the document of a hosted company. Its path is a JSON Pointer from the root of the document, and an empty list, an empty object and a null each have their own kind. Only the loader's user writes it.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read
- **Built by:** [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | - |
| `path` | `text` | no | - |
| `kind` | `text` | no | one of `boolean`, `date`, `empty-list`, `empty-object`, `null`, `number`, `text` |
| `text_value` | `text` | yes | set for the kind `text` only |
| `number_value` | `numeric` | yes | set for the kind `number` only |
| `boolean_value` | `boolean` | yes | set for the kind `boolean` only |
| `date_value` | `timestamptz` | yes | set for the kind `date` only |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `company_id`, `path` | The values of one company's document |
| foreign key to `source.company_source`, deleted with it | `company_id` | - |

### `source.company_source_sector`

One sector of a hosted company, which the adapter reads out of the list of sectors of the document. Only the loader's user writes it.

- **Entities:** [E-F25-07](../../02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- **Service user may:** read
- **Built by:** [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57)

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | - |
| `sector` | `text` | no | not empty |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `company_id`, `sector` | The sectors of one company |
| foreign key to `source.company_source`, deleted with it | `company_id` | - |

## Not in this database

- **What GitHub holds**: the issues, the pull requests, the advisories, the labels and the checks. The service keeps
  their number and asks GitHub for the rest.
- **What the CI keeps beside a run**: the work contracts, the handoffs, the verifications and the checkpoints.
- **The configuration and the catalogues** of `conf/`.

## To be added by later tickets

| Table | Entity | Ticket |
|---|---|---|
| `devops.roadmap_item` | [E-F25-16](../../02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) | [T1.29](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-29) |
| `devops.beta_enrolment` | [E-F25-17](../../02-functional/f25-devops-agents/data/e-f25-17-beta-enrolment.md) | [T1.30](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-30) |
| `devops.report_credit` | [E-F25-18](../../02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) | [T1.31](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-31) |

## Assumptions

The most conservative option, where no specification answers (TKT-8):

- **The screenshots are in the database** because the `devops` service has no object storage. They are few, 5 MiB at
  most and in a table apart. They move to the object storage of
  [D409](../../06-decisions/technical/d409-storage-choices.md) when the service gets one.
- **A ticket has its row as soon as GitHub gives its number**, with the status `received`. Its date of change stays
  empty until the first change, so what the API answers does not change.
- **The past ratings are not kept.** Only the last one is ever read.
- **No table is partitioned.** The largest, the audit trail, is expected to stay under the size that calls for it.

---

⬅️ [Data model](README.md) · ⬆️ [Up](README.md) · ➡️ [Tables by service](services/README.md)
