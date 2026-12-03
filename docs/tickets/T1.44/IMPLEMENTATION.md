# T1.44: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

No worker reported a decision for this ticket. Each decision below comes from the plan, the events of [PROGRESS.md](PROGRESS.md), the review or the diff, and says so. Where the reason is not recorded, it is written as an open point.

## 🎯 Constraints

- Every rule judges every package once the transition ends, and nothing reads the old layout (criteria 1 and 2, [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), TKT-27).
- `ticket_refs.py check`, `check_ticket.py` and `ticket_tree.py docs` print nothing on every done ticket (criteria 3 and 23).
- No module-level constant or function in Python, nothing but `from __future__`, `import sys` and `Path` at the top of a harness command, and Pydantic only in the packages ([AGENT.md](../../../AGENT.md), "File shape" and "Harness code").
- No `Any` and no `object` in an annotation, the harness included ([D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), criterion 11).
- The open and closed editions keep their own copy of the service and repository bases, which share a shape only ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)).
- Files are named after their entity and sit in one folder per entity ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md), [D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)), and moves keep the code.
- One test of `tests/conventions/` per trait a test can check, each failing on a fixture of its breach (criteria 8 to 21, 25, 28 to 31).
- What every session loads of [`AGENT.md`](../../../AGENT.md) has a budget (task K82 of the plan).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the done tickets' links reach the final paths | The rewriter, then the coordinator fix to the final D580 and D581 paths | Keep the round-1 targets | Historical changes tables of T0.10 and T1.20 show duplicate rows |
| [D2](#d2) | Where the typed JSON lives in the harness | `JsonTypes` class attributes in `erp_harness` and `erp_ci` | A module-level alias | A `type` statement inside a class |
| [D3](#d3) | How the new rules are enforced | One AST scanner class per rule, with its own test and fixtures | Not stated | Eleven new scanner folders to maintain |
| [D4](#d4) | The three devops name clashes of D579 | Sub-folders by kind | Rename one file of each pair | Deeper folders |
| [D5](#d5) | How runnables share a base | A `BaseRunnable` holding only the logger, once in the shared library and once in `devops` | Give `Runnable` and `AsyncRunnable` the same methods through one class | A constructor-only base |
| [D6](#d6) | The runs router's error bodies | Fold `RunProblemBuilder` into the `ProblemHandler` family | Keep `RunProblemBuilder` | One more handler class |
| [D7](#d7) | Folder number in `devops` | Singular folder names (`service/budget`) | The plural of D580's example | Open against D580 |
| [D8](#d8) | Factories in the shared-name rule | `factories/` is a group of its own | Compare factories' `create()` with services' | A carve-out without its fixture test |
| [D9](#d9) | Where the list of rules a test enforces lives | [`docs/technical/architecture/conventions.md`](../../../docs/technical/architecture/conventions.md), linked from [`AGENT.md`](../../../AGENT.md) | Keep it in [`AGENT.md`](../../../AGENT.md) | Criteria 24, 25, 28 and 32 word an older place |
| [D10](#d10) | How the entity-folder test isolates its list | `monkeypatch` of the scanner's `NO_ENTITY_FOLDERS` | Restore the shared list after each test | A fixture that patches a module attribute |
| [D11](#d11) | How the plan outline reaches the run | Read in parts after the gate | One relayed outline | Three more runner calls |

## <a id="d1"></a>D1: How the done tickets' links reach the final paths

**Chosen:** the rewriter of [`ticket_documents_rewriter.py:13`](../../../.claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py#L13) then a coordinator fix that points `retired-paths.yaml` and the links at the final D580 and D581 destinations · **Where:** [`retired-paths.yaml`](tests-evidences/retired-paths.yaml) · **Source:** review round 3 and the person's decision of 2026-12-03 11:37, in [PROGRESS.md](PROGRESS.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Final paths | Every link of the done tickets resolves in the working tree (306 targets checked in the review), which criterion 3 asks | The rewrite collapsed per-file paths onto grouped files: T0.10 and T1.20 now show duplicate or mis-mapped changes-table rows |
| Round-1 targets (the plan's first rewrite) | Mechanical, one pass of the script | Round 3 found the done tickets linking to paths D580 had moved again: 26 dead links in `T0.10/EXPLAIN.md` and a blocking finding |

**Trade-off:** the historical changes tables no longer describe what each ticket added, in exchange for working links. The follow-up lists the cleanup.

**Revisit when:** a ticket regenerates its changes table with `changes --write`, which would drop the duplicate rows.

## <a id="d2"></a>D2: Where the typed JSON lives in the harness

**Chosen:** `JsonTypes.Value` and `JsonTypes.Object` as class attributes · **Where:** [`json_types.py:20-21`](../../../.claude/scripts/erp_harness/models/json_types.py#L20-L21) and [`json_types.py:20-21`](../../../.github/scripts/erp_ci/models/json_types.py#L20-L21) · **Source:** TICKET.md assumption, D577

| Option | For | Against |
| --- | --- | --- |
| ✅ Class attributes of `JsonTypes` | AGENT.md forbids module-level constants, and D577 names `JsonTypes.Value` and `JsonTypes.Object` | A `type` statement inside a class body, and the same class written twice |
| A module-level alias | The common Python style | Breaks "nothing else sits at module level" in [AGENT.md](../../../AGENT.md) |

**Trade-off:** the harness and the CI each keep a copy, since the harness and CI packages share no library. The reason for two copies rather than one is not recorded: open point.

**Revisit when:** the harness and the CI share a package.

## <a id="d3"></a>D3: How the new rules are enforced

**Chosen:** one scanner class per rule, parsing with `ast`, with its test on a fixture and on the repository, e.g. [`EndpointScanner`](../../../tests/conventions/endpoints/endpoint_scanner.py#L11) · **Source:** criteria 8 to 31

| Option | For | Against |
| --- | --- | --- |
| ✅ A scanner and its test per trait | Criteria ask for "a fixture of the breach" per rule, and AGENT.md's "Rules a test enforces" is `tests/conventions/` | Eleven new folders, each with a scanner and two test files |
| Another mechanism | No alternative was named in the ticket, the plan or the review | Not considered here: open point |

**Trade-off:** each rule costs a scanner class, accepted because the ticket's acceptance criteria require the test form.

**Revisit when:** the number of scanners makes a shared base worth its own decision. The review already asks that the D578 base names be defined once.

## <a id="d4"></a>D4: The three devops name clashes of D579

**Chosen:** sub-folders by kind (`entities/services/base.py`, `entities/repositories/base.py`, `tests/entities/services/` and `repositories/`), and `stand_in_request.py` renamed to `stand_in.py` · **Source:** the owner's choice of 2026-12-01 16:28, in PROGRESS.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Sub-folders by kind | Dropping the suffix would leave two files named `base.py` in one folder, and the owner chose it | One more level in `backend/devops` |
| Another file name | Not named in the record | The ticket says to ask the owner rather than choose another name ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)) |

**Trade-off:** deeper folders for names that stay the entity's.

**Revisit when:** D579's wording on clashes changes.

## <a id="d5"></a>D5: How runnables share a base

**Chosen:** [`BaseRunnable`](../../../backend/shared/lifecycle/src/erp_lifecycle/runnables/base_runnable.py#L8) holds only the constructor, and `Runnable` and `AsyncRunnable` extend it; `devops` has its own ([`base_runnable.py:8`](../../../backend/devops/src/erp_devops/lifecycle/runnables/base_runnable.py#L8)) · **Source:** plan task K77, after the plan change of 2026-12-03 09:16

| Option | For | Against |
| --- | --- | --- |
| ✅ A base with the constructor only | The two kinds share `initialize`, `run`, `close` and `execute`, and AGENT.md says classes sharing a public method name share a base. The base's docstring says a sync and an async method cannot override each other under mypy | The base holds no behaviour |
| Give `BaseService` and `BaseRepository` an `__init__` | The first brief of K77 asked for it | It contradicted D578, which leaves them without one; the run stopped on it and the brief was changed |

**Trade-off:** two copies of the base, one per edition, because `devops` may not link AGPL code ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)).

**Revisit when:** mypy can type a base with both a sync and an async `run`.

## <a id="d6"></a>D6: The runs router's error bodies

**Chosen:** [`RunProblemHandler`](../../../backend/devops/src/erp_devops/api/exception_handlers/run_problem_handler.py#L31), on the catalogue codes, and `RunProblemBuilder` deleted · **Source:** the plan change of 2026-12-01 21:37 and criterion 27

| Option | For | Against |
| --- | --- | --- |
| ✅ One handler family | The person asked for no redundancy; no module under `backend/devops/src` builds an `application/problem+json` body by hand | The runs tests of T1.12 had to be rewritten (task K40) |
| Keep `RunProblemBuilder` | No change to T1.12's code | Two ways to build the same answer |

**Trade-off:** a rewrite of tests for one way to answer an error.

**Revisit when:** a second answer format is needed beside problem+json.

## <a id="d7"></a>D7: Singular folder names in `devops`

**Chosen:** `service/budget`, `service/cost`, `service/copy`, `service/run_admission`, `storage/request_budget`, `storage/budget_notice` · **Source:** read from the diff, raised by the review

| Option | For | Against |
| --- | --- | --- |
| ✅ Singular, as it is | The codemod produced them, and the scanner does not check plurality | D580's example names plural folders |
| Plural | D580's example | Not done in this ticket |

**Trade-off:** the reason for the singular choice is not recorded: open point. The review lists it as a follow-up.

**Revisit when:** the person decides between renaming and recording a decision, and the scanner checks it.

## <a id="d8"></a>D8: Factories in the shared-name rule

**Chosen:** a layer's `factories/` folder is a group of its own ([`shared_name_scanner.py:55-58`](../../../tests/conventions/shared_names/shared_name_scanner.py#L55-L58)) · **Source:** read from the diff, raised by the review

| Option | For | Against |
| --- | --- | --- |
| ✅ A group of its own | AGENT.md requires factories in the layer, so their `create()` would otherwise clash with the services' `create()` | A narrow carve-out with no fixture test and no line in `conventions.md` yet |
| Compare them with the layer | One rule, no exception | Fails on a factory the rules require |

**Trade-off:** an exception the rule's text does not state.

**Revisit when:** the follow-up adds the fixture test and the page line.

## <a id="d9"></a>D9: Where the rules a test enforces are listed

**Chosen:** [`conventions.md`](../../../docs/technical/architecture/conventions.md), linked from [AGENT.md](../../../AGENT.md) · **Source:** plan task K82

| Option | For | Against |
| --- | --- | --- |
| ✅ A design page | AGENT.md has a budget for what every session loads | The criteria 24, 25, 28 and 32 still say AGENT.md lists them |
| Keep the list in AGENT.md | The wording of the ticket | Over the budget; the precise figure is not given in the record: open point |

**Trade-off:** one more hop to read the list.

**Revisit when:** the criteria are reworded, as the follow-up asks.

## <a id="d10"></a>D10: How the entity-folder test isolates its list

**Chosen:** [`listed`](../../../tests/conventions/entity_folders/test_entity_folder_scanner.py#L81) patches the scanner module's `NO_ENTITY_FOLDERS` with an empty dict · **Source:** coordinator fix of 2026-12-03 09:57, replaced by K55 in round 2

| Option | For | Against |
| --- | --- | --- |
| ✅ Monkeypatch | The shared list is never touched, so no xdist worker leaks keys into the repository test | The test depends on a module attribute name |
| Restore the list whole after each test | First coordinator fix | Round 2 failed on a stale copy of it, and K55's version was cleaner |

**Trade-off:** a patched attribute for no shared state.

**Revisit when:** the list becomes a constructor argument of the scanner.

## <a id="d11"></a>D11: How the plan outline reaches the run

**Chosen:** `plan.py outline --part I/N`, read after the gate in three runner calls and joined by task id ([`ticket-run.js:576-589`](../../../.claude/workflows/ticket-run.js#L576-L589)) · **Source:** harness gap closed by the coordinator and approved by the person (TKT-22, TKT-7)

| Option | For | Against |
| --- | --- | --- |
| ✅ Parts | The haiku runner would not relay the 28.6 KB outline of 83 tasks word for word; the gate stopped three times | Three runner calls instead of one |
| One relayed outline | One call | It failed three times |

**Trade-off:** more calls for a reliable gate. Tests are in [`tests/harness/plan/test_plan_outline_parts.py`](../../../tests/harness/plan/test_plan_outline_parts.py) and [`tests/harness/workflows/gate_output/test_outline_parts.py`](../../../tests/harness/workflows/gate_output/test_outline_parts.py).

**Revisit when:** the runner's output limit changes.

## 📝 Assumptions behind the choices

- The recorded decision of 2026-12-03 11:37 and 11:38, a coordinator fix after which `ticket_tree.py docs` prints only the changes-table line: supports [D1](#d1).
- The reused code checks verdict (the code tree 73fec669 is unchanged): supports [D1](#d1) and [D9](#d9), whose fixes touch documents only.
