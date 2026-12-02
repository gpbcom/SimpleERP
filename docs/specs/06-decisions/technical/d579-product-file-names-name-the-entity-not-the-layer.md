🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D579 Product file names name the entity, not the layer

# 📜 D579 Product file names name the entity, not the layer

**Status:** ✅ decided

## Context

`AGENT.md` gives each class its own file, "named after the class: `CustomerService` in `customer_service.py`", and
[D576](d576-repository-layout-after-mega-trends.md) puts each service in `service/<entity>/<entity>_service.py` and
each repository in `storage/<entity>/<entity>_repository.py`. The layer is then said twice, once by the folder and once
by the file name, and the file name says the kind of the class rather than what it is about:

- **On `develop`, 50 Python files of `backend/` end in one of five suffixes that name a layer or a kind**: `_service`,
  `_repository`, `_store`, `_response` and `_request`, 24 in `src/` and 26 in `tests/`, in the services, `backend/models`
  and `backend/shared`; `plugins/` and `sdk/` have none yet. Examples: `erp_platform/service/contracts/contract_service.py`,
  `erp_outbox/storage/outbox_store.py`, `erp_context/api/problems/problem_response.py`, and their tests
  `test_contract_service.py`, `test_sqlite_outbox_store.py`.
- **Some files end in one of these words because the entity's own name does**, not because of their kind: the `devops`
  model `BugOrFeatureRequest`, a bug or a feature a customer sends to the maintainers (E-F25-01), lives in
  `models/requests/bug_or_feature_request.py`.
- **No test of `tests/conventions/` checks a file name** against its layer or kind.
- **The harness has its own naming**, `<name>_command.py` for a command class and the like (`AGENT.md`, "Harness code"),
  kept by the files that workflows, skills, hooks and agents call.

T1.44 already ends the transition of D576 and rewrites the moved module paths, with the module codemod of the harness,
`move_modules.py`, written by T1.42.

## Options

- **Keep naming each file after its class.** Nothing moves, but the layer stays written twice and the file name keeps
  saying the kind rather than the entity.
- **Drop the suffix from the file and from the class** (`class Customer` in `service/customers/customer.py`). The
  service, the repository and the model of one entity would share one class name, ambiguous in imports and in the logs.
- **Name the file after the entity or action it is about, and keep the class's suffix**: the folder says the layer and
  the kind, the file says the entity or the action, and the class name stays unambiguous.
- **Apply it to the harness as well.** The harness's command files keep their paths, since workflows, skills, hooks
  and agents call them (TKT-33).

## Choice

The third option, for the product code only: **a Python file is named after the entity or action it is about, never
after its layer or kind; its class keeps its suffix.** The rules:

- **Scope.** Every Python file of `backend/` (the services, `backend/models` and `backend/shared`), `plugins/` and
  `sdk/`, in their `src/` and their `tests/`. The harness (`.claude/`, `.github/`) keeps its own naming.
- **No layer or kind suffix.** No file name ends in `_service`, `_repository`, `_store`, `_response` or `_request`
  when that word names the layer or the kind of the class it holds: `class CustomerService` lives in
  `service/customers/customer.py`, `class CustomerRepository` in `storage/customers/customer.py`, `OutboxStore` in
  `storage/outbox.py`. The suffix is dropped, and nothing else of the name changes.
- **Class names keep their suffix**: `CustomerService`, `CustomerRepository`, `OutboxStore`, `ProblemResponse`, so that
  an import and a log line still say what the class is.
- **An entity whose own name ends in the word keeps it.** The `devops` model `BugOrFeatureRequest` stays in
  `bug_or_feature_request.py`, and its test in `test_bug_or_feature_request.py`: the word is part of the entity's name,
  not the kind of its class.
- **How the two are told apart.** The suffix names the kind when the file's class is `<Name>Service`,
  `<Name>Repository`, `<Name>Store`, `<Name>Request` or `<Name>Response` and is a service, a repository or a store, or a
  request or a response of an API. It is part of the entity's name when the class is the model of that entity itself.
  **The conservative reading holds**: every file that ends in one of the five suffixes is renamed, but for the files
  listed by path in `tests/conventions/helpers.py`, each with the entity it is named after.
- **Structural names stay**: `exceptions/<model>_exceptions.py`, `exceptions/<domain>_errors.py`, `enums.py`,
  `__init__.py`, `conftest.py` and `helpers.py`.
- **Tests follow the renamed file.** A test file is `test_<subject>.py`, its subject the renamed file
  (`test_customer.py`), and a test folder named after a source file follows it
  (`tests/service/customers/customer/`).
- **Same-named modules in different layers are fine**: `service/customers/customer.py`,
  `storage/customers/customer.py` and the model's `customer.py` are different modules of different packages, imported
  by their full path.

## Decided by

The owner, on 1 December 2026, during phase P1, to be applied by
[T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44), after
[T1.43](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43).

## Consequences

- **`AGENT.md`'s File shape** changes from "Each class has its own file, named after the class: `CustomerService` in
  `customer_service.py`." to "Each class has its own file, named after the entity or action it is about, never after
  its layer or kind: `CustomerService` in `service/customers/customer.py`." Its examples follow
  (`from service.customers.customer import CustomerService`, `tests/service/customers/customer/`), and its Rules a test
  enforces gain: "A Python file of `backend/`, `plugins/` or `sdk/` whose name ends in `_service`, `_repository`,
  `_store`, `_response` or `_request`, but for the files listed in `tests/conventions/helpers.py`, named after an
  entity whose own name ends in that word. See File shape.", with its link to that section.
- **A test of `tests/conventions/`** fails on every Python file of `backend/`, `plugins/` and `sdk/`, in `src/` and in
  `tests/`, whose name without `.py` ends in `_service`, `_repository`, `_store`, `_response` or `_request`, test files
  included, unless its path is listed in `tests/conventions/helpers.py`; it fails on a fixture of the breach, and on a
  listed path that names no file, as the harness backlog's test does (TKT-33).
- **T1.44 renames every such file of the product**, src and tests, and rewrites every import with the codemod of
  T1.42, `move_modules.py`, before it removes the layout codemods; the renamed paths are moved paths, rewritten in the
  documents of the done tickets like the others. The READMEs and graphs of the packages it touches are redrawn
  (TKT-29), and the design pages that name a suffixed file
  ([The repository layout](../../../technical/architecture/repository-layout.md),
  [The service and repository layers](../../../technical/architecture/service-and-repository-layers.md), the back-end
  architecture and the data model of `docs/technical/`) follow.
- **D576 stands**: its `service/<entity>/<entity>_service.py` and `storage/<entity>/<entity>_repository.py` become
  `service/<entity>/<entity>.py` and `storage/<entity>/<entity>.py`, and nothing else of its layout changes.
  [D578](d578-every-service-and-repository-built-like-devops.md) stands too: it names classes, not files.
- A new service, plugin or package needs no change to `tests/conventions/`: the rule judges every product package.
- Rules out: a product file named after its layer or kind, and a class that drops its suffix.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - The list of `tests/conventions/helpers.py` starts with the `BugOrFeatureRequest` files and `erp_testing`'s
    `StandInRequest` (`models/stand_in/stand_in_request.py` and its test), the model of one request a stand-in server
    received, whose entity is that request rather than the kind of its class. The reviewer of T1.44 checks it, and the
    owner may drop it from the list.
  - The repository-level `tests/` and `qa/` are not product packages and keep their names, like the harness.
  - The test checks file names only. A folder is renamed only when a rule of `AGENT.md` names it after a file, as a
    test folder of a source file is.
  - Should dropping a suffix give a name already taken in its folder (none does on `develop`), T1.44 asks the owner
    rather than choose another name. Should two test files of one package then share a name, that package's pytest
    runs with `--import-mode=importlib`, as `devops`, `platform` and `erp-context` already do.

## Related

- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the layout whose file names
  this decision changes.
- [D578 Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md):
  also applied by T1.44.
- [The repository layout](../../../technical/architecture/repository-layout.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D578 Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md) · ⬆️ [Up](README.md) · ➡️ [D580](d580-one-folder-per-entity.md)
