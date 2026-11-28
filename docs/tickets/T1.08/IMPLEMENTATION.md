# T1.08: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A USER feature holds exactly one ticket with one component label (D433, BR-F25-02), and a report is answered "received" in plain words (BR-F25-09), as [TICKET.md](TICKET.md) states.
- A possible vulnerability never reaches a public issue (BR-F25-12), and a company holding health data is left to a person with no agent run on it (BR-F25-13).
- The closed service adds no AGPL source (D388), so it cannot import `erp_models` ([`yaml_catalog.py`](../../../backend/services/devops/src/erp_devops/models/sanitising/yaml_catalog.py)).
- Retries follow BR-F3-32 (1, 2 and 4 s), and what was typed is kept on failure (UC-F25-01, UC-F25-02).
- [`AGENT.md`](../../../AGENT.md): one class per file, no hard-coded data (catalogues in `conf/catalogs/`), no Pydantic model outside `models`, async methods after sync ones, no `print`, no command line.
- A service is a FastAPI application served by uvicorn on its factory ([`app_builder.py`](../../../backend/services/devops/src/erp_devops/api/http/app_builder.py)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where "what was typed" is kept | A JSON file per submission, saved before any GitHub call | A database | No query, no cross-process lock, until the service has a database |
| [D2](#d2) | How a resend avoids a second feature | Client-made `submission_id` and a resumable record | No idempotency, the caller retries blind | The id is the only key, so collisions are not detected |
| [D3](#d3) | How a report is routed | Health, then reporter flag, then security terms, else public | Public unless the reporter flags it | Some harmless reports go private |
| [D4](#d4) | Retries | A retrier on "not answering" only, base wait in configuration | Retry every error | A failing call can outlast the caller's timeout |
| [D5](#d5) | Reading catalogues | `read_mapping` in a local `YamlCatalog` | Import the `erp_models` one | Slightly different error messages |
| [D6](#d6) | Finding catalogue paths | `_locate`: working folder, then service folder | Absolute paths in configuration | A fallback that only tests need |
| [D7](#d7) | The GitHub stand-in of the tests | stdlib `ThreadingHTTPServer` on a real socket | `httpx.MockTransport` or a FastAPI server | A custom handler and a state class |
| [D8](#d8) | Capturing logs in tests | A `logging.Handler` in a `with` block | pytest `caplog` | Sets the root level to DEBUG while open |
| [D9](#d9) | How the README describes access | Access depends on the deployment | "Closed to the outside" as a service property | The guarantee is left to the operator |

## <a id="d1"></a>D1: Where "what was typed" is kept

**Chosen:** one JSON file per submission, written atomically before any GitHub call · **Where:** [`intake_record_repository.py:57`](../../../backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py#L57) and [`:81`](../../../backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py#L81) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ File per submission | The closed service has no database yet. A temporary file then `os.replace` leaves a whole record or the old one | Not queryable, one folder to back up, personal data on disk |
| A database | Queries and transactions | The service has none in this ticket, and adding one is out of scope |

**Trade-off:** the plan accepts the file store until the service has a database.

**Revisit when:** the closed service gets its database.

## <a id="d2"></a>D2: How a resend avoids a second feature

**Chosen:** a client-made `submission_id`, and a record whose steps (feature, ticket, link) are skipped once done · **Where:** [`intake_service.py:209`](../../../backend/services/devops/src/erp_devops/service/intake/intake_service.py#L209) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Idempotency key plus resumable record | BR-F25-02 wants exactly one ticket, and a failed send must be resendable | The key is the client's, and the record is keyed by it alone (see the follow-up on collisions) |
| No key | Simpler | A resend after a failure files a second feature |

**Trade-off:** correctness of the resend over a key that nothing else checks.

**Revisit when:** the follow-up on company and id collisions, or T1.16's duplicate linking, is taken.

## <a id="d3"></a>D3: How a report is routed

**Chosen:** health sector first, then the reporter's flag, then a security term (English and French), else a public issue · **Where:** [`route_selector.py:76`](../../../backend/services/devops/src/erp_devops/service/routing/route_selector.py#L76) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Ordered rules, "when in doubt, private" | BR-F25-13 and BR-F25-12 both forbid the public path when a signal is present, and health outranks security | A term in a harmless text sends it private |
| Public unless flagged | Fewer private advisories | A reporter who does not flag a vulnerability leaks it |

**Trade-off:** more private advisories for no public leak.

**Revisit when:** the term catalogue ([`security_terms.yaml`](../../../backend/services/devops/conf/catalogs/security_terms.yaml)) produces too many false positives.

## <a id="d4"></a>D4: Retries

**Chosen:** retry only "GitHub not answering", three times after waits of 1, 2 and 4 s, with the base in configuration · **Where:** [`call_retrier.py:40`](../../../backend/services/devops/src/erp_devops/service/retries/call_retrier.py#L40) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Retry on transport errors, 5xx and 429 | BR-F3-32 gives the waits, and a refusal would fail the same way again | Failure path can take 4 x 10 s of timeouts plus 7 s of waits per call |
| Retry every error | Simpler | Repeats a refusal for nothing |

**Trade-off:** the plan accepts that a failed send can exceed the 5-second report budget. The base wait is configurable only so that tests run fast.

**Revisit when:** a total deadline per submission is added (follow-up).

## <a id="d5"></a>D5: Reading catalogues

**Chosen:** a local `YamlCatalog` whose `read_mapping` uses `Path.read_text`, and `load` only validates · **Where:** [`yaml_catalog.py:34`](../../../backend/services/devops/src/erp_devops/models/sanitising/yaml_catalog.py#L34) · **Source:** K23

| Option | For | Against |
| --- | --- | --- |
| ✅ Local class | D388 forbids importing the AGPL `erp_models` one | Error messages differ slightly, and no test pins them |
| Import `erp_models` `YamlCatalog` | No duplicate | Forbidden by D388 |
| Copy the same `load` body | Same behaviour | A 20-line duplicate of an AGPL file |

**Trade-off:** slightly different messages for a clean licence boundary.

**Revisit when:** the closed service may share a permissive library with the open core.

## <a id="d6"></a>D6: Finding catalogue paths

**Chosen:** use a relative path from the working folder if it exists, else from the service folder, and copy the config with the resolved paths · **Where:** [`app_builder.py:55`](../../../backend/services/devops/src/erp_devops/api/http/app_builder.py#L55) · **Source:** K20

| Option | For | Against |
| --- | --- | --- |
| ✅ `_locate` | Behaviour from the service folder (uvicorn, Docker) is unchanged, and it works from any folder | A fallback that tests need, and `model_copy` skips re-validation (the paths are already valid) |
| Let `ProblemHandler` resolve its own path | Local | Spreads the lookup over classes |
| Absolute paths in the defaults | No lookup | Breaks the relative defaults of `app.yaml` |
| Change the tests' working folder | No code | The tests were not this task's files (TKT-19) |

**Trade-off:** a small helper that only tests need.

**Revisit when:** tests pass absolute paths and `IntakeConfig` gets an `error_codes_path` (follow-up).

## <a id="d7"></a>D7: The GitHub stand-in of the tests

**Chosen:** stdlib `ThreadingHTTPServer` with a handler built by `functools.partial`, and a separate state class · **Where:** [`stand_in_server.py:49`](../../../backend/services/devops/tests/support/stand_in/stand_in_server.py#L49) · **Source:** K23

| Option | For | Against |
| --- | --- | --- |
| ✅ stdlib server | No new dependency, a real socket so connection-refused cases work, and [`AGENT.md`](../../../AGENT.md) prefers real things to mocks | A handler with a custom `__init__` and an extra state class |
| Subclass `ThreadingHTTPServer` | Handler reads `self.server` | One class per file and a circular import made it worse |
| FastAPI or uvicorn in a thread | Realistic | A heavier stand-in |
| `httpx.MockTransport` | Light | No socket, and [`AGENT.md`](../../../AGENT.md) bans `unittest.mock`-style doubles; no connection-refused test |

The request and answer holders are plain frozen dataclasses with the method as a string ([`stand_in_request.py:8`](../../../backend/services/devops/tests/support/stand_in/stand_in_request.py#L8)), because Pydantic is allowed only in `models`. The method is not type-checked.

**Trade-off:** more files for a real socket.

**Revisit when:** another service needs the same stand-in, which would then go to `backend/shared/testing`.

## <a id="d8"></a>D8: Capturing logs in tests

**Chosen:** `LogCapture` is a `logging.Handler` attached to the root logger inside a `with` block · **Where:** [`log_capture.py:8`](../../../backend/services/devops/tests/support/logs/log_capture.py#L8) · **Source:** K23

| Option | For | Against |
| --- | --- | --- |
| ✅ Handler class | Existing calls (`with LogCapture() as logs`, `logs.contains`) stay unchanged | Sets the root level to DEBUG while open |
| pytest `caplog` | Built in | The tests already used another call shape |
| A separate context-manager class | Separation | A second class for the same job |

**Trade-off:** a temporary change of the root level. **Revisit when:** the tests are rewritten around `caplog`.

## <a id="d9"></a>D9: How the README describes access to the API

**Chosen:** the caller restriction depends on the deployment, and the `app.yaml` sections are described rather than only renamed · **Where:** [`README.md:17`](../../../backend/services/devops/README.md#L17) · **Source:** the fix of the round-1 review

| Option | For | Against |
| --- | --- | --- |
| ✅ Deployment-dependent | Accurate: [`intake_router.py`](../../../backend/services/devops/src/erp_devops/api/http/intake_router.py) checks no caller | The guarantee is left to the operator |
| "Closed to the outside" as a service fact | Reassuring | False for the code |
| Name a network or edition as the guarantee | Concrete | Not stated by the specifications |

**Trade-off:** honesty over reassurance.

**Revisit when:** the caller authentication of the first follow-up is built.

## 📝 Assumptions behind the choices

- The service is built in `backend/services/devops` and the split into the private repository is T1.06's concern: supports [D5](#d5).
- A file store for records until the service has a database: supports [D1](#d1).
- The retry waits and the 5-second budget on the failure path: supports [D4](#d4).
- The terms of "may be a vulnerability" (flag or catalogue match, English and French): supports [D3](#d3).
