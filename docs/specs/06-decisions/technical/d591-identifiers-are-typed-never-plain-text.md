🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D591 Every identifier is typed with its opaque id, never held as plain text

# 📜 D591 Every identifier is typed with its opaque id, never held as plain text

**Status:** ✅ decided

## Context

`erp_models` has two opaque id types, both built on `OpaqueId` of `erp_models/base/`: `CompanyId`, the company of
[E-T01-01](../../03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md), and `RecordId`, any record.
They exist so that one kind of id cannot be passed where another is expected, and so that the logs tag the company
and the request with an opaque id ([D416](d416-observability-design.md), [D589](d589-logs-trace-every-entry-and-case.md)).

A scan of `backend/`, `plugins/` and `sdk/` on `origin/develop`, on 10 December 2026, finds identifiers still held as
`str` or `Optional[str]`, in the `src/` folders:

| What | Where | Sites |
| --- | --- | --- |
| A record's id | `RecordRef.record_id` (`erp_models/context/record_ref.py`) | 1 |
| A user's id | `UserContext.user_id` (`erp_models/context/user.py`), `PaidCall.user_id` (`erp_models/schema/metering/paid_call.py`), the `user_id` parameter of `CompanyContextMiddleware._refuse` (`erp_context/api/company_context/company_context.py`) | 3 |
| A request's id | `RequestContext.request_id` (`erp_models/context/request.py`), the `request_id` parameters of `CompanyContextMiddleware._refuse` and `ProblemBuilder.build` (`erp_context/api/`) | 3 |
| The customer a DevOps agent run serves (F25) | `DevOpsAgentRun.customer_ref`, `DevOpsAgentRead.customer_ref` (`erp_models/records/agent/devops_agent/run/`), `ReadRequest.run_customer_ref` and `ReadRequest.target_customer_ref` (`erp_models/schema/requests/github/read/read.py`), and the `run_customer_ref` and `target_customer_ref` parameters of `DevOpsAgentService` (`erp_devops/service/agent/devops_agent.py`) | 6 |
| A company's id | `company` (40 sites in 19 files), `company_id` (20 in 11), `voter` (2) and `companies` (2), in `erp_devops` and the `erp_models` records, requests and responses it uses | 64 |
| A DevOps agent run's id | `run_id`, in 20 files of `erp_devops` and `erp_models` | 27 |
| Another record's id | `reservation_id` (6), `submission_id` (4) and `entry_id` (1) | 11 |
| **Total** | | **115** |

None of these was a deliberate choice: the brief of T0.09 wrote `Optional[str]` for `RecordRef.record_id`, and T1.12
made `customer_ref` a one-word `str` that it trusts to be an opaque id. No `UserId` and no `RequestId` type exists.
**T1.50 recounts the sites on its own base** before it plans.

**Corrected on 10 December 2026.** The first version of this page listed only the first 13 sites, and said that an
opaque id is already serialised as its text. It is not: `OpaqueId` is a model with one `value` field, so
`RecordId(value="C-12")` is written `{"value": "C-12"}`, and the plain text `"C-12"` is refused when read.

## Options

- **Keep the text.** Nothing changes, and a user id, a request id and a record id stay interchangeable.
- **Type every identifier with an opaque id of `erp_models/ids/`.** A record's id is a `RecordId`, and two new types
  join `CompanyId` and `RecordId`: `UserId` and `RequestId`.
- **Type only the records' ids.** `RecordRef.record_id` and the customer references become `RecordId`, and the user
  and request ids stay text.

## Choice

**Type every identifier with an opaque id of `erp_models/ids/`**:

- **The rule.** In `backend/`, `plugins/` and `sdk/`, a field, a parameter or a return value that holds the identifier
  of a company, a record, a user or a request is typed with its opaque id (`CompanyId`, `RecordId`, `UserId`,
  `RequestId`), alone or inside `Optional`, `List` or another generic, never with `str`.
- **Two new types**, `UserId` and `RequestId`, in `erp_models/ids/`, each in its own file on `OpaqueId`, with its
  `INVALID_VALUE` exception in `ids/exceptions/` and its `Test<Model>` with the six tests of `AGENT.md`, as `RecordId`.
- **The F25 customer is a `RecordId`.** `customer_ref`, `run_customer_ref` and `target_customer_ref` are typed
  `Optional[RecordId]`; their names stay.
- **Every site of the table is converted**, the 115 of them. A run, a reservation, a submission and an audit entry are
  records, so their ids are `RecordId`; a `voter` and the items of `companies` are `CompanyId`.
- **`OpaqueId` reads and writes plain text.** It is written as its text, it is read from a text, and its JSON schema is
  a plain string. `RecordId(value="C-12")` still builds one, and the `{"value": "C-12"}` form is still read.
- **The HTTP contract does not change**: with that form, every field name, value and status code of the OpenAPI
  documents stays.

## Decided by

The owner, on 9 December 2026, during phase P1, asking why `RecordRef.record_id` is not a `RecordId` and whether
`DevOpsAgentRun.customer_ref` is an id, then, on 10 December 2026, approving the fix for these ids and the two new
types, then, the same day, approving the correction of this page and the conversion of every site. [T1.50](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-50) applies it, since it already changes the
request context of `erp_context` and `erp_logging`.

## Consequences

- **Completes [D416](d416-observability-design.md) and [D589](d589-logs-trace-every-entry-and-case.md)**: the request
  id and the company that the logs carry are typed ids, never a text taken from a client.
- **The validation of a request id stays in the middleware**: D589's request-context middleware keeps only an incoming
  `X-Request-ID` it accepts, else makes a new one, then builds the `RequestId`.
- **The models that already hold an opaque id are written differently**: `EventEnvelope`, `RecordRef`, `UserContext` and
  `PaidCall` write their ids as text, no longer as `{"value": ...}`.
- **The checks of each field stay**: a `run_id` that names a file or a path keeps the validation it has today.
- **`backend/models/importers.yaml` is regenerated**, and the tests of every changed model and caller are updated.
- **`AGENT.md`'s Naming and [the conventions page](../../../technical/architecture/conventions.md) are updated by
  T1.50**, not with this decision.
- Rules out: an identifier of a company, a record, a user or a request held as `str`.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **The F25 customer is a `RecordId`**, not a `CompanyId`: the owner has not said whether a customer is a company
    of SimpleERP. A `RecordId` accepts every opaque id a `CompanyId` accepts, so the choice can be narrowed later.
  - **No conventions test is added**: a name alone (`*_id`, `*_ref`) does not tell an identifier from another text,
    so the reviewer checks the rule.
  - **The harness is not covered**: `.claude/` and `.github/` use no Pydantic, as `AGENT.md`'s Harness code states.
  - **Ids of other systems stay text**: a GitHub login, an issue number or a provider's own id is not one of
    SimpleERP's identifiers. GitHub's `ghsa_id` and `advisory_id` stay text too, and so does the `user` of a
    database configuration. The `request_id` of the request votes, budgets and costs is a request number, an `int`, and
    stays one.

## Related

- [D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md):
  the ticket that applies this decision.
- [D416 Observability design](d416-observability-design.md): the logs tagged with the company as an opaque id and the
  request.
- [D590 No JSON dictionary in a public signature: every public method and endpoint takes and returns models](d590-no-json-dictionaries-in-public-signatures.md):
  the ticket before.
- [E-T01-01 Company](../../03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md): the company's id.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D590 No JSON dictionary in a public signature: every public method and endpoint takes and returns models](d590-no-json-dictionaries-in-public-signatures.md) · ⬆️ [Up](README.md) ·
➡️ [D592 The caller comes from a verified token, never from a header](d592-caller-from-a-verified-token-never-a-header.md)
