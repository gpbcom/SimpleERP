# T1.39: The entities library and its rules

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Adds the shared library `erp-entities`, with the abstract, generic, async `BaseService` and `BaseRepository` that every entity's service and repository build on (D576).
- Adds `NoPayload` and `SEOperationNotSupportedError` to `erp_models`, so an entity can say that it takes no payload and refuses an operation the same way everywhere.
- Adds a handler in `erp_context` that answers a refused operation with a 405 problem+json built from the error catalogue only.
- Adds two conventions rules: the shape of a service's `service/` and `storage/` layers, and the shared-name rule scoped to one layer. A new service needs no change to them.

## ⚙️ How it works

1. **An entity subclasses a base:** `BaseService` takes five type parameters in PEP 695 syntax, with `KeyT` bound to `Hashable`, in [`backend/shared/entities/src/erp_entities/service/base_service.py:14`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L14). `BaseRepository` has the same shape in [`backend/shared/entities/src/erp_entities/storage/base_repository.py:13`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L13).
2. **Five abstract operations:** the service declares `create`, `get`, `update`, `delete` and `list`, starting at [`base_service.py:62`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L62). `list` returns a `CursorPage` ([`base_service.py:116`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L116)). The repository has `create`, `read`, `update`, `delete` and `list` from [`base_repository.py:60`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L60), and its `list` returns a `List` ([`base_repository.py:114`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L114)).
3. **An entity refuses an operation:** it calls `_not_supported`, which logs at ERROR and raises `SEOperationNotSupportedError`, in [`base_service.py:42`](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L42) and [`base_repository.py:40`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L40). The error and its code `OPERATION-NOT-SUPPORTED-01` are in [`se_operation_not_supported_error.py:18`](../../../backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py#L18). The catalogue entry is in [`error_codes.yaml:24-28`](../../../backend/models/conf/catalogs/error_codes.yaml#L24-L28).
4. **An entity takes no payload or query:** it uses `NoPayload`, an empty frozen model, in [`no_payload.py:7`](../../../backend/models/src/erp_models/base/no_payload.py#L7).
5. **The application answers 405:** once an application registers `OperationNotSupportedHandler`, it resolves the code in the catalogue ([`operation_not_supported_handler.py:64`](../../../backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py#L64)), logs at ERROR and re-raises if the code is unknown, and builds the `Problem` with status 405 from the catalogue entry only ([`operation_not_supported_handler.py:70-78`](../../../backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py#L70-L78)). The error's message is never read. No application registers it yet: T1.40 and T1.43 will.
6. **The layer rules read the folders:** `EntityLayerScanner` walks every service found by `service_folders`, skipping those whose distribution is in `ENTITY_LAYERS_PENDING` ([`entity_layer_scanner.py:59`](../../../tests/conventions/entities/entity_layer_scanner.py#L59)). That list is `LAYOUT_PENDING` plus `devops` ([`helpers.py:67`](../../../tests/conventions/helpers.py#L67)).
7. **Stray files:** `_is_stray` accepts only `<entity>/<entity>_service.py` (or `_repository.py`), the extra folders and each entity's `exceptions/` ([`entity_layer_scanner.py:96-106`](../../../tests/conventions/entities/entity_layer_scanner.py#L96-L106)). `stray_layer_files` reports the rest ([`entity_layer_scanner.py:166`](../../../tests/conventions/entities/entity_layer_scanner.py#L166)).
8. **Entity classes and bases:** `stray_entity_classes` wants exactly one class, named after the folder ([`entity_layer_scanner.py:175`](../../../tests/conventions/entities/entity_layer_scanner.py#L175)). `classes_off_their_base` wants the base imported from `erp_entities` or the service's own package ([`entity_layer_scanner.py:191`](../../../tests/conventions/entities/entity_layer_scanner.py#L191), [`:128`](../../../tests/conventions/entities/entity_layer_scanner.py#L128)). `repositories_with_other_public_methods` allows the five methods and private ones ([`entity_layer_scanner.py:205`](../../../tests/conventions/entities/entity_layer_scanner.py#L205)).
9. **Shared names per layer:** `SharedNameScanner` groups classes by the first folder under the package and reports unrelated classes of one group that share a public name, in [`shared_name_scanner.py:125`](../../../tests/conventions/shared_names/shared_name_scanner.py#L125). It skips the same pending list ([`shared_name_scanner.py:129`](../../../tests/conventions/shared_names/shared_name_scanner.py#L129)).
10. **The tests run it on the repository:** [`test_entity_layers.py`](../../../tests/conventions/entities/test_entity_layers.py) and [`test_shared_names.py`](../../../tests/conventions/shared_names/test_shared_names.py) assert `[]` on the real tree.

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`AGENT.md`](../../../AGENT.md) | Modified | [37-38](../../../AGENT.md#L37), [54-56](../../../AGENT.md#L54), [101](../../../AGENT.md#L101), [211-212](../../../AGENT.md#L211) | +8 | −5 |
| [`backend/devops/Dockerfile`](../../../backend/devops/Dockerfile) | Modified | [19](../../../backend/devops/Dockerfile#L19) | +1 | −0 |
| [`backend/models/.graphify/GRAPH_REPORT.md`](../../../backend/models/.graphify/GRAPH_REPORT.md) | Modified | 🔄 generated | +42 | −37 |
| [`backend/models/.graphify/graph.svg`](../../../backend/models/.graphify/graph.svg) | Modified | 🔄 generated | +4119 | −3827 |
| [`backend/models/README.md`](../../../backend/models/README.md) | Modified | [54](../../../backend/models/README.md#L54), [81-85](../../../backend/models/README.md#L81), [96](../../../backend/models/README.md#L96), [102](../../../backend/models/README.md#L102), [104](../../../backend/models/README.md#L104), [110-111](../../../backend/models/README.md#L110), [129](../../../backend/models/README.md#L129), [205](../../../backend/models/README.md#L205), [209](../../../backend/models/README.md#L209) | +14 | −6 |
| [`backend/models/conf/catalogs/error_codes.yaml`](../../../backend/models/conf/catalogs/error_codes.yaml) | Modified | [24-28](../../../backend/models/conf/catalogs/error_codes.yaml#L24) | +5 | −0 |
| [`backend/models/src/erp_models/base/no_payload.py`](../../../backend/models/src/erp_models/base/no_payload.py) | Added | [1-12](../../../backend/models/src/erp_models/base/no_payload.py#L1) | +12 | −0 |
| [`backend/models/src/erp_models/exceptions/__init__.py`](../../../backend/models/src/erp_models/exceptions/__init__.py) | Modified | [3](../../../backend/models/src/erp_models/exceptions/__init__.py#L3), [8](../../../backend/models/src/erp_models/exceptions/__init__.py#L8) | +2 | −1 |
| [`backend/models/src/erp_models/exceptions/errors/__init__.py`](../../../backend/models/src/erp_models/exceptions/errors/__init__.py) | Added | [1-5](../../../backend/models/src/erp_models/exceptions/errors/__init__.py#L1) | +5 | −0 |
| [`backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py`](../../../backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py) | Added | [1-18](../../../backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py#L1) | +18 | −0 |
| [`backend/models/tests/base/test_no_payload.py`](../../../backend/models/tests/base/test_no_payload.py) | Added | [1-35](../../../backend/models/tests/base/test_no_payload.py#L1) | +35 | −0 |
| [`backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py`](../../../backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py) | Added | [1-38](../../../backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py#L1) | +38 | −0 |
| [`backend/shared/context/.graphify/GRAPH_REPORT.md`](../../../backend/shared/context/.graphify/GRAPH_REPORT.md) | Modified | 🔄 generated | +52 | −52 |
| [`backend/shared/context/.graphify/graph.svg`](../../../backend/shared/context/.graphify/graph.svg) | Modified | 🔄 generated | +6414 | −6040 |
| [`backend/shared/context/README.md`](../../../backend/shared/context/README.md) | Modified | [65-67](../../../backend/shared/context/README.md#L65), [112-115](../../../backend/shared/context/README.md#L112), [143](../../../backend/shared/context/README.md#L143), [162-163](../../../backend/shared/context/README.md#L162) | +10 | −1 |
| [`backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py`](../../../backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py) | Added | [1-82](../../../backend/shared/context/src/erp_context/api/problems/operation_not_supported_handler.py#L1) | +82 | −0 |
| [`backend/shared/context/tests/api/problems/test_operation_not_supported_handler.py`](../../../backend/shared/context/tests/api/problems/test_operation_not_supported_handler.py) | Added | [1-124](../../../backend/shared/context/tests/api/problems/test_operation_not_supported_handler.py#L1) | +124 | −0 |
| [`backend/shared/entities/.graphify/GRAPH_REPORT.md`](../../../backend/shared/entities/.graphify/GRAPH_REPORT.md) | Added | 🔄 generated | +45 | −0 |
| [`backend/shared/entities/.graphify/graph.svg`](../../../backend/shared/entities/.graphify/graph.svg) | Added | 🔄 generated | +1335 | −0 |
| [`backend/shared/entities/README.md`](../../../backend/shared/entities/README.md) | Added | [1-183](../../../backend/shared/entities/README.md#L1) | +183 | −0 |
| [`backend/shared/entities/pyproject.toml`](../../../backend/shared/entities/pyproject.toml) | Added | [1-23](../../../backend/shared/entities/pyproject.toml#L1) | +23 | −0 |
| [`backend/shared/entities/src/erp_entities/__init__.py`](../../../backend/shared/entities/src/erp_entities/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/shared/entities/src/erp_entities/service/__init__.py`](../../../backend/shared/entities/src/erp_entities/service/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/shared/entities/src/erp_entities/service/base_service.py`](../../../backend/shared/entities/src/erp_entities/service/base_service.py) | Added | [1-127](../../../backend/shared/entities/src/erp_entities/service/base_service.py#L1) | +127 | −0 |
| [`backend/shared/entities/src/erp_entities/storage/__init__.py`](../../../backend/shared/entities/src/erp_entities/storage/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/shared/entities/src/erp_entities/storage/base_repository.py`](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py) | Added | [1-125](../../../backend/shared/entities/src/erp_entities/storage/base_repository.py#L1) | +125 | −0 |
| [`backend/shared/entities/tests/service/note_service.py`](../../../backend/shared/entities/tests/service/note_service.py) | Added | [1-33](../../../backend/shared/entities/tests/service/note_service.py#L1) | +33 | −0 |
| [`backend/shared/entities/tests/service/settings_service.py`](../../../backend/shared/entities/tests/service/settings_service.py) | Added | [1-32](../../../backend/shared/entities/tests/service/settings_service.py#L1) | +32 | −0 |
| [`backend/shared/entities/tests/service/test_base_service.py`](../../../backend/shared/entities/tests/service/test_base_service.py) | Added | [1-86](../../../backend/shared/entities/tests/service/test_base_service.py#L1) | +86 | −0 |
| [`backend/shared/entities/tests/storage/note_repository.py`](../../../backend/shared/entities/tests/storage/note_repository.py) | Added | [1-32](../../../backend/shared/entities/tests/storage/note_repository.py#L1) | +32 | −0 |
| [`backend/shared/entities/tests/storage/test_base_repository.py`](../../../backend/shared/entities/tests/storage/test_base_repository.py) | Added | [1-69](../../../backend/shared/entities/tests/storage/test_base_repository.py#L1) | +69 | −0 |
| [`backend/shared/entities/tests/test_package.py`](../../../backend/shared/entities/tests/test_package.py) | Added | [1-24](../../../backend/shared/entities/tests/test_package.py#L1) | +24 | −0 |
| [`docs/technical/README.md`](../../../docs/technical/README.md) | Modified | [27](../../../docs/technical/README.md#L27) | +1 | −0 |
| [`docs/technical/architecture/README.md`](../../../docs/technical/architecture/README.md) | Modified | [12](../../../docs/technical/architecture/README.md#L12) | +1 | −0 |
| [`docs/technical/architecture/service-and-repository-layers.md`](../../../docs/technical/architecture/service-and-repository-layers.md) | Added | [1-54](../../../docs/technical/architecture/service-and-repository-layers.md#L1) | +54 | −0 |
| [`tests/conventions/entities/entity_layer_scanner.py`](../../../tests/conventions/entities/entity_layer_scanner.py) | Added | [1-222](../../../tests/conventions/entities/entity_layer_scanner.py#L1) | +222 | −0 |
| [`tests/conventions/entities/test_entity_layer_scanner.py`](../../../tests/conventions/entities/test_entity_layer_scanner.py) | Added | [1-164](../../../tests/conventions/entities/test_entity_layer_scanner.py#L1) | +164 | −0 |
| [`tests/conventions/entities/test_entity_layers.py`](../../../tests/conventions/entities/test_entity_layers.py) | Added | [1-21](../../../tests/conventions/entities/test_entity_layers.py#L1) | +21 | −0 |
| [`tests/conventions/helpers.py`](../../../tests/conventions/helpers.py) | Modified | [64-67](../../../tests/conventions/helpers.py#L64) | +4 | −0 |
| [`tests/conventions/shared_names/shared_name_scanner.py`](../../../tests/conventions/shared_names/shared_name_scanner.py) | Added | [1-135](../../../tests/conventions/shared_names/shared_name_scanner.py#L1) | +135 | −0 |
| [`tests/conventions/shared_names/test_shared_name_scanner.py`](../../../tests/conventions/shared_names/test_shared_name_scanner.py) | Added | [1-159](../../../tests/conventions/shared_names/test_shared_name_scanner.py#L1) | +159 | −0 |
| [`tests/conventions/shared_names/test_shared_names.py`](../../../tests/conventions/shared_names/test_shared_names.py) | Added | [1-11](../../../tests/conventions/shared_names/test_shared_names.py#L1) | +11 | −0 |
| [`uv.lock`](../../../uv.lock) | Modified | 🔄 generated | +12 | −0 |
| **43 files** | | | **+13879** | **−9969** |
<!-- /changes -->

- [`backend/shared/entities/`](../../../backend/shared/entities/): the new library. [`pyproject.toml`](../../../backend/shared/entities/pyproject.toml) is AGPL-3.0-only, with `erp-models` as its only dependency (lines [`5-7`](../../../backend/shared/entities/pyproject.toml#L5-L7)). The two bases are described above. The `tests/` helpers (`NoteService`, `SettingsService`, `NoteRepository`) use plain `str` records, because no Pydantic model may be defined outside the models library. The README and its graph are generated for the folder.
- [`backend/models/src/erp_models/`](../../../backend/models/src/erp_models/): `NoPayload`, `SEOperationNotSupportedError` in a one-exception file under `exceptions/errors/`, and the re-exports in [`exceptions/__init__.py`](../../../backend/models/src/erp_models/exceptions/__init__.py). [`error_codes.yaml`](../../../backend/models/conf/catalogs/error_codes.yaml) gains the code. The README and graph follow.
- [`backend/shared/context/`](../../../backend/shared/context/): `OperationNotSupportedHandler`, with its tests, README and graph.
- [`tests/conventions/entities/`](../../../tests/conventions/entities/) and [`tests/conventions/shared_names/`](../../../tests/conventions/shared_names/): the two scanners and their tests. They are sub-folders because `tests/conventions/` already held five files. [`helpers.py`](../../../tests/conventions/helpers.py) gains `ENTITY_LAYERS_PENDING`.
- [`AGENT.md`](../../../AGENT.md): the layers table lines 37-38, the one-line rule at 54-55, the `erp_entities` row at 101, and the shared-name rule at 211.
- [`docs/technical/architecture/service-and-repository-layers.md`](../../../docs/technical/architecture/service-and-repository-layers.md): the new design page, linked from [`docs/technical/README.md`](../../../docs/technical/README.md) and [`docs/technical/architecture/README.md`](../../../docs/technical/architecture/README.md).
- [`backend/devops/Dockerfile`](../../../backend/devops/Dockerfile) line [`19`](../../../backend/devops/Dockerfile#L19) and [`uv.lock`](../../../uv.lock): the new workspace member. The platform image copies all of `backend/shared/`, and `dependabot.yml` lists no library, so neither changes.

## 🧪 How to test it

```bash
uv run --package erp-entities pytest backend/shared/entities/tests -n 2
uv run --package erp-context pytest backend/shared/context/tests/api/problems -n 2
uv run pytest tests/conventions/entities tests/conventions/shared_names -n 2
uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src
python3 .claude/scripts/docs/readmes.py check
```

## 🔗 Evidence

- [Entities tests](tests-evidences/pytest-backend-shared-entities.txt): 43 passed.
- [Context tests](tests-evidences/pytest-backend-shared-context.txt): 371 passed.
- [Models tests](tests-evidences/pytest-backend-models.txt): 412 passed.
- [Whole repository](tests-evidences/pytest.txt): 4882 passed, 4 skipped.
- [mypy](tests-evidences/mypy.txt), [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt): clean.
- [README check](tests-evidences/readmes.txt): empty.
- [Devops image build](tests-evidences/docker-build-backend-devops.txt) and [scan](tests-evidences/trivy-backend-devops.txt).
- [Ticket references](tests-evidences/ticket-refs.txt) and [onto develop](tests-evidences/onto-develop.txt).

## 📝 Assumptions accepted

- K04: [`test_entity_layers.py`](../../../tests/conventions/entities/test_entity_layers.py) needs no change. It asserts `[]` on ROOT, and the earlier failure came from the scanner's skip list.
- K07: the scanners skip a package when `distribution_name(folder)` is in `ENTITY_LAYERS_PENDING` (`LAYOUT_PENDING` plus `devops`). This keeps platform (T1.43) and devops (T1.40) skipped, as the transition-list assumption of TICKET.md and D576 Consequences require.
- K04: the reported devops failure came from a scanner state that skipped only `LAYOUT_PENDING`. The integrated scanner skips `ENTITY_LAYERS_PENDING`, so no test change was needed for ROOT to pass.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`backend/shared/README.md`](../../../backend/shared/README.md), [`backend/README.md`](../../../backend/README.md) | Add the Entities row (`erp_entities`, T1.39) and the `entities/` tree entry, and update the shared row of [`backend/README.md`](../../../backend/README.md). Nothing they say is false, only incomplete. |
| [`backend/shared/entities/README.md`](../../../backend/shared/entities/README.md) | Step 5 should say "once the application registers it". The bullet "Each service keeps its own copy" should say that only the closed devops service keeps copies, because D576 forbids it to link or copy AGPL code. |
| [`docs/technical/architecture/service-and-repository-layers.md`](../../../docs/technical/architecture/service-and-repository-layers.md) | Name `ENTITY_LAYERS_PENDING` instead of `LAYOUT_PENDING`, and narrow "every rule below": the rule that a business command is listed in Notes has no test. |
| [`tests/conventions/entities/test_entity_layer_scanner.py`](../../../tests/conventions/entities/test_entity_layer_scanner.py), [`tests/conventions/shared_names/test_shared_name_scanner.py`](../../../tests/conventions/shared_names/test_shared_name_scanner.py) | K04 reported a devops skip test, but the skip test at line [`146`](../../../tests/conventions/entities/test_entity_layer_scanner.py#L146) uses platform only. Add a devops case to both, to pin `ENTITY_LAYERS_PENDING`. |
| [`tests/conventions/entities/entity_layer_scanner.py`](../../../tests/conventions/entities/entity_layer_scanner.py), [`tests/conventions/entities/test_entity_layer_scanner.py`](../../../tests/conventions/entities/test_entity_layer_scanner.py) | `_bound_names` accepts an own-package base for every service. When T1.40 removes devops from the pending list, accept it only for the closed service, with a fixture for an open service that defines its own base. |
| [`backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py`](../../../backend/models/src/erp_models/exceptions/errors/se_operation_not_supported_error.py), [`backend/models/src/erp_models/exceptions/errors/__init__.py`](../../../backend/models/src/erp_models/exceptions/errors/__init__.py), [`backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py`](../../../backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py) | The error is alone in a file with no family base, the shape D576 rules out. Group it in an `operation_errors.py` opened by `SEOperationError`, or record the choice for T1.42. |
| [`frontend/packages/i18n/src/errors/errorCatalog.ts`](../../../frontend/packages/i18n/src/errors/errorCatalog.ts), [`frontend/packages/i18n/src/catalogues/en/errors.json`](../../../frontend/packages/i18n/src/catalogues/en/errors.json), [`frontend/packages/i18n/src/catalogues/fr/errors.json`](../../../frontend/packages/i18n/src/catalogues/fr/errors.json) | Add `OPERATION-NOT-SUPPORTED-01` and its texts, or a 405 reaches the back office as raw keys. |
| [`docs/tickets/T1.39/tests-evidences/`](tests-evidences/) | Record `uv lock --check` and the platform image build as evidence for acceptance criterion 5. |
| [`AGENT.md`](../../../AGENT.md) | List the new entity-layer and shared-name tests under "Rules a test enforces". |
