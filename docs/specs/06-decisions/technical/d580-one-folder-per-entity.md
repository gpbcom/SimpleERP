🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D580 One folder per entity, in the back end and the front ends

# 📜 D580 One folder per entity, in the back end and the front ends

**Status:** ✅ decided

## Context

[D576](d576-repository-layout-after-mega-trends.md) gives each package its layers (`api`, `service`, `storage`,
`models`), each split into domain folders, and [D579](d579-product-file-names-name-the-entity-not-the-layer.md) names
each file after its entity. A domain folder still holds the files of several entities side by side, and the front ends
gather unrelated files in one layer folder:

- **In the back end**, a domain folder mixes entities: `erp_devops/models/budgets/` holds `budget_notice.py`,
  `budget_status.py`, `request_budget.py` and `run_admission.py`, four models of four entities, and
  `erp_devops/service/budgets/` holds `admission.py` beside `budget.py`; `erp_devops/models/copies/` holds
  `company_profile.py`, `company_snapshot.py`, `copy_read.py` and `masked_copy.py`.
- **In `frontend/devops`**, `src/components/` holds eleven components of unrelated screens, `src/views/agentTeam/`
  fourteen views, `src/api/` the clients of intake, duplicates and triages, and `src/stores/` four stores of three
  entities.
- **The same module is written more than once in one app**: `StateBadge.vue` three times (`src/components/`,
  `src/views/agentTeam/shared/`, `src/work/`), `useOnline.ts` twice (`src/network/`, `src/work/`), and `LoadProgress.vue`,
  `OfflineBanner.vue` and `PlaceholderRows.vue` both in `src/components/` and `src/components/states/`.
- **No test of `tests/conventions/` checks** which files share a folder, nor two modules of one name in a front end.

T1.44 already moves and renames the product files (D579) with the module codemod of T1.42, `move_modules.py`, and
then removes the layout codemods from the tree; the codemod stays on `develop` until T1.44 is merged.

## Options

- **Keep the domain folders.** Nothing moves, but a folder keeps mixing entities, and a reader cannot tell from the
  tree which files belong together.
- **A domain folder with one sub-folder per entity inside it** (`models/budgets/request_budget/`). Related entities
  stay together, at the cost of one more level in every path.
- **One folder per entity in each layer**: every folder below a layer is named after one entity and holds only that
  entity's files, a domain that mixes entities split into sibling folders; in the front ends, the same inside each
  layer folder, with one `shared/` folder for what several entities use.
- **Feature-first front ends** (`src/<entity>/{views,components,api,stores,locales}`). A bigger move, and a shape other
  than the back end's layer-first one.

## Choice

The third option: **one folder per entity, in every layer of the back end and of each front end; a front end holds
one module per purpose.** The rules:

- **Back-end scope.** Every package of `backend/` (the services, `backend/models` and `backend/shared`), `plugins/` and
  `sdk/`, in `src/` and in `tests/`, which mirrors `src/`. The harness (`.claude/`, `.github/`) keeps its own layout
  (TKT-33).
- **One entity per folder.** Below each layer folder (`api/v1/`, `service/`, `storage/`, `models/`, and below each kind
  of `erp_models`), a folder is named after one entity, in the singular and in `snake_case` (`request_budget/`), and
  holds only that entity's files: the file of its class (named after it, D579), its `enums.py`, its `exceptions/`, and
  its helpers, every file's name starting with the entity's name (`request_budget.py`,
  `exceptions/request_budget_exceptions.py`). A domain folder that holds several entities is split into one sibling
  folder per entity: `models/budgets/request_budget.py` moves to `models/request_budget/request_budget.py`, and
  `service/budgets/admission.py`, the admission of a run, to `service/run_admission/run_admission.py`.
- **What is about no entity stays where it is**: the files at the root of a layer (`api/app_factory.py`,
  `api/dependencies.py`), and the folders whose files are about no entity (the base classes of `erp_models/base/`, the
  error families of `exceptions/errors/`, the runnables of `lifecycle/runnables/`, the exception handlers of
  `api/exception_handlers/`, the test support of `erp_testing`), each listed by path in `tests/conventions/helpers.py`
  with the reason it is about no entity.
  [D600](d600-one-layout-for-the-api-layer.md) lists the folders of an `api/` layer outside `v1/`.
- **Front-end scope.** Every app of `frontend/` (`frontend/devops`, `frontend/backoffice`, the portals and
  `frontend/mobile`), in its `src/` and in its `tests/` and `e2e/`, which follow `src/`. The shared packages of
  `frontend/packages/` are libraries about no entity and keep their layout.
- **Layer folders, entity sub-folders.** In an app's layer folders (`src/api/`, `src/components/`, `src/composables/`,
  `src/stores/`, `src/views/` and `src/locales/`), every file sits in a sub-folder named after one entity, in
  `camelCase` as `src/views/agentTeam/` already is (`src/views/triages/TriageBoardView.vue`,
  `src/api/triages/triagesClient.ts`, `src/stores/triages/triageBoard.ts`, `src/locales/triages/en.json`), or in
  `shared/` when several entities use it (`src/components/shared/StateBadge.vue`). An app's other folders (`app/`,
  `i18n/`, `router/`, `navigation/`, `shell/`, `styles/`) are about no entity and stay.
- **One module per purpose.** No two files of one app's `src/` share a file name, but for `index.ts`: the copies are
  merged into one, in `shared/` when several entities use it, and every import follows.
- **Moves keep the code.** A move changes paths and imports only: no behaviour, no public name and no screen changes,
  but for the merged copies, which keep one implementation and the props and test identifiers their callers use.

## Decided by

The owner, on 2 December 2026, during phase P1, to be applied by
[T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44), after
[T1.32](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-32) is merged.

Revised by the owner on 3 December 2026: **an entity folder is named in the singular**, the entity's own name
(`service/devops_agent/devops_agent.py`, `ids/company_id/company_id.py`), and never in the plural. T1.44 left both
forms in the tree (87 plural folders and 70 singular ones in `backend/`), so one rule is needed. It holds for every
folder this decision covers, `erp_models` and the shared libraries included, and is applied by
[T1.46](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-46), whose test of `tests/conventions/` fails on a
folder named in the plural of the entity its files start with.

Revised by [D582](d582-folders-grouped-by-domain.md) on 4 December 2026: below the service, storage and models
layers, the folders are grouped by domain (`service/github/user/ticket/ticket.py`, `service/github/user/feature.py`),
a domain folder holding sub-domain folders and entity files, and a file is named after its entity without repeating
its folders' prefix (`request/triage.py`, not `request/request_triage.py`). Applied by
[T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47). At most five Python files per folder still
holds.

## Consequences

- **`AGENT.md`'s File shape** gains the rule: "One folder per entity: below each layer, a folder is named after one
  entity and holds only that entity's files, every file's name starting with the entity's name; a domain that mixes
  entities is split into sibling folders. The folders about no entity are listed in `tests/conventions/helpers.py`."
  Its Front ends section gains: "In an app's `api/`, `components/`, `composables/`, `stores/`, `views/` and `locales/`,
  every file sits in a sub-folder named after one entity, or in `shared/`; no two files of one app's `src/` share a
  name, but for `index.ts`." Its Rules a test enforces gains both, with their links.
- **Tests of `tests/conventions/`**, each failing on a fixture of its breach and passing on the repository:
  - a back-end folder below a layer holding a file whose name does not start with the folder's entity (its name),
    but for the listed folders, and a listed folder that names no folder;
  - a file of a front-end app's layer folder that sits directly in it rather than in an entity sub-folder or
    `shared/`;
  - two files of one front-end app's `src/` with the same name, but for `index.ts`.
- **T1.44 moves every file** that breaks the rule, `src/` and `tests/`: the back end with `move_modules.py` of T1.42,
  run from its copy on `develop` outside the repository (T1.44 removes it from the tree and does not restore it), each
  test file and test folder following its source; the front ends with
  their imports rewritten, `vue-tsc`, the unit tests and Playwright passing. The moved paths are rewritten in the
  documents of the done tickets like the other moved paths, the READMEs and graphs of the packages it touches are
  redrawn (TKT-29), and the design pages that name a moved file follow.
- **The approved plans of the tickets not started yet** name files that move. Each is brought to the new paths by a
  plan change the owner approves (TKT-3) before it runs.
- **D576, D578 and D579 stand**: the layers, the shape of a service and a repository, and the file names do not change;
  only the folders between a layer and a file do.
- A new service, plugin, package or front end needs no change to `tests/conventions/`: the rules judge every package
  and every app.
- Rules out: a folder below a layer that mixes entities, a file directly in a front end's layer folder, and two copies
  of one module in one app.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - A file belongs to an entity when its name starts with the entity's name. A folder's entity is its name
    (`request_budget/` holds the `request_budget` files): `audit_entry.py`, `audit_page.py` and
    `audit_query.py` stay together in `models/audit/`. The reviewer of T1.44 checks each split, and the owner may ask
    for a finer one.
  - `erp_models`'s kind folders (`ids/`, `money/`, `times/`, `paging/`, `events/`) hold one file per entity, so each
    such file moves into its entity's folder (`ids/company_ids/company_id.py`) unless the owner lists the kind folder
    as about no entity.
  - Front-end entity folders take the name the specifications give the entity, in `camelCase`; a screen of several
    entities goes with the entity it shows first.
  - The repository-level `tests/` and `qa/` are not product packages and keep their layout, like the harness.

## Related

- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the layers whose folders
  this decision shapes.
- [D579 Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md):
  the file names the folders now group.
- [D407 Front end](d407-front-end.md): the stack of the front ends.
- [The repository layout](../../../technical/architecture/repository-layout.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D579 Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md) · ⬆️ [Up](README.md) · ➡️ [D581](d581-a-service-package-holds-only-its-layers-and-utils.md)
