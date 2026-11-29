# T1.39: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- One abstract generic base per layer, one service and one repository per entity, strict, and a transition list of packages that are not converted yet (D576, [`d576-repository-layout-after-mega-trends.md`](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- The only dependency of `erp-entities` is `erp-models`, and the library is AGPL-3.0-only ([`pyproject.toml`](../../../backend/shared/entities/pyproject.toml), D388).
- No Pydantic model outside the models library, and `tests/conventions/` already held five files, so new rules need sub-folders ([`AGENT.md`](../../../AGENT.md)).
- An unsupported operation logs at ERROR, raises and is answered 405 from the catalogue, never from the error's text (acceptance criterion 3).
- A new service must need no change to `tests/conventions/` (acceptance criterion 4).
- The platform and devops services are converted later (T1.43, T1.40) and must not fail the new rules before.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Which packages the scanners skip | `ENTITY_LAYERS_PENDING` | `layout_pending(service)` | A second list to remove in T1.44 |
| [D2](#d2) | Where the K04 devops skip is tested | Not tested for devops (platform only) | A parametrized devops case | The devops skip is unpinned |
| [D3](#d3) | How an unsupported operation is refused | `_not_supported` helper on each base | Each entity raises by itself | One more private method on each base |
| [D4](#d4) | Shape of `list` and the paging inputs | Service returns `CursorPage`, cursor inside `QueryT` | Cursor and size as separate arguments | Callers pack the cursor into the query |
| [D5](#d5) | The 405 body | Catalogue of `erp_models`, no error text | The refusal catalogue of `erp_context` | A second catalogue source in the handler |
| [D6](#d6) | Where the new error lives | One file under `exceptions/errors/` | A grouped family file | T1.42 will have to move it |
| [D7](#d7) | Accepted bases | `erp_entities` or the service's own package | `erp_entities` only | An open service could define its own base |
| [D8](#d8) | Where the scanners live | New sub-folders of `tests/conventions/` | Extend existing files | Two more folders to mirror |
| [D9](#d9) | Test helper records | Plain `str` | Pydantic models | The tests do not exercise real models |

## <a id="d1"></a>D1: Which packages the scanners skip

**Chosen:** skip when `distribution_name(service)` is in `ENTITY_LAYERS_PENDING` · **Where:** [`tests/conventions/entities/entity_layer_scanner.py:59`](../../../tests/conventions/entities/entity_layer_scanner.py#L59), [`tests/conventions/helpers.py:67`](../../../tests/conventions/helpers.py#L67) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `ENTITY_LAYERS_PENDING` (`LAYOUT_PENDING` plus `devops`) | Matches [`shared_name_scanner.py:129`](../../../tests/conventions/shared_names/shared_name_scanner.py#L129), so both rules skip the same packages. Keeps devops out until T1.40, as D576 Consequences require | A second pending list |
| `layout_pending(service)` | Already exists, one list only | Does not skip devops, whose `enums.py` is done (T1.38) but whose services are not converted, so the ROOT test would fail |

**Trade-off:** one more constant, with a comment that names the tickets that remove it.

**Revisit when:** T1.40 removes `devops` from the list, and T1.44 removes the list.

## <a id="d2"></a>D2: Where the devops skip is tested

**Chosen:** the existing skip test, which uses platform only · **Where:** [`tests/conventions/entities/test_entity_layer_scanner.py:146`](../../../tests/conventions/entities/test_entity_layer_scanner.py#L146) · **Source:** K04 reported a devops case, corrected by the review

K04 reported "a parametrized test that a broken devops service is skipped". The review found that no such test exists: line 146 builds a platform tree only.

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep the platform-only skip test | The ROOT test passes with devops skipped ([`pytest.txt`](tests-evidences/pytest.txt)) | `ENTITY_LAYERS_PENDING` is not pinned for devops: a regression back to `LAYOUT_PENDING` would show only through the ROOT test |
| Add a devops case to both scanners' skip tests | Pins D1 in a synthetic tree | Not done in this ticket |

**Trade-off:** the devops skip is covered only by the whole-repository tests.

**Revisit when:** the follow-up that adds a devops case to both scanners is done, or T1.40 removes devops from the list.

## <a id="d3"></a>D3: How an unsupported operation is refused

**Chosen:** a private `_not_supported(operation) -> NoReturn` on each base · **Where:** [`base_service.py:42`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L42), [`base_repository.py:40`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L40) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ A helper that logs at ERROR, then raises | Every entity refuses the same way. AGENT.md asks to log at ERROR just before raising, outside models | The helper is copied in the two bases, which share no parent |
| Each entity raises `SEOperationNotSupportedError` itself | No helper | Each entity would repeat the log and the message, and could forget the log |

**Trade-off:** the same ten lines in two classes, since `service` and `storage` may not share a base.

**Revisit when:** a third base needs it.

## <a id="d4"></a>D4: Shape of `list` and its paging inputs

**Chosen:** `BaseService.list(query) -> CursorPage[ResourceT]`, the cursor and size inside `QueryT`; `BaseRepository.list(query) -> List[RecordT]` · **Where:** [`base_service.py:116`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L116), [`base_repository.py:114`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L114) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One `query` argument | The five-parameter generic stays fixed, and a `NoPayload` query works for an entity with no filter. D576 names `CursorPage` but no signature | The entity's query model must carry the cursor |
| A separate cursor and size | Explicit in the signature | Would change the abstract signature per entity |

**Trade-off:** D576 fixes the meaning of the parameters, not the signature, so this is a reading of it recorded as an assumption in PLAN.md.

**Revisit when:** the first paged entity shows that its query model cannot carry the cursor cleanly.

## <a id="d5"></a>D5: The 405 body

**Chosen:** built from `ErrorCatalog.resolve` of `erp_models`, never from the error's message · **Where:** [`operation_not_supported_handler.py:64-78`](../../../backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py#L64-L78) · **Source:** PLAN.md, K09

| Option | For | Against |
| --- | --- | --- |
| ✅ The D122 error catalogue | The code `OPERATION-NOT-SUPPORTED-01` is an error code, not a refusal. The message cannot leak company data | The handler takes a catalogue the refusal handlers do not |
| The refusal catalogue of `erp_context` | One catalogue in the package | It keeps access refusals only, per PLAN.md |
| Quote the error's message | More detail for the caller | The tests check that a secret in the message stays out |

**Trade-off:** an unknown code propagates after an ERROR log, so a missing catalogue entry is a failure, not a default answer.

**Revisit when:** a front end needs per-operation detail in the 405 body.

## <a id="d6"></a>D6: Where the new error lives

**Chosen:** one class in one file, [`se_operation_not_supported_error.py`](../../../backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py) · **Source:** PLAN.md, review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ One file under `exceptions/errors/` | The path TICKET.md names. `erp-models` is in `LAYOUT_PENDING`, so no test fails | D576 rules out one exception per file |
| `operation_errors.py` opened by a family base | The D576 shape | Would anticipate T1.41 and T1.42, outside this ticket |

**Trade-off:** a move by T1.42.

**Revisit when:** T1.41 or T1.42 groups the exceptions of `erp-models`.

## <a id="d7"></a>D7: Which bases an entity class may import

**Chosen:** `erp_entities` or a module of the service's own package · **Where:** [`entity_layer_scanner.py:128`](../../../tests/conventions/entities/entity_layer_scanner.py#L128) · **Source:** PLAN.md, review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ Both allowed | The closed devops service may not link AGPL code (D388, D576), so it needs its own copies | An open service could define its own base and pass |
| `erp_entities` only | Strict for open services | Devops, once converted, would fail |

**Trade-off:** a hole the rule does not close yet.

**Revisit when:** T1.40 removes devops from the pending list. Then accept the own-package base for the closed service only.

## <a id="d8"></a>D8: Where the scanners live

**Chosen:** `tests/conventions/entities/` and `tests/conventions/shared_names/` · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ New sub-folders | `tests/conventions/` is at five of five files, and AGENT.md allows no sixth | Two more folders |
| Add to existing files | No new folder | Breaks the five-file rule |

**Trade-off:** the scanners are found by folder, and neither lists a service by name.

**Revisit when:** the folder is reorganised by a later ticket.

## <a id="d9"></a>D9: Records of the test helpers

**Chosen:** plain `str` records in `NoteService`, `NoteRepository` and `SettingsService` · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ `str` | AGENT.md forbids a Pydantic model outside the models library | The helpers show no real entity |
| Pydantic models in `tests/` | More realistic | The `Pydantic model outside src/models/` rule fails |

**Trade-off:** realism for compliance.

**Revisit when:** the first real entity, with its own models, can serve as the example.

## 📝 Assumptions behind the choices

- K07: the scanners skip a package when `distribution_name(folder)` is in `ENTITY_LAYERS_PENDING`: supports [D1](#d1).
- K04: `test_entity_layers.py` needs no change, and the earlier devops failure came from a scanner that skipped `LAYOUT_PENDING` only: supports [D1](#d1) and [D2](#d2).
- A base counts as found when it comes from `erp_entities` or the service's own package: supports [D7](#d7).
- `BaseService.list` takes only the query, and the error code `OPERATION-NOT-SUPPORTED-01` is the plan's own: supports [D4](#d4) and [D5](#d5).
