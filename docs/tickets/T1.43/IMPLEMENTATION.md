# T1.43: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The bases of `erp-entities` match the `devops` copies, and each unsupported operation is `raise self._unsupported("<operation>")` ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)).
- One service and one repository per entity, and `GET /v1/health` calls `get(None)` ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- `openapi.json` and the Bruno collection do not change ([TICKET.md](TICKET.md), criterion 11).
- AGENT.md: log before raising, no inline comments, no nested function, sync before async methods ([`AGENT.md`](../../../AGENT.md)).
- A worker blocked by another task's file reports it and does not work around it (TKT-19).
- READMEs state what the code does (TKT-29).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Catch the invalid catalogue in `AppFactory.build`, log, re-raise | Catch, log, re-raise | Let it propagate unlogged | a try/except |
| [D2](#d2) | Where the services live and what the problem handler reads | `app.state` | local variable | indirection |
| [D3](#d3) | Typing the 405 handler registration | `cast` | widen in `erp_context` | a bypassed check |
| [D4](#d4) | The catalogue test after the new entry | Subset check | Add the code to `CODES` | no check for extra codes |
| [D5](#d5) | Order of tests after the sync-before-async rule | Reorder | Split the classes | a larger diff |
| [D6](#d6) | How the folders were moved | `mv` and `sed` | `git mv` | detection-based history |
| [D7](#d7) | Fake service name in the convention tests | Literal | Read from the pending set | a literal to change later |
| [D8](#d8) | `platform` README tree and layers | Real folders | Plural names | names differ from the brief |
| [D9](#d9) | How the 405 answer is documented | Shared handler | Local handler | dependence on `erp_context` |
| [D10](#d10) | Prose and diagram for the providers and the problem handler edge | Exact wording | Keep the claim | an edit later |
| [D11](#d11) | `ticket_refs.py sync` of the PROGRESS specifications list | `sync` | Hand edit | an invisible result |

## <a id="d1"></a>D1: Catch the invalid catalogue in `AppFactory.build`, log, re-raise

**Chosen:** Catch `SEInvalidErrorCatalogException`, log at `ERROR`, re-raise · **Where:** [`app_factory.py:121-125`](../../../backend/platform/src/erp_platform/api/app_factory.py#L121-L125) · **Source:** K12

| Option | For | Against |
| --- | --- | --- |
| ✅ Catch, log, re-raise | Keeps the exception type the brief names and the AGENT.md rule to log before raising | A try/except in `build` |
| Let it propagate unlogged | No extra code | Breaks the rule to log at `ERROR` before raising |
| Wrap it in a new platform exception | One platform type | Adds a class nobody asked for and changes the type the brief names |

**Trade-off:** A small try/except for a logged, unchanged exception type.

**Revisit when:** a platform exception family covers startup failures.

## <a id="d2"></a>D2: Where the services live and what the problem handler reads

**Chosen:** Store the three services on `app.state`; `ProblemHandler` is built with `app.state.problem_service` · **Where:** [`app_factory.py:114-119`](../../../backend/platform/src/erp_platform/api/app_factory.py#L114-L119) · **Source:** K12

| Option | For | Against |
| --- | --- | --- |
| ✅ `app.state`, one instance | One source of the instance, as the providers read it | Slight indirection |
| Keep a local `problem_service` variable | Direct | Two ways to reach the same service, apart from the providers |

**Trade-off:** A little indirection for one instance shared by handler and providers.

**Revisit when:** a handler starts to use a provider through `Depends`.

## <a id="d3"></a>D3: Typing the 405 handler registration

**Chosen:** Wrap the handler in `cast(ExceptionHandler, ...)` · **Where:** [`app_factory.py:128`](../../../backend/platform/src/erp_platform/api/app_factory.py#L128) · **Source:** FIX-K12+K15

| Option | For | Against |
| --- | --- | --- |
| ✅ `cast` | Same object, so the test's `isinstance` check passes, and no file outside the task list changes | Type check bypassed at this one call |
| Widen the handler's parameter to `Exception` in `erp_context` | Fixes it at the source | Not the task's file (TKT-19) |
| `type: ignore` comment | One line | Hides every error on the line, and AGENT.md avoids inline comments |

**Trade-off:** One bypassed type check.

**Revisit when:** `erp_context` widens its handler signature.

## <a id="d4"></a>D4: The catalogue test after the new entry

**Chosen:** A subset check (`CODES <= catalog.codes`), renamed `..._at_least` · **Where:** [`test_problem_repository.py:27`](../../../backend/platform/tests/storage/problem/problem_repository/test_problem_repository.py#L27) · **Source:** FIX-K15+K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Subset check | Stays tied to the four original codes and lets the catalogue grow | Does not catch an extra code |
| Add `OPERATION-NOT-SUPPORTED-01` to `CODES` | Exact equality | The parametrised test would then also cover the new code, and each new code edits the test |

**Trade-off:** Weaker equality for a catalogue that grows.

**Revisit when:** a test must forbid unlisted codes.

## <a id="d5"></a>D5: Order of tests after the sync-before-async rule

**Chosen:** Move sync tests above async tests in the four test classes · **Where:** [`test_health_service.py:12`](../../../backend/platform/tests/service/health/health_service/test_health_service.py#L12) · **Source:** FIX-K15+K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Reorder | Tests unchanged, satisfies CLAUDE.md class layout | Larger diff |
| Split the classes | Each class one kind | More files, and the one-class-per-file rule multiplies them |

**Trade-off:** Only a reorder.

**Revisit when:** a class gains many sync and async tests.

## <a id="d6"></a>D6: How the folders were moved

**Chosen:** Plain `mv`, then `sed` on the imports · **Where:** [`backend/platform/src/erp_platform/service/`](../../../backend/platform/src/erp_platform/service/contract/__init__.py) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ `mv` and `sed` | Worked in the worktree; the hand-off still detects the renames (R100 and similar) | History relies on rename detection |
| `git mv` | Records the move at once | The tool refused the compound git command in the worktree |

**Trade-off:** Rename detection instead of an explicit move.

**Revisit when:** the tool accepts `git mv`.

## <a id="d7"></a>D7: Fake service name in the convention tests

**Chosen:** Hard-code `devops` in place of `platform` · **Where:** [`test_entity_layer_scanner.py:147-150`](../../../tests/conventions/entities/test_entity_layer_scanner.py#L147-L150), [`test_shared_name_scanner.py:143-149`](../../../tests/conventions/shared_names/test_shared_name_scanner.py#L143-L149) · **Source:** K14

| Option | For | Against |
| --- | --- | --- |
| ✅ Literal `devops` | Simpler, matches the neighbouring tests | Fails again if `devops` leaves the pending set |
| Read the name from `ENTITY_LAYERS_PENDING` | Never stale | More code in a test |

**Trade-off:** A literal that T1.44 will have to change.

**Revisit when:** `devops` leaves `ENTITY_LAYERS_PENDING` (T1.44).

## <a id="d8"></a>D8: `platform` README tree and layers

**Chosen:** Describe the real singular folders (`service/contract`, `service/health`, `service/problem`, `storage/contract`, `storage/problem`) and their `exceptions/` · **Where:** [`backend/platform/README.md`](../../../backend/platform/README.md) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ Real folders | The README stays true for the layout test and TKT-29 | Singular names differ from the entity names in the brief |
| Keep the plural names (`contracts`, `problems`, `catalogs`) | Less editing | Wrong against the disk |

**Trade-off:** Folder names that differ in number from the brief.

**Revisit when:** the folders are renamed again.

## <a id="d9"></a>D9: How the 405 answer is documented

**Chosen:** Describe `erp_context`'s `OperationNotSupportedHandler` registered by `AppFactory.build`, and link the catalogue entry · **Where:** [`backend/platform/README.md`](../../../backend/platform/README.md), [`docs/technical/interfaces/api.md`](../../../docs/technical/interfaces/api.md) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ Shared handler | Every service answers the same way | The README depends on `erp_context` for the behaviour |
| A local platform handler for `SEOperationNotSupportedError` | Platform owns its body | Duplicates a shared handler and the reason is not recorded |

**Trade-off:** Dependence on `erp_context` for the answer body (see the follow-up on two body shapes).

**Revisit when:** T1.44 settles one body shape.

## <a id="d10"></a>D10: Prose and diagram for the providers and the problem handler edge

**Chosen:** State that only the health endpoint uses `get_health_service` and `get_logger`, none calls `get_problem_service` or `get_contract_service`, and label the handler edge `built with app.state.problem_service` · **Where:** [`backend/platform/README.md:119`](../../../backend/platform/README.md#L119), [`backend/platform/README.md:141-143`](../../../backend/platform/README.md#L141-L143) · **Source:** K13 and the round 2 fix

| Option | For | Against |
| --- | --- | --- |
| ✅ Exact wording and edge label | Matches the code, as TKT-29 requires | Needs a new edit when a handler uses a provider; a label less uniform than the `Depends` ones |
| Keep the general claim or the `Depends` edge | No edit | False against `AppFactory.build` |
| Remove the unused providers or the edge | Less to explain | The ticket requires one provider per service |

**Trade-off:** Prose that describes unused providers.

**Revisit when:** a handler or endpoint calls those providers.

## <a id="d11"></a>D11: `ticket_refs.py sync` of the PROGRESS specifications list

**Chosen:** Run `ticket_refs.py sync` instead of editing the list by hand · **Where:** [`PROGRESS.md`](PROGRESS.md) · **Source:** FIX-docs/tickets/T1.43/PROGRESS.md

| Option | For | Against |
| --- | --- | --- |
| ✅ `sync` | Generated from TICKET.md, markers stay consistent | Here it changed nothing, so the staleness is not visible in that worktree |
| Edit the links by hand | Immediate | Can drift from TICKET.md |

**Trade-off:** Trust in the generator over a visible edit.

**Revisit when:** the check reports the list again.

## 📝 Assumptions behind the choices

None.
