# T1.50: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every entry point and every `case` logs, and no secret or typed value reaches a log ([`AGENT.md`](../../../AGENT.md) Logging, D589, criteria 2, 3 and 6 of [TICKET.md](TICKET.md)).
- `devops` is a closed service that may link no shared library but `erp_models` (D388), checked by [`backend/devops/tests/boundary/test_agpl_boundary.py`](../../../backend/devops/tests/boundary/test_agpl_boundary.py).
- No identifier of a company, a record, a user or a request is held as `str` (D591, criterion 7), and the HTTP contract and the OpenAPI documents stay as they are (criterion 8).
- FastAPI refuses a Pydantic model as a path or query scalar ([`PLAN.md`](PLAN.md), assumptions).
- `devops` is built on its own bases, as D578 did, and `erp_models` logs nothing (D589).
- T1.53 and T1.54 must share no file with this ticket ([TICKET.md](TICKET.md), criterion 10).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How `devops` gets the request context | Its own middleware, handler, context, filter and formatter | Import `erp_logging` | Two versions to keep aligned |
| [D2](#d2) | How an identifier is written | Read and written as plain text, string schema | A `{"value": ...}` object on the wire | Every model with an id depends on one class |
| [D3](#d3) | Where raw path and query text is read | In providers of `api/dependencies.py` | A typed id as the endpoint parameter | A second layer of providers |
| [D4](#d4) | Form of the middleware | Pure ASGI class | `BaseHTTPMiddleware` | More code, private route walking |
| [D5](#d5) | Answer to an unexpected failure | A handler that binds the tags kept in the scope | Leave the 500 without the request id | A tuple of tags read by position |
| [D6](#d6) | Which incoming request id is kept | Only a text matching a fixed pattern | Keep any header text | A valid foreign id of another form is replaced |
| [D7](#d7) | How the rules are enforced | Three convention tests, no D591 test | A reviewer's reading only | D591 is not checked by a test |
| [D8](#d8) | Logging of an unsupported operation | One `Start` line, then the raise | No line before raising | One line for a refused call |
| [D9](#d9) | Database packages | Declared now, no code uses them | Left to T1.53 and T1.54 | Unused dependencies for a while |

## <a id="d1"></a>D1: How `devops` gets the request context

**Chosen:** its own classes · **Where:** [`backend/devops/src/erp_devops/api/request_context/request_context.py:20`](../../../backend/devops/src/erp_devops/api/request_context/request_context.py#L20) · **Source:** [PLAN.md](PLAN.md), reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ Own middleware, filter and formatter | Obeys D388 and its boundary test; D589 asks only for a middleware of each service's `api/` layer; D578 already did this for the bases | Two versions of the same wording, and the review found they share some |
| Import `erp_logging` | One version of the code | D388 forbids the closed service to link an AGPL library other than `erp_models` |

**Trade-off:** duplicated logic, kept apart by a test that refuses 20 copied lines.

**Revisit when:** D388 changes, or the follow-up of the shared wording is done.

## <a id="d2"></a>D2: How an identifier is written

**Chosen:** text on the wire, plain string schema · **Where:** [`backend/models/src/erp_models/base/opaque_id.py:95-148`](../../../backend/models/src/erp_models/base/opaque_id.py#L95-L148) · **Source:** [TICKET.md](TICKET.md), D591

| Option | For | Against |
| --- | --- | --- |
| ✅ Read from text, `{"value": ...}` or instance, written as text | Keeps every path, body and OpenAPI document unchanged (criterion 8) | Every model with an id depends on this one class |
| Write `{"value": ...}` | No custom schema | Changes the HTTP contract of every endpoint with an id |

**Trade-off:** one central class carries the compatibility, tested by `test_opaque_id.py` and the OpenAPI snapshot.

**Revisit when:** the HTTP contract is versioned and may change.

## <a id="d3"></a>D3: Where raw path and query text is read

**Chosen:** providers · **Where:** [`backend/devops/src/erp_devops/api/dependencies.py:72`](../../../backend/devops/src/erp_devops/api/dependencies.py#L72) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ `str` read in a provider, typed id handed on | Works with FastAPI; D591 reads raw text only in `api/dependencies.py` | Extra providers |
| Typed id as the endpoint parameter | Shorter endpoints | FastAPI refuses a model as a path or query scalar |

**Trade-off:** a few more providers. **Revisit when:** FastAPI accepts an opaque id as a scalar.

## <a id="d4"></a>D4: Form of the middleware

**Chosen:** pure ASGI · **Where:** [`backend/shared/logging/src/erp_logging/middlewares/request_context.py:21`](../../../backend/shared/logging/src/erp_logging/middlewares/request_context.py#L21) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Pure ASGI class | Its own docstring: the context variables are bound in the task that runs the route | It walks routes with `effective_candidates`, a private FastAPI method (a follow-up of the first review) |
| `BaseHTTPMiddleware` | Less code | Not chosen, for the reason in the docstring |

**Trade-off:** reliance on a private method. **Revisit when:** FastAPI exposes route matching publicly.

## <a id="d5"></a>D5: Answer to an unexpected failure

**Chosen:** a handler with the tags kept in the scope · **Where:** [`backend/shared/logging/src/erp_logging/middlewares/request_context_error.py:52`](../../../backend/shared/logging/src/erp_logging/middlewares/request_context_error.py#L52) · **Source:** review, first blocking finding 3

| Option | For | Against |
| --- | --- | --- |
| ✅ Handler binds the tags again and adds `X-Request-ID` | A 500 keeps its id; bodies unchanged | The tags are an untyped tuple (follow-up) |
| No handler | Nothing to maintain | `ServerErrorMiddleware` runs outside the middleware, so the 500 had no request id |

**Trade-off:** an untyped tuple read by position. **Revisit when:** the follow-up data holder is written.

## <a id="d6"></a>D6: Which incoming request id is kept

**Chosen:** a text of 1 to 128 letters, digits, `.`, `_`, `:` or `-`, starting with a letter or digit · **Where:** [`request_context.py:46`](../../../backend/shared/logging/src/erp_logging/middlewares/request_context.py#L46) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Pattern | No free text reaches the logs; the company header follows the same rule | Another form is replaced by a new id |
| Keep any text | A caller's id is always kept | Free text in logs, against D589 and criterion 6 |

**Trade-off:** the pattern is the plan's own, as D589 and D591 leave the rule to the middleware. **Revisit when:** a caller needs another id form.

## <a id="d7"></a>D7: How the rules are enforced

**Chosen:** three scanners in `tests/conventions/logs/`, none for D591 · **Where:** [`tests/conventions/logs/entry_logs/entry_log_scanner.py:132`](../../../tests/conventions/logs/entry_logs/entry_log_scanner.py#L132) · **Source:** [TICKET.md](TICKET.md), D591

| Option | For | Against |
| --- | --- | --- |
| ✅ Tests for the log rules, reviewer for D591 | Criterion 1 asks for the three tests; D591 leaves its check to the reviewer | A new `str` identifier is caught only by a reader |
| A test for D591 too | Automatic | Not asked, and the table has sites of other systems that stay text |

**Trade-off:** the ids rely on review. **Revisit when:** a `str` id slips back in.

## <a id="d8"></a>D8: Logging of an unsupported operation

**Chosen:** one `Start` line, then the raise · **Where:** [`backend/devops/src/erp_devops/service/platform/audit.py`](../../../backend/devops/src/erp_devops/service/platform/audit.py) · **Source:** [PLAN.md](PLAN.md), [`AGENT.md`](../../../AGENT.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Start line then raise | [`AGENT.md`](../../../AGENT.md) says an unsupported operation logs that line, then raises; the scanner refuses anything else | One line for a refused call |
| No line | Quieter | Breaks the rule and the scanner |

**Trade-off:** one line per refusal. **Revisit when:** D589 changes.

## <a id="d9"></a>D9: Database packages

**Chosen:** declared here · **Where:** [`backend/devops/pyproject.toml`](../../../backend/devops/pyproject.toml) · **Source:** [TICKET.md](TICKET.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Declare now, with [`uv.lock`](../../../uv.lock) | T1.53 and T1.54 share no file | Unused dependencies until they land |
| Let each ticket declare its own | Declared when used | Both would edit the same files and [`uv.lock`](../../../uv.lock) |

**Trade-off:** unused packages for a time. **Revisit when:** T1.53 and T1.54 are merged.

## 📝 Assumptions behind the choices

- `devops` keeps its own middleware and failure handler, because D388 forbids it to import `erp_logging`: supports [D1](#d1) and [D5](#d5).
- The F25 customer is a `RecordId`, and ids of other systems and request numbers keep their types: supports [D2](#d2) and [D7](#d7).
- No convention test for D591: supports [D7](#d7).
- An unsupported operation logs its one `Start` line before it raises: supports [D8](#d8).
- The OpenAPI comparison leaves out the model descriptions: supports [D2](#d2).
