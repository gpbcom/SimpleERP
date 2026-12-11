# T1.48: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The OpenAPI document keeps every path, method, role, status, body and `operationId`, and only tags and descriptions change (acceptance criterion 4 of [TICKET.md](TICKET.md)).
- No module-level function, constant or class outside a router module's `router` and its endpoints, and no nested helper ([AGENT.md](../../../AGENT.md), "File shape").
- Every endpoint is a module-level decorated `async def` with `Depends` providers, and a router class is only allowed in `api/v1/routers/` ([D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md)).
- One kebab-case tag per endpoint, listed in `AppFactory.TAGS`, and `api/v1/` mirrors `service/` ([D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md)).
- AGENT.md, CLAUDE.md and the rules index must fit the always-loaded budget `ALWAYS_LOADED_BUDGET` of [`tests/harness/rules/helpers.py:21`](../../../tests/harness/rules/helpers.py#L21).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | What to do with the five class routers | Convert all five, leave `api/v1/routers/` empty | Keep some in `api/v1/routers/` | More rewriting in one ticket |
| [D2](#d2) | Where the private helpers of the old classes go | Inline them in each endpoint | A shared module-level helper, or a helper class | Some repeated lines |
| [D3](#d3) | How the roles are written and tested | `RoleGuard` per decorator, proven by behaviour tests | Read the guards off the router's routes | The maintainer test checks "not refused", not an exact status |
| [D4](#d4) | How `AppFactory` includes the routers | One tuple of 13 routers and a loop | Includes scattered through `build()` | Status and vote services are built before the loop |
| [D5](#d5) | How the scanners are built | Separate `ast` scanners, no shared base class | A common base class | Small duplicated package iteration |
| [D6](#d6) | Which `TAGS` each endpoint is checked against | The `TAGS` of the `app.py` in the same `api/` folder | One merged `TAGS` per service | A service with several packages is checked per package |
| [D7](#d7) | How the mirror rule treats deep router paths | Deep paths accepted only in a domain area | Accept them everywhere | A router directly under `api/v1/` is reported |
| [D8](#d8) | The OpenAPI snapshot | Regenerate it, then compare with tags and descriptions stripped | Edit it by hand | None noted |
| [D9](#d9) | How to fit AGENT.md in the always-loaded budget | Cut four redundant passages | Trim CLAUDE.md or the rules index | Prose dropped, one owner sentence among it |

## <a id="d1"></a>D1: What to do with the five class routers

**Chosen:** convert budget, copy, cost, quality and vulnerability case, and delete `api/v1/resource.py` (a deleted file) · **Where:** [`backend/devops/src/erp_devops/api/v1/spend/budget.py:20`](../../../backend/devops/src/erp_devops/api/v1/spend/budget.py#L20) · **Source:** PLAN.md, TICKET.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Convert all five | D585 prefers it, and the ticket names it the conservative option. Criterion 2 can then require `resource.py` gone | Five modules rewritten, and their tests moved |
| Keep some in `api/v1/routers/` | Less rewriting | No router was found that cannot be converted, so nothing justifies the exception |

**Trade-off:** a larger ticket for an empty `api/v1/routers/` and a smaller rule surface.

**Revisit when:** a router appears that cannot be written as module-level endpoints.

## <a id="d2"></a>D2: Where the private helpers of the old classes go

**Chosen:** inline them in each endpoint that used them · **Where:** [`spend/budget.py:28`](../../../backend/devops/src/erp_devops/api/v1/spend/budget.py#L28), [`agent/quality.py:20`](../../../backend/devops/src/erp_devops/api/v1/agent/quality.py#L20), [`github/vulnerability_case.py:37`](../../../backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py#L37) · **Source:** K14, K15, K16, K18

| Option | For | Against |
| --- | --- | --- |
| ✅ Inline | Complies with "Nothing else sits at module level" and bans nested functions. The `operationId` values stay | The `changed_by` check is repeated in four endpoints, the status body in three, the copy summary in two |
| Module-level helper function | No repetition | Refused by AGENT.md "File shape" |
| A helper class in `api/` | One definition | Workers rejected it for K14. `api/` holds routers, not helper classes. The reason beyond that is not recorded |

**Trade-off:** repeated lines in exchange for compliance and unchanged operation IDs.

**Revisit when:** a service-layer or `erp_models` home exists for the shared body building, which would remove the repetition.

## <a id="d3"></a>D3: How the roles are written and tested

**Chosen:** each decorator carries its own `RoleGuard((...))`, and tests prove the roles by behaviour · **Where:** [`github/vulnerability_case.py:31-34`](../../../backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py#L31-L34), [`github/vulnerability_case/test_rights.py:26`](../../../backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py#L26) · **Source:** K05, K14, K16

| Option | For | Against |
| --- | --- | --- |
| ✅ Guard per route, behaviour tests | The old `HANDLERS`, `READERS` and `SETTERS` constants cannot stay as class attributes. Tests do not depend on how a router stores its dependencies. The reviewer checked each tuple against the deleted constants | The maintainer test asserts the absence of 401 or 403, not an exact success status |
| Read the dependencies off the router's routes | Asserts the exact guard | Ties the test to FastAPI's internal route layout. The workers named it as the alternative without giving a further reason |

**Trade-off:** a slightly weaker positive check for a test that survives a change of router internals.

**Revisit when:** a role bug slips past the "not refused" check.

## <a id="d4"></a>D4: How `AppFactory` includes the routers

**Chosen:** a tuple of 13 routers in the old order and one loop, after every service is on `app.state` · **Where:** [`backend/devops/src/erp_devops/api/app.py:226-242`](../../../backend/devops/src/erp_devops/api/app.py#L226-L242) · **Source:** K19

| Option | For | Against |
| --- | --- | --- |
| ✅ One tuple and loop | The order, which matters for `/{advisory}` and its sub-paths, is visible in one place | The status and vote services are still built before the loop, and the lifespan must still be set after it |
| Includes scattered through `build()` | Smaller diff | The order is spread over the method |

**Trade-off:** a reshaped `build()` for one visible route order.

**Revisit when:** a router needs a different position, or a service is built after the loop.

## <a id="d5"></a>D5: How the new scanners are built

**Chosen:** `RouterClassScanner`, `TagScanner` and `ApiMirrorScanner` are separate `ast`-only classes that sort their offender texts, with no shared base · **Where:** [`tests/conventions/routers/router_class_scanner.py:10`](../../../tests/conventions/routers/router_class_scanner.py#L10), [`tests/conventions/tags/tag_scanner.py:11`](../../../tests/conventions/tags/tag_scanner.py#L11), [`tests/conventions/api_mirror/api_mirror_scanner.py:9`](../../../tests/conventions/api_mirror/api_mirror_scanner.py#L9) · **Source:** K01, K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate classes | They share no public method name, so the base-class rule of AGENT.md does not apply. They follow the existing `EndpointScanner` | The package iteration is written more than once |
| Common base class | One iteration | No shared public method, so nothing to share by rule |

`RouterClassScanner` also shares one private walk, [`_subclasses`](../../../tests/conventions/routers/router_class_scanner.py#L74), between its unused-base and misplaced-class checks, instead of two walkers (K01).

**Trade-off:** a little duplicated code for independent scanners.

**Revisit when:** two scanners start to share a public method name.

## <a id="d6"></a>D6: Which `TAGS` each endpoint is checked against

**Chosen:** the `TAGS` of the `app.py` in the same `api/` folder · **Where:** [`tests/conventions/tags/tag_scanner.py:147`](../../../tests/conventions/tags/tag_scanner.py#L147) · **Source:** K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Per `api/` folder | Simple, and matches one package per service | A service with several packages would be checked per package |
| One merged `TAGS` per service | Handles several packages | More code, and no current service needs it |

Each kebab-case offender is reported once by path, line and tag. A tag on a router and in `TAGS` stay two offenders at different lines.

**Trade-off:** simplicity now for a limit that matters only with several packages.

**Revisit when:** a service has a second `api/` package.

## <a id="d7"></a>D7: How the mirror rule treats deep router paths

**Chosen:** `_well_named` treats every part but the last as a folder and applies the stem rule to the last folder only, with deep paths accepted only in a domain area · **Where:** [`tests/conventions/file_names/layer_name_scanner.py:108`](../../../tests/conventions/file_names/layer_name_scanner.py#L108) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Generalised `_well_named` | Simple, and matches D586 and D582. A router directly under `api/v1/` is reported | Only the immediate folder's prefix is checked, not its ancestors |
| A regex on the whole path | Compact | Named by the worker. The reason against it is not recorded |
| A recursive per-level prefix check | Checks every ancestor | Not needed by the paths of this ticket. Not recorded as measured |

A separate [`DEEP_AREAS`](../../../tests/conventions/file_names/test_layer_name_scanner.py#L181) fixture was added in the scanner test, which keeps the existing `AREAS` cases untouched.

**Trade-off:** ancestors are not checked, to keep the rule simple.

**Revisit when:** a wrong ancestor folder gets through.

## <a id="d8"></a>D8: The OpenAPI snapshot

**Chosen:** regenerate [`openapi-before.json`](../../../backend/devops/tests/api/openapi-before.json) with the command of the brief, then compare it with HEAD with tags and descriptions stripped · **Where:** [`backend/devops/tests/api/openapi-before.json`](../../../backend/devops/tests/api/openapi-before.json) · **Source:** K19

| Option | For | Against |
| --- | --- | --- |
| ✅ Regenerate and compare | A generated file cannot drift from the code, and the comparison shows only tags and descriptions changed (40 paths, same order, per the review) | Needs the worktree's own environment: `uv run pytest` picked the main checkout's old sources, so the tests ran through the worktree's `.venv` |
| Edit by hand | No run needed | It can drift from the code |

**Trade-off:** a slower, environment-specific run for a snapshot that matches the code.

**Revisit when:** the harness runs the tests in the worktree environment by default.

## <a id="d9"></a>D9: How to fit AGENT.md in the always-loaded budget

**Chosen:** cut four passages of [`AGENT.md`](../../../AGENT.md) (the opening sentence, the harness stderr bullet under Logging, the "FastAPI application is not a runnable" paragraph, and the DEBUG default sentence, shortened) · **Where:** [`AGENT.md`](../../../AGENT.md) · **Source:** FIX-AGENT.md task

| Option | For | Against |
| --- | --- | --- |
| ✅ Cut four passages | Every rule stays in the one file the budget test reads | The reviewer found two of the four are not repeated elsewhere: the owner's sentence "Follow these rules even where neighbours do not." and the DEBUG default fact |
| Trim CLAUDE.md or the rules index | Leaves AGENT.md whole | Named as an alternative by the worker. The reason against it is not recorded |

**Trade-off:** shorter prose, and an owner sentence lost until the person decides.

**Revisit when:** the person confirms or reverts the cuts, which is the first follow-up of [EXPLAIN.md](EXPLAIN.md).

## 📝 Assumptions behind the choices

- All five routers are converted and `api/v1/routers/` stays empty (TICKET.md): supports [D1](#d1).
- Private helpers are inlined and `operationId` values stay: supports [D2](#d2), [D8](#d8).
- Roles are proven by behaviour tests: supports [D3](#d3).
- The 13 routers keep the old order: supports [D4](#d4).
- The scanners read nested classes, literal tags only and module-level endpoints only: supports [D5](#d5), [D6](#d6).
- Deep router paths are accepted only in a domain area: supports [D7](#d7).
- The always-loaded budget counts CLAUDE.md, AGENT.md and the rules index: supports [D9](#d9).
