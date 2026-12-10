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
| **Total** | | **13** |

None of these was a deliberate choice: the brief of T0.09 wrote `Optional[str]` for `RecordRef.record_id`, and T1.12
made `customer_ref` a one-word `str` that it trusts to be an opaque id. No `UserId` and no `RequestId` type exists.
**T1.50 recounts the sites on its own base** before it plans.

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
- **The HTTP contract does not change**: an opaque id is serialised as its text, so every field name, value and
  status code of `openapi.json` stays.

## Decided by

The owner, on 9 December 2026, during phase P1, asking why `RecordRef.record_id` is not a `RecordId` and whether
`DevOpsAgentRun.customer_ref` is an id, then, on 10 December 2026, approving the fix for these ids and the two new
types. [T1.50](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-50) applies it, since it already changes the
request context of `erp_context` and `erp_logging`.

## Consequences

- **Completes [D416](d416-observability-design.md) and [D589](d589-logs-trace-every-entry-and-case.md)**: the request
  id and the company that the logs carry are typed ids, never a text taken from a client.
- **The validation of a request id stays in the middleware**: D589's request-context middleware keeps only an incoming
  `X-Request-ID` it accepts, else makes a new one, then builds the `RequestId`.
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
    SimpleERP's identifiers.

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

⬅️ [D590 No JSON dictionary in a public signature: every public method and endpoint takes and returns models](d590-no-json-dictionaries-in-public-signatures.md) · ⬆️ [Up](README.md)
