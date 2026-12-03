## Review: T1.39 The entities library and its rules

**Verdict:** approve. No blocking finding, 9 follow-ups.

### What changed
- New AGPL library `erp-entities`, which depends on `erp-models` only. It holds the abstract, generic (PEP 695), async bases `BaseService` (create, get, update, delete, list returning a `CursorPage`) and `BaseRepository` (create, read, update, delete, list returning a `List`). Both have a `_not_supported` helper that logs at ERROR, then raises.
- `erp_models` gains `NoPayload` (an empty frozen model) and `SEOperationNotSupportedError` with the catalogue code `OPERATION-NOT-SUPPORTED-01`. `erp_context` gains `OperationNotSupportedHandler`, which answers 405 problem+json from the catalogue only and never quotes the error message.
- New conventions rules: the entity-layer scanner (stray layer files, stray or missing entity classes, classes off their base, repositories with extra public methods) and the shared-name rule scoped to one layer. Both skip `ENTITY_LAYERS_PENDING` (`LAYOUT_PENDING` plus `devops`).
- AGENT.md states the per-entity layers and the one-layer shared-name rule, and points to a new design page, `docs/technical/architecture/service-and-repository-layers.md`.
- Workspace: `uv.lock` member and the devops Dockerfile `COPY` line. The platform image copies all of `backend/shared/`. `dependabot.yml` does not list the libraries one by one, so it is left unchanged.

### Acceptance criteria
1. pytest and mypy pass, and the only dependency is erp-models: met. Evidence: `tests-evidences/pytest-backend-shared-entities.txt` (43 passed), `mypy.txt`, and `test_package.py::test_the_only_dependency_is_erp_models`.
2. Broken fixtures fail and a conforming service passes: met. Evidence: `test_entity_layer_scanner.py::test_each_broken_fixture_fails_its_rule_with_the_path_of_the_file` (helper in a layer, second class, service or repository off its base, extra public method) and `test_the_conforming_service_passes_all_four_rules_from_its_folders_alone`.
3. An unsupported operation logs ERROR, raises, and is answered 405: met. Evidence: `test_base_service.py::test_an_unsupported_operation_logs_an_error_and_raises`, `test_base_repository.py` (same test), and `test_operation_not_supported_handler.py::test_a_route_that_raises_it_answers_405_problem_json`.
4. A new service needs no change to `tests/conventions/`: met. The scanners find services through `service_folders`, and the conforming `backend/sales` fixture passes.
5. Lock check and both images build: met in substance. `uv.lock` adds erp-entities, and `docker-build-backend-devops.txt` passes. There is no `uv lock --check` or platform-build evidence file (follow-up). CI runs `uv sync --locked`.
6. Docs, READMEs and infrastructure updated, `readmes.py check` empty: met. Evidence: `readmes.txt` is empty, and `readmes.py check` printed nothing on re-run. The backend/shared library table still lacks the entities row (follow-up).

### What to look at first
- `backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py`: the body comes from the catalogue only, `instance` is only the request id, and no company data or error text reaches the caller. The tests check that a secret in the message stays out of the response.
- `backend/shared/entities/src/erp_entities/service/base.py` and `storage/base_repository.py`: the type parameters, `KeyT: Hashable` (`None` for a single resource), and `_not_supported` returning `NoReturn`.
- `tests/conventions/entities/entity_layer_scanner.py`: `_is_stray` and `_has_base`. An own-package base is accepted for every service, not only the closed one (follow-up).
- `tests/conventions/helpers.py`: `ENTITY_LAYERS_PENDING`.

### Assumptions accepted
- K04 and K07: skipping on `ENTITY_LAYERS_PENDING` keeps platform and devops out until T1.40 and T1.43, as TICKET.md and D576 Consequences set. The ROOT test needs no change.

### Decisions
- K07 (skip on `ENTITY_LAYERS_PENDING`): sound.
- K04 ("added a devops skip test"): not true of the code. The skip test uses platform only, so the explainer must not record this decision as written.

### Follow-ups
- The backend/shared and backend README tables lack erp_entities.
- The entities README says the handler is "registered by each application" and gives the wrong reason for devops keeping its own copies.
- The design page names `LAYOUT_PENDING` and overstates what the tests enforce.
- Add a devops skip fixture to both scanners.
- Accept an own-package base only for the closed devops service.
- Group the new error in an `operation_errors.py` file with a family base (D576).
- Add front-end i18n texts for `OPERATION-NOT-SUPPORTED-01`.
- Record `uv lock --check` and platform-image evidence.
- List the new tests under AGENT.md's "Rules a test enforces".
