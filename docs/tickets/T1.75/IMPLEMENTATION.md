# T1.75: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Each moved file sits at the path D600 gives, its old path is gone, and class names do not change ([D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md), [TICKET.md](TICKET.md) criteria 1 and 3).
- The OpenAPI documents, A2A card and MCP tools stay the same (criterion 4).
- A conventions test fails on a stray entry of an `api/` layer, and the endpoints' answer scanner reads the new folders ([D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), criteria 5 and 6).
- No folder holds more than five Python files, and each entity folder holds one entity ([D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md), [`AGENT.md`](../../../AGENT.md)).
- Every test has a Google docstring, and the docstring backlog only loses lines ([`AGENT.md`](../../../AGENT.md), Tests).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | What stays at an old path | No module or re-export left | Keep forwarding modules | Every importer changes in one ticket |
| [D2](#d2) | Where the layer test lives | New folder `tests/conventions/api_layer/` | Add to an existing conventions folder | One more folder in `tests/conventions/` |
| [D3](#d3) | How the answer scanner exempts folders | Folder names `ai` and `exception_handlers`, at any depth | Only the first folder below `api/` | A future `api/v1/ai/` would escape |
| [D4](#d4) | Where the devops error handler is tested | Beside the middleware tests | A new `tests/api/error_handlers/` folder | The test folder does not mirror the source |
| [D5](#d5) | New folders and entity naming | Listed in `NO_ENTITY_FOLDERS` | Name them after an entity | Folders named after a kind, an exception to D580 |
| [D6](#d6) | Proof that the contract is unchanged | Existing tests move with their classes | New snapshots | No new snapshot of the AI surfaces |
| [D7](#d7) | The observability line | K15 also owns the page | Leave the old path | One plan change |

## <a id="d1"></a>D1: What stays at an old path

**Chosen:** nothing · **Where:** [`backend/devops/src/erp_devops/api/app.py`](../../../backend/devops/src/erp_devops/api/app.py) · **Source:** plan interface (K01 to K09)

| Option | For | Against |
| --- | --- | --- |
| ✅ Delete each old module, change importers | Criterion 1 asks that the old path does not exist; the layer test would report a leftover | Every importer changes in this ticket |
| Forwarding modules at the old paths | Smaller diff of importers | Breaks criterion 1 and the layer rule |

**Trade-off:** a larger import diff, limited to import lines in `app.py`, `lifespan.py`, `v1/` and platform's `app.py`.

**Revisit when:** never for this layout; D600 states it.

## <a id="d2"></a>D2: Where the layer test lives

**Chosen:** [`tests/conventions/api_layer/`](../../../tests/conventions/api_layer/) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ A new sub-folder | `tests/conventions/` already holds 5 of 5 Python files | One more folder |
| Add the files to `tests/conventions/` | Fewer folders | Passes the five-file limit |

**Trade-off:** one folder for the scanner, its test and its repository test.

**Revisit when:** the folder is merged into a wider layout scanner.

## <a id="d3"></a>D3: How the answer scanner exempts folders

**Chosen:** `EXEMPT_FOLDERS` of `ai` and `exception_handlers`, tested against every path part ([`tests/conventions/responses/response_scanner.py:35`](../../../tests/conventions/responses/response_scanner.py#L35), [`:73`](../../../tests/conventions/responses/response_scanner.py#L73)) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Match a name at any depth | Simple, and it covers `ai/` and `exception_handlers/` where they stand today | A future `api/v1/ai/` would escape the rule that endpoints return models |
| Only the first folder below `api/` | Exact | Not chosen in the diff; the reason is not recorded (open point) |

**Trade-off:** accepted for now; the reviewer lists the stricter form as a follow-up.

**Revisit when:** a domain folder named `ai` or `exception_handlers` appears under `api/v1/`.

## <a id="d4"></a>D4: Where the devops error handler is tested

**Chosen:** with the middleware tests, in `backend/devops/tests/api/middlewares/context/` · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Beside the middleware tests | The handler had no test of its own; the failure test exercises both | The tests do not mirror `error_handlers/` |
| A new `tests/api/error_handlers/` folder | Mirrors the source | A folder for a test that is really about the middleware |

**Trade-off:** a small gap in the mirror rule, accepted by the reviewer.

**Revisit when:** the handler gets tests of its own.

## <a id="d5"></a>D5: New folders and entity naming

**Chosen:** list them in [`tests/conventions/helpers.py:67`](../../../tests/conventions/helpers.py#L67) · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Folders about no entity | D600 names them after a kind of class | An exception to D580, listed by hand |
| Entity folders | Follows D580 literally | Contradicts the D600 tables |

**Trade-off:** more lines in `NO_ENTITY_FOLDERS`.

**Revisit when:** D580 and D600 are merged into one rule.

## <a id="d6"></a>D6: Proof that the contract is unchanged

**Chosen:** the existing OpenAPI, A2A card and MCP tools tests move with their classes · **Source:** PLAN.md assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Existing tests, assertions untouched | They already compare against `openapi-before.json` and check the card and tools | No new check for the move itself |
| New snapshots | Explicit for this ticket | Duplicates existing checks |

**Trade-off:** criterion 4 rests on tests that keep their assertions word for word.

**Revisit when:** a move changes a document these tests do not cover.

## <a id="d7"></a>D7: The observability line

**Chosen:** K15 also owns [`docs/technical/operations/observability.md`](../../../docs/technical/operations/observability.md), line 24 · **Source:** review and the person's plan change

| Option | For | Against |
| --- | --- | --- |
| ✅ Add the page to K15 | The review found the old path named as present (criterion 7), and the change is one line | A change to an approved plan |
| Leave it | No plan change | Fails criterion 7 |

**Trade-off:** the person approved the change, recorded in [PROGRESS.md](PROGRESS.md).

**Revisit when:** not applicable.

## 📝 Assumptions behind the choices

- T1.75 runs after T1.53 and T1.76: supports [D1](#d1).
- No Compose change is needed, and the criteria cite D600 and D587 only: supports [D6](#d6).
- The new folders are about no entity, and the devops error handler keeps its test beside the middleware tests: supports [D4](#d4) and [D5](#d5).
- K15 also owns the observability page: supports [D7](#d7).
