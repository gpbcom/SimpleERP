# T1.29: Public roadmap and module changelog, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-16](../../specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md)
- [S-F25-25](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- [S-F25-L16](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- [UC-F25-25](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- [Release and versioning](../../technical/delivery/release-and-versioning.md)
- [S-F25-28](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- [UC-F25-28](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- [🔀 FL-F25-07 Roadmap, beta, credits and changelog](../../specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- [📏 BR-F25-18 The roadmap shows accepted tickets only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)
- [📏 BR-F25-21 The changelog shows installed modules only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [DevOps](../../technical/operations/devops.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.29 (public roadmap and module changelog) split into 27 tasks over 7 waves, all in `backend/devops` (Python package `erp_devops`, uv package `devops`, created by T1.06) and `frontend/devops`.

- **Wave 1, tests (10 tasks):**
  - roadmap and changelog models;
  - roadmap and changelog storage;
  - roadmap service (BR-F25-18 and the lifecycle);
  - changelog service (BR-F25-21);
  - roadmap and changelog API with their configuration;
  - the Playwright tests of S-F25-25, S-F25-L16 and S-F25-28, one test per state of each screen page and HTML mock-up, at phone width;
  - Vitest tests of the front end's API clients and offline store.
- **Wave 2:**
  - the two model packages;
  - the `frontend/devops` app scaffold, which is created if no earlier ticket made it, and adds the app to the pnpm workspace;
  - the devops API and web images in `compose.e2e.yaml`, with the e2e fixture data mounted.
- **Wave 3:**
  - roadmap storage (JSON file stores, and a reader of GitHub's REST API for an issue or a security advisory);
  - changelog storage (reads the `RELEASE_NOTES.md` that `release.yml` writes);
  - the configuration sections and catalogues;
  - the front end's API clients and stores.
- **Wave 4:**
  - the roadmap service (who may publish, the lifecycle, the audit, Shipped when a release ships);
  - the changelog service (installed modules only, breaking changes first, before-installation marks, mark as read);
  - the roadmap views and the changelog view.
- **Waves 5 and 6:** the roadmap router, then the changelog router with the OpenAPI copy. They come one after the other because both register in `api/app_factory.py`.
- **Docs, last:**
  - the README tasks of TKT-29 for `backend/devops` and `backend`, and for `frontend/devops` and `frontend`;
  - the release-and-versioning and DevOps design pages.

Every brief links the specification pages it applies: UC-F25-25, UC-F25-28, BR-F25-18, BR-F25-21, BR-F25-09, E-F25-16, FL-F25-07, S-F25-25, S-F25-L16, S-F25-28, the Performance page, D438, D434 and D122.

The plan assumes T1.06's file names (`erp_devops`, `api/app_factory.py`, `models/config/devops_config.py`, `conf/app.yaml`). If T1.06 used other names, the tasks that edit those files must follow T1.06's names.

The specifications do not settle these points, so the plan fixes them as recorded assumptions for review:
- how health data is marked on a ticket;
- where a company's installed modules are read from;
- how the data is stored;
- the endpoints, ports and role names.

I wrote no file, and the relayed `/issue-plan P1` request asked nothing of this task.

## Assumptions

- The changelog's source is the release notes that release.yml writes; the feed's exact format is not specified, so the plan fixes it from the release-and-versioning design page and TKT-26.
- `backend/devops` and `frontend/devops` are folders of the private repository of the closed hosted service, as the P1 phase page says.
- Budgets are taken from the general Performance page (first list page and 95% of screens within 1 second); the use cases' "2 seconds for 10,000 records" note is not on that page, so the stricter general targets are kept.
- I had no shell, so I could not run check_ticket.py or spec_ids.py. All links were built by hand from the files I read, and the workflow's check should confirm them.
- `tests-evidences/` holds a `.gitkeep` so the folder exists.
- The `devops` service exists once T1.06 is merged. It is uv package `devops` and Python package `erp_devops`, on the model of `backend/platform` (`erp_platform`). The plan assumes T1.06's files are named `api/app_factory.py`, `models/config/devops_config.py`, `conf/app.yaml`, `conf/catalogs/error_codes.yaml` and `Dockerfile`. If T1.06 used other names, K17, K23 and K24 change the files T1.06 wrote and report it.
- Both `backend/devops` and `frontend/devops` are built in this checkout, as TICKET.md says, even though the roadmap names them as folders of the closed service's private repository (T1.06 and T1.09 make the same choice).
- T1.29 does not depend on T1.09, so `frontend/devops` may not exist yet. K13 creates the app (`@simpleerp/devops`), its Dockerfile and its pnpm workspace entry if it is absent. If it is present, K13 adds only what is missing.
- "The maintainers' approval" (BR-F25-18, E-F25-16) is read as D434 and T1.03 define it: the ticket no longer carries `needs-maintainer-approval`. A ticket still carrying the label is pending and is refused.
- A declined ticket is read from GitHub as an issue closed with state_reason `not_planned`.
- A vulnerability case is published only from its private advisory (BR-F25-12: it never becomes a public issue). The publish reference may be a GHSA advisory id, and it is refused unless GitHub reports the advisory as `published`, that is disclosed (UC-F25-25 error flow 2f).
- No specification says how a ticket is marked as holding health data. The rules catalogue lists health-data labels, with `health-data` as the default. This is an open point for the person to confirm.
- The GitHub token is read from the secret store entry named by `github_token_key`. If T1.06 provides no secret-store client, it is read from the environment variable of that name. It is never put in configuration or logs.
- T1.06 specifies no database. The roadmap items, the audit, the changelog entries, the installed modules and the read marks are kept in JSON files under `data/` (paths in `conf/app.yaml`), behind repository classes, so a database can replace them in storage only.
- There is no public API of SimpleERP yet for a company's installed modules (F21, D388). They are read from a per-company JSON file as a stand-in, behind `InstalledModuleRepository`.
- The changelog's release dates and delivered tickets come from the `RELEASE_NOTES.md` that `.github/scripts/releases/release_notes.py` writes. A delivered `GH-<n>` is matched to the roadmap item of issue `#<n>`.
- The release notes carry no module, plain-words text or breaking flag. The maintainers write those entries through `POST /v1/changelog/entries` (UC-F25-28: maintainers write the entries). Shipped roadmap items also become entries of their module (AC4).
- An item ships through a maintainer-started endpoint, `POST /v1/releases/{version}/ship` (`AGENT.md`: an operation a person starts is an endpoint). Only In-progress items ship, as the E-F25-16 lifecycle says.
- Fields not listed in E-F25-16 are added to the roadmap item to meet its Lifecycle, Retention and Audit sections: `published_at`, `changed_at`, `dropped_at` and `shipped_in`.
- Page size is 50 by default and at most 50, from the "first 50" of S-F25-L16. The performance targets are those of TICKET.md: the first page within 1 second, tested on 10,000 records.
- These parts of the use cases are not in TICKET.md's acceptance criteria and are left as follow-ups:
  - grouping several tickets under one item (UC-F25-25 2a);
  - Follow and its notifications;
  - "whether their own request is behind it" (UC-F25-25 step 4);
  - the employee's filter by the screens of their role (UC-F25-28 criterion 3);
  - the 30-day reminder (3e);
  - the AI assistant summaries.
  The Follow button is shown but sends nothing.
- The rights are checked through `erp_context`'s RightsGuard with the actions `roadmap.publish`, `roadmap.change`, `releases.ship`, `changelog.write` and `changelog.mark_read`. Their policies follow whatever T1.06 sets up.
- For the e2e stack, the ports are 8001 for the devops API and 8081 for the devops web app. K09's fixture data is mounted read-write as the service's `data/` folder.
- The relayed user request (`/issue-plan P1`) was addressed to the coordinator. It asks nothing of this planning task, and nothing in the plan was changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10) | 8 of 10 |
| 2 | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 4 of 4 |
| 3 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | 4 of 4 |
| 4 | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22) | 4 of 4 |
| 5 | [K23](#k23), [K26](#k26), [K27](#k27) | 3 of 3 |
| 6 | [K24](#k24) | 1 of 1 |
| 7 | [K25](#k25) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: roadmap models | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K02](#k02) Tests: changelog models | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K03](#k03) Tests: roadmap storage | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K04](#k04) Tests: changelog storage | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K05](#k05) Tests: roadmap service (BR-F25-18 and the item lifecycle) | 🧪 test-writer | none | [K19](#k19) |
| 1 | [K06](#k06) Tests: changelog service (BR-F25-21) | 🧪 test-writer | none | [K20](#k20) |
| 1 | [K07](#k07) Tests: roadmap API and its configuration | 🧪 test-writer | none | [K17](#k17), [K23](#k23) |
| 1 | [K08](#k08) Tests: changelog API and its configuration | 🧪 test-writer | none | [K17](#k17), [K24](#k24) |
| 1 | [K09](#k09) Playwright tests: S-F25-25, S-F25-L16 and S-F25-28 in every state | 🧪 test-writer | none | [K13](#k13), [K14](#k14), [K21](#k21), [K22](#k22) |
| 1 | [K10](#k10) Vitest tests: devops API clients, offline store and grouping | 🧪 test-writer | none | [K13](#k13), [K18](#k18) |
| 2 | [K11](#k11) Roadmap models | 🐍 implementer | [K01](#k01) | [K15](#k15), [K17](#k17) |
| 2 | [K12](#k12) Changelog models | 🐍 implementer | [K02](#k02) | [K16](#k16), [K17](#k17) |
| 2 | [K13](#k13) frontend/devops app scaffold and routes | 🖥️ frontend-implementer | [K09](#k09), [K10](#k10) | [K18](#k18) |
| 2 | [K14](#k14) compose.e2e.yaml: the devops service and front end with the e2e data | 🐍 implementer | [K09](#k09) | [K26](#k26) |
| 3 | [K15](#k15) Roadmap storage | 🐍 implementer | [K03](#k03), [K11](#k11) | [K19](#k19), [K20](#k20) |
| 3 | [K16](#k16) Changelog storage: release notes, entries, installed modules, read marks | 🐍 implementer | [K04](#k04), [K12](#k12) | [K19](#k19), [K20](#k20), [K27](#k27) |
| 3 | [K17](#k17) Configuration: roadmap and changelog sections, rules and error catalogues | 🐍 implementer | [K07](#k07), [K08](#k08), [K11](#k11), [K12](#k12) | [K19](#k19), [K20](#k20), [K25](#k25) |
| 3 | [K18](#k18) Front end: devops API clients, last-read store and horizon grouping | 🖥️ frontend-implementer | [K10](#k10), [K13](#k13) | [K21](#k21), [K22](#k22) |
| 4 | [K19](#k19) Roadmap service: BR-F25-18 eligibility, publication lifecycle, audit, shipping | 🐍 implementer | [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17) | [K23](#k23), [K27](#k27) |
| 4 | [K20](#k20) Changelog service: BR-F25-21 installed modules only, ordering, read marks | 🐍 implementer | [K06](#k06), [K15](#k15), [K16](#k16), [K17](#k17) | [K27](#k27), [K24](#k24) |
| 4 | [K21](#k21) Front end: Public roadmap (S-F25-25) and Roadmap items list (S-F25-L16) | 🖥️ frontend-implementer | [K09](#k09), [K18](#k18) | [K26](#k26) |
| 4 | [K22](#k22) Front end: Module changelog (S-F25-28) | 🖥️ frontend-implementer | [K09](#k09), [K18](#k18) | [K26](#k26) |
| 5 | [K23](#k23) API: roadmap routes (public feed and maintainer actions) | 🐍 implementer | [K07](#k07), [K19](#k19) | [K24](#k24) |
| 5 | [K26](#k26) READMEs: frontend/devops and frontend | 📝 doc-writer | [K14](#k14), [K21](#k21), [K22](#k22) | none |
| 5 | [K27](#k27) Design pages: the module changelog feed and the roadmap in the DevOps service | 📝 doc-writer | [K16](#k16), [K19](#k19), [K20](#k20) | none |
| 6 | [K24](#k24) API: changelog routes and the committed OpenAPI document | 🐍 implementer | [K08](#k08), [K20](#k20), [K23](#k23) | [K25](#k25) |
| 7 | [K25](#k25) READMEs: backend/devops and backend | 📝 doc-writer | [K17](#k17), [K24](#k24) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: roadmap models"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: changelog models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: roadmap storage"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: changelog storage"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: roadmap service (BR-F25-18 and the item lifecycle)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: changelog service (BR-F25-21)"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: roadmap API and its configuration"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: changelog API and its configuration"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Playwright tests: S-F25-25, S-F25-L16 and S-F25-28 in every state"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Vitest tests: devops API clients, offline store and grouping"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K11["K11 · 🐍 implementer<br/>Roadmap models"]:::implementer
    K12["K12 · 🐍 implementer<br/>Changelog models"]:::implementer
    K13["K13 · 🖥️ frontend-implementer<br/>frontend/devops app scaffold and routes"]:::frontend_implementer
    K14["K14 · 🐍 implementer<br/>compose.e2e.yaml: the devops service and front end with the e2e data"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Roadmap storage"]:::implementer
    K16["K16 · 🐍 implementer<br/>Changelog storage: release notes, entries, installed modules, read marks"]:::implementer
    K17["K17 · 🐍 implementer<br/>Configuration: roadmap and changelog sections, rules and error catalogues"]:::implementer
    K18["K18 · 🖥️ frontend-implementer<br/>Front end: devops API clients, last-read store and horizon grouping"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Roadmap service: BR-F25-18 eligibility, publication lifecycle, audit, shipping"]:::implementer
    K20["K20 · 🐍 implementer<br/>Changelog service: BR-F25-21 installed modules only, ordering, read marks"]:::implementer
    K21["K21 · 🖥️ frontend-implementer<br/>Front end: Public roadmap (S-F25-25) and Roadmap items list (S-F25-L16)"]:::frontend_implementer
    K22["K22 · 🖥️ frontend-implementer<br/>Front end: Module changelog (S-F25-28)"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K23["K23 · 🐍 implementer<br/>API: roadmap routes (public feed and maintainer actions)"]:::implementer
    K26["K26 · 📝 doc-writer<br/>READMEs: frontend/devops and frontend"]:::doc_writer
    K27["K27 · 📝 doc-writer<br/>Design pages: the module changelog feed and the roadmap in the DevOps service"]:::doc_writer
  end
  subgraph W6["Wave 6"]
    direction TB
    K24["K24 · 🐍 implementer<br/>API: changelog routes and the committed OpenAPI document"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K25["K25 · 📝 doc-writer<br/>READMEs: backend/devops and backend"]:::doc_writer
  end
  K01 --> K11
  K02 --> K12
  K09 --> K13
  K10 --> K13
  K09 --> K14
  K03 --> K15
  K11 --> K15
  K04 --> K16
  K12 --> K16
  K07 --> K17
  K08 --> K17
  K11 --> K17
  K12 --> K17
  K10 --> K18
  K13 --> K18
  K05 --> K19
  K15 --> K19
  K16 --> K19
  K17 --> K19
  K06 --> K20
  K15 --> K20
  K16 --> K20
  K17 --> K20
  K09 --> K21
  K18 --> K21
  K09 --> K22
  K18 --> K22
  K07 --> K23
  K19 --> K23
  K14 --> K26
  K21 --> K26
  K22 --> K26
  K16 --> K27
  K19 --> K27
  K20 --> K27
  K08 --> K24
  K20 --> K24
  K23 --> K24
  K17 --> K25
  K24 --> K25
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: roadmap models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/roadmap/`

**Done when:** `uv run ruff check backend/devops/tests/models/roadmap` and `uv run ruff format --check backend/devops/tests/models/roadmap` pass. `uv run --package devops pytest backend/devops/tests/models/roadmap -n 2` fails only on imports of the `erp_devops.models.roadmap` modules named in the brief.

**Brief:**

Write the pytest tests of the roadmap models of the `devops` service (uv package `devops`, Python package `erp_devops`, created by T1.06 on the model of `backend/platform`). Tests first (TKT-4): the code does not exist yet. Follow `AGENT.md` "Tests": one `Test<Subject>` class per file, file names `test_<subject>.py` mirroring the source, no `__init__.py`, at most five Python files per folder (use sub-folders), the six model tests of every model (`test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` parametrised with the specific `SE` exception, `test_rejects_unknown_keys`, `test_round_trip`), no `unittest.mock`, no `|` unions.

Specifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

The models K11 writes, under `erp_devops.models.roadmap`, with exceptions importable from `erp_devops.models.roadmap.exceptions` (one `SEInvalid<Model>Exception` base and one `SE<Model>Invalid<Field>` per field):
- `enums/roadmap_horizon.py` `RoadmapHorizon` StrEnum: `now`, `next`, `later`. `enums/roadmap_item_state.py` `RoadmapItemState`: `planned`, `in_progress`, `shipped`, `dropped`. `enums/roadmap_action.py` `RoadmapAction`: `published`, `reworded`, `moved`, `dropped`, `started`, `shipped`.
- `items/roadmap_item.py` `RoadmapItem` (frozen, extra forbid): `ticket` (str `#<number>`), `title` (stripped, 1 to 100 characters), `module` (stripped, non-empty), `horizon` (default `later`), `reason` (Optional[str], default None), `state` (default `planned`), `owner` (non-empty user id), `published_at` and `changed_at` (datetime), `dropped_at` (Optional[datetime]), `shipped_in` (Optional[str], a release version `x.y.z`). Cross-field rules (model validator): a `dropped` item has a `reason` and a `dropped_at`; a `shipped` item has a `shipped_in`; `changed_at` is not before `published_at`.
- `items/public_roadmap_item.py` `PublicRoadmapItem`: the same fields without `owner` (the hidden field of S-F25-L16; no reporter is ever named, BR-F25-18), and a classmethod `from_item(item)`.
- `items/roadmap_page.py` `RoadmapPage`: `items` (List[PublicRoadmapItem]), `total` (int >= 0), `page` (>= 1), `page_size` (`PAGE_SIZE_MIN` 1, `PAGE_SIZE_MAX` 50, default 50, the first 50 of S-F25-L16), `horizon_counts`, `module_counts`, `state_counts` (Dict[str, int], counts >= 0).
- `tickets/roadmap_ticket.py` `RoadmapTicket`, the facts read about the ticket behind an item: `reference` (`#<number>` or a GitHub advisory id `GHSA-xxxx-xxxx-xxxx`), `title`, `labels` (List[str]), `state` (`open` or `closed`), `state_reason` (Optional[str]), `advisory_state` (Optional[str], set only for an advisory). It never holds a reporter.
- `tickets/roadmap_rules.py` `RoadmapRules`, a `YamlCatalog` (`erp_models.catalogs.yaml_catalogs.yaml_catalog`): `approval_label` (default `needs-maintainer-approval`, D434), `declined_state_reason` (default `not_planned`), `disclosed_advisory_state` (default `published`), `health_data_labels` (List[str], non-empty strings), with its `UNREADABLE` exception; test `load` on a file written in `tmp_path` and on a missing file.
- `audit/roadmap_audit_event.py` `RoadmapAuditEvent`: `ticket`, `action` (RoadmapAction), `maintainer` (non-empty user id), `at` (datetime), `detail` (Optional[str]).
- `commands/roadmap_publication.py` `RoadmapPublication` (`ticket`, `title`, `module`, `horizon`), `commands/roadmap_move.py` `RoadmapMove` (`horizon`, `reason` required, non-empty), `commands/roadmap_drop.py` `RoadmapDrop` (`reason` required), `commands/roadmap_reword.py` `RoadmapReword` (`title`).
Also test each enum's members, and that `bool` is refused where a number is expected.

### <a id="k02"></a>K02: Tests: changelog models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/changelog/`

**Done when:** `uv run ruff check backend/devops/tests/models/changelog` and `uv run ruff format --check backend/devops/tests/models/changelog` pass. `uv run --package devops pytest backend/devops/tests/models/changelog -n 2` fails only on imports of the `erp_devops.models.changelog` modules named in the brief.

**Brief:**

Write the pytest tests of the module changelog models of the `devops` service (Python package `erp_devops`, created by T1.06). Tests first (TKT-4). Follow `AGENT.md` "Tests": one `Test<Subject>` class per file, at most five Python files per folder, the six model tests of every model, the specific `SE` exception in `pytest.raises`, no mocks, no `|` unions.

Specifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).

The models K12 writes, under `erp_devops.models.changelog`, with exceptions importable from `erp_devops.models.changelog.exceptions`:
- `enums/changelog_entry_kind.py` `ChangelogEntryKind` StrEnum: `new`, `changed`, `breaking` (UC-F25-28: what is new, what behaves differently, breaking changes first).
- `feed/changelog_entry.py` `ChangelogEntry` (frozen): `id` (non-empty), `release` (version `x.y.z`), `released_on` (date), `module` (non-empty), `kind`, `text` (plain words, stripped, non-empty), `why` and `what_to_do` (Optional[str]), `action_needed` (bool, default False), `action_link` (Optional[str], the screen to review), `ticket` (Optional[str] `#<number>`, set when the entry comes from a shipped roadmap item). Model validator: a `breaking` entry always has `action_needed` True (AC6 of TICKET.md).
- `feed/release_note.py` `ReleaseNote`: `version` (`x.y.z`), `released_on` (date), `tickets` (List[str], the ticket ids the release notes list, such as `T1.29` or `GH-313`).
- `company/installed_module.py` `InstalledModule`: `module`, `installed_on` (date), `removed_on` (Optional[date], not before `installed_on`).
- `company/changelog_read_mark.py` `ChangelogReadMark`: `company_id`, `entry_id`, `user_id` (non-empty), `read_at` (datetime).
- `company/company_changelog_entry.py` `CompanyChangelogEntry`: `entry` (ChangelogEntry), `before_installation` (bool, default False), `read` (bool, default False).
- `company/changelog_page.py` `ChangelogPage`: `entries` (List[CompanyChangelogEntry]), `total` (>= 0), `page` (>= 1), `page_size` (`PAGE_SIZE_MIN` 1, `PAGE_SIZE_MAX` 50, default 50), `action_needed_count` (>= 0), `unwritten_releases` (List[ReleaseNote]: releases whose notes exist but whose entries are not written yet, named with their date on the error state of S-F25-28).

### <a id="k03"></a>K03: Tests: roadmap storage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/roadmap/`

**Done when:** `uv run ruff check backend/devops/tests/storage/roadmap` and `uv run ruff format --check backend/devops/tests/storage/roadmap` pass. The tests fail only on imports of the `erp_devops.storage.roadmap` modules named in the brief.

**Brief:**

Write the pytest tests of the roadmap storage of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). `AGENT.md` "Tests": real things, no `unittest.mock`. Use a local stand-in HTTP server for GitHub, a helper class in its own file. A source file that needs several classes gets a folder of its name with `helpers.py` and `conftest.py`. At most five Python files per folder, no `|` unions.

Specifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Indexes and search, Retention, Audit), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (error flows: retry before an error), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md) (lists paged on the server), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).

What K15 writes, under `erp_devops.storage.roadmap`, with exceptions in `erp_devops.storage.roadmap.exceptions` (base `SERoadmapStorageError`):
- `roadmap_item_repository.py` `RoadmapItemRepository(items_path, dropped_retention_days, logger)`. It stores the `RoadmapItem`s (models of K11) in one JSON file: an array of `model_dump(mode="json")`, written atomically through a temporary file and a rename. Methods: `get(ticket) -> Optional[RoadmapItem]`, `save(item)` (inserts or replaces by ticket), and `page(module, horizon, state, page, page_size, now) -> RoadmapPage`. A page is ordered by horizon (now, next, later), then by `changed_at` newest first, and computes the horizon, module and state counts on the filtered rows. It leaves out a dropped item whose `dropped_at` is more than `dropped_retention_days` (90, E-F25-16 Retention) before `now`. A missing file means no item. An unreadable file raises `SERoadmapItemsUnreadableError`. Test it with 10,000 items written to `tmp_path`: the first page of 50 returns within 1 second.
- `roadmap_audit_repository.py` `RoadmapAuditRepository(audit_path, logger)`: `append(event)` adds one JSON line per `RoadmapAuditEvent`, and `events(ticket) -> List[RoadmapAuditEvent]` reads them back in order.
- `github_ticket_reader.py` `GitHubTicketReader(api_url, repository, token, timeout_s, retries, logger)`. `read(reference) -> RoadmapTicket`: for `#<n>` it reads `GET {api_url}/repos/{repository}/issues/{n}` (title, labels' names, state, state_reason). For `GHSA-...` it reads `GET {api_url}/repos/{repository}/security-advisories/{ghsa_id}` (summary as title, state as `advisory_state`). It sends `Authorization: Bearer <token>` only when a token is given. It retries once before an error (BR-F3-32 in UC-F25-25). An unknown ticket raises `SERoadmapTicketNotFoundError`. GitHub unreachable after the retries raises `SERoadmapTicketUnavailableError`. The reader never returns a reporter or an assignee.

### <a id="k04"></a>K04: Tests: changelog storage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/changelog/`

**Done when:** `uv run ruff check backend/devops/tests/storage/changelog` and `uv run ruff format --check backend/devops/tests/storage/changelog` pass. The tests fail only on imports of the `erp_devops.storage.changelog` modules named in the brief.

**Brief:**

Write the pytest tests of the changelog storage of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Real files in `tmp_path`, no mocks, one `Test<Subject>` class per file, at most five Python files per folder, no `|` unions (`AGENT.md`).

Specifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md) ("the changelog and release notes are written by `release.yml` (TKT-26)"), and the release notes layout written by `.github/scripts/releases/release_notes.py` (`ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`): title `# 🚀 SimpleERP v<version>`, a line `**Released:** <YYYY-MM-DD> · **Commit:** ...`, and a `## 🎫 Tickets delivered` table whose first column links each ticket id (`[T1.29](../../tickets/T1.29/EXPLAIN.md)`, or a `GH-<n>` id), or the line `No roadmap ticket was finished in this release.`.

What K16 writes, under `erp_devops.storage.changelog`, with exceptions in `erp_devops.storage.changelog.exceptions` (base `SEChangelogStorageError`). The models come from K12.
- `release_note_repository.py` `ReleaseNoteRepository(release_notes_dir, logger)`. `get(version) -> Optional[ReleaseNote]` reads `<dir>/v<version>/RELEASE_NOTES.md`, and `all() -> List[ReleaseNote]` returns every release, newest first. Test it on files written in that exact layout, including a release with no ticket. A file without its `**Released:**` line raises `SEReleaseNotesUnreadableError`.
- `changelog_entry_repository.py` `ChangelogEntryRepository(entries_path, logger)`. The file is a JSON array of `ChangelogEntry` dumps, written atomically. Methods: `add(entry)` (a duplicate id raises `SEChangelogEntryExistsError`), `get(entry_id)`, and `for_modules(modules, release) -> List[ChangelogEntry]`.
- `installed_module_repository.py` `InstalledModuleRepository(installed_modules_path, logger)`. The file is a JSON object from company id to an array of `InstalledModule` dumps. `for_company(company_id) -> List[InstalledModule]` returns an empty list for an unknown company.
- `changelog_read_mark_repository.py` `ChangelogReadMarkRepository(read_marks_path, logger)`: `mark(read_mark)` (idempotent) and `read_entry_ids(company_id) -> Set[str]`.
A missing file means no data, and an unreadable file raises the `...UnreadableError` of its repository.

### <a id="k05"></a>K05: Tests: roadmap service (BR-F25-18 and the item lifecycle)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/roadmap/`

**Done when:** `uv run ruff check backend/devops/tests/service/roadmap` and `uv run ruff format --check backend/devops/tests/service/roadmap` pass. The tests fail only on imports of the `erp_devops` modules this plan creates.

**Brief:**

Write the pytest tests of the roadmap business rules of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Use real repositories on `tmp_path` and the local GitHub stand-in pattern of K03, kept in your own helper files under this folder: no mocks. Fix the clock by passing `now` or a clock argument. One `Test<Subject>` class per file, a folder per source file that needs several classes, at most five Python files per folder (`AGENT.md`).

Specifications: BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Lifecycle, Audit, Retention), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).

What K19 writes, under `erp_devops.service.roadmap`, with exceptions in `erp_devops.service.roadmap.exceptions` (base `SERoadmapError`):
- `roadmap_eligibility.py` `RoadmapEligibility(rules)`. `check(ticket: RoadmapTicket)` refuses with `SERoadmapTicketNotApprovedError` a ticket that still carries the `approval_label`. It refuses with `SERoadmapTicketPrivateError`: a ticket closed with the `declined_state_reason`; an advisory whose `advisory_state` is not the `disclosed_advisory_state`; and a ticket with a label of `health_data_labels`. It returns normally for an approved, open or completed issue and for a published advisory.
- `roadmap_publisher.py` `RoadmapPublisher(items, audit, reader, eligibility, logger)`. `publish(publication, maintainer, now)` refuses as above (AC1, AC3 and AC5 of TICKET.md), refuses a ticket already on the roadmap, and creates a `planned` item owned by the maintainer. `reword(ticket, reword, maintainer, now)`. `move(ticket, move, maintainer, now)` needs a reason. `drop(ticket, drop, maintainer, now)` needs a reason, and is allowed from planned or in progress. `start(ticket, maintainer, now)` goes from planned to in progress. Each change writes one `RoadmapAuditEvent` with the maintainer and the time. A transition outside the lifecycle raises `SERoadmapTransitionRefusedError`, and an unknown ticket raises `SERoadmapItemNotFoundError`. Shipped and dropped items are final: no reword, move or start.
- `roadmap_reader.py` `RoadmapReader(items, page_size_max, logger)`: `page(module, horizon, state, page, page_size, now) -> RoadmapPage` and `item(ticket) -> PublicRoadmapItem`. Assert that no page or item holds the owner or any reporter (BR-F25-18).
- `roadmap_shipping_service.py` `RoadmapShippingService(items, audit, release_notes, logger)`. `ship(version, maintainer, now) -> List[RoadmapItem]` reads the release notes of `version`, moves each in-progress item whose ticket the notes list (`GH-<n>` for `#<n>`) to `shipped` with `shipped_in` = version, and audits it (AC4). Unknown release notes raise `SERoadmapReleaseNotFoundError`. Running it again changes nothing.

### <a id="k06"></a>K06: Tests: changelog service (BR-F25-21)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/changelog/`

**Done when:** `uv run ruff check backend/devops/tests/service/changelog` and `uv run ruff format --check backend/devops/tests/service/changelog` pass. The tests fail only on imports of the `erp_devops` modules this plan creates.

**Brief:**

Write the pytest tests of the module changelog business rules of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Use real repositories on `tmp_path` (files in the formats of K04's brief, and release notes in the layout of `.github/scripts/releases/release_notes.py`, written by `ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`) and a fixed `now`. No mocks, one `Test<Subject>` class per file, at most five Python files per folder (`AGENT.md`).

Specifications: BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (step 5: a shipped item appears in the changelog), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).

What K20 writes, under `erp_devops.service.changelog`, with exceptions in `erp_devops.service.changelog.exceptions` (base `SEChangelogError`):
- `changelog_reader.py` `ChangelogReader(entries, installed_modules, read_marks, release_notes, roadmap_items, page_size_max, logger)`. `page(company_id, module, release, page, page_size) -> ChangelogPage`, tested for these cases:
  - (a) Only entries of the company's installed modules are listed, counted or summarised. An entry for manufacturing in 3.5.0 never shows for a company without manufacturing, and is not in `total` or `action_needed_count` (AC2, UC-F25-28 criterion 1).
  - (b) Entries are ordered newest release first, breaking and action-needed entries at the top, and flagged (AC6).
  - (c) A module installed after a release shows its older entries with `before_installation` True (AC7).
  - (d) A module removed (`removed_on` set) leaves the list (BR-F25-21 examples).
  - (e) The entries are completed by the shipped roadmap items (`state` shipped, `shipped_in` = release, module installed) as `new` entries whose text is the item's plain-words title and whose `ticket` is set (AC4). The release date comes from the release notes.
  - (f) `read` is True for entries the company marked as read.
  - (g) Release notes whose release has no entry at all are listed in `unwritten_releases`.
  - (h) An unknown module filter gives an empty page, not an error.
  - (i) The first page of 10,000 entries returns within 1 second.
- `changelog_writer.py` `ChangelogWriter(entries, logger)`: `write(entry)` adds a maintainer's plain-words entry, and a duplicate raises `SEChangelogEntryDuplicateError`.
- `changelog_read_marker.py` `ChangelogReadMarker(entries, installed_modules, read_marks, logger)`. `mark(company_id, entry_id, user_id, now)` marks an entry of an installed module as read. An entry of a module not installed, or an unknown entry, raises `SEChangelogEntryNotFoundError`, so that it never reveals the module (BR-F25-21).

### <a id="k07"></a>K07: Tests: roadmap API and its configuration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/roadmap/`
- `backend/devops/tests/models/config/roadmap/`
- `backend/devops/tests/conf/test_roadmap_conf.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the three paths of this task. The tests fail only on imports or routes this plan creates.

**Brief:**

Write the pytest tests of the roadmap HTTP API and its configuration in the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Build the application with `erp_devops.api.app_factory.AppFactory.create()` (T1.06) from a working folder in `tmp_path` that holds a `conf/` copied from `backend/devops/conf/` with its paths pointed at `tmp_path`, the way `backend/platform/tests/api/` does. Use FastAPI's `TestClient`, a local GitHub stand-in server (own helper file) and the company and user headers of `erp_context`'s `ContextConfig`. No mocks (`AGENT.md`).

Specifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (API exposure: a public read-only feed; writing needs the maintainer's role), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md) (Error state: a refused item shows that its ticket lacks the approval label or is private), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md).

Endpoints K23 writes:
- Public, needing no company context: `GET /v1/roadmap/items?module=&horizon=&state=&page=&page_size=` returns a `RoadmapPage`, and `GET /v1/roadmap/items/{number}` returns a `PublicRoadmapItem`. The JSON never holds `owner` or a reporter. The first page of 10,000 items answers within 1 second.
- Maintainer actions, checked by `erp_context`'s `RightsGuard` (actions `roadmap.publish`, `roadmap.change`, `releases.ship`):
  - `POST /v1/roadmap/items` with a `RoadmapPublication` answers 201 with the item;
  - `PATCH /v1/roadmap/items/{number}` with a `RoadmapReword`;
  - `POST /v1/roadmap/items/{number}/move` with a `RoadmapMove`;
  - `POST /v1/roadmap/items/{number}/drop` with a `RoadmapDrop`;
  - `POST /v1/roadmap/items/{number}/start`;
  - `POST /v1/releases/{version}/ship`.
- Refusals are problem+json (D122) with the error codes K17 adds to `conf/catalogs/error_codes.yaml`: `roadmap.ticket_not_approved`, `roadmap.ticket_private`, `roadmap.transition_refused`, `roadmap.item_not_found`, `roadmap.item_exists`, `roadmap.release_not_found`, `roadmap.ticket_unavailable`. Test that a ticket still carrying `needs-maintainer-approval` is refused (AC3), an undisclosed advisory is refused (AC5), and a user without the right is refused.

Configuration: test `RoadmapConfig` of `erp_devops.models.config.roadmap.roadmap_config` (K17) with the six model tests in `tests/models/config/roadmap/`. Its fields, with these defaults:
- `items_path` `data/roadmap/items.json`;
- `audit_path` `data/roadmap/audit.jsonl`;
- `rules_path` `conf/catalogs/roadmap_rules.yaml`;
- `github_api_url` `https://api.github.com`;
- `github_repository` `gpbcom/SimpleERP`;
- `github_token_key` `devops/github-token`;
- `github_timeout_s` 10;
- `github_retries` 1;
- `dropped_retention_days` 90;
- `page_size` 50.
In `tests/conf/test_roadmap_conf.py`, test that `conf/app.yaml` holds a `roadmap` section with every default written out, that `public_paths` includes `/v1/roadmap/items`, and that `conf/catalogs/roadmap_rules.yaml` loads as `RoadmapRules`.

### <a id="k08"></a>K08: Tests: changelog API and its configuration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/changelog/`
- `backend/devops/tests/models/config/changelog/`
- `backend/devops/tests/conf/test_changelog_conf.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the three paths of this task. The tests fail only on imports or routes this plan creates.

**Brief:**

Write the pytest tests of the module changelog HTTP API and its configuration in the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Build the application with `AppFactory.create()` from a `tmp_path` working folder holding a copy of `backend/devops/conf/` with its data paths pointed at `tmp_path`. Use `TestClient` and the company and user headers of `erp_context`'s `ContextConfig`. No mocks (`AGENT.md`).

Specifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md) (API exposure: a feed filtered by the company's installed modules; maintainers write the entries), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).

Endpoints K24 writes, all needing a company context:
- `GET /v1/changelog?module=&release=&page=&page_size=` returns the company's `ChangelogPage`. It holds only the installed modules (AC2), breaking entries first and flagged (AC6), and older entries marked `before_installation` (AC7). The first page of 10,000 entries answers within 1 second. A request without a company is refused by `erp_context`.
- `POST /v1/changelog/entries/{entry_id}/read` returns the `ChangelogReadMark`. It is the administrator's action `changelog.mark_read`, and it answers 404 for an entry of a module not installed.
- `POST /v1/changelog/entries` with a `ChangelogEntry` is the maintainer's action `changelog.write`. It answers 201, and 409 for a duplicate id.
Problem codes: `changelog.entry_not_found`, `changelog.entry_exists`.

Configuration: the six model tests of `ChangelogConfig` of `erp_devops.models.config.changelog.changelog_config` (K17), in `tests/models/config/changelog/`. Its fields, with these defaults:
- `entries_path` `data/changelog/entries.json`;
- `installed_modules_path` `data/changelog/installed_modules.json`;
- `read_marks_path` `data/changelog/read_marks.json`;
- `release_notes_dir` `data/releases`;
- `page_size` 50.
In `tests/conf/test_changelog_conf.py`, test that `conf/app.yaml` holds a `changelog` section with every default written out.

### <a id="k09"></a>K09: Playwright tests: S-F25-25, S-F25-L16 and S-F25-28 in every state

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13), [K14](#k14), [K21](#k21), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/roadmap/public-roadmap.e2e.ts`
- `frontend/devops/e2e/roadmap/roadmap-items.e2e.ts`
- `frontend/devops/e2e/changelog/module-changelog.e2e.ts`
- `frontend/devops/e2e/fixtures/`
- `frontend/devops/e2e/playwright.config.ts`
- `frontend/devops/e2e/tsconfig.json`

**Done when:** Every file listed exists. Each state named in the brief has its own `test(` in its spec file (`grep -c "test("` on each file counts at least the states listed). `pnpm exec eslint frontend/devops/e2e` passes once K13 installed the app's dependencies.

**Brief:**

Write the Playwright tests of the three screens of T1.29 in `frontend/devops/e2e/` (TKT-21). They run against the real images started by `compose.e2e.yaml` (`AGENT.md` "Front ends"), never a dev server.

If `e2e/playwright.config.ts` and `e2e/tsconfig.json` do not exist yet, create them on the model of `frontend/backoffice/e2e/`. If they exist, change them only to add what is missing:
- `baseURL` from `ERP_E2E_DEVOPS_BASE_URL`, defaulting to `http://localhost:8081`, the port K14 publishes;
- a desktop project (1440x900) and a phone project (390x844), each light and dark.
AC8 of TICKET.md: both screens pass on a phone width.

Specifications:
- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)
- BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)
- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)
- the HTML mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/`: `07-roadmap-beta-and-credits/`, `lists/`, `states/` and `states/u09-customer/`, `states/u47-simpleerp-maintainer/`.

Write one test per state, asserting the texts, landmarks and controls each mock-up shows (role and name selectors, no pixel compare). Produce loading, error and offline with `page.route` (delay, a problem+json answer, `context.setOffline`) against the real image. Then check accessibility: keyboard reach, states announced, never colour alone.

`public-roadmap.e2e.ts`, S-F25-25:
- normal, U09 phone (`1-public-roadmap-phone.html`): NOW, NEXT and LATER headings with counts, items as cards with module and status badge, the module filter on top, and the statement of intent;
- normal, U47 desktop (`1-public-roadmap-desktop.html`): New item, and Publish, Move and Drop on items;
- empty (`states/s-f25-25-public-roadmap-empty-phone.html`): "No item published yet" with the link to the declined requests;
- loading (`...-loading-phone.html`);
- error: the D122 pattern, and a refused publication saying the ticket lacks the approval label or is private;
- read-only (`...-read-only-phone.html`): values, no action;
- offline (`...-offline-phone.html`): the last roadmap read, with its date;
- the entity states Planned, In progress, Shipped and Dropped (with its reason), for U09 phone and U47 desktop and phone, from the `states/u09-customer/` and `states/u47-simpleerp-maintainer/` mock-ups;
- the module filter;
- no reporter or owner name anywhere on the page (BR-F25-18).

`roadmap-items.e2e.ts`, S-F25-L16:
- listed, U09 and U47, phone and desktop (`lists/s-f25-l16-*.html`), with the KPI strip and facets;
- loading;
- filtered: chips and result count;
- no result: "Nothing matches these filters" with Clear filters;
- empty;
- selected: the bulk bar for U47;
- error: Retry;
- owner never a column.

`module-changelog.e2e.ts`, S-F25-28:
- normal, U07 desktop (`07-roadmap-beta-and-credits/u07-administrator/4-module-changelog-desktop.html`): releases newest first, the breaking payroll entry at the top with Action needed and Open (AC6), and Mark as read;
- normal, U01 phone (`u01-employee/4-module-changelog-phone.html`): one column;
- empty (`states/s-f25-28-module-changelog-empty-desktop.html`): "Nothing changed yet in your modules" with the roadmap link;
- loading;
- error: a release not yet written, named with its date;
- read-only;
- offline: the last changelog read with its date, and Mark as read waiting for the network;
- the manufacturing entry of 3.5.0 never shown (AC2);
- a module installed after 3.4.0 shown "before installation" (AC7);
- a shipped roadmap item listed in its release (AC4).

Seed data in `e2e/fixtures/data/`, mounted by K14 as the devops service's `data/` folder, with the values of the mock-ups:
- `roadmap/items.json`: a JSON array of `RoadmapItem` dumps with fields `ticket`, `title`, `module`, `horizon` (now, next or later), `reason`, `state` (planned, in_progress, shipped or dropped), `owner`, `published_at`, `changed_at`, `dropped_at`, `shipped_in`;
- `roadmap/audit.jsonl`, empty;
- `changelog/entries.json`: `ChangelogEntry` with `id`, `release`, `released_on`, `module`, `kind` (new, changed or breaking), `text`, `why`, `what_to_do`, `action_needed`, `action_link`, `ticket`;
- `changelog/installed_modules.json`: company id to `[{module, installed_on, removed_on}]`;
- `changelog/read_marks.json`: `[]`;
- `releases/v3.4.0/RELEASE_NOTES.md` and `releases/v3.5.0/RELEASE_NOTES.md`, in the layout of `.github/scripts/releases/release_notes.py`, written by `ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`.
Shared helpers go in `e2e/fixtures/test.ts`: the company and user context headers that `erp_context` reads, and the routes.

### <a id="k10"></a>K10: Vitest tests: devops API clients, offline store and grouping

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/`

**Done when:** Every file listed exists. `pnpm exec eslint frontend/devops/tests` passes once K13 installed the app's dependencies. The tests fail only on imports of the `src/` modules K18 creates.

**Brief:**

Write the Vitest unit tests of the front-end logic of `frontend/devops` for the screens of T1.29, on the model of `frontend/backoffice/tests/`:
- `tests/api/standInDevops.ts`: a local stand-in HTTP server, as `tests/api/standInPlatform.ts` does, so no mocks;
- `tests/setup.ts`: created if absent.

Specifications:
- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (error flows: retry first, then D122)
- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)

What K18 writes, under `frontend/devops/src/`:
- `api/roadmapClient.ts`:
  - `fetchRoadmap({module, horizon, state, page, pageSize})` calls `GET /v1/roadmap/items`;
  - `fetchRoadmapItem(number)`, then `publishItem`, `rewordItem`, `moveItem`, `dropItem` and `startItem` call the endpoints of K07's brief;
  - each call retries once before it rejects with a refusal in the D122 shape.
- `api/changelogClient.ts`: `fetchChangelog({module, release, page, pageSize})` calls `GET /v1/changelog`, and `markRead(entryId)` calls `POST /v1/changelog/entries/{id}/read`.
- `stores/lastRead.ts`: a Pinia store that keeps the last roadmap and changelog pages read, with the date, in `localStorage`, and gives them back offline (the Offline states). A mark as read made offline waits and is sent when the network returns.
- `roadmap/groupByHorizon.ts`: groups a page's items under Now, Next and Later, in that order, with the counts of the page.
Also test that no client or store keeps an `owner` field (BR-F25-18).

### <a id="k11"></a>K11: Roadmap models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K15](#k15), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/roadmap/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/models/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/roadmap -n 2` passes.

**Brief:**

Write the roadmap models of the `devops` service under `backend/devops/src/erp_devops/models/roadmap/`, exactly as the tests of K01 (`backend/devops/tests/models/roadmap/`) and K01's brief describe:
- `enums/`: `RoadmapHorizon`, `RoadmapItemState` and `RoadmapAction`, `StrEnum` with `@unique`, re-exported by `enums/__init__.py`;
- `items/`: `RoadmapItem`, `PublicRoadmapItem`, `RoadmapPage`;
- `tickets/`: `RoadmapTicket`, and `RoadmapRules`, a `YamlCatalog` subclass of `erp_models.catalogs.yaml_catalogs.yaml_catalog`;
- `audit/`: `RoadmapAuditEvent`;
- `commands/`: `RoadmapPublication`, `RoadmapMove`, `RoadmapDrop`, `RoadmapReword`;
- `exceptions/`, in sub-folders per model so that no folder holds more than five Python files, re-exported by a sorted `__all__`.

Specifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

Rules (`AGENT.md`):
- one class per file, named after it;
- every field has `Field(description=...)` and a `validate_<field>` with `mode="before"` raising its own `SE<Model>Invalid<Field>`;
- `None` becomes the default; reject `bool` for numbers; strip strings and reject empty ones;
- cross-field rules go in `@model_validator(mode="after")`;
- `extra="forbid"`, and `frozen=True` for `RoadmapItem` and `PublicRoadmapItem`;
- bounds as `ClassVar` `<FIELD>_MIN` and `<FIELD>_MAX`;
- Google docstrings, no logging in models, `Optional`, `List` and `Dict` from `typing`, never `|`;
- messages read `Invalid <field>: {value!r}.` then `Must be ...` (the `exception-and-log-messages` skill).
If a test is wrong (a wrong import or call), hand off and report it in `blocked_by` (TKT-19).

### <a id="k12"></a>K12: Changelog models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/changelog/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/models/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/changelog -n 2` passes.

**Brief:**

Write the module changelog models of the `devops` service under `backend/devops/src/erp_devops/models/changelog/`, exactly as the tests of K02 (`backend/devops/tests/models/changelog/`) and K02's brief describe:
- `enums/changelog_entry_kind.py` `ChangelogEntryKind`;
- `feed/`: `ChangelogEntry` (frozen; a breaking entry always needs an action) and `ReleaseNote`;
- `company/`: `InstalledModule`, `ChangelogReadMark`, `CompanyChangelogEntry` and `ChangelogPage`;
- `exceptions/`, in sub-folders per model, re-exported by a sorted `__all__`.

Specifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

Rules (`AGENT.md`): one class per file; at most five Python files per folder; `Field(description=...)` and `validate_<field>` (`mode="before"`) with its own `SE` exception; `extra="forbid"`; no logging; never `|` unions; Google docstrings; British English. Report a wrong test in `blocked_by` (TKT-19).

### <a id="k13"></a>K13: frontend/devops app scaffold and routes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K09](#k09), [K10](#k10) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/package.json`
- `frontend/devops/index.html`
- `frontend/devops/vite.config.ts`
- `frontend/devops/tsconfig.json`
- `frontend/devops/tsconfig.app.json`
- `frontend/devops/tsconfig.node.json`
- `frontend/devops/tsconfig.vitest.json`
- `frontend/devops/eslint.config.js`
- `frontend/devops/Dockerfile`
- `frontend/devops/nginx.conf`
- `frontend/devops/src/main.ts`
- `frontend/devops/src/App.vue`
- `frontend/devops/src/env.d.ts`
- `frontend/devops/src/app/createDevopsApp.ts`
- `frontend/devops/src/i18n/createDevopsI18n.ts`
- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/router/createDevopsRouter.ts`
- `frontend/devops/src/locales/en.json`
- `frontend/devops/src/locales/fr.json`
- `frontend/devops/src/views/roadmap/PublicRoadmapView.vue`
- `frontend/devops/src/views/roadmap/RoadmapItemsView.vue`
- `frontend/devops/src/views/changelog/ModuleChangelogView.vue`
- `pnpm-workspace.yaml`
- `pnpm-lock.yaml`

**Done when:** `pnpm install` succeeds. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. `docker build -f frontend/devops/Dockerfile .` builds.

**Brief:**

Make sure the DevOps console front end `frontend/devops` exists and routes the three screens of T1.29.

If no earlier ticket (T1.09, T1.24, T1.28) has created it, create it on the model of `frontend/backoffice/`:
- package `@simpleerp/devops` (the `@simpleerp` scope is required), Vue 3, TypeScript, Vite, Pinia, vue-router;
- the shared `@simpleerp/tokens`, `@simpleerp/ui`, `@simpleerp/i18n` and `@simpleerp/api-client`, at the same pinned versions as the backoffice;
- the `lint`, `typecheck` and `test` scripts as the backoffice has them;
- a multi-stage `Dockerfile` built from the repository root, serving on 8080 through `nginx.conf`, which proxies `/v1/` to the `devops` service at `http://devops:8000`;
- `frontend/devops` added to `pnpm-workspace.yaml`, then `pnpm install` run to update `pnpm-lock.yaml`.
If the app exists, change only what is missing.

Routes:
- `/roadmap`: `PublicRoadmapView`, S-F25-25, public, needing no sign-in;
- `/roadmap/items`: `RoadmapItemsView`, S-F25-L16;
- `/changelog`: `ModuleChangelogView`, S-F25-28.
Write the three views as placeholder components that K21 and K22 replace. In `src/locales/en.json` and `fr.json`, write every text of the three screens, taken from the mock-ups. The view tasks change no locale file, so every key must be here.

Specifications:
- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md)
- the mock-ups of `docs/specs/04-ux/mockups/src/f25-devops-agents/`, for the texts.
The tests to make runnable are those of K09 (`e2e/`) and K10 (`tests/`).

### <a id="k14"></a>K14: compose.e2e.yaml: the devops service and front end with the e2e data

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K09](#k09) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `compose.e2e.yaml`

**Done when:** `ERP_IMAGE_PREFIX=x ERP_IMAGE_TAG=y docker compose -f compose.e2e.yaml config --quiet` exits 0. `uv run pytest tests/ci -n 2` passes.

**Brief:**

Add the DevOps service and its front end to `compose.e2e.yaml`, so that the Playwright tests of K09 run against the real images (`AGENT.md` "Front ends", TKT-21):
- A `devops` service: image `${ERP_IMAGE_PREFIX}-devops:${ERP_IMAGE_TAG}`, built from `backend/devops/Dockerfile` (T1.06), context `.`, published on `${ERP_DEVOPS_PORT:-8001}:8000`. It has a healthcheck on its health route, as `platform` does. It mounts `./frontend/devops/e2e/fixtures/data` (K09's seed data) as the `data/` folder of the service's working directory in the image, read-write, since marking as read writes to it.
- A `devops-web` service: image `${ERP_IMAGE_PREFIX}-devops-web:${ERP_IMAGE_TAG}`, built from `frontend/devops/Dockerfile` (K13), published on `${ERP_DEVOPS_WEB_PORT:-8081}:8080`, with a `depends_on` on `devops` being healthy and the healthcheck of `backoffice`.
Read the Dockerfile T1.06 wrote for the working directory and the health route. Keep the existing services unchanged, and keep the header comment true.

Specifications: S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k15"></a>K15: Roadmap storage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K11](#k11) | [K19](#k19), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/roadmap/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/storage/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/storage/roadmap -n 2` passes.

**Brief:**

Write the roadmap storage of the `devops` service under `backend/devops/src/erp_devops/storage/roadmap/`, exactly as the tests of K03 (`backend/devops/tests/storage/roadmap/`) and K03's brief describe:
- `RoadmapItemRepository`: one JSON file written atomically, server-side paging with counts, and the 90-day removal of dropped items;
- `RoadmapAuditRepository`: JSON lines;
- `GitHubTicketReader`: GitHub's REST API for an issue or a security advisory, through `httpx` if T1.06's `pyproject.toml` already has it, otherwise the standard library's `urllib`, adding no new dependency; one retry before an error;
- `exceptions/`, with base `SERoadmapStorageError`.
Storage only reads and writes, and holds no business rule (`AGENT.md` Layout). The reader never returns a reporter or an assignee (BR-F25-18).

Specifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).

Rules (`AGENT.md`):
- the logger is the last constructor argument, with lazy log arguments; `ERROR` just before each raise; `raise ... from error`;
- never log the token or a typed value;
- files opened with `encoding="utf-8"`;
- one class per file, at most five Python files per folder, banners, sync methods before async ones, Google docstrings, never `|`.
Report a wrong test in `blocked_by` (TKT-19).

### <a id="k16"></a>K16: Changelog storage: release notes, entries, installed modules, read marks

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K12](#k12) | [K19](#k19), [K20](#k20), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/changelog/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/storage/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/storage/changelog -n 2` passes.

**Brief:**

Write the changelog storage of the `devops` service under `backend/devops/src/erp_devops/storage/changelog/`, exactly as the tests of K04 (`backend/devops/tests/storage/changelog/`) and K04's brief describe:
- `ReleaseNoteRepository`: parses `<release_notes_dir>/v<version>/RELEASE_NOTES.md` in the layout `.github/scripts/releases/release_notes.py` writes (`ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`): the version from the title, the date from `**Released:**`, and the ticket ids from the `🎫 Tickets delivered` table;
- `ChangelogEntryRepository`, `InstalledModuleRepository` and `ChangelogReadMarkRepository`: JSON files written atomically;
- `exceptions/`, with base `SEChangelogStorageError`.
Storage holds no business rule: the installed-modules filter and the ordering belong to K20's service.

Specifications: Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md) ("the changelog and release notes are written by `release.yml` (TKT-26)"), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md).

Rules (`AGENT.md`): logging as `AGENT.md` says (`ERROR` before raising, lazy arguments); `encoding="utf-8"`; one class per file; at most five Python files per folder; never `|`; Google docstrings. Report a wrong test in `blocked_by` (TKT-19).

### <a id="k17"></a>K17: Configuration: roadmap and changelog sections, rules and error catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K08](#k08), [K11](#k11), [K12](#k12) | [K19](#k19), [K20](#k20), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/config/`
- `backend/devops/conf/app.yaml`
- `backend/devops/conf/catalogs/roadmap_rules.yaml`
- `backend/devops/conf/catalogs/error_codes.yaml`

**Done when:** `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes.

**Brief:**

Add the configuration of the roadmap and the module changelog to the `devops` service:
- `erp_devops/models/config/roadmap/roadmap_config.py` `RoadmapConfig` and `erp_devops/models/config/changelog/changelog_config.py` `ChangelogConfig`, with their exceptions in sub-folders. Fields and defaults as in K07's and K08's briefs, with `validate_default=True` and `extra="forbid"`, and the bounds as `ClassVar`s (`PAGE_SIZE_MAX` 50).
- Both sections added to the service's configuration model, which T1.06 wrote in `models/config/` (expected `devops_config.py`), as `roadmap` and `changelog`, each defaulting to its own defaults.
- `conf/app.yaml`: the `roadmap` and `changelog` sections with every default written out, and `/v1/roadmap/items` added to `public_paths` (the public feed of UC-F25-25).
- `conf/catalogs/roadmap_rules.yaml`, loaded by `RoadmapRules` (K11):
  - `approval_label: needs-maintainer-approval` (D434);
  - `declined_state_reason: not_planned`;
  - `disclosed_advisory_state: published`;
  - `health_data_labels: [health-data]`, an assumption to be confirmed: no specification names that label.
- `conf/catalogs/error_codes.yaml`: the problem codes listed in K07's and K08's briefs, each with its D122 title, detail and action in plain words. `roadmap.ticket_not_approved` says the ticket lacks the maintainers' approval label. `roadmap.ticket_private` says it is private.
The GitHub token is never in configuration: only the secret store entry's name `github_token_key` is.

Specifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Retention: 90 days), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md) (first 50), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md).
The tests are K07's and K08's under `tests/models/config/` and `tests/conf/`. T1.06's own configuration tests must keep passing.

### <a id="k18"></a>K18: Front end: devops API clients, last-read store and horizon grouping

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K10](#k10), [K13](#k13) | [K21](#k21), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/`
- `frontend/devops/src/stores/`
- `frontend/devops/src/roadmap/`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass.

**Brief:**

Write the front-end logic of the roadmap and the changelog in `frontend/devops/src/`, exactly as the Vitest tests of K10 (`frontend/devops/tests/`) and K10's brief describe:
- `api/roadmapClient.ts` and `api/changelogClient.ts`, on `@simpleerp/api-client` as `frontend/backoffice/src/api/platform/platformClient.ts` uses it, with one retry before a refusal in the D122 shape;
- `stores/lastRead.ts`: Pinia, keeping the last pages read with their date for the Offline states, and queuing a mark as read made offline;
- `stores/roadmap.ts` and `stores/changelog.ts`: the screens' state (filters, page, loading, error, refusal);
- `roadmap/groupByHorizon.ts`.
The endpoints are those of K07's and K08's briefs: `/v1/roadmap/items`, `/v1/roadmap/items/{number}` with `/move`, `/drop` and `/start`, `/v1/releases/{version}/ship`, `/v1/changelog` and `/v1/changelog/entries/{id}/read`. No store or client keeps an owner or a reporter (BR-F25-18).

Specifications:
- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)
Report a wrong test in `blocked_by` (TKT-19).

### <a id="k19"></a>K19: Roadmap service: BR-F25-18 eligibility, publication lifecycle, audit, shipping

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K15](#k15), [K16](#k16), [K17](#k17) | [K23](#k23), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/roadmap/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/service/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/service/roadmap -n 2` passes.

**Brief:**

Write the roadmap business rules of the `devops` service under `backend/devops/src/erp_devops/service/roadmap/`, exactly as the tests of K05 (`backend/devops/tests/service/roadmap/`) and K05's brief describe:
- `RoadmapEligibility`: BR-F25-18 from `RoadmapRules`, refusing a ticket that is pending approval, declined, an undisclosed advisory or health data;
- `RoadmapPublisher`: publish, reword, move (with a reason), drop (with a reason), start, along the E-F25-16 lifecycle, auditing every change with the maintainer and the time;
- `RoadmapReader`: public pages and items, never with owner or reporter;
- `RoadmapShippingService`: the release notes of a version move its in-progress items to Shipped (AC4), and running it again changes nothing;
- `exceptions/`, with base `SERoadmapError`, re-exported.
The service imports storage (K15, K16) and models (K11, K17) only, never `api`.

Specifications: BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).

Rules (`AGENT.md`):
- use `match`/`case` on the enums;
- every method logs (`INFO` for what was done, `DEBUG` for decisions, `ERROR` just before each raise), with lazy arguments, and never logs a reporter;
- one class per file, at most five Python files per folder;
- classes that share a method name share a base class;
- never `|`.
Report a wrong test in `blocked_by` (TKT-19).

### <a id="k20"></a>K20: Changelog service: BR-F25-21 installed modules only, ordering, read marks

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K15](#k15), [K16](#k16), [K17](#k17) | [K27](#k27), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/changelog/`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/service/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/service/changelog -n 2` passes.

**Brief:**

Write the module changelog business rules of the `devops` service under `backend/devops/src/erp_devops/service/changelog/`, exactly as the tests of K06 (`backend/devops/tests/service/changelog/`) and K06's brief describe:
- `ChangelogReader`:
  - only the company's installed modules are listed, counted or summarised (BR-F25-21);
  - newest release first, breaking and action-needed entries at the top (AC6);
  - `before_installation` for older entries of a module installed later (AC7);
  - removed modules leave the list;
  - shipped roadmap items of a release become plain-words entries of their module (AC4);
  - `read` comes from the read marks;
  - `unwritten_releases` lists the releases with notes but no entry;
  - pages are made on the server.
- `ChangelogWriter`: maintainers' plain-words entries (BR-F25-09).
- `ChangelogReadMarker`: an entry of a module not installed answers as not found, so the module is never revealed.
- `exceptions/`, with base `SEChangelogError`, re-exported.
The service imports storage (K15, K16) and models only.

Specifications: BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).

Rules (`AGENT.md`): logging at each level that applies, with lazy arguments; one class per file; at most five Python files per folder; never `|`; Google docstrings. Report a wrong test in `blocked_by` (TKT-19).

### <a id="k21"></a>K21: Front end: Public roadmap (S-F25-25) and Roadmap items list (S-F25-L16)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K09](#k09), [K18](#k18) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/roadmap/PublicRoadmapView.vue`
- `frontend/devops/src/views/roadmap/RoadmapItemsView.vue`
- `frontend/devops/src/components/roadmap/`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass. The Playwright tests of `frontend/devops/e2e/roadmap/` pass against the images of `compose.e2e.yaml` once K23 and K24 are integrated.

**Brief:**

Build the screens S-F25-25 Public roadmap and S-F25-L16 Roadmap items in `frontend/devops`, replacing K13's placeholder views. Use the stores and clients of K18, the components of `@simpleerp/ui` (C-01 Button, C-02 Form field, C-03 Data table, C-15 Facet panel, C-16 KPI strip, C-09 Chart) and the design tokens.

S-F25-25:
- items grouped NOW, NEXT and LATER with counts, the module filter, the status badges Planned, In progress, Shipped and Dropped (with the reason shown on a moved or dropped item);
- the statement "This is a statement of intent, not a promise of dates.";
- the maintainer actions New item, Publish, Move and Drop, desktop only for editing, with a refusal shown in the D122 pattern saying the ticket lacks the approval label or is private;
- the states empty (with the link to the declined requests), loading placeholders, error, read-only (no action) and offline (the last read, with its date);
- on a phone, one column of cards with the filter on top.

S-F25-L16:
- the KPI strip (count, Planned as needs attention, new this month) and the facets module, horizon and state counted on visible rows, which become a drawer on a phone;
- the columns title, module, horizon, ticket, reason and state, and never the owner;
- the states listed, filtered (chips and count), no result (Clear filters), empty, selected (bulk bar) and error (Retry);
- Open goes to S-F25-25.
No reporter or owner is ever shown (BR-F25-18). Every control is reachable by keyboard, states are announced and never rely on colour alone, and texts come from the locale files of K13.

Specifications:
- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)
- E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md)
- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)
- Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md)
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/07-roadmap-beta-and-credits/u09-customer/1-public-roadmap-phone.html` and `u47-simpleerp-maintainer/1-public-roadmap-desktop.html`, plus `states/s-f25-25-*`, `states/u09-customer/`, `states/u47-simpleerp-maintainer/` and `lists/s-f25-l16-*`.
The Playwright tests to pass are `frontend/devops/e2e/roadmap/` (K09). If a key is missing from the locale files, report it in `blocked_by` for K13 (TKT-19).

### <a id="k22"></a>K22: Front end: Module changelog (S-F25-28)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K09](#k09), [K18](#k18) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/changelog/ModuleChangelogView.vue`
- `frontend/devops/src/components/changelog/`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass. The Playwright tests of `frontend/devops/e2e/changelog/` pass against the images of `compose.e2e.yaml` once K24 is integrated.

**Brief:**

Build the screen S-F25-28 Module changelog ("What changed") in `frontend/devops`, replacing K13's placeholder view. Use the stores and clients of K18 and the `@simpleerp/ui` components C-01, C-02 and C-03:
- the entries of the installed modules grouped by release and date, newest first;
- breaking and action-needed entries at the top with an "Action needed" badge (with a text, never colour alone) and Open the screen;
- the header count "Action needed N", the Module (All installed) and Release filters, Open (what changed, why, what to do) and Mark as read for the administrator;
- entries of a module installed after a release shown "before installation";
- the states empty ("Nothing changed yet in your modules", with the link to the roadmap), loading placeholders, error (a release not yet written, named with its date, from `unwritten_releases`), read-only (no action) and offline (the last changelog read with its date; Mark as read waits for the network);
- on a phone, one column of entries with the administrator's actions reachable from the entry.
A module the company has not installed never appears (BR-F25-21). The screen is keyboard reachable and announces its states, and its texts come from K13's locale files.

Specifications:
- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)
- BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)
- Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md)
- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/07-roadmap-beta-and-credits/u07-administrator/4-module-changelog-desktop.html` and `u01-employee/4-module-changelog-phone.html`, plus `states/s-f25-28-*`.
The Playwright tests to pass are `frontend/devops/e2e/changelog/` (K09). Report a missing locale key in `blocked_by` for K13 (TKT-19).

### <a id="k23"></a>K23: API: roadmap routes (public feed and maintainer actions)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K19](#k19) | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/roadmap/`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/api` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/api -n 2` passes. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Expose the roadmap of the `devops` service over HTTP, as the tests of K07 (`backend/devops/tests/api/v1/roadmap/`) and K07's brief describe:
- a `RoadmapRouter` under `/v1`, in `api/v1/roadmap/`, with its `Depends` providers. It builds `RoadmapReader`, `RoadmapPublisher`, `RoadmapShippingService` and their repositories from `RoadmapConfig`, and `GitHubTicketReader` with the token read from the secret store entry `github_token_key`. When T1.06 gives no secret-store client, the token comes from the environment variable of that name; it is never logged or in configuration.
- The public `GET /v1/roadmap/items` and `GET /v1/roadmap/items/{number}`, answering `RoadmapPage` and `PublicRoadmapItem` with no owner.
- The maintainer routes `POST /v1/roadmap/items`, `PATCH /v1/roadmap/items/{number}`, `POST .../move`, `.../drop`, `.../start` and `POST /v1/releases/{version}/ship`, each checked by `erp_context`'s `RightsGuard` (`roadmap.publish`, `roadmap.change`, `releases.ship`).
- Each service exception mapped to its problem+json code of `conf/catalogs/error_codes.yaml` (K17), in the D122 pattern.
- The router registered in `AppFactory.build()` of T1.06's `api/app_factory.py`, beside the routers it already includes. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count.
The API calls `service` and holds no business rule. It never imports `storage` except through the providers T1.06's pattern allows; if `AGENT.md` forbids that, build the repositories in a service-layer factory.

Specifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).
`AGENT.md` rules apply: layers, one class per file, logging, never `|`. Report a wrong test in `blocked_by` (TKT-19).

### <a id="k26"></a>K26: READMEs: frontend/devops and frontend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K14](#k14), [K21](#k21), [K22](#k22) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/README.md`
- `frontend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.

**Brief:**

Write or update `frontend/devops/README.md` and update `frontend/README.md` to the shape of TKT-29 with the `readme` skill (`.claude/skills/readme/`). Write `frontend/devops/README.md` if T1.29 created the app, and update it if an earlier ticket did.

Cover:
- the screens S-F25-25 Public roadmap, S-F25-L16 Roadmap items and S-F25-28 Module changelog, with their states and the phone layout;
- the business logic: only accepted tickets are shown, no reporter named (BR-F25-18); only installed modules, breaking first (BR-F25-21);
- How it works, with a Mermaid diagram: the views, stores, clients, the devops API through nginx, and the offline last-read store;
- Usage, Testing (Vitest and Playwright against `compose.e2e.yaml`, the `devops` and `devops-web` services on ports 8001 and 8081), Structure, and Related documentation.
Say what is not built yet with its ticket, without inventing anything (TKT-8). Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

Specifications to cite: S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k27"></a>K27: Design pages: the module changelog feed and the roadmap in the DevOps service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K16](#k16), [K19](#k19), [K20](#k20) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/release-and-versioning.md`
- `docs/technical/operations/devops.md`

**Done when:** `grep -n 'T1.29' docs/technical/delivery/release-and-versioning.md docs/technical/operations/devops.md` finds the new paragraphs in both pages. Every link they add resolves.

**Brief:**

Update two design pages of `docs/technical/` (not specifications, which stay read-only).

In [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), add to "Today" how the module changelog of the DevOps service (T1.29) reads what `release.yml` writes (TKT-26):
- the version, the `**Released:**` date and the delivered ticket ids of `docs/releases/v<version>/RELEASE_NOTES.md`;
- `GH-<n>` matched to the roadmap item of issue `#<n>`, which becomes Shipped;
- the maintainers' plain-words entries by module, with breaking changes needing an action (UC-F25-28, BR-F25-21, BR-F25-09).

In [docs/technical/operations/devops.md](docs/technical/operations/devops.md), add to "Today" one paragraph:
- the `devops` service now serves the public roadmap feed and the changelog of the installed modules;
- the front end `frontend/devops` shows S-F25-25, S-F25-L16 and S-F25-28 (UC-F25-25, BR-F25-18).

Link each ID: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md). Use plain British English, no em dashes, and change the "Last reviewed" line.

### <a id="k24"></a>K24: API: changelog routes and the committed OpenAPI document

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K08](#k08), [K20](#k20), [K23](#k23) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/changelog/`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/api` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests -n 2` passes. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Expose the module changelog of the `devops` service over HTTP, as the tests of K08 (`backend/devops/tests/api/v1/changelog/`) and K08's brief describe:
- a `ChangelogRouter` under `/v1`, in `api/v1/changelog/`, with its providers building `ChangelogReader`, `ChangelogWriter` and `ChangelogReadMarker` from `ChangelogConfig` and `RoadmapConfig`;
- `GET /v1/changelog` for the company of the `erp_context` company context;
- `POST /v1/changelog/entries/{entry_id}/read`, the administrator's `changelog.mark_read`;
- `POST /v1/changelog/entries`, the maintainer's `changelog.write`;
- exceptions mapped to `changelog.entry_not_found` and `changelog.entry_exists` (D122);
- the router registered in `AppFactory.build()` (`api/app_factory.py`), beside K23's roadmap router.
Then regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent, so that it holds the roadmap and changelog routes. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count.

Specifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).
`AGENT.md` rules apply. Report a wrong test in `blocked_by` (TKT-19).

### <a id="k25"></a>K25: READMEs: backend/devops and backend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K17](#k17), [K24](#k24) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/README.md`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update the README of `backend/devops` (written by T1.06) and the README of the folder above it, `backend`, to the shape of TKT-29 with the `readme` skill (`.claude/skills/readme/`).

In `backend/devops/README.md`:
- Business logic: the public roadmap of accepted tickets (BR-F25-18: never declined, pending, vulnerability or health-data, no reporter named), and the module changelog of the installed modules only (BR-F25-21: breaking first, before-installation marks), with their IDs.
- How it works: a Mermaid diagram and the steps linked to their files. A maintainer publishes, GitHub is read, eligibility is checked, the item is stored and audited, the release notes of `release.yml` ship it, and the changelog reads the entries, installed modules and read marks.
- Configuration: the `roadmap` and `changelog` sections of `conf/app.yaml`, and the data files and their format.
- The endpoints, Structure and Testing.
Say what is not built yet, with the ticket that brings it, without inventing anything (TKT-8). Then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` and update the parents' status, tree and links.

Specifications to cite: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), DevOps [docs/technical/operations/devops.md](docs/technical/operations/devops.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: roadmap models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/roadmap/"
    ],
    "brief": "Write the pytest tests of the roadmap models of the `devops` service (uv package `devops`, Python package `erp_devops`, created by T1.06 on the model of `backend/platform`). Tests first (TKT-4): the code does not exist yet. Follow `AGENT.md` \"Tests\": one `Test<Subject>` class per file, file names `test_<subject>.py` mirroring the source, no `__init__.py`, at most five Python files per folder (use sub-folders), the six model tests of every model (`test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` parametrised with the specific `SE` exception, `test_rejects_unknown_keys`, `test_round_trip`), no `unittest.mock`, no `|` unions.\n\nSpecifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe models K11 writes, under `erp_devops.models.roadmap`, with exceptions importable from `erp_devops.models.roadmap.exceptions` (one `SEInvalid<Model>Exception` base and one `SE<Model>Invalid<Field>` per field):\n- `enums/roadmap_horizon.py` `RoadmapHorizon` StrEnum: `now`, `next`, `later`. `enums/roadmap_item_state.py` `RoadmapItemState`: `planned`, `in_progress`, `shipped`, `dropped`. `enums/roadmap_action.py` `RoadmapAction`: `published`, `reworded`, `moved`, `dropped`, `started`, `shipped`.\n- `items/roadmap_item.py` `RoadmapItem` (frozen, extra forbid): `ticket` (str `#<number>`), `title` (stripped, 1 to 100 characters), `module` (stripped, non-empty), `horizon` (default `later`), `reason` (Optional[str], default None), `state` (default `planned`), `owner` (non-empty user id), `published_at` and `changed_at` (datetime), `dropped_at` (Optional[datetime]), `shipped_in` (Optional[str], a release version `x.y.z`). Cross-field rules (model validator): a `dropped` item has a `reason` and a `dropped_at`; a `shipped` item has a `shipped_in`; `changed_at` is not before `published_at`.\n- `items/public_roadmap_item.py` `PublicRoadmapItem`: the same fields without `owner` (the hidden field of S-F25-L16; no reporter is ever named, BR-F25-18), and a classmethod `from_item(item)`.\n- `items/roadmap_page.py` `RoadmapPage`: `items` (List[PublicRoadmapItem]), `total` (int >= 0), `page` (>= 1), `page_size` (`PAGE_SIZE_MIN` 1, `PAGE_SIZE_MAX` 50, default 50, the first 50 of S-F25-L16), `horizon_counts`, `module_counts`, `state_counts` (Dict[str, int], counts >= 0).\n- `tickets/roadmap_ticket.py` `RoadmapTicket`, the facts read about the ticket behind an item: `reference` (`#<number>` or a GitHub advisory id `GHSA-xxxx-xxxx-xxxx`), `title`, `labels` (List[str]), `state` (`open` or `closed`), `state_reason` (Optional[str]), `advisory_state` (Optional[str], set only for an advisory). It never holds a reporter.\n- `tickets/roadmap_rules.py` `RoadmapRules`, a `YamlCatalog` (`erp_models.catalogs.yaml_catalogs.yaml_catalog`): `approval_label` (default `needs-maintainer-approval`, D434), `declined_state_reason` (default `not_planned`), `disclosed_advisory_state` (default `published`), `health_data_labels` (List[str], non-empty strings), with its `UNREADABLE` exception; test `load` on a file written in `tmp_path` and on a missing file.\n- `audit/roadmap_audit_event.py` `RoadmapAuditEvent`: `ticket`, `action` (RoadmapAction), `maintainer` (non-empty user id), `at` (datetime), `detail` (Optional[str]).\n- `commands/roadmap_publication.py` `RoadmapPublication` (`ticket`, `title`, `module`, `horizon`), `commands/roadmap_move.py` `RoadmapMove` (`horizon`, `reason` required, non-empty), `commands/roadmap_drop.py` `RoadmapDrop` (`reason` required), `commands/roadmap_reword.py` `RoadmapReword` (`title`).\nAlso test each enum's members, and that `bool` is refused where a number is expected.",
    "done_when": "`uv run ruff check backend/devops/tests/models/roadmap` and `uv run ruff format --check backend/devops/tests/models/roadmap` pass. `uv run --package devops pytest backend/devops/tests/models/roadmap -n 2` fails only on imports of the `erp_devops.models.roadmap` modules named in the brief.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: changelog models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/changelog/"
    ],
    "brief": "Write the pytest tests of the module changelog models of the `devops` service (Python package `erp_devops`, created by T1.06). Tests first (TKT-4). Follow `AGENT.md` \"Tests\": one `Test<Subject>` class per file, at most five Python files per folder, the six model tests of every model, the specific `SE` exception in `pytest.raises`, no mocks, no `|` unions.\n\nSpecifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).\n\nThe models K12 writes, under `erp_devops.models.changelog`, with exceptions importable from `erp_devops.models.changelog.exceptions`:\n- `enums/changelog_entry_kind.py` `ChangelogEntryKind` StrEnum: `new`, `changed`, `breaking` (UC-F25-28: what is new, what behaves differently, breaking changes first).\n- `feed/changelog_entry.py` `ChangelogEntry` (frozen): `id` (non-empty), `release` (version `x.y.z`), `released_on` (date), `module` (non-empty), `kind`, `text` (plain words, stripped, non-empty), `why` and `what_to_do` (Optional[str]), `action_needed` (bool, default False), `action_link` (Optional[str], the screen to review), `ticket` (Optional[str] `#<number>`, set when the entry comes from a shipped roadmap item). Model validator: a `breaking` entry always has `action_needed` True (AC6 of TICKET.md).\n- `feed/release_note.py` `ReleaseNote`: `version` (`x.y.z`), `released_on` (date), `tickets` (List[str], the ticket ids the release notes list, such as `T1.29` or `GH-313`).\n- `company/installed_module.py` `InstalledModule`: `module`, `installed_on` (date), `removed_on` (Optional[date], not before `installed_on`).\n- `company/changelog_read_mark.py` `ChangelogReadMark`: `company_id`, `entry_id`, `user_id` (non-empty), `read_at` (datetime).\n- `company/company_changelog_entry.py` `CompanyChangelogEntry`: `entry` (ChangelogEntry), `before_installation` (bool, default False), `read` (bool, default False).\n- `company/changelog_page.py` `ChangelogPage`: `entries` (List[CompanyChangelogEntry]), `total` (>= 0), `page` (>= 1), `page_size` (`PAGE_SIZE_MIN` 1, `PAGE_SIZE_MAX` 50, default 50), `action_needed_count` (>= 0), `unwritten_releases` (List[ReleaseNote]: releases whose notes exist but whose entries are not written yet, named with their date on the error state of S-F25-28).",
    "done_when": "`uv run ruff check backend/devops/tests/models/changelog` and `uv run ruff format --check backend/devops/tests/models/changelog` pass. `uv run --package devops pytest backend/devops/tests/models/changelog -n 2` fails only on imports of the `erp_devops.models.changelog` modules named in the brief.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: roadmap storage",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/roadmap/"
    ],
    "brief": "Write the pytest tests of the roadmap storage of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). `AGENT.md` \"Tests\": real things, no `unittest.mock`. Use a local stand-in HTTP server for GitHub, a helper class in its own file. A source file that needs several classes gets a folder of its name with `helpers.py` and `conftest.py`. At most five Python files per folder, no `|` unions.\n\nSpecifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Indexes and search, Retention, Audit), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (error flows: retry before an error), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md) (lists paged on the server), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).\n\nWhat K15 writes, under `erp_devops.storage.roadmap`, with exceptions in `erp_devops.storage.roadmap.exceptions` (base `SERoadmapStorageError`):\n- `roadmap_item_repository.py` `RoadmapItemRepository(items_path, dropped_retention_days, logger)`. It stores the `RoadmapItem`s (models of K11) in one JSON file: an array of `model_dump(mode=\"json\")`, written atomically through a temporary file and a rename. Methods: `get(ticket) -> Optional[RoadmapItem]`, `save(item)` (inserts or replaces by ticket), and `page(module, horizon, state, page, page_size, now) -> RoadmapPage`. A page is ordered by horizon (now, next, later), then by `changed_at` newest first, and computes the horizon, module and state counts on the filtered rows. It leaves out a dropped item whose `dropped_at` is more than `dropped_retention_days` (90, E-F25-16 Retention) before `now`. A missing file means no item. An unreadable file raises `SERoadmapItemsUnreadableError`. Test it with 10,000 items written to `tmp_path`: the first page of 50 returns within 1 second.\n- `roadmap_audit_repository.py` `RoadmapAuditRepository(audit_path, logger)`: `append(event)` adds one JSON line per `RoadmapAuditEvent`, and `events(ticket) -> List[RoadmapAuditEvent]` reads them back in order.\n- `github_ticket_reader.py` `GitHubTicketReader(api_url, repository, token, timeout_s, retries, logger)`. `read(reference) -> RoadmapTicket`: for `#<n>` it reads `GET {api_url}/repos/{repository}/issues/{n}` (title, labels' names, state, state_reason). For `GHSA-...` it reads `GET {api_url}/repos/{repository}/security-advisories/{ghsa_id}` (summary as title, state as `advisory_state`). It sends `Authorization: Bearer <token>` only when a token is given. It retries once before an error (BR-F3-32 in UC-F25-25). An unknown ticket raises `SERoadmapTicketNotFoundError`. GitHub unreachable after the retries raises `SERoadmapTicketUnavailableError`. The reader never returns a reporter or an assignee.",
    "done_when": "`uv run ruff check backend/devops/tests/storage/roadmap` and `uv run ruff format --check backend/devops/tests/storage/roadmap` pass. The tests fail only on imports of the `erp_devops.storage.roadmap` modules named in the brief.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: changelog storage",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/changelog/"
    ],
    "brief": "Write the pytest tests of the changelog storage of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Real files in `tmp_path`, no mocks, one `Test<Subject>` class per file, at most five Python files per folder, no `|` unions (`AGENT.md`).\n\nSpecifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md) (\"the changelog and release notes are written by `release.yml` (TKT-26)\"), and the release notes layout written by `.github/scripts/releases/release_notes.py` (`ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`): title `# 🚀 SimpleERP v<version>`, a line `**Released:** <YYYY-MM-DD> · **Commit:** ...`, and a `## 🎫 Tickets delivered` table whose first column links each ticket id (`[T1.29](../../tickets/T1.29/EXPLAIN.md)`, or a `GH-<n>` id), or the line `No roadmap ticket was finished in this release.`.\n\nWhat K16 writes, under `erp_devops.storage.changelog`, with exceptions in `erp_devops.storage.changelog.exceptions` (base `SEChangelogStorageError`). The models come from K12.\n- `release_note_repository.py` `ReleaseNoteRepository(release_notes_dir, logger)`. `get(version) -> Optional[ReleaseNote]` reads `<dir>/v<version>/RELEASE_NOTES.md`, and `all() -> List[ReleaseNote]` returns every release, newest first. Test it on files written in that exact layout, including a release with no ticket. A file without its `**Released:**` line raises `SEReleaseNotesUnreadableError`.\n- `changelog_entry_repository.py` `ChangelogEntryRepository(entries_path, logger)`. The file is a JSON array of `ChangelogEntry` dumps, written atomically. Methods: `add(entry)` (a duplicate id raises `SEChangelogEntryExistsError`), `get(entry_id)`, and `for_modules(modules, release) -> List[ChangelogEntry]`.\n- `installed_module_repository.py` `InstalledModuleRepository(installed_modules_path, logger)`. The file is a JSON object from company id to an array of `InstalledModule` dumps. `for_company(company_id) -> List[InstalledModule]` returns an empty list for an unknown company.\n- `changelog_read_mark_repository.py` `ChangelogReadMarkRepository(read_marks_path, logger)`: `mark(read_mark)` (idempotent) and `read_entry_ids(company_id) -> Set[str]`.\nA missing file means no data, and an unreadable file raises the `...UnreadableError` of its repository.",
    "done_when": "`uv run ruff check backend/devops/tests/storage/changelog` and `uv run ruff format --check backend/devops/tests/storage/changelog` pass. The tests fail only on imports of the `erp_devops.storage.changelog` modules named in the brief.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: roadmap service (BR-F25-18 and the item lifecycle)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/roadmap/"
    ],
    "brief": "Write the pytest tests of the roadmap business rules of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Use real repositories on `tmp_path` and the local GitHub stand-in pattern of K03, kept in your own helper files under this folder: no mocks. Fix the clock by passing `now` or a clock argument. One `Test<Subject>` class per file, a folder per source file that needs several classes, at most five Python files per folder (`AGENT.md`).\n\nSpecifications: BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Lifecycle, Audit, Retention), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).\n\nWhat K19 writes, under `erp_devops.service.roadmap`, with exceptions in `erp_devops.service.roadmap.exceptions` (base `SERoadmapError`):\n- `roadmap_eligibility.py` `RoadmapEligibility(rules)`. `check(ticket: RoadmapTicket)` refuses with `SERoadmapTicketNotApprovedError` a ticket that still carries the `approval_label`. It refuses with `SERoadmapTicketPrivateError`: a ticket closed with the `declined_state_reason`; an advisory whose `advisory_state` is not the `disclosed_advisory_state`; and a ticket with a label of `health_data_labels`. It returns normally for an approved, open or completed issue and for a published advisory.\n- `roadmap_publisher.py` `RoadmapPublisher(items, audit, reader, eligibility, logger)`. `publish(publication, maintainer, now)` refuses as above (AC1, AC3 and AC5 of TICKET.md), refuses a ticket already on the roadmap, and creates a `planned` item owned by the maintainer. `reword(ticket, reword, maintainer, now)`. `move(ticket, move, maintainer, now)` needs a reason. `drop(ticket, drop, maintainer, now)` needs a reason, and is allowed from planned or in progress. `start(ticket, maintainer, now)` goes from planned to in progress. Each change writes one `RoadmapAuditEvent` with the maintainer and the time. A transition outside the lifecycle raises `SERoadmapTransitionRefusedError`, and an unknown ticket raises `SERoadmapItemNotFoundError`. Shipped and dropped items are final: no reword, move or start.\n- `roadmap_reader.py` `RoadmapReader(items, page_size_max, logger)`: `page(module, horizon, state, page, page_size, now) -> RoadmapPage` and `item(ticket) -> PublicRoadmapItem`. Assert that no page or item holds the owner or any reporter (BR-F25-18).\n- `roadmap_shipping_service.py` `RoadmapShippingService(items, audit, release_notes, logger)`. `ship(version, maintainer, now) -> List[RoadmapItem]` reads the release notes of `version`, moves each in-progress item whose ticket the notes list (`GH-<n>` for `#<n>`) to `shipped` with `shipped_in` = version, and audits it (AC4). Unknown release notes raise `SERoadmapReleaseNotFoundError`. Running it again changes nothing.",
    "done_when": "`uv run ruff check backend/devops/tests/service/roadmap` and `uv run ruff format --check backend/devops/tests/service/roadmap` pass. The tests fail only on imports of the `erp_devops` modules this plan creates.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: changelog service (BR-F25-21)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/changelog/"
    ],
    "brief": "Write the pytest tests of the module changelog business rules of the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Use real repositories on `tmp_path` (files in the formats of K04's brief, and release notes in the layout of `.github/scripts/releases/release_notes.py`, written by `ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`) and a fixed `now`. No mocks, one `Test<Subject>` class per file, at most five Python files per folder (`AGENT.md`).\n\nSpecifications: BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (step 5: a shipped item appears in the changelog), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).\n\nWhat K20 writes, under `erp_devops.service.changelog`, with exceptions in `erp_devops.service.changelog.exceptions` (base `SEChangelogError`):\n- `changelog_reader.py` `ChangelogReader(entries, installed_modules, read_marks, release_notes, roadmap_items, page_size_max, logger)`. `page(company_id, module, release, page, page_size) -> ChangelogPage`, tested for these cases:\n  - (a) Only entries of the company's installed modules are listed, counted or summarised. An entry for manufacturing in 3.5.0 never shows for a company without manufacturing, and is not in `total` or `action_needed_count` (AC2, UC-F25-28 criterion 1).\n  - (b) Entries are ordered newest release first, breaking and action-needed entries at the top, and flagged (AC6).\n  - (c) A module installed after a release shows its older entries with `before_installation` True (AC7).\n  - (d) A module removed (`removed_on` set) leaves the list (BR-F25-21 examples).\n  - (e) The entries are completed by the shipped roadmap items (`state` shipped, `shipped_in` = release, module installed) as `new` entries whose text is the item's plain-words title and whose `ticket` is set (AC4). The release date comes from the release notes.\n  - (f) `read` is True for entries the company marked as read.\n  - (g) Release notes whose release has no entry at all are listed in `unwritten_releases`.\n  - (h) An unknown module filter gives an empty page, not an error.\n  - (i) The first page of 10,000 entries returns within 1 second.\n- `changelog_writer.py` `ChangelogWriter(entries, logger)`: `write(entry)` adds a maintainer's plain-words entry, and a duplicate raises `SEChangelogEntryDuplicateError`.\n- `changelog_read_marker.py` `ChangelogReadMarker(entries, installed_modules, read_marks, logger)`. `mark(company_id, entry_id, user_id, now)` marks an entry of an installed module as read. An entry of a module not installed, or an unknown entry, raises `SEChangelogEntryNotFoundError`, so that it never reveals the module (BR-F25-21).",
    "done_when": "`uv run ruff check backend/devops/tests/service/changelog` and `uv run ruff format --check backend/devops/tests/service/changelog` pass. The tests fail only on imports of the `erp_devops` modules this plan creates.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: roadmap API and its configuration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/roadmap/",
      "backend/devops/tests/models/config/roadmap/",
      "backend/devops/tests/conf/test_roadmap_conf.py"
    ],
    "brief": "Write the pytest tests of the roadmap HTTP API and its configuration in the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Build the application with `erp_devops.api.app_factory.AppFactory.create()` (T1.06) from a working folder in `tmp_path` that holds a `conf/` copied from `backend/devops/conf/` with its paths pointed at `tmp_path`, the way `backend/platform/tests/api/` does. Use FastAPI's `TestClient`, a local GitHub stand-in server (own helper file) and the company and user headers of `erp_context`'s `ContextConfig`. No mocks (`AGENT.md`).\n\nSpecifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (API exposure: a public read-only feed; writing needs the maintainer's role), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md) (Error state: a refused item shows that its ticket lacks the approval label or is private), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md).\n\nEndpoints K23 writes:\n- Public, needing no company context: `GET /v1/roadmap/items?module=&horizon=&state=&page=&page_size=` returns a `RoadmapPage`, and `GET /v1/roadmap/items/{number}` returns a `PublicRoadmapItem`. The JSON never holds `owner` or a reporter. The first page of 10,000 items answers within 1 second.\n- Maintainer actions, checked by `erp_context`'s `RightsGuard` (actions `roadmap.publish`, `roadmap.change`, `releases.ship`):\n  - `POST /v1/roadmap/items` with a `RoadmapPublication` answers 201 with the item;\n  - `PATCH /v1/roadmap/items/{number}` with a `RoadmapReword`;\n  - `POST /v1/roadmap/items/{number}/move` with a `RoadmapMove`;\n  - `POST /v1/roadmap/items/{number}/drop` with a `RoadmapDrop`;\n  - `POST /v1/roadmap/items/{number}/start`;\n  - `POST /v1/releases/{version}/ship`.\n- Refusals are problem+json (D122) with the error codes K17 adds to `conf/catalogs/error_codes.yaml`: `roadmap.ticket_not_approved`, `roadmap.ticket_private`, `roadmap.transition_refused`, `roadmap.item_not_found`, `roadmap.item_exists`, `roadmap.release_not_found`, `roadmap.ticket_unavailable`. Test that a ticket still carrying `needs-maintainer-approval` is refused (AC3), an undisclosed advisory is refused (AC5), and a user without the right is refused.\n\nConfiguration: test `RoadmapConfig` of `erp_devops.models.config.roadmap.roadmap_config` (K17) with the six model tests in `tests/models/config/roadmap/`. Its fields, with these defaults:\n- `items_path` `data/roadmap/items.json`;\n- `audit_path` `data/roadmap/audit.jsonl`;\n- `rules_path` `conf/catalogs/roadmap_rules.yaml`;\n- `github_api_url` `https://api.github.com`;\n- `github_repository` `gpbcom/SimpleERP`;\n- `github_token_key` `devops/github-token`;\n- `github_timeout_s` 10;\n- `github_retries` 1;\n- `dropped_retention_days` 90;\n- `page_size` 50.\nIn `tests/conf/test_roadmap_conf.py`, test that `conf/app.yaml` holds a `roadmap` section with every default written out, that `public_paths` includes `/v1/roadmap/items`, and that `conf/catalogs/roadmap_rules.yaml` loads as `RoadmapRules`.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the three paths of this task. The tests fail only on imports or routes this plan creates.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: changelog API and its configuration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/changelog/",
      "backend/devops/tests/models/config/changelog/",
      "backend/devops/tests/conf/test_changelog_conf.py"
    ],
    "brief": "Write the pytest tests of the module changelog HTTP API and its configuration in the `devops` service (Python package `erp_devops`). Tests first (TKT-4). Build the application with `AppFactory.create()` from a `tmp_path` working folder holding a copy of `backend/devops/conf/` with its data paths pointed at `tmp_path`. Use `TestClient` and the company and user headers of `erp_context`'s `ContextConfig`. No mocks (`AGENT.md`).\n\nSpecifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md) (API exposure: a feed filtered by the company's installed modules; maintainers write the entries), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).\n\nEndpoints K24 writes, all needing a company context:\n- `GET /v1/changelog?module=&release=&page=&page_size=` returns the company's `ChangelogPage`. It holds only the installed modules (AC2), breaking entries first and flagged (AC6), and older entries marked `before_installation` (AC7). The first page of 10,000 entries answers within 1 second. A request without a company is refused by `erp_context`.\n- `POST /v1/changelog/entries/{entry_id}/read` returns the `ChangelogReadMark`. It is the administrator's action `changelog.mark_read`, and it answers 404 for an entry of a module not installed.\n- `POST /v1/changelog/entries` with a `ChangelogEntry` is the maintainer's action `changelog.write`. It answers 201, and 409 for a duplicate id.\nProblem codes: `changelog.entry_not_found`, `changelog.entry_exists`.\n\nConfiguration: the six model tests of `ChangelogConfig` of `erp_devops.models.config.changelog.changelog_config` (K17), in `tests/models/config/changelog/`. Its fields, with these defaults:\n- `entries_path` `data/changelog/entries.json`;\n- `installed_modules_path` `data/changelog/installed_modules.json`;\n- `read_marks_path` `data/changelog/read_marks.json`;\n- `release_notes_dir` `data/releases`;\n- `page_size` 50.\nIn `tests/conf/test_changelog_conf.py`, test that `conf/app.yaml` holds a `changelog` section with every default written out.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the three paths of this task. The tests fail only on imports or routes this plan creates.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Playwright tests: S-F25-25, S-F25-L16 and S-F25-28 in every state",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/roadmap/public-roadmap.e2e.ts",
      "frontend/devops/e2e/roadmap/roadmap-items.e2e.ts",
      "frontend/devops/e2e/changelog/module-changelog.e2e.ts",
      "frontend/devops/e2e/fixtures/",
      "frontend/devops/e2e/playwright.config.ts",
      "frontend/devops/e2e/tsconfig.json"
    ],
    "brief": "Write the Playwright tests of the three screens of T1.29 in `frontend/devops/e2e/` (TKT-21). They run against the real images started by `compose.e2e.yaml` (`AGENT.md` \"Front ends\"), never a dev server.\n\nIf `e2e/playwright.config.ts` and `e2e/tsconfig.json` do not exist yet, create them on the model of `frontend/backoffice/e2e/`. If they exist, change them only to add what is missing:\n- `baseURL` from `ERP_E2E_DEVOPS_BASE_URL`, defaulting to `http://localhost:8081`, the port K14 publishes;\n- a desktop project (1440x900) and a phone project (390x844), each light and dark.\nAC8 of TICKET.md: both screens pass on a phone width.\n\nSpecifications:\n- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)\n- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)\n- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)\n- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)\n- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)\n- BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)\n- BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)\n- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)\n- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)\n- the HTML mock-ups in `docs/specs/04-ux/mockups/src/f25-devops-agents/`: `07-roadmap-beta-and-credits/`, `lists/`, `states/` and `states/u09-customer/`, `states/u47-simpleerp-maintainer/`.\n\nWrite one test per state, asserting the texts, landmarks and controls each mock-up shows (role and name selectors, no pixel compare). Produce loading, error and offline with `page.route` (delay, a problem+json answer, `context.setOffline`) against the real image. Then check accessibility: keyboard reach, states announced, never colour alone.\n\n`public-roadmap.e2e.ts`, S-F25-25:\n- normal, U09 phone (`1-public-roadmap-phone.html`): NOW, NEXT and LATER headings with counts, items as cards with module and status badge, the module filter on top, and the statement of intent;\n- normal, U47 desktop (`1-public-roadmap-desktop.html`): New item, and Publish, Move and Drop on items;\n- empty (`states/s-f25-25-public-roadmap-empty-phone.html`): \"No item published yet\" with the link to the declined requests;\n- loading (`...-loading-phone.html`);\n- error: the D122 pattern, and a refused publication saying the ticket lacks the approval label or is private;\n- read-only (`...-read-only-phone.html`): values, no action;\n- offline (`...-offline-phone.html`): the last roadmap read, with its date;\n- the entity states Planned, In progress, Shipped and Dropped (with its reason), for U09 phone and U47 desktop and phone, from the `states/u09-customer/` and `states/u47-simpleerp-maintainer/` mock-ups;\n- the module filter;\n- no reporter or owner name anywhere on the page (BR-F25-18).\n\n`roadmap-items.e2e.ts`, S-F25-L16:\n- listed, U09 and U47, phone and desktop (`lists/s-f25-l16-*.html`), with the KPI strip and facets;\n- loading;\n- filtered: chips and result count;\n- no result: \"Nothing matches these filters\" with Clear filters;\n- empty;\n- selected: the bulk bar for U47;\n- error: Retry;\n- owner never a column.\n\n`module-changelog.e2e.ts`, S-F25-28:\n- normal, U07 desktop (`07-roadmap-beta-and-credits/u07-administrator/4-module-changelog-desktop.html`): releases newest first, the breaking payroll entry at the top with Action needed and Open (AC6), and Mark as read;\n- normal, U01 phone (`u01-employee/4-module-changelog-phone.html`): one column;\n- empty (`states/s-f25-28-module-changelog-empty-desktop.html`): \"Nothing changed yet in your modules\" with the roadmap link;\n- loading;\n- error: a release not yet written, named with its date;\n- read-only;\n- offline: the last changelog read with its date, and Mark as read waiting for the network;\n- the manufacturing entry of 3.5.0 never shown (AC2);\n- a module installed after 3.4.0 shown \"before installation\" (AC7);\n- a shipped roadmap item listed in its release (AC4).\n\nSeed data in `e2e/fixtures/data/`, mounted by K14 as the devops service's `data/` folder, with the values of the mock-ups:\n- `roadmap/items.json`: a JSON array of `RoadmapItem` dumps with fields `ticket`, `title`, `module`, `horizon` (now, next or later), `reason`, `state` (planned, in_progress, shipped or dropped), `owner`, `published_at`, `changed_at`, `dropped_at`, `shipped_in`;\n- `roadmap/audit.jsonl`, empty;\n- `changelog/entries.json`: `ChangelogEntry` with `id`, `release`, `released_on`, `module`, `kind` (new, changed or breaking), `text`, `why`, `what_to_do`, `action_needed`, `action_link`, `ticket`;\n- `changelog/installed_modules.json`: company id to `[{module, installed_on, removed_on}]`;\n- `changelog/read_marks.json`: `[]`;\n- `releases/v3.4.0/RELEASE_NOTES.md` and `releases/v3.5.0/RELEASE_NOTES.md`, in the layout of `.github/scripts/releases/release_notes.py`, written by `ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`.\nShared helpers go in `e2e/fixtures/test.ts`: the company and user context headers that `erp_context` reads, and the routes.",
    "done_when": "Every file listed exists. Each state named in the brief has its own `test(` in its spec file (`grep -c \"test(\"` on each file counts at least the states listed). `pnpm exec eslint frontend/devops/e2e` passes once K13 installed the app's dependencies.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Vitest tests: devops API clients, offline store and grouping",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/"
    ],
    "brief": "Write the Vitest unit tests of the front-end logic of `frontend/devops` for the screens of T1.29, on the model of `frontend/backoffice/tests/`:\n- `tests/api/standInDevops.ts`: a local stand-in HTTP server, as `tests/api/standInPlatform.ts` does, so no mocks;\n- `tests/setup.ts`: created if absent.\n\nSpecifications:\n- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)\n- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)\n- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)\n- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md) (error flows: retry first, then D122)\n- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)\n- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)\n\nWhat K18 writes, under `frontend/devops/src/`:\n- `api/roadmapClient.ts`:\n  - `fetchRoadmap({module, horizon, state, page, pageSize})` calls `GET /v1/roadmap/items`;\n  - `fetchRoadmapItem(number)`, then `publishItem`, `rewordItem`, `moveItem`, `dropItem` and `startItem` call the endpoints of K07's brief;\n  - each call retries once before it rejects with a refusal in the D122 shape.\n- `api/changelogClient.ts`: `fetchChangelog({module, release, page, pageSize})` calls `GET /v1/changelog`, and `markRead(entryId)` calls `POST /v1/changelog/entries/{id}/read`.\n- `stores/lastRead.ts`: a Pinia store that keeps the last roadmap and changelog pages read, with the date, in `localStorage`, and gives them back offline (the Offline states). A mark as read made offline waits and is sent when the network returns.\n- `roadmap/groupByHorizon.ts`: groups a page's items under Now, Next and Later, in that order, with the counts of the page.\nAlso test that no client or store keeps an `owner` field (BR-F25-18).",
    "done_when": "Every file listed exists. `pnpm exec eslint frontend/devops/tests` passes once K13 installed the app's dependencies. The tests fail only on imports of the `src/` modules K18 creates.",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Roadmap models",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/roadmap/"
    ],
    "brief": "Write the roadmap models of the `devops` service under `backend/devops/src/erp_devops/models/roadmap/`, exactly as the tests of K01 (`backend/devops/tests/models/roadmap/`) and K01's brief describe:\n- `enums/`: `RoadmapHorizon`, `RoadmapItemState` and `RoadmapAction`, `StrEnum` with `@unique`, re-exported by `enums/__init__.py`;\n- `items/`: `RoadmapItem`, `PublicRoadmapItem`, `RoadmapPage`;\n- `tickets/`: `RoadmapTicket`, and `RoadmapRules`, a `YamlCatalog` subclass of `erp_models.catalogs.yaml_catalogs.yaml_catalog`;\n- `audit/`: `RoadmapAuditEvent`;\n- `commands/`: `RoadmapPublication`, `RoadmapMove`, `RoadmapDrop`, `RoadmapReword`;\n- `exceptions/`, in sub-folders per model so that no folder holds more than five Python files, re-exported by a sorted `__all__`.\n\nSpecifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nRules (`AGENT.md`):\n- one class per file, named after it;\n- every field has `Field(description=...)` and a `validate_<field>` with `mode=\"before\"` raising its own `SE<Model>Invalid<Field>`;\n- `None` becomes the default; reject `bool` for numbers; strip strings and reject empty ones;\n- cross-field rules go in `@model_validator(mode=\"after\")`;\n- `extra=\"forbid\"`, and `frozen=True` for `RoadmapItem` and `PublicRoadmapItem`;\n- bounds as `ClassVar` `<FIELD>_MIN` and `<FIELD>_MAX`;\n- Google docstrings, no logging in models, `Optional`, `List` and `Dict` from `typing`, never `|`;\n- messages read `Invalid <field>: {value!r}.` then `Must be ...` (the `exception-and-log-messages` skill).\nIf a test is wrong (a wrong import or call), hand off and report it in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/models/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/roadmap -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Changelog models",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/changelog/"
    ],
    "brief": "Write the module changelog models of the `devops` service under `backend/devops/src/erp_devops/models/changelog/`, exactly as the tests of K02 (`backend/devops/tests/models/changelog/`) and K02's brief describe:\n- `enums/changelog_entry_kind.py` `ChangelogEntryKind`;\n- `feed/`: `ChangelogEntry` (frozen; a breaking entry always needs an action) and `ReleaseNote`;\n- `company/`: `InstalledModule`, `ChangelogReadMark`, `CompanyChangelogEntry` and `ChangelogPage`;\n- `exceptions/`, in sub-folders per model, re-exported by a sorted `__all__`.\n\nSpecifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nRules (`AGENT.md`): one class per file; at most five Python files per folder; `Field(description=...)` and `validate_<field>` (`mode=\"before\"`) with its own `SE` exception; `extra=\"forbid\"`; no logging; never `|` unions; Google docstrings; British English. Report a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/models/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/changelog -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "frontend/devops app scaffold and routes",
    "agent": "frontend-implementer",
    "depends_on": [
      "K09",
      "K10"
    ],
    "files": [
      "frontend/devops/package.json",
      "frontend/devops/index.html",
      "frontend/devops/vite.config.ts",
      "frontend/devops/tsconfig.json",
      "frontend/devops/tsconfig.app.json",
      "frontend/devops/tsconfig.node.json",
      "frontend/devops/tsconfig.vitest.json",
      "frontend/devops/eslint.config.js",
      "frontend/devops/Dockerfile",
      "frontend/devops/nginx.conf",
      "frontend/devops/src/main.ts",
      "frontend/devops/src/App.vue",
      "frontend/devops/src/env.d.ts",
      "frontend/devops/src/app/createDevopsApp.ts",
      "frontend/devops/src/i18n/createDevopsI18n.ts",
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/router/createDevopsRouter.ts",
      "frontend/devops/src/locales/en.json",
      "frontend/devops/src/locales/fr.json",
      "frontend/devops/src/views/roadmap/PublicRoadmapView.vue",
      "frontend/devops/src/views/roadmap/RoadmapItemsView.vue",
      "frontend/devops/src/views/changelog/ModuleChangelogView.vue",
      "pnpm-workspace.yaml",
      "pnpm-lock.yaml"
    ],
    "brief": "Make sure the DevOps console front end `frontend/devops` exists and routes the three screens of T1.29.\n\nIf no earlier ticket (T1.09, T1.24, T1.28) has created it, create it on the model of `frontend/backoffice/`:\n- package `@simpleerp/devops` (the `@simpleerp` scope is required), Vue 3, TypeScript, Vite, Pinia, vue-router;\n- the shared `@simpleerp/tokens`, `@simpleerp/ui`, `@simpleerp/i18n` and `@simpleerp/api-client`, at the same pinned versions as the backoffice;\n- the `lint`, `typecheck` and `test` scripts as the backoffice has them;\n- a multi-stage `Dockerfile` built from the repository root, serving on 8080 through `nginx.conf`, which proxies `/v1/` to the `devops` service at `http://devops:8000`;\n- `frontend/devops` added to `pnpm-workspace.yaml`, then `pnpm install` run to update `pnpm-lock.yaml`.\nIf the app exists, change only what is missing.\n\nRoutes:\n- `/roadmap`: `PublicRoadmapView`, S-F25-25, public, needing no sign-in;\n- `/roadmap/items`: `RoadmapItemsView`, S-F25-L16;\n- `/changelog`: `ModuleChangelogView`, S-F25-28.\nWrite the three views as placeholder components that K21 and K22 replace. In `src/locales/en.json` and `fr.json`, write every text of the three screens, taken from the mock-ups. The view tasks change no locale file, so every key must be here.\n\nSpecifications:\n- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)\n- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)\n- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)\n- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)\n- D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md)\n- the mock-ups of `docs/specs/04-ux/mockups/src/f25-devops-agents/`, for the texts.\nThe tests to make runnable are those of K09 (`e2e/`) and K10 (`tests/`).",
    "done_when": "`pnpm install` succeeds. `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass. `docker build -f frontend/devops/Dockerfile .` builds.",
    "wave": 2
  },
  {
    "id": "K14",
    "title": "compose.e2e.yaml: the devops service and front end with the e2e data",
    "agent": "implementer",
    "depends_on": [
      "K09"
    ],
    "files": [
      "compose.e2e.yaml"
    ],
    "brief": "Add the DevOps service and its front end to `compose.e2e.yaml`, so that the Playwright tests of K09 run against the real images (`AGENT.md` \"Front ends\", TKT-21):\n- A `devops` service: image `${ERP_IMAGE_PREFIX}-devops:${ERP_IMAGE_TAG}`, built from `backend/devops/Dockerfile` (T1.06), context `.`, published on `${ERP_DEVOPS_PORT:-8001}:8000`. It has a healthcheck on its health route, as `platform` does. It mounts `./frontend/devops/e2e/fixtures/data` (K09's seed data) as the `data/` folder of the service's working directory in the image, read-write, since marking as read writes to it.\n- A `devops-web` service: image `${ERP_IMAGE_PREFIX}-devops-web:${ERP_IMAGE_TAG}`, built from `frontend/devops/Dockerfile` (K13), published on `${ERP_DEVOPS_WEB_PORT:-8081}:8080`, with a `depends_on` on `devops` being healthy and the healthcheck of `backoffice`.\nRead the Dockerfile T1.06 wrote for the working directory and the health route. Keep the existing services unchanged, and keep the header comment true.\n\nSpecifications: S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "`ERP_IMAGE_PREFIX=x ERP_IMAGE_TAG=y docker compose -f compose.e2e.yaml config --quiet` exits 0. `uv run pytest tests/ci -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K15",
    "title": "Roadmap storage",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/roadmap/"
    ],
    "brief": "Write the roadmap storage of the `devops` service under `backend/devops/src/erp_devops/storage/roadmap/`, exactly as the tests of K03 (`backend/devops/tests/storage/roadmap/`) and K03's brief describe:\n- `RoadmapItemRepository`: one JSON file written atomically, server-side paging with counts, and the 90-day removal of dropped items;\n- `RoadmapAuditRepository`: JSON lines;\n- `GitHubTicketReader`: GitHub's REST API for an issue or a security advisory, through `httpx` if T1.06's `pyproject.toml` already has it, otherwise the standard library's `urllib`, adding no new dependency; one retry before an error;\n- `exceptions/`, with base `SERoadmapStorageError`.\nStorage only reads and writes, and holds no business rule (`AGENT.md` Layout). The reader never returns a reporter or an assignee (BR-F25-18).\n\nSpecifications: E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md).\n\nRules (`AGENT.md`):\n- the logger is the last constructor argument, with lazy log arguments; `ERROR` just before each raise; `raise ... from error`;\n- never log the token or a typed value;\n- files opened with `encoding=\"utf-8\"`;\n- one class per file, at most five Python files per folder, banners, sync methods before async ones, Google docstrings, never `|`.\nReport a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/storage/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/storage/roadmap -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Changelog storage: release notes, entries, installed modules, read marks",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/changelog/"
    ],
    "brief": "Write the changelog storage of the `devops` service under `backend/devops/src/erp_devops/storage/changelog/`, exactly as the tests of K04 (`backend/devops/tests/storage/changelog/`) and K04's brief describe:\n- `ReleaseNoteRepository`: parses `<release_notes_dir>/v<version>/RELEASE_NOTES.md` in the layout `.github/scripts/releases/release_notes.py` writes (`ReleaseRenderer.release_notes()` in `.github/scripts/erp_ci/releases/release_renderer.py`): the version from the title, the date from `**Released:**`, and the ticket ids from the `🎫 Tickets delivered` table;\n- `ChangelogEntryRepository`, `InstalledModuleRepository` and `ChangelogReadMarkRepository`: JSON files written atomically;\n- `exceptions/`, with base `SEChangelogStorageError`.\nStorage holds no business rule: the installed-modules filter and the ordering belong to K20's service.\n\nSpecifications: Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md) (\"the changelog and release notes are written by `release.yml` (TKT-26)\"), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md).\n\nRules (`AGENT.md`): logging as `AGENT.md` says (`ERROR` before raising, lazy arguments); `encoding=\"utf-8\"`; one class per file; at most five Python files per folder; never `|`; Google docstrings. Report a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/storage/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/storage/changelog -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "Configuration: roadmap and changelog sections, rules and error catalogues",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K08",
      "K11",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/config/",
      "backend/devops/conf/app.yaml",
      "backend/devops/conf/catalogs/roadmap_rules.yaml",
      "backend/devops/conf/catalogs/error_codes.yaml"
    ],
    "brief": "Add the configuration of the roadmap and the module changelog to the `devops` service:\n- `erp_devops/models/config/roadmap/roadmap_config.py` `RoadmapConfig` and `erp_devops/models/config/changelog/changelog_config.py` `ChangelogConfig`, with their exceptions in sub-folders. Fields and defaults as in K07's and K08's briefs, with `validate_default=True` and `extra=\"forbid\"`, and the bounds as `ClassVar`s (`PAGE_SIZE_MAX` 50).\n- Both sections added to the service's configuration model, which T1.06 wrote in `models/config/` (expected `devops_config.py`), as `roadmap` and `changelog`, each defaulting to its own defaults.\n- `conf/app.yaml`: the `roadmap` and `changelog` sections with every default written out, and `/v1/roadmap/items` added to `public_paths` (the public feed of UC-F25-25).\n- `conf/catalogs/roadmap_rules.yaml`, loaded by `RoadmapRules` (K11):\n  - `approval_label: needs-maintainer-approval` (D434);\n  - `declined_state_reason: not_planned`;\n  - `disclosed_advisory_state: published`;\n  - `health_data_labels: [health-data]`, an assumption to be confirmed: no specification names that label.\n- `conf/catalogs/error_codes.yaml`: the problem codes listed in K07's and K08's briefs, each with its D122 title, detail and action in plain words. `roadmap.ticket_not_approved` says the ticket lacks the maintainers' approval label. `roadmap.ticket_private` says it is private.\nThe GitHub token is never in configuration: only the secret store entry's name `github_token_key` is.\n\nSpecifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md) (Retention: 90 days), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md) (first 50), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md).\nThe tests are K07's and K08's under `tests/models/config/` and `tests/conf/`. T1.06's own configuration tests must keep passing.",
    "done_when": "`uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Front end: devops API clients, last-read store and horizon grouping",
    "agent": "frontend-implementer",
    "depends_on": [
      "K10",
      "K13"
    ],
    "files": [
      "frontend/devops/src/api/",
      "frontend/devops/src/stores/",
      "frontend/devops/src/roadmap/"
    ],
    "brief": "Write the front-end logic of the roadmap and the changelog in `frontend/devops/src/`, exactly as the Vitest tests of K10 (`frontend/devops/tests/`) and K10's brief describe:\n- `api/roadmapClient.ts` and `api/changelogClient.ts`, on `@simpleerp/api-client` as `frontend/backoffice/src/api/platform/platformClient.ts` uses it, with one retry before a refusal in the D122 shape;\n- `stores/lastRead.ts`: Pinia, keeping the last pages read with their date for the Offline states, and queuing a mark as read made offline;\n- `stores/roadmap.ts` and `stores/changelog.ts`: the screens' state (filters, page, loading, error, refusal);\n- `roadmap/groupByHorizon.ts`.\nThe endpoints are those of K07's and K08's briefs: `/v1/roadmap/items`, `/v1/roadmap/items/{number}` with `/move`, `/drop` and `/start`, `/v1/releases/{version}/ship`, `/v1/changelog` and `/v1/changelog/entries/{id}/read`. No store or client keeps an owner or a reporter (BR-F25-18).\n\nSpecifications:\n- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)\n- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)\n- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)\n- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)\n- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)\n- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)\nReport a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Roadmap service: BR-F25-18 eligibility, publication lifecycle, audit, shipping",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K15",
      "K16",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/roadmap/"
    ],
    "brief": "Write the roadmap business rules of the `devops` service under `backend/devops/src/erp_devops/service/roadmap/`, exactly as the tests of K05 (`backend/devops/tests/service/roadmap/`) and K05's brief describe:\n- `RoadmapEligibility`: BR-F25-18 from `RoadmapRules`, refusing a ticket that is pending approval, declined, an undisclosed advisory or health data;\n- `RoadmapPublisher`: publish, reword, move (with a reason), drop (with a reason), start, along the E-F25-16 lifecycle, auditing every change with the maintainer and the time;\n- `RoadmapReader`: public pages and items, never with owner or reporter;\n- `RoadmapShippingService`: the release notes of a version move its in-progress items to Shipped (AC4), and running it again changes nothing;\n- `exceptions/`, with base `SERoadmapError`, re-exported.\nThe service imports storage (K15, K16) and models (K11, K17) only, never `api`.\n\nSpecifications: BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D434 [docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md](docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).\n\nRules (`AGENT.md`):\n- use `match`/`case` on the enums;\n- every method logs (`INFO` for what was done, `DEBUG` for decisions, `ERROR` just before each raise), with lazy arguments, and never logs a reporter;\n- one class per file, at most five Python files per folder;\n- classes that share a method name share a base class;\n- never `|`.\nReport a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/service/roadmap` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/service/roadmap -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "Changelog service: BR-F25-21 installed modules only, ordering, read marks",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K15",
      "K16",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/changelog/"
    ],
    "brief": "Write the module changelog business rules of the `devops` service under `backend/devops/src/erp_devops/service/changelog/`, exactly as the tests of K06 (`backend/devops/tests/service/changelog/`) and K06's brief describe:\n- `ChangelogReader`:\n  - only the company's installed modules are listed, counted or summarised (BR-F25-21);\n  - newest release first, breaking and action-needed entries at the top (AC6);\n  - `before_installation` for older entries of a module installed later (AC7);\n  - removed modules leave the list;\n  - shipped roadmap items of a release become plain-words entries of their module (AC4);\n  - `read` comes from the read marks;\n  - `unwritten_releases` lists the releases with notes but no entry;\n  - pages are made on the server.\n- `ChangelogWriter`: maintainers' plain-words entries (BR-F25-09).\n- `ChangelogReadMarker`: an entry of a module not installed answers as not found, so the module is never revealed.\n- `exceptions/`, with base `SEChangelogError`, re-exported.\nThe service imports storage (K15, K16) and models only.\n\nSpecifications: BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).\n\nRules (`AGENT.md`): logging at each level that applies, with lazy arguments; one class per file; at most five Python files per folder; never `|`; Google docstrings. Report a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/service/changelog` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/service/changelog -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K21",
    "title": "Front end: Public roadmap (S-F25-25) and Roadmap items list (S-F25-L16)",
    "agent": "frontend-implementer",
    "depends_on": [
      "K09",
      "K18"
    ],
    "files": [
      "frontend/devops/src/views/roadmap/PublicRoadmapView.vue",
      "frontend/devops/src/views/roadmap/RoadmapItemsView.vue",
      "frontend/devops/src/components/roadmap/"
    ],
    "brief": "Build the screens S-F25-25 Public roadmap and S-F25-L16 Roadmap items in `frontend/devops`, replacing K13's placeholder views. Use the stores and clients of K18, the components of `@simpleerp/ui` (C-01 Button, C-02 Form field, C-03 Data table, C-15 Facet panel, C-16 KPI strip, C-09 Chart) and the design tokens.\n\nS-F25-25:\n- items grouped NOW, NEXT and LATER with counts, the module filter, the status badges Planned, In progress, Shipped and Dropped (with the reason shown on a moved or dropped item);\n- the statement \"This is a statement of intent, not a promise of dates.\";\n- the maintainer actions New item, Publish, Move and Drop, desktop only for editing, with a refusal shown in the D122 pattern saying the ticket lacks the approval label or is private;\n- the states empty (with the link to the declined requests), loading placeholders, error, read-only (no action) and offline (the last read, with its date);\n- on a phone, one column of cards with the filter on top.\n\nS-F25-L16:\n- the KPI strip (count, Planned as needs attention, new this month) and the facets module, horizon and state counted on visible rows, which become a drawer on a phone;\n- the columns title, module, horizon, ticket, reason and state, and never the owner;\n- the states listed, filtered (chips and count), no result (Clear filters), empty, selected (bulk bar) and error (Retry);\n- Open goes to S-F25-25.\nNo reporter or owner is ever shown (BR-F25-18). Every control is reachable by keyboard, states are announced and never rely on colour alone, and texts come from the locale files of K13.\n\nSpecifications:\n- S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)\n- S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)\n- UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)\n- BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)\n- E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md)\n- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)\n- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)\n- Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md)\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/07-roadmap-beta-and-credits/u09-customer/1-public-roadmap-phone.html` and `u47-simpleerp-maintainer/1-public-roadmap-desktop.html`, plus `states/s-f25-25-*`, `states/u09-customer/`, `states/u47-simpleerp-maintainer/` and `lists/s-f25-l16-*`.\nThe Playwright tests to pass are `frontend/devops/e2e/roadmap/` (K09). If a key is missing from the locale files, report it in `blocked_by` for K13 (TKT-19).",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass. The Playwright tests of `frontend/devops/e2e/roadmap/` pass against the images of `compose.e2e.yaml` once K23 and K24 are integrated.",
    "wave": 4
  },
  {
    "id": "K22",
    "title": "Front end: Module changelog (S-F25-28)",
    "agent": "frontend-implementer",
    "depends_on": [
      "K09",
      "K18"
    ],
    "files": [
      "frontend/devops/src/views/changelog/ModuleChangelogView.vue",
      "frontend/devops/src/components/changelog/"
    ],
    "brief": "Build the screen S-F25-28 Module changelog (\"What changed\") in `frontend/devops`, replacing K13's placeholder view. Use the stores and clients of K18 and the `@simpleerp/ui` components C-01, C-02 and C-03:\n- the entries of the installed modules grouped by release and date, newest first;\n- breaking and action-needed entries at the top with an \"Action needed\" badge (with a text, never colour alone) and Open the screen;\n- the header count \"Action needed N\", the Module (All installed) and Release filters, Open (what changed, why, what to do) and Mark as read for the administrator;\n- entries of a module installed after a release shown \"before installation\";\n- the states empty (\"Nothing changed yet in your modules\", with the link to the roadmap), loading placeholders, error (a release not yet written, named with its date, from `unwritten_releases`), read-only (no action) and offline (the last changelog read with its date; Mark as read waits for the network);\n- on a phone, one column of entries with the administrator's actions reachable from the entry.\nA module the company has not installed never appears (BR-F25-21). The screen is keyboard reachable and announces its states, and its texts come from K13's locale files.\n\nSpecifications:\n- S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)\n- UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)\n- BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)\n- BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)\n- FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)\n- D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md)\n- Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md)\n- the mock-ups `docs/specs/04-ux/mockups/src/f25-devops-agents/07-roadmap-beta-and-credits/u07-administrator/4-module-changelog-desktop.html` and `u01-employee/4-module-changelog-phone.html`, plus `states/s-f25-28-*`.\nThe Playwright tests to pass are `frontend/devops/e2e/changelog/` (K09). Report a missing locale key in `blocked_by` for K13 (TKT-19).",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `pnpm --filter ./frontend/devops run typecheck` and `pnpm --filter ./frontend/devops run test` pass. The Playwright tests of `frontend/devops/e2e/changelog/` pass against the images of `compose.e2e.yaml` once K24 is integrated.",
    "wave": 4
  },
  {
    "id": "K23",
    "title": "API: roadmap routes (public feed and maintainer actions)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/roadmap/",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Expose the roadmap of the `devops` service over HTTP, as the tests of K07 (`backend/devops/tests/api/v1/roadmap/`) and K07's brief describe:\n- a `RoadmapRouter` under `/v1`, in `api/v1/roadmap/`, with its `Depends` providers. It builds `RoadmapReader`, `RoadmapPublisher`, `RoadmapShippingService` and their repositories from `RoadmapConfig`, and `GitHubTicketReader` with the token read from the secret store entry `github_token_key`. When T1.06 gives no secret-store client, the token comes from the environment variable of that name; it is never logged or in configuration.\n- The public `GET /v1/roadmap/items` and `GET /v1/roadmap/items/{number}`, answering `RoadmapPage` and `PublicRoadmapItem` with no owner.\n- The maintainer routes `POST /v1/roadmap/items`, `PATCH /v1/roadmap/items/{number}`, `POST .../move`, `.../drop`, `.../start` and `POST /v1/releases/{version}/ship`, each checked by `erp_context`'s `RightsGuard` (`roadmap.publish`, `roadmap.change`, `releases.ship`).\n- Each service exception mapped to its problem+json code of `conf/catalogs/error_codes.yaml` (K17), in the D122 pattern.\n- The router registered in `AppFactory.build()` of T1.06's `api/app_factory.py`, beside the routers it already includes. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count.\nThe API calls `service` and holds no business rule. It never imports `storage` except through the providers T1.06's pattern allows; if `AGENT.md` forbids that, build the repositories in a service-layer factory.\n\nSpecifications: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).\n`AGENT.md` rules apply: layers, one class per file, logging, never `|`. Report a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/api` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests/api -n 2` passes. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 5
  },
  {
    "id": "K26",
    "title": "READMEs: frontend/devops and frontend",
    "agent": "doc-writer",
    "depends_on": [
      "K14",
      "K21",
      "K22"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/README.md",
      "frontend/.graphify/"
    ],
    "brief": "Write or update `frontend/devops/README.md` and update `frontend/README.md` to the shape of TKT-29 with the `readme` skill (`.claude/skills/readme/`). Write `frontend/devops/README.md` if T1.29 created the app, and update it if an earlier ticket did.\n\nCover:\n- the screens S-F25-25 Public roadmap, S-F25-L16 Roadmap items and S-F25-28 Module changelog, with their states and the phone layout;\n- the business logic: only accepted tickets are shown, no reporter named (BR-F25-18); only installed modules, breaking first (BR-F25-21);\n- How it works, with a Mermaid diagram: the views, stores, clients, the devops API through nginx, and the offline last-read store;\n- Usage, Testing (Vitest and Playwright against `compose.e2e.yaml`, the `devops` and `devops-web` services on ports 8001 and 8081), Structure, and Related documentation.\nSay what is not built yet with its ticket, without inventing anything (TKT-8). Redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n\nSpecifications to cite: S-F25-25 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md), S-F25-L16 [docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.",
    "wave": 5
  },
  {
    "id": "K27",
    "title": "Design pages: the module changelog feed and the roadmap in the DevOps service",
    "agent": "doc-writer",
    "depends_on": [
      "K16",
      "K19",
      "K20"
    ],
    "files": [
      "docs/technical/delivery/release-and-versioning.md",
      "docs/technical/operations/devops.md"
    ],
    "brief": "Update two design pages of `docs/technical/` (not specifications, which stay read-only).\n\nIn [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), add to \"Today\" how the module changelog of the DevOps service (T1.29) reads what `release.yml` writes (TKT-26):\n- the version, the `**Released:**` date and the delivered ticket ids of `docs/releases/v<version>/RELEASE_NOTES.md`;\n- `GH-<n>` matched to the roadmap item of issue `#<n>`, which becomes Shipped;\n- the maintainers' plain-words entries by module, with breaking changes needing an action (UC-F25-28, BR-F25-21, BR-F25-09).\n\nIn [docs/technical/operations/devops.md](docs/technical/operations/devops.md), add to \"Today\" one paragraph:\n- the `devops` service now serves the public roadmap feed and the changelog of the installed modules;\n- the front end `frontend/devops` shows S-F25-25, S-F25-L16 and S-F25-28 (UC-F25-25, BR-F25-18).\n\nLink each ID: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md). Use plain British English, no em dashes, and change the \"Last reviewed\" line.",
    "done_when": "`grep -n 'T1.29' docs/technical/delivery/release-and-versioning.md docs/technical/operations/devops.md` finds the new paragraphs in both pages. Every link they add resolves.",
    "wave": 5
  },
  {
    "id": "K24",
    "title": "API: changelog routes and the committed OpenAPI document",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K20",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/changelog/",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Expose the module changelog of the `devops` service over HTTP, as the tests of K08 (`backend/devops/tests/api/v1/changelog/`) and K08's brief describe:\n- a `ChangelogRouter` under `/v1`, in `api/v1/changelog/`, with its providers building `ChangelogReader`, `ChangelogWriter` and `ChangelogReadMarker` from `ChangelogConfig` and `RoadmapConfig`;\n- `GET /v1/changelog` for the company of the `erp_context` company context;\n- `POST /v1/changelog/entries/{entry_id}/read`, the administrator's `changelog.mark_read`;\n- `POST /v1/changelog/entries`, the maintainer's `changelog.write`;\n- exceptions mapped to `changelog.entry_not_found` and `changelog.entry_exists` (D122);\n- the router registered in `AppFactory.build()` (`api/app_factory.py`), beside K23's roadmap router.\nThen regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent, so that it holds the roadmap and changelog routes. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count.\n\nSpecifications: UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), S-F25-28 [docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md), D122 [docs/specs/06-decisions/ux/d122-error-message-standard.md](docs/specs/06-decisions/ux/d122-error-message-standard.md), Performance [docs/specs/05-non-functional/performance.md](docs/specs/05-non-functional/performance.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md).\n`AGENT.md` rules apply. Report a wrong test in `blocked_by` (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/api` passes. `uv run mypy backend/devops/src` passes. `uv run --package devops pytest backend/devops/tests -n 2` passes. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 6
  },
  {
    "id": "K25",
    "title": "READMEs: backend/devops and backend",
    "agent": "doc-writer",
    "depends_on": [
      "K17",
      "K24"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/README.md",
      "backend/.graphify/"
    ],
    "brief": "Update the README of `backend/devops` (written by T1.06) and the README of the folder above it, `backend`, to the shape of TKT-29 with the `readme` skill (`.claude/skills/readme/`).\n\nIn `backend/devops/README.md`:\n- Business logic: the public roadmap of accepted tickets (BR-F25-18: never declined, pending, vulnerability or health-data, no reporter named), and the module changelog of the installed modules only (BR-F25-21: breaking first, before-installation marks), with their IDs.\n- How it works: a Mermaid diagram and the steps linked to their files. A maintainer publishes, GitHub is read, eligibility is checked, the item is stored and audited, the release notes of `release.yml` ship it, and the changelog reads the entries, installed modules and read marks.\n- Configuration: the `roadmap` and `changelog` sections of `conf/app.yaml`, and the data files and their format.\n- The endpoints, Structure and Testing.\nSay what is not built yet, with the ticket that brings it, without inventing anything (TKT-8). Then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` and update the parents' status, tree and links.\n\nSpecifications to cite: UC-F25-25 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md), UC-F25-28 [docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md), BR-F25-18 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md), BR-F25-21 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md), BR-F25-09 [docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), E-F25-16 [docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md), FL-F25-07 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md), Release and versioning [docs/technical/delivery/release-and-versioning.md](docs/technical/delivery/release-and-versioning.md), DevOps [docs/technical/operations/devops.md](docs/technical/operations/devops.md), D438 [docs/specs/06-decisions/technical/d438-repository-layout.md](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 7
  }
]
```

</details>
