# PLAN: T1.37 Services under `backend/`

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [Repository layout](../../technical/architecture/repository-layout.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
<!-- /ticket:specs -->

## Summary

T1.37 moves platform and devops from `backend/services/<service>/` to `backend/<service>/` (D576) with a harness codemod (TKT-33), and adds `tests/layout/test_repository_paths.py`, which catches dead paths. The plan has 15 tasks in 5 waves.

Wave 1 has 5 test-writer tasks:

- K01: tests of the codemod (ServiceMove and its command).
- K02: tests of RetiredLines and RepositoryPaths, including the new repository test.
- K03: the layout, Compose and Dependabot tests that name the folders.
- K04: the services' own tests that reach outside their folder: the image test, the app factory test, the contract test and the AGPL boundary test.
- K05: the front-end test and the e2e fixtures' comments.

Waves 2 to 4 are a chain of implementer tasks:

- K06 builds RetiredLines and RepositoryPaths on DocumentLinks, the link check of `ticket_tree.py docs`.
- K07 builds ServiceMove, its report, its exception, MoveServicesCommand and `.claude/scripts/layout/move_services.py`.
- K08 runs the codemod. It moves the two folders, fixes their relative links and rewrites every path in scope, `docs/specs/` included. It then fixes `pyproject.toml`, the platform Dockerfile and `uv.lock`.

Wave 5 has 7 tasks in parallel:

- K09 (implementer): `.github/dependabot.yml`, `python.yml`, `compose.e2e.yaml` and the regenerated Bruno collection.
- K10 to K15 (doc-writers):
  - K10: merges `backend/services/README.md` into `backend/README.md` and removes `backend/services/`.
  - K11 and K12: the `platform` and `devops` READMEs with their graphs.
  - K13: `AGENT.md`, `CONTRIBUTING.md` and the root README.
  - K14: the `docs/technical/` pages.
  - K15: the `frontend/packages/` READMEs.

Two of the file choices need the person's decision at approval:

- **The specifications.** K08 rewrites `docs/specs/`, which the harness rules treat as read-only, because D576 orders that rewrite for T1.37.
- **T1.19's files.** No task gets `docs/technical/delivery/ci-cd-and-stages.md`, which T1.19 holds, and K08 skips it.

The tickets these tasks build on:

- **T1.11:** the plan uses none of its interface.
- **The harness tooling for both layouts, already merged:** BackendLayout, the Dependabot globs and the uv globs. The plan uses all of these.

## Assumptions

- Documents of done tickets keep the old paths until T1.44, so the codemod and the new test skip them; which tickets are done is read from `done_tickets()` of `tickets.py` (TKT-23).
- The devops service lives in the private repository of the closed service; whether this checkout holds its folder is settled at planning.
- The roadmap names the merge of `backend/services/README.md` into `backend/README.md` but not how the texts are combined; the planner chooses it under the readme skill.
- The row names no use case, business rule or requirement, so the acceptance criteria verify D576 and D388 only.
- The ticket graph gives T1.37 the dependency T1.11 only; the open tickets' plans are planned again by their owners (D576).
- No screen is built: the front-end edits only rewrite folder paths. No budget is touched.
- PROGRESS.md and tests-evidences/ (with a .gitkeep) were created; the Bash tool was unavailable, so check_ticket.py was not run by me.
- Specifications: the planner's rule says `docs/specs/` is read-only for every task. D576 (Consequences, 'The paths move with the code') and acceptance criterion 5 order T1.37 to rewrite `backend/services/<service>` as `backend/<service>` in the specifications and in the roadmap with its ticket graph. K08 therefore rewrites `docs/specs/` by script, paths only, and changes no statement. The person decides this at plan approval. If the person refuses it, K08 runs the codemod with `--skip` for each `docs/specs` file and the person runs it on a specs branch, and until then `tests/layout/test_repository_paths.py` fails on those files.
- Criterion 5 ('grep -r backend/services finds it only in the documents of done tickets') is read as applying to the files the ticket lists and the new test scans. D576 says the harness, CI and the start rule read both layouts until T1.44. So the harness and CI code and their tests keep naming `backend/services` as the old layout they still accept, and the codemod leaves them out: `.claude/` (agents' prompts, hooks, `erp_harness`), `.github/scripts/`, `tests/harness/`, `tests/ci/` fixtures and `tests/conventions/`.
- The D576 page, and every line that names both the old and the new path (a sentence that states the move, such as the T1.37, T1.38 and T1.40 rows of the P1 page), record the move: the codemod leaves them as they are and the new test accepts them. The documents of T1.37 itself are left out like those of done tickets, because they describe the move.
- Open tickets' documents: D576 asks T1.37 to rewrite them, but they are untracked in the shared checkout, are missing from a worker's worktree and belong to their own tickets (TKT-16). No task holds them. After integration the coordinator runs `python3 .claude/scripts/layout/move_services.py --open-tickets` in the shared checkout. Their plans are planned again by their owners (D576).
- T1.19 holds `docs/technical/delivery/ci-cd-and-stages.md`, which names `backend/services` twice. K08 skips it and no task gets it. T1.37's areas (docs, tests/ci) overlap T1.19's files, so the start rule holds T1.37 until T1.19 is done. If the file is still unchanged when T1.37 runs, the coordinator approves adding it to K08 (TKT-11). Otherwise `tests/layout/test_repository_paths.py` fails on it.
- The checkout holds `backend/services/devops/`, so devops moves here like platform. This settles the TICKET.md assumption.
- Merging the READMEs: `backend/README.md` takes the content of `backend/services/README.md` into its own sections, the service rows of the Overview table included, and `backend/services/README.md` is deleted. Its `backend/services/.graphify/` is removed with it by K10, because without its README the folder is no longer a container whose graph is derived. If integrate refuses that removal, the coordinator removes the empty folder.
- AGENT.md keeps its models layer rows, with a sentence saying T1.41 to T1.43 move the open services' models into `erp_models`. `tests/conventions/` still enforces that layer, and D576 gives that section to T1.42. T1.37 changes only the folder rule, how a service is recognised by its Dockerfile, the import names and the commands.
- The new test checks a Dependabot directory, or a Dockerfile COPY source written with a glob, only when it is a literal path. The glob `/frontend/portals/*` names no folder yet and stays.
- If the new test finds a dead link that existed before this ticket and lies outside the files the move changes, it is reported, not fixed: the specifications are read-only.
- The codemod moves folders with `Path.rename`. The hand-off records the move as deletions and additions (`git diff --no-renames`), and the history follows when the ticket is committed.
- Wave 1 test-writers edit the services' tests at their old paths (K04), and the move carries those edits to `backend/platform/` and `backend/devops/`. Those tests fail between waves 1 and 4.
- The codemod leaves the derived files alone (`backend/models/importers.yaml` and every `.graphify/`), and the README tasks or integrate redraw them. It also leaves `uv.lock` alone: K08 regenerates it with `uv lock`.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06) | 1 of 1 |
| 3 | [K07](#k07) | 1 of 1 |
| 4 | [K08](#k08) | 1 of 1 |
| 5 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | 7 of 7 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the service move codemod and its command | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K02](#k02) Tests of the retired lines and of tests/layout/test_repository_paths.py | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K03](#k03) Layout, Compose and Dependabot tests on the moved folders | 🧪 test-writer | none | [K08](#k08), [K09](#k09) |
| 1 | [K04](#k04) The services' own tests that reach outside their folder, AGPL boundary included | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K05](#k05) Front-end test and e2e fixture comments on the moved folders | 🧪 test-writer | none | [K08](#k08) |
| 2 | [K06](#k06) RetiredLines and RepositoryPaths: the dead-path check | 🐍 implementer | [K02](#k02) | [K07](#k07) |
| 3 | [K07](#k07) ServiceMove codemod and its move_services.py command | 🐍 implementer | [K01](#k01), [K06](#k06) | [K08](#k08) |
| 4 | [K08](#k08) Run the move: services under backend/, paths rewritten, workspace and Dockerfiles fixed | 🐍 implementer | [K07](#k07), [K03](#k03), [K04](#k04), [K05](#k05) | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) |
| 5 | [K09](#k09) Dependabot, the Python workflow, Compose and the Bruno collection after the move | 🐍 implementer | [K08](#k08), [K03](#k03) | none |
| 5 | [K10](#k10) Merge backend/services/README.md into backend/README.md and remove backend/services/ | 📝 doc-writer | [K08](#k08) | none |
| 5 | [K11](#k11) README and graph of backend/platform | 📝 doc-writer | [K08](#k08) | none |
| 5 | [K12](#k12) README and graph of backend/devops | 📝 doc-writer | [K08](#k08) | none |
| 5 | [K13](#k13) AGENT.md, CONTRIBUTING.md and the root README on the new layout | 📝 doc-writer | [K08](#k08) | none |
| 5 | [K14](#k14) The docs/technical pages on the moved services | 📝 doc-writer | [K08](#k08) | none |
| 5 | [K15](#k15) The frontend/packages READMEs on the moved OpenAPI document | 📝 doc-writer | [K08](#k08) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the service move codemod and its command"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the retired lines and of tests/layout/test_repository_paths.py"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Layout, Compose and Dependabot tests on the moved folders"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>The services' own tests that reach outside their folder, AGPL boundary included"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Front-end test and e2e fixture comments on the moved folders"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>RetiredLines and RepositoryPaths: the dead-path check"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K07["K07 · 🐍 implementer<br/>ServiceMove codemod and its move_services.py command"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K08["K08 · 🐍 implementer<br/>Run the move: services under backend/, paths rewritten, workspace and Dockerfiles fixed"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Dependabot, the Python workflow, Compose and the Bruno collection after the move"]:::implementer
    K10["K10 · 📝 doc-writer<br/>Merge backend/services/README.md into backend/README.md and remove backend/services/"]:::doc_writer
    K11["K11 · 📝 doc-writer<br/>README and graph of backend/platform"]:::doc_writer
    K12["K12 · 📝 doc-writer<br/>README and graph of backend/devops"]:::doc_writer
    K13["K13 · 📝 doc-writer<br/>AGENT.md, CONTRIBUTING.md and the root README on the new layout"]:::doc_writer
    K14["K14 · 📝 doc-writer<br/>The docs/technical pages on the moved services"]:::doc_writer
    K15["K15 · 📝 doc-writer<br/>The frontend/packages READMEs on the moved OpenAPI document"]:::doc_writer
  end
  K02 --> K06
  K01 --> K07
  K06 --> K07
  K07 --> K08
  K03 --> K08
  K04 --> K08
  K05 --> K08
  K08 --> K09
  K03 --> K09
  K08 --> K10
  K08 --> K11
  K08 --> K12
  K08 --> K13
  K08 --> K14
  K08 --> K15
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the service move codemod and its command

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/harness/layout/moves/conftest.py`
- `tests/harness/layout/moves/test_service_move.py`
- `tests/harness/layout/commands/test_move_services_command.py`

**Done when:** python3 -m py_compile tests/harness/layout/moves/conftest.py tests/harness/layout/moves/test_service_move.py tests/harness/layout/commands/test_move_services_command.py exits 0, and uv run ruff check on those files passes (the tests fail on ImportError until K07 lands).

**Brief:**

Write the tests of the harness codemod that moves the services from backend/services/&lt;service>/ to backend/&lt;service>/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, which revises D438, docs/specs/06-decisions/technical/d438-repository-layout.md; design page docs/technical/architecture/repository-layout.md). The codemod is harness code (TKT-33, docs/harness/rules/tkt-33.md): its classes are in .claude/scripts/erp_harness/, which is on pytest's pythonpath, and tests run its command file as a child process. The code does not exist yet (task K07 writes it): write the tests against the interface below and nothing else. Follow AGENT.md, Tests: one Test&lt;Subject> class per file, sentence names, pytest.raises(SEServiceMoveError) imported from erp_harness.layout.models.exceptions, pytest.mark.parametrize for cases of one behaviour, no unittest.mock, real fixture trees in tmp_path (put the fixture that builds a small tree in tests/harness/layout/moves/conftest.py: backend/services/platform/ and backend/services/devops/ each with a Dockerfile, pyproject.toml and a README.md whose links climb with ../../../docs/... and ../../models/README.md, a backend/services/README.md, backend/models/README.md, docs/a.md, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, docs/tickets/T9.99/TICKET.md, .claude/x.md, tests/harness/x.py, frontend/node_modules/x/README.md).

Cover: services() lists only the folders holding a Dockerfile; move() renames them to backend/&lt;name>, returns the sorted (old, new) pairs and a second call returns []; move() raises SEServiceMoveError and moves nothing when one target already exists; relink() keeps every relative link of a moved Markdown file opening the same file (../../../docs/a.md becomes ../../docs/a.md, ../../models/README.md becomes ../models/README.md, a link to the other moved service and a link inside the folder still open their file, an HTML href="..." too); rewrite_text() turns backend/services/platform/x, backend/services/&lt;service>/ and /backend/services/* into backend/platform/x, backend/&lt;service>/ and /backend/*, leaves a line that names both backend/services/devops and backend/devops unchanged, and leaves a bare `backend/services` alone; rewrite() changes files in SCOPE only, never docs/tickets/, the D576 page, a skipped file, a node_modules file, .claude/ or tests/harness/; rewrite(tickets=["T9.99"]) changes only that ticket's documents; remaining() reports the bare `backend/services` line as "&lt;path>:&lt;line>: &lt;text>"; apply() returns a ServiceMoveReport and a second apply() reports nothing moved, relinked or rewritten. For the command: exit 0 on a tree with nothing left, the "moved &lt;old> -> &lt;new>" lines printed; exit 1 when a line remains; exit 2 and the usage on stderr for an unknown option; --skip &lt;path> leaves that file untouched.

Interface:
Harness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.

Module erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):
@dataclass(frozen=True)
class ServiceMoveReport:
    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as ("backend/services/platform", "backend/platform")
    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root
    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root
    remaining: Tuple[str, ...]  # "&lt;path>:&lt;line>: &lt;text>" lines that still name a retired path

Package erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = ["SEServiceMoveError"]):
class SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/&lt;name> already exists.

Module erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):
class ServiceMove:
    OLD_FOLDER: ClassVar[str] = "backend/services"
    NEW_FOLDER: ClassVar[str] = "backend"
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    SCOPE: ClassVar[Tuple[str, ...]] = ("docs/", "backend/", "frontend/", "infra/", "bruno/", "tests/layout/", "tests/infra/", ".github/workflows/", ".github/dependabot.yml", "AGENT.md", "CLAUDE.md", "CONTRIBUTING.md", "README.md", "compose.e2e.yaml", "pyproject.toml")
    LEFT_OUT: ClassVar[Tuple[str, ...]] = ("docs/tickets/", "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md")
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"node_modules", ".git", ".venv", "__pycache__", "dist", ".graphify"})
    TICKETS: ClassVar[str] = "docs/tickets"
    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)
    def services(self) -> List[str]  # sorted "backend/services/&lt;name>" of every visible folder of backend/services/ that holds a Dockerfile
    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept
    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/&lt;name> exists; then renames each service folder to backend/&lt;name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move
    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href="target" and src="target" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted
    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/&lt;ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is
    def remaining(self) -> List[str]  # "&lt;path>:&lt;line>: &lt;text>" of each line of the files rewrite() covers for which names_retired is True and records_move is False
    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing

Module erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):
class MoveServicesCommand(HarnessCommand):
    MOVE_TICKET: ClassVar[str] = "T1.37"
    USAGE: ClassVar[str] = "usage: move_services.py [--root &lt;repo root>] [--skip &lt;path>]... [--open-tickets]"
    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None
    def handle(self, argv: List[str]) -> int
  Default: ServiceMove(root, skipped).apply(); prints "moved &lt;old> -> &lt;new>" per move, "rewritten &lt;n> files", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/&lt;ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.
Command file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).
DoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].

Tests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).

### <a id="k02"></a>K02: Tests of the retired lines and of tests/layout/test_repository_paths.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/harness/layout/paths/test_retired_lines.py`
- `tests/layout/test_repository_paths.py`

**Done when:** python3 -m py_compile tests/harness/layout/paths/test_retired_lines.py tests/layout/test_repository_paths.py exits 0, and uv run ruff check on both files passes (they fail on ImportError until K06 lands).

**Brief:**

Write the tests of the repository's dead-path check that D576 asks of T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Choice, 'Consistent at each step': a test of the repository fails when a file names a path that no longer exists), on the layout of D438 as revised (docs/specs/06-decisions/technical/d438-repository-layout.md, design page docs/technical/architecture/repository-layout.md). The check is harness code (TKT-33, docs/harness/rules/tkt-33.md) in .claude/scripts/erp_harness/, on pytest's pythonpath. It reuses DocumentLinks, the link check of ticket_tree.py docs (erp_harness.tickets.tree.documents.document_links). The code does not exist yet (task K06 writes it): write against the interface below only. Follow AGENT.md, Tests (one Test&lt;Subject> class per file, sentence names, parametrize, real files in tmp_path, no mocks). tests/layout/ holds 4 Python files: this file makes 5, so put no helpers file beside it.

tests/harness/layout/paths/test_retired_lines.py: names_retired is True for backend/services/x, `backend/services`, 'backend/services.' and False for backend/servicesx and backend/platform; records_move is True for a line naming backend/services/&lt;service>/ and backend/&lt;service>/, or backend/services/devops and backend/devops, and False for a line naming only backend/services/devops; rewrite_line rewrites backend/services/platform/Dockerfile, ../../../backend/services/platform/openapi.json, /backend/services/* and backend/services/&lt;service>, leaves a bare `backend/services` and a records_move line unchanged.

tests/layout/test_repository_paths.py, class TestRepositoryPaths with ROOT = Path(__file__).resolve().parents[2]: one fixture tree in tmp_path per kind of dead path (acceptance criterion 6 of docs/tickets/T1.37/TICKET.md), each asserting that problems() holds exactly one problem starting with the path of the file: a README.md link to a missing file; an href in a docs/technical page to a missing file; a Dockerfile COPY of a missing source; a compose.e2e.yaml build context that is no folder; a compose dockerfile that is no file; a .github/dependabot.yml directory that is no folder; a package.json script --input to a missing file; AGENT.md naming backend/services/x (retired path). And the cases that pass: a clean tree gives []; a link inside a fenced code block, an https link and a #anchor are ignored; a COPY --from line is ignored; a dependabot directory with * is ignored; a line naming backend/services/devops and backend/devops passes; the D576 page naming backend/services passes; docs/tickets/ and node_modules/ are not scanned. Last, test_the_repository_names_no_dead_path asserts RepositoryPaths(ROOT).problems() == [] (it fails until the move and the documents land).

Interface:
Harness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).

Module erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):
class RetiredLines:
    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = ("backend/services",)
    OLD_PREFIX: ClassVar[str] = "backend/services/"
    NEW_PREFIX: ClassVar[str] = "backend/"
    def __init__(self, logger: Optional[Logger] = None) -> None
    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, "_" or "-" ("backend/services/x", "`backend/services`" and "backend/services." count; "backend/servicesx" does not)
    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, "_", "-", "&lt;", ">", "*"), the line names both "backend/services/&lt;seg>" and "backend/&lt;seg>": a sentence that states the move itself
    def rewrite_line(self, line: str) -> str  # every "backend/services/" followed by a letter, digit, "_", "&lt;", "*" or "{" becomes "backend/"; a line for which records_move is True is returned unchanged, as is any other text

Module erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):
class RepositoryPaths:
    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = ("docs/specs", "docs/technical", "infra", "bruno", ".github/workflows")
    SCANNED_FILES: ClassVar[Tuple[str, ...]] = ("AGENT.md", "CLAUDE.md", "compose.e2e.yaml", ".github/dependabot.yml", "pyproject.toml")
    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = ("README.md", "Dockerfile", "package.json")
    LEFT_OUT: ClassVar[Tuple[str, ...]] = ("docs/tickets/",)
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"node_modules", ".git", ".venv", "__pycache__", "dist", ".graphify"})
    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = ("docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md",)
    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None
    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with "."; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out
    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href="target" and src="target" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not "#...", not starting with "/" or "&lt;") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its "does not exist" problems
    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level "services" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every "directory" and "directories" entry of "updates" without *, ? or [ must be a folder of root (leading "/" stripped); package.json: each "--input &lt;path>" or "--input=&lt;path>" of its "scripts" must exist relative to the package.json's folder
    def retired_path_problems(self) -> List[str]  # "&lt;path>:&lt;line>: names the retired path &lt;retired>." for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out
    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order
Every problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem "&lt;path>: cannot be read." It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).

Tests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).

### <a id="k03"></a>K03: Layout, Compose and Dependabot tests on the moved folders

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/layout/test_uv_workspace.py`
- `tests/layout/test_folder_readmes.py`
- `tests/infra/compose/e2e/helpers.py`
- `tests/ci/dependabot/test_dependabot.py`

**Done when:** uv run pytest tests/layout/test_uv_workspace.py tests/layout/test_folder_readmes.py tests/infra/compose tests/ci/dependabot --collect-only -q exits 0, and uv run ruff check on the four files passes.

**Brief:**

Rewrite the repository tests that name the service folders so that they expect the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every service directly under backend/, recognised by its Dockerfile, names unchanged), which revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The move itself is task K08. Edit only these four files and keep their existing tests. Follow AGENT.md, Tests.
- tests/layout/test_uv_workspace.py: EXPECTED_MEMBERS without "backend/services/*", EXPECTED_EXCLUDES == ["backend/shared"], and a new test that no member, exclude or ruff per-file-ignore key of pyproject.toml names backend/services; parametrize the 'named project for Python 3.13' and 'pinned in the one lock' tests over backend/platform and backend/devops as well.
- tests/layout/test_folder_readmes.py: drop the OLD_SERVICES transition (backend/services is gone) and add backend/platform and backend/devops to FOLDERS.
- tests/infra/compose/e2e/helpers.py: BUILT_SERVICES["platform"] = "backend/platform/Dockerfile".
- tests/ci/dependabot/test_dependabot.py: drop the D438 case of LAYOUTS (dependabot.yml no longer lists /backend/services/*); keep the D576, portal and front-end cases.
These tests fail until K08 and K09 land.

Interface:
The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.
- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_&lt;service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.
- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.
- pyproject.toml [tool.uv.workspace]: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"], exclude = ["backend/shared"]; [tool.ruff.lint.per-file-ignores] holds "backend/*/src/*/api/v1/**" = ["D301"] and no key naming backend/services.
- uv.lock: editable sources "backend/devops" and "backend/platform"; uv lock --check passes.
- compose.e2e.yaml: service platform builds with context "." and dockerfile "backend/platform/Dockerfile".
- .github/dependabot.yml: the one docker entry's directories are ["/backend/*", "/frontend/*", "/frontend/portals/*"].
- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.
- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in "generate" and "check:generated".
- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).

### <a id="k04"></a>K04: The services' own tests that reach outside their folder, AGPL boundary included

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/services/platform/tests/image/test_image.py`
- `backend/services/platform/tests/api/test_app_factory.py`
- `backend/services/platform/tests/contracts/test_committed_document.py`
- `backend/services/devops/tests/boundary/helpers.py`
- `backend/services/devops/tests/boundary/test_agpl_boundary_scanner.py`

**Done when:** uv run --package platform pytest backend/services/platform/tests/image backend/services/platform/tests/api/test_app_factory.py backend/services/platform/tests/contracts --collect-only -q and uv run --package devops pytest backend/services/devops/tests/boundary -n 2 both exit 0 (the boundary scanner tests pass already: they use tmp_path trees), and uv run ruff check on the five files passes.

**Brief:**

Edit the tests of the two services that name or climb to a folder outside the service, so that they hold once K08 moves backend/services/&lt;service>/ to backend/&lt;service>/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). Edit them at their current paths: the move carries them to backend/platform/ and backend/devops/. The AGPL boundary test must keep passing once devops has moved like platform (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). Change nothing else, and keep every test's meaning. Follow AGENT.md, Tests.
- platform tests/image/test_image.py: DOCKERFILE = "backend/platform/Dockerfile", ROOT = Path(__file__).resolve().parents[4].
- platform tests/api/test_app_factory.py: the refusal-code catalogue is reached as SERVICE_DIR.parent / "shared" / "context" / "conf" / "catalogs" / "refusal_codes.yaml" (backend/ is now the service folder's parent).
- platform tests/contracts/test_committed_document.py: the hint command names backend/platform.
- devops tests/boundary/helpers.py: SOURCE_FILE = "backend/platform/src/erp_platform/api/app_factory.py".
- devops tests/boundary/test_agpl_boundary_scanner.py: the fake AGPL trees use backend/x/src/erp_devops/__init__.py and fake_agpl / "backend" / "devops" in place of the backend/services forms; first read tests/boundary/agpl_boundary_scanner.py and keep each case testing the same rule.
The first three fail until the move.

Interface:
The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.
- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_&lt;service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.
- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.
- pyproject.toml [tool.uv.workspace]: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"], exclude = ["backend/shared"]; [tool.ruff.lint.per-file-ignores] holds "backend/*/src/*/api/v1/**" = ["D301"] and no key naming backend/services.
- uv.lock: editable sources "backend/devops" and "backend/platform"; uv lock --check passes.
- compose.e2e.yaml: service platform builds with context "." and dockerfile "backend/platform/Dockerfile".
- .github/dependabot.yml: the one docker entry's directories are ["/backend/*", "/frontend/*", "/frontend/portals/*"].
- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.
- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in "generate" and "check:generated".
- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).

### <a id="k05"></a>K05: Front-end test and e2e fixture comments on the moved folders

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `frontend/packages/i18n/tests/errors/errorCatalog.test.ts`
- `frontend/devops/e2e/fixtures/intakeApi.ts`
- `frontend/devops/e2e/fixtures/userTicketApi.ts`

**Done when:** pnpm --filter ./frontend/packages/i18n run lint and pnpm --filter ./frontend/devops run lint pass (and run typecheck where the package has it), and grep -n 'backend/services' on the three files prints nothing.

**Brief:**

Rewrite the folder paths of the front-end test files that name a service folder, for the move of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). The ticket builds no screen (Screens touched: none), so no new Playwright test is needed: only folder paths change.
- frontend/packages/i18n/tests/errors/errorCatalog.test.ts: the path segments 'backend/services/platform/conf/catalogs/error_codes.yaml' become 'backend/platform/conf/catalogs/error_codes.yaml'.
- frontend/devops/e2e/fixtures/intakeApi.ts and userTicketApi.ts: the comments that name backend/services/devops name backend/devops.
Change nothing else. The i18n test fails until K08 moves the folder.

Interface:
The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.
- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_&lt;service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.
- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.
- pyproject.toml [tool.uv.workspace]: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"], exclude = ["backend/shared"]; [tool.ruff.lint.per-file-ignores] holds "backend/*/src/*/api/v1/**" = ["D301"] and no key naming backend/services.
- uv.lock: editable sources "backend/devops" and "backend/platform"; uv lock --check passes.
- compose.e2e.yaml: service platform builds with context "." and dockerfile "backend/platform/Dockerfile".
- .github/dependabot.yml: the one docker entry's directories are ["/backend/*", "/frontend/*", "/frontend/portals/*"].
- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.
- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in "generate" and "check:generated".
- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).

### <a id="k06"></a>K06: RetiredLines and RepositoryPaths: the dead-path check

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/paths/__init__.py`
- `.claude/scripts/erp_harness/layout/paths/retired_lines.py`
- `.claude/scripts/erp_harness/layout/paths/repository_paths.py`

**Done when:** uv run pytest tests/harness/layout/paths -n 2 passes; uv run pytest tests/layout/test_repository_paths.py -n 2 -k 'not test_the_repository_names_no_dead_path' passes; uv run pytest tests/conventions -n 2 passes; uv run ruff check .claude/scripts/erp_harness/layout passes.

**Brief:**

Implement the repository's dead-path check that D576 asks of T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step' and Consequences, 'The paths move with the code'; layout of D438, docs/specs/06-decisions/technical/d438-repository-layout.md; design page docs/technical/architecture/repository-layout.md). It is harness code under TKT-33 (docs/harness/rules/tkt-33.md, AGENT.md 'Harness code'): standard library and yaml only, no module docstring, a Google docstring on every class and method, no module constants (ClassVar), the logger as the last constructor argument, one class per file. It goes in a new sub-package .claude/scripts/erp_harness/layout/paths/, because erp_harness/layout/ already holds 3 of its 5 Python files. Reuse DocumentLinks (.claude/scripts/erp_harness/tickets/tree/documents/document_links.py, the link check of ticket_tree.py docs) for the links: strip_non_prose, then link_problems on each relative target, keeping only the problems of a missing file. Make the tests of K02 pass without changing them: tests/harness/layout/paths/test_retired_lines.py and the fixture tests of tests/layout/test_repository_paths.py. test_the_repository_names_no_dead_path fails until the move (K08) and the documents (K09 to K15) land, so leave it failing, but run it once and report what it prints. If it finds a dead link that predates this ticket, outside the files the move changes, list it in your result.

Interface:
Harness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).

Module erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):
class RetiredLines:
    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = ("backend/services",)
    OLD_PREFIX: ClassVar[str] = "backend/services/"
    NEW_PREFIX: ClassVar[str] = "backend/"
    def __init__(self, logger: Optional[Logger] = None) -> None
    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, "_" or "-" ("backend/services/x", "`backend/services`" and "backend/services." count; "backend/servicesx" does not)
    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, "_", "-", "&lt;", ">", "*"), the line names both "backend/services/&lt;seg>" and "backend/&lt;seg>": a sentence that states the move itself
    def rewrite_line(self, line: str) -> str  # every "backend/services/" followed by a letter, digit, "_", "&lt;", "*" or "{" becomes "backend/"; a line for which records_move is True is returned unchanged, as is any other text

Module erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):
class RepositoryPaths:
    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = ("docs/specs", "docs/technical", "infra", "bruno", ".github/workflows")
    SCANNED_FILES: ClassVar[Tuple[str, ...]] = ("AGENT.md", "CLAUDE.md", "compose.e2e.yaml", ".github/dependabot.yml", "pyproject.toml")
    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = ("README.md", "Dockerfile", "package.json")
    LEFT_OUT: ClassVar[Tuple[str, ...]] = ("docs/tickets/",)
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"node_modules", ".git", ".venv", "__pycache__", "dist", ".graphify"})
    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = ("docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md",)
    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None
    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with "."; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out
    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href="target" and src="target" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not "#...", not starting with "/" or "&lt;") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its "does not exist" problems
    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level "services" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every "directory" and "directories" entry of "updates" without *, ? or [ must be a folder of root (leading "/" stripped); package.json: each "--input &lt;path>" or "--input=&lt;path>" of its "scripts" must exist relative to the package.json's folder
    def retired_path_problems(self) -> List[str]  # "&lt;path>:&lt;line>: names the retired path &lt;retired>." for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out
    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order
Every problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem "&lt;path>: cannot be read." It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).

Tests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).

### <a id="k07"></a>K07: ServiceMove codemod and its move_services.py command

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K06](#k06) | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/moves/__init__.py`
- `.claude/scripts/erp_harness/layout/moves/service_move.py`
- `.claude/scripts/erp_harness/layout/models/__init__.py`
- `.claude/scripts/erp_harness/layout/models/service_move_report.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/__init__.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/se_service_move_error.py`
- `.claude/scripts/erp_harness/layout/commands/__init__.py`
- `.claude/scripts/erp_harness/layout/commands/move_services_command.py`
- `.claude/scripts/layout/move_services.py`

**Done when:** uv run pytest tests/harness/layout -n 2 passes; uv run pytest tests/conventions -n 2 passes; uv run ruff check .claude/scripts/erp_harness/layout .claude/scripts/layout passes.

**Brief:**

Implement the harness codemod that moves the services from backend/services/&lt;service>/ to backend/&lt;service>/ and rewrites every path that names them. D576 decides this move (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Choice 'Services' and Consequences 'The paths move with the code'), revising D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); the design page is docs/technical/architecture/repository-layout.md. It is harness code under TKT-33 (docs/harness/rules/tkt-33.md, AGENT.md 'Harness code'): classes in erp_harness, one class per file, the data holder a frozen dataclass in models/, the exception in models/exceptions/ re-exported by its __init__.py, the command class in commands/ subclassing HarnessCommand (.claude/scripts/erp_harness/commands/harness_command.py) with its work in handle(argv), and a command file of the standard shape. Model it on .claude/scripts/docs/readmes.py, which uses parents[1]. The command is idempotent (TKT-23, docs/harness/rules/tkt-23.md): run again, it does nothing twice. It runs anywhere (TKT-24): the default mode needs no git and no GitHub. Use RetiredLines from erp_harness.layout.paths.retired_lines (written by K06) for every line decision, and never define the retired-path rules a second time. Never name a method run: the conventions refuse run on a class with no lifecycle base. Make the tests of K01 pass without changing them: tests/harness/layout/moves/ and tests/harness/layout/commands/. If a harness test that lists the command files fails because of the new one, report it as blocked and do not edit that test. Do not run the command on the repository: K08 does.

Interface:
Harness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.

Module erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):
@dataclass(frozen=True)
class ServiceMoveReport:
    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as ("backend/services/platform", "backend/platform")
    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root
    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root
    remaining: Tuple[str, ...]  # "&lt;path>:&lt;line>: &lt;text>" lines that still name a retired path

Package erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = ["SEServiceMoveError"]):
class SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/&lt;name> already exists.

Module erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):
class ServiceMove:
    OLD_FOLDER: ClassVar[str] = "backend/services"
    NEW_FOLDER: ClassVar[str] = "backend"
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    SCOPE: ClassVar[Tuple[str, ...]] = ("docs/", "backend/", "frontend/", "infra/", "bruno/", "tests/layout/", "tests/infra/", ".github/workflows/", ".github/dependabot.yml", "AGENT.md", "CLAUDE.md", "CONTRIBUTING.md", "README.md", "compose.e2e.yaml", "pyproject.toml")
    LEFT_OUT: ClassVar[Tuple[str, ...]] = ("docs/tickets/", "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md")
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"node_modules", ".git", ".venv", "__pycache__", "dist", ".graphify"})
    TICKETS: ClassVar[str] = "docs/tickets"
    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)
    def services(self) -> List[str]  # sorted "backend/services/&lt;name>" of every visible folder of backend/services/ that holds a Dockerfile
    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept
    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/&lt;name> exists; then renames each service folder to backend/&lt;name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move
    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href="target" and src="target" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted
    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/&lt;ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is
    def remaining(self) -> List[str]  # "&lt;path>:&lt;line>: &lt;text>" of each line of the files rewrite() covers for which names_retired is True and records_move is False
    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing

Module erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):
class MoveServicesCommand(HarnessCommand):
    MOVE_TICKET: ClassVar[str] = "T1.37"
    USAGE: ClassVar[str] = "usage: move_services.py [--root &lt;repo root>] [--skip &lt;path>]... [--open-tickets]"
    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None
    def handle(self, argv: List[str]) -> int
  Default: ServiceMove(root, skipped).apply(); prints "moved &lt;old> -> &lt;new>" per move, "rewritten &lt;n> files", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/&lt;ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.
Command file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).
DoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].

Tests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).

### <a id="k08"></a>K08: Run the move: services under backend/, paths rewritten, workspace and Dockerfiles fixed

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K07](#k07), [K03](#k03), [K04](#k04), [K05](#k05) | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/platform/`
- `backend/services/devops/`
- `backend/platform/`
- `backend/devops/`
- `backend/README.md`
- `backend/services/README.md`
- `pyproject.toml`
- `uv.lock`
- `compose.e2e.yaml`
- `.github/dependabot.yml`
- `.github/workflows/python.yml`
- `bruno/platform/collection.bru`
- `frontend/packages/README.md`
- `frontend/packages/api-client/README.md`
- `frontend/packages/api-client/package.json`
- `AGENT.md`
- `CONTRIBUTING.md`
- `README.md`
- `docs/harness/rules/README.md`
- `docs/harness/rules/tkt-16.md`
- `docs/specs/00-vision/roadmap/phases/README.md`
- `docs/specs/00-vision/roadmap/phases/01-p0-foundations.md`
- `docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md`
- `docs/specs/00-vision/roadmap/phases/03-p2-platform-core.md`
- `docs/specs/00-vision/roadmap/phases/04-p3-platform-features.md`
- `docs/specs/00-vision/roadmap/phases/05-p4-customers-and-sales.md`
- `docs/specs/00-vision/roadmap/phases/06-p5-purchasing-and-stock.md`
- `docs/specs/00-vision/roadmap/phases/07-p6-accounting.md`
- `docs/specs/00-vision/roadmap/phases/08-p7-hr-projects-and-legal.md`
- `docs/specs/00-vision/roadmap/phases/09-p8-plugins-and-the-plugin-store.md`
- `docs/specs/00-vision/roadmap/phases/10-p9-growth-and-insight.md`
- `docs/specs/00-vision/roadmap/phases/gantt/parallel-plan.html`
- `docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json`
- `docs/technical/architecture/architecture.md`
- `docs/technical/architecture/configuration.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/delivery/tests-and-traceability.md`
- `docs/technical/interfaces/api.md`
- `frontend/packages/api-client/tests/generate/check-generated.test.ts`
- `docs/technical/delivery/ci-cd-and-stages.md`

**Done when:** test ! -e backend/services/platform && test ! -e backend/services/devops; a second python3 .claude/scripts/layout/move_services.py --skip docs/technical/delivery/ci-cd-and-stages.md moves nothing and rewrites 0 files; uv lock --check passes; uv run --package platform pytest backend/platform/tests -n 2 and uv run --package devops pytest backend/devops/tests -n 2 pass (the AGPL boundary test included); uv run pytest tests/layout/test_uv_workspace.py tests/infra/compose -n 2 passes; pnpm --filter ./frontend/packages/api-client run check:generated passes; docker build -f backend/platform/Dockerfile . and docker build -f backend/devops/Dockerfile . succeed where Docker is available.

**Brief:**

Run the codemod of K07 on the repository to make the move D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: 'Every micro-service sits directly under backend/, as backend/&lt;service>/, and is recognised by its Dockerfile'; Consequences: T1.37 rewrites backend/services/&lt;service> as backend/&lt;service> by script everywhere but in the documents of done tickets, the specifications and the roadmap with its ticket graph included). D576 revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), and devops moves like platform (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The package and import names do not change. Rewriting docs/specs/ is the mechanical path rewrite D576 orders, and nothing else: change no statement of a specification by hand.
Steps:
1. python3 .claude/scripts/tickets/ticket_tree.py start --ticket T1.37.
2. python3 .claude/scripts/layout/move_services.py --skip docs/technical/delivery/ci-cd-and-stages.md. T1.19 holds that file: never touch it. The command moves backend/services/platform and backend/services/devops to backend/platform and backend/devops, fixes the relative links of their Markdown files and rewrites the paths of the files in its SCOPE.
3. Fix by hand what the codemod leaves:
- pyproject.toml: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"] and exclude = ["backend/shared"]; one per-file-ignore "backend/*/src/*/api/v1/**" = ["D301"]; its comment no longer names backend/services.
- backend/platform/Dockerfile: the build stage copies backend/platform/ and backend/devops/pyproject.toml in place of backend/services/, since uv checks every member's manifest.
- uv lock.
4. Check what the codemod wrote in backend/devops/Dockerfile, compose.e2e.yaml, frontend/packages/api-client/package.json and .github/workflows/python.yml, and that the second run of the command prints nothing to move.
Do not edit backend/models/importers.yaml or any .graphify/ folder: they are derived, and integrate or the doc tasks redraw them. Do not edit test files: the tests of K03, K04 and K05 already expect the new paths, and if one is wrong, report it. The lines the command still reports are for the doc tasks K10 to K15, which own those files: backend/README.md, backend/services/README.md, AGENT.md, CONTRIBUTING.md, README.md, the docs/technical pages and the frontend/packages READMEs. Leave those lines, but list them in your result.

Interface:
The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.
- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_&lt;service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.
- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.
- pyproject.toml [tool.uv.workspace]: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"], exclude = ["backend/shared"]; [tool.ruff.lint.per-file-ignores] holds "backend/*/src/*/api/v1/**" = ["D301"] and no key naming backend/services.
- uv.lock: editable sources "backend/devops" and "backend/platform"; uv lock --check passes.
- compose.e2e.yaml: service platform builds with context "." and dockerfile "backend/platform/Dockerfile".
- .github/dependabot.yml: the one docker entry's directories are ["/backend/*", "/frontend/*", "/frontend/portals/*"].
- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.
- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in "generate" and "check:generated".
- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).

Plan change of 2026-11-29 (approved by the person, TKT-11): also own `frontend/packages/api-client/tests/generate/check-generated.test.ts`. It still builds the retired path with `join(repoRoot, 'backend', 'services', 'platform', 'openapi.json')`, which the codemod does not see because the path is split into segments. Change it to `join(repoRoot, 'backend', 'platform', 'openapi.json')`, paths only, so that the api-client test reads the moved document. Never recreate `backend/services/` or copy a file back into it.

Plan completion of 2026-11-29 (the coordinator adds it, as the approved plan's assumptions say once T1.19 is done): also own `docs/technical/delivery/ci-cd-and-stages.md` and rewrite its `backend/services/<service>` paths as `backend/<service>`, paths only.

### <a id="k09"></a>K09: Dependabot, the Python workflow, Compose and the Bruno collection after the move

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K08](#k08), [K03](#k03) | none |

**Files** (only this task may change them in its wave):

- `.github/dependabot.yml`
- `.github/workflows/python.yml`
- `compose.e2e.yaml`
- `bruno/platform/collection.bru`

**Done when:** uv run pytest tests/ci/dependabot tests/ci/bruno_collection tests/infra/compose -n 2 passes; python3 .github/scripts/api/bruno_collection.py check --service backend/platform exits 0; docker compose -f compose.e2e.yaml config exits 0 with ERP_IMAGE_PREFIX and ERP_IMAGE_TAG set; uv run pytest tests/layout/test_repository_paths.py -n 2 names none of the four files among its problems.

**Brief:**

Finish the CI and API-tool files of the move D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: the services under backend/&lt;service>/, recognised by their Dockerfile; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md). Run python3 .claude/scripts/tickets/ticket_tree.py start --ticket T1.37 first.
- .github/dependabot.yml: the docker entry lists "/backend/*", "/frontend/*" and "/frontend/portals/*" once each. Remove the duplicate the codemod left and the old D438 glob, and rewrite its comment so that it names the D576 layout only. A folder without a Dockerfile (backend/models, backend/shared) holds no image.
- .github/workflows/python.yml: the input description names backend/&lt;service> folders.
- compose.e2e.yaml: platform builds from backend/platform/Dockerfile with context ".".
- bruno/platform/collection.bru: regenerate it with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
The profiles of infra/compose/, the Helm charts and the Terraform modules name images, not source folders, and stay as they are: do not touch them. Make the tests of K03 (tests/ci/dependabot, tests/infra/compose) pass without changing them.

Interface:
The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.
- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_&lt;service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.
- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.
- pyproject.toml [tool.uv.workspace]: members = ["backend/models", "backend/shared/*", "backend/*", "plugins/*", "sdk"], exclude = ["backend/shared"]; [tool.ruff.lint.per-file-ignores] holds "backend/*/src/*/api/v1/**" = ["D301"] and no key naming backend/services.
- uv.lock: editable sources "backend/devops" and "backend/platform"; uv lock --check passes.
- compose.e2e.yaml: service platform builds with context "." and dockerfile "backend/platform/Dockerfile".
- .github/dependabot.yml: the one docker entry's directories are ["/backend/*", "/frontend/*", "/frontend/portals/*"].
- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.
- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in "generate" and "check:generated".
- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.
- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).

### <a id="k10"></a>K10: Merge backend/services/README.md into backend/README.md and remove backend/services/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `backend/README.md`
- `backend/services/README.md`
- `backend/services/.graphify/`

**Done when:** test ! -e backend/services; uv run pytest tests/layout/test_folder_readmes.py -n 2 passes; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/README.md; python3 .claude/scripts/docs/readmes.py check prints nothing about backend/README.md but, at most, its derived graph.

**Brief:**

D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) puts every service directly under backend/, recognised by its Dockerfile, and T1.37 merges backend/services/README.md into backend/README.md (roadmap row T1.37 in docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37). Use the readme skill (.claude/skills/readme/) and TKT-29 (docs/harness/rules/tkt-29.md). backend/ is a container folder: edit its README text, never backend/.graphify/, which integrate redraws.
- In backend/README.md, replace the services/ row of the Overview table with the two services, platform/ (AGPL-3.0) and the closed devops/ (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), each linking its README and recognised by its Dockerfile.
- Carry over into backend's Business logic and How it works what backend/services/README.md says that backend/README.md does not: one image per service, regular FastAPI applications (D406), HTTP between services and events through the outbox, a service never imports another, contract tests, and the requirement and decision table with their IDs. Keep every link valid from backend/.
- Fix the status callout and the relative links that pointed into services/: services/platform/README.md becomes platform/README.md.
- Update the Mermaid diagram, the Structure tree and the Usage and Testing commands for backend/platform and backend/devops.
- Rewrite the 'Layout revised (D576)' paragraph to say that T1.37 has moved the services, with T1.38 to T1.44 still to come.
- Delete backend/services/README.md and backend/services/.graphify/, so that no backend/services/ folder is left. With its README gone the folder is no longer a container, so its graph is no longer a derived file.
Keep the links to D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): tests/layout/test_folder_readmes.py requires them. Write plain British English with no em dashes.

### <a id="k11"></a>K11: README and graph of backend/platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/`

**Done when:** python3 .claude/scripts/docs/readmes.py check --folder backend/platform prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/platform/README.md.

**Brief:**

Update the README of the moved platform service and redraw its graph (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). The service now sits in backend/platform/, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), which revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The codemod has already rewritten its paths and relative links. Read it whole and fix what the codemod could not:
- the 'Layout revised (D576)' paragraph now says that T1.37 has moved it to backend/platform/, and that T1.41 to T1.43 are still to come;
- the Structure tree, the How it works steps, the Usage commands (cd backend/platform, uvicorn) and the Testing commands (uv run --package platform pytest backend/platform/tests -n 2), and the export_openapi command naming backend/platform;
- every link opens its file.
Then redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/platform. Keep the link to D438, which tests/layout/test_folder_readmes.py requires. Write plain British English with no em dashes.

### <a id="k12"></a>K12: README and graph of backend/devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`

**Done when:** python3 .claude/scripts/docs/readmes.py check --folder backend/devops prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/devops/README.md.

**Brief:**

Update the README of the moved closed devops service and redraw its graph (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). The service now sits in backend/devops/, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and it moved like platform, so the AGPL boundary of D388 still holds (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The codemod has already rewritten its paths and relative links. Read it whole and fix what the codemod could not:
- the 'Layout revised (D576)' paragraph now says that T1.37 has moved it, and that T1.38 and T1.40 are still to come;
- the Structure tree, the How it works steps, the Usage commands (cd backend/devops) and the Testing commands (uv run --package devops pytest backend/devops/tests -n 2, the AGPL boundary test);
- every link opens its file.
Then redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops. Keep the link to D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), which tests/layout/test_folder_readmes.py requires. Write plain British English with no em dashes.

### <a id="k13"></a>K13: AGENT.md, CONTRIBUTING.md and the root README on the new layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `CONTRIBUTING.md`
- `README.md`

**Done when:** uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in AGENT.md or README.md; grep -n 'backend/services' AGENT.md CONTRIBUTING.md README.md prints only lines that also name backend/&lt;service>; uv run pytest tests/layout/test_readme_quick_start.py -n 2 passes.

**Brief:**

Bring AGENT.md's Commands, Layout, Mono-repo and Services sections to the layout D576 sets for T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Consequences: 'Layout and Mono-repo: backend/&lt;service>/ recognised by its Dockerfile, the layers api, service, storage, the import names (T1.37)'). D576 revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); the design page is docs/technical/architecture/repository-layout.md. The codemod has already rewritten the backend/services/&lt;service> paths. Read the sections and write what it could not:
- a service is backend/&lt;service>/, recognised by its Dockerfile, next to backend/models/ and backend/shared/;
- the names: folder backend/&lt;service>, distribution &lt;service>, import erp_&lt;service>, or erp_&lt;service>_service when a library already holds that name;
- the Commands, whose mypy line must name each source folder once (check that the command you write runs);
- the Mono-repo table row of a service.
Keep the models layer row and rules, with one sentence saying that T1.41 to T1.43 move the open services' models into erp_models while the closed devops keeps its own. tests/conventions/ still enforces them, and T1.42 changes that section. Then fix the same commands in CONTRIBUTING.md, and in README.md, whose sentence 'T1.37 moves them and updates this page' becomes a statement of the layout today. No line may name backend/services unless it also names the new path (a sentence that states the move). Write plain British English with no em dashes.

Plan change of 2026-11-29 (approved by the person, TKT-11): CLAUDE.md, AGENT.md and .claude/rules/tickets.md must stay within the always-loaded budget of 47,000 bytes (tests/harness/rules). The paragraph 'A service is recognised by its `Dockerfile`...' is left out, since the Mono-repo table row already says it with the import names, and so is the sentence 'T1.41 to T1.43 move the open services' models...'. K13 was integrated before this change, so the coordinator applied this exact trim in the shared checkout.

### <a id="k14"></a>K14: The docs/technical pages on the moved services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/architecture.md`
- `docs/technical/architecture/configuration.md`
- `docs/technical/delivery/tests-and-traceability.md`
- `docs/technical/interfaces/api.md`

**Done when:** uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in the five pages; grep -n 'backend/services' on the five pages prints only lines that also name backend/&lt;service>.

**Brief:**

Update the design pages that name the service folders, now that backend/&lt;service>/ holds the services (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step'; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md).
- docs/technical/architecture/repository-layout.md: the 'Today' section names backend/platform/ and backend/devops/, each with its README, and backend/README.md, which now covers the services; the uv workspace members are those of pyproject.toml. The 'Target design' paragraph says that T1.37 has moved the services and that T1.38 to T1.44 move the rest. Update 'Last reviewed'.
- The other four pages: the codemod has rewritten their paths. Read each passage it changed, and fix any sentence that now reads wrong, any link that opens nothing and any backend/services/README.md link that became backend/README.md where a service README was meant.
T1.19 holds docs/technical/delivery/ci-cd-and-stages.md: do not touch it. Write plain British English with no em dashes.

### <a id="k15"></a>K15: The frontend/packages READMEs on the moved OpenAPI document

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `frontend/packages/README.md`
- `frontend/packages/api-client/README.md`
- `frontend/packages/api-client/.graphify/`

**Done when:** python3 .claude/scripts/docs/readmes.py check --folder frontend/packages/api-client prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in the two READMEs.

**Brief:**

The api-client package now generates its client from backend/platform/openapi.json (its package.json --input, rewritten by K08), because the services moved under backend/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md). Update frontend/packages/api-client/README.md: its How it works, Usage and Structure name backend/platform/openapi.json and the generate and check:generated scripts as they now read, and every link opens its file. Redraw its graph with python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/api-client if readmes.py check finds it stale (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). frontend/packages/ is a container: fix its README text where it names the old folder, and never edit frontend/packages/.graphify/. Write plain British English with no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the service move codemod and its command",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/layout/moves/conftest.py",
      "tests/harness/layout/moves/test_service_move.py",
      "tests/harness/layout/commands/test_move_services_command.py"
    ],
    "brief": "Write the tests of the harness codemod that moves the services from backend/services/<service>/ to backend/<service>/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, which revises D438, docs/specs/06-decisions/technical/d438-repository-layout.md; design page docs/technical/architecture/repository-layout.md). The codemod is harness code (TKT-33, docs/harness/rules/tkt-33.md): its classes are in .claude/scripts/erp_harness/, which is on pytest's pythonpath, and tests run its command file as a child process. The code does not exist yet (task K07 writes it): write the tests against the interface below and nothing else. Follow AGENT.md, Tests: one Test<Subject> class per file, sentence names, pytest.raises(SEServiceMoveError) imported from erp_harness.layout.models.exceptions, pytest.mark.parametrize for cases of one behaviour, no unittest.mock, real fixture trees in tmp_path (put the fixture that builds a small tree in tests/harness/layout/moves/conftest.py: backend/services/platform/ and backend/services/devops/ each with a Dockerfile, pyproject.toml and a README.md whose links climb with ../../../docs/... and ../../models/README.md, a backend/services/README.md, backend/models/README.md, docs/a.md, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, docs/tickets/T9.99/TICKET.md, .claude/x.md, tests/harness/x.py, frontend/node_modules/x/README.md).\n\nCover: services() lists only the folders holding a Dockerfile; move() renames them to backend/<name>, returns the sorted (old, new) pairs and a second call returns []; move() raises SEServiceMoveError and moves nothing when one target already exists; relink() keeps every relative link of a moved Markdown file opening the same file (../../../docs/a.md becomes ../../docs/a.md, ../../models/README.md becomes ../models/README.md, a link to the other moved service and a link inside the folder still open their file, an HTML href=\"...\" too); rewrite_text() turns backend/services/platform/x, backend/services/<service>/ and /backend/services/* into backend/platform/x, backend/<service>/ and /backend/*, leaves a line that names both backend/services/devops and backend/devops unchanged, and leaves a bare `backend/services` alone; rewrite() changes files in SCOPE only, never docs/tickets/, the D576 page, a skipped file, a node_modules file, .claude/ or tests/harness/; rewrite(tickets=[\"T9.99\"]) changes only that ticket's documents; remaining() reports the bare `backend/services` line as \"<path>:<line>: <text>\"; apply() returns a ServiceMoveReport and a second apply() reports nothing moved, relinked or rewritten. For the command: exit 0 on a tree with nothing left, the \"moved <old> -> <new>\" lines printed; exit 1 when a line remains; exit 2 and the usage on stderr for an unknown option; --skip <path> leaves that file untouched.\n\nInterface:\nHarness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.\n\nModule erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):\n@dataclass(frozen=True)\nclass ServiceMoveReport:\n    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as (\"backend/services/platform\", \"backend/platform\")\n    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root\n    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root\n    remaining: Tuple[str, ...]  # \"<path>:<line>: <text>\" lines that still name a retired path\n\nPackage erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = [\"SEServiceMoveError\"]):\nclass SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/<name> already exists.\n\nModule erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):\nclass ServiceMove:\n    OLD_FOLDER: ClassVar[str] = \"backend/services\"\n    NEW_FOLDER: ClassVar[str] = \"backend\"\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    SCOPE: ClassVar[Tuple[str, ...]] = (\"docs/\", \"backend/\", \"frontend/\", \"infra/\", \"bruno/\", \"tests/layout/\", \"tests/infra/\", \".github/workflows/\", \".github/dependabot.yml\", \"AGENT.md\", \"CLAUDE.md\", \"CONTRIBUTING.md\", \"README.md\", \"compose.e2e.yaml\", \"pyproject.toml\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\", \"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\")\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)\n    def services(self) -> List[str]  # sorted \"backend/services/<name>\" of every visible folder of backend/services/ that holds a Dockerfile\n    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept\n    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/<name> exists; then renames each service folder to backend/<name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move\n    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href=\"target\" and src=\"target\" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted\n    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/<ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is\n    def remaining(self) -> List[str]  # \"<path>:<line>: <text>\" of each line of the files rewrite() covers for which names_retired is True and records_move is False\n    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing\n\nModule erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):\nclass MoveServicesCommand(HarnessCommand):\n    MOVE_TICKET: ClassVar[str] = \"T1.37\"\n    USAGE: ClassVar[str] = \"usage: move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]\"\n    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None\n    def handle(self, argv: List[str]) -> int\n  Default: ServiceMove(root, skipped).apply(); prints \"moved <old> -> <new>\" per move, \"rewritten <n> files\", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/<ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.\nCommand file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).\nDoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].\n\nTests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).",
    "done_when": "python3 -m py_compile tests/harness/layout/moves/conftest.py tests/harness/layout/moves/test_service_move.py tests/harness/layout/commands/test_move_services_command.py exits 0, and uv run ruff check on those files passes (the tests fail on ImportError until K07 lands).",
    "interface": "Harness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.\n\nModule erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):\n@dataclass(frozen=True)\nclass ServiceMoveReport:\n    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as (\"backend/services/platform\", \"backend/platform\")\n    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root\n    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root\n    remaining: Tuple[str, ...]  # \"<path>:<line>: <text>\" lines that still name a retired path\n\nPackage erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = [\"SEServiceMoveError\"]):\nclass SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/<name> already exists.\n\nModule erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):\nclass ServiceMove:\n    OLD_FOLDER: ClassVar[str] = \"backend/services\"\n    NEW_FOLDER: ClassVar[str] = \"backend\"\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    SCOPE: ClassVar[Tuple[str, ...]] = (\"docs/\", \"backend/\", \"frontend/\", \"infra/\", \"bruno/\", \"tests/layout/\", \"tests/infra/\", \".github/workflows/\", \".github/dependabot.yml\", \"AGENT.md\", \"CLAUDE.md\", \"CONTRIBUTING.md\", \"README.md\", \"compose.e2e.yaml\", \"pyproject.toml\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\", \"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\")\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)\n    def services(self) -> List[str]  # sorted \"backend/services/<name>\" of every visible folder of backend/services/ that holds a Dockerfile\n    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept\n    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/<name> exists; then renames each service folder to backend/<name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move\n    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href=\"target\" and src=\"target\" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted\n    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/<ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is\n    def remaining(self) -> List[str]  # \"<path>:<line>: <text>\" of each line of the files rewrite() covers for which names_retired is True and records_move is False\n    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing\n\nModule erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):\nclass MoveServicesCommand(HarnessCommand):\n    MOVE_TICKET: ClassVar[str] = \"T1.37\"\n    USAGE: ClassVar[str] = \"usage: move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]\"\n    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None\n    def handle(self, argv: List[str]) -> int\n  Default: ServiceMove(root, skipped).apply(); prints \"moved <old> -> <new>\" per move, \"rewritten <n> files\", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/<ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.\nCommand file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).\nDoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].\n\nTests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the retired lines and of tests/layout/test_repository_paths.py",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/layout/paths/test_retired_lines.py",
      "tests/layout/test_repository_paths.py"
    ],
    "brief": "Write the tests of the repository's dead-path check that D576 asks of T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Choice, 'Consistent at each step': a test of the repository fails when a file names a path that no longer exists), on the layout of D438 as revised (docs/specs/06-decisions/technical/d438-repository-layout.md, design page docs/technical/architecture/repository-layout.md). The check is harness code (TKT-33, docs/harness/rules/tkt-33.md) in .claude/scripts/erp_harness/, on pytest's pythonpath. It reuses DocumentLinks, the link check of ticket_tree.py docs (erp_harness.tickets.tree.documents.document_links). The code does not exist yet (task K06 writes it): write against the interface below only. Follow AGENT.md, Tests (one Test<Subject> class per file, sentence names, parametrize, real files in tmp_path, no mocks). tests/layout/ holds 4 Python files: this file makes 5, so put no helpers file beside it.\n\ntests/harness/layout/paths/test_retired_lines.py: names_retired is True for backend/services/x, `backend/services`, 'backend/services.' and False for backend/servicesx and backend/platform; records_move is True for a line naming backend/services/<service>/ and backend/<service>/, or backend/services/devops and backend/devops, and False for a line naming only backend/services/devops; rewrite_line rewrites backend/services/platform/Dockerfile, ../../../backend/services/platform/openapi.json, /backend/services/* and backend/services/<service>, leaves a bare `backend/services` and a records_move line unchanged.\n\ntests/layout/test_repository_paths.py, class TestRepositoryPaths with ROOT = Path(__file__).resolve().parents[2]: one fixture tree in tmp_path per kind of dead path (acceptance criterion 6 of docs/tickets/T1.37/TICKET.md), each asserting that problems() holds exactly one problem starting with the path of the file: a README.md link to a missing file; an href in a docs/technical page to a missing file; a Dockerfile COPY of a missing source; a compose.e2e.yaml build context that is no folder; a compose dockerfile that is no file; a .github/dependabot.yml directory that is no folder; a package.json script --input to a missing file; AGENT.md naming backend/services/x (retired path). And the cases that pass: a clean tree gives []; a link inside a fenced code block, an https link and a #anchor are ignored; a COPY --from line is ignored; a dependabot directory with * is ignored; a line naming backend/services/devops and backend/devops passes; the D576 page naming backend/services passes; docs/tickets/ and node_modules/ are not scanned. Last, test_the_repository_names_no_dead_path asserts RepositoryPaths(ROOT).problems() == [] (it fails until the move and the documents land).\n\nInterface:\nHarness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).\n\nModule erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):\nclass RetiredLines:\n    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = (\"backend/services\",)\n    OLD_PREFIX: ClassVar[str] = \"backend/services/\"\n    NEW_PREFIX: ClassVar[str] = \"backend/\"\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, \"_\" or \"-\" (\"backend/services/x\", \"`backend/services`\" and \"backend/services.\" count; \"backend/servicesx\" does not)\n    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, \"_\", \"-\", \"<\", \">\", \"*\"), the line names both \"backend/services/<seg>\" and \"backend/<seg>\": a sentence that states the move itself\n    def rewrite_line(self, line: str) -> str  # every \"backend/services/\" followed by a letter, digit, \"_\", \"<\", \"*\" or \"{\" becomes \"backend/\"; a line for which records_move is True is returned unchanged, as is any other text\n\nModule erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):\nclass RepositoryPaths:\n    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = (\"docs/specs\", \"docs/technical\", \"infra\", \"bruno\", \".github/workflows\")\n    SCANNED_FILES: ClassVar[Tuple[str, ...]] = (\"AGENT.md\", \"CLAUDE.md\", \"compose.e2e.yaml\", \".github/dependabot.yml\", \"pyproject.toml\")\n    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = (\"README.md\", \"Dockerfile\", \"package.json\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\",)\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = (\"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\",)\n    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None\n    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with \".\"; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out\n    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href=\"target\" and src=\"target\" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not \"#...\", not starting with \"/\" or \"<\") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its \"does not exist\" problems\n    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level \"services\" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every \"directory\" and \"directories\" entry of \"updates\" without *, ? or [ must be a folder of root (leading \"/\" stripped); package.json: each \"--input <path>\" or \"--input=<path>\" of its \"scripts\" must exist relative to the package.json's folder\n    def retired_path_problems(self) -> List[str]  # \"<path>:<line>: names the retired path <retired>.\" for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out\n    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order\nEvery problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem \"<path>: cannot be read.\" It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).\n\nTests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).",
    "done_when": "python3 -m py_compile tests/harness/layout/paths/test_retired_lines.py tests/layout/test_repository_paths.py exits 0, and uv run ruff check on both files passes (they fail on ImportError until K06 lands).",
    "interface": "Harness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).\n\nModule erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):\nclass RetiredLines:\n    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = (\"backend/services\",)\n    OLD_PREFIX: ClassVar[str] = \"backend/services/\"\n    NEW_PREFIX: ClassVar[str] = \"backend/\"\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, \"_\" or \"-\" (\"backend/services/x\", \"`backend/services`\" and \"backend/services.\" count; \"backend/servicesx\" does not)\n    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, \"_\", \"-\", \"<\", \">\", \"*\"), the line names both \"backend/services/<seg>\" and \"backend/<seg>\": a sentence that states the move itself\n    def rewrite_line(self, line: str) -> str  # every \"backend/services/\" followed by a letter, digit, \"_\", \"<\", \"*\" or \"{\" becomes \"backend/\"; a line for which records_move is True is returned unchanged, as is any other text\n\nModule erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):\nclass RepositoryPaths:\n    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = (\"docs/specs\", \"docs/technical\", \"infra\", \"bruno\", \".github/workflows\")\n    SCANNED_FILES: ClassVar[Tuple[str, ...]] = (\"AGENT.md\", \"CLAUDE.md\", \"compose.e2e.yaml\", \".github/dependabot.yml\", \"pyproject.toml\")\n    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = (\"README.md\", \"Dockerfile\", \"package.json\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\",)\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = (\"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\",)\n    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None\n    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with \".\"; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out\n    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href=\"target\" and src=\"target\" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not \"#...\", not starting with \"/\" or \"<\") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its \"does not exist\" problems\n    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level \"services\" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every \"directory\" and \"directories\" entry of \"updates\" without *, ? or [ must be a folder of root (leading \"/\" stripped); package.json: each \"--input <path>\" or \"--input=<path>\" of its \"scripts\" must exist relative to the package.json's folder\n    def retired_path_problems(self) -> List[str]  # \"<path>:<line>: names the retired path <retired>.\" for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out\n    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order\nEvery problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem \"<path>: cannot be read.\" It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).\n\nTests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Layout, Compose and Dependabot tests on the moved folders",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/layout/test_uv_workspace.py",
      "tests/layout/test_folder_readmes.py",
      "tests/infra/compose/e2e/helpers.py",
      "tests/ci/dependabot/test_dependabot.py"
    ],
    "brief": "Rewrite the repository tests that name the service folders so that they expect the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every service directly under backend/, recognised by its Dockerfile, names unchanged), which revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The move itself is task K08. Edit only these four files and keep their existing tests. Follow AGENT.md, Tests.\n- tests/layout/test_uv_workspace.py: EXPECTED_MEMBERS without \"backend/services/*\", EXPECTED_EXCLUDES == [\"backend/shared\"], and a new test that no member, exclude or ruff per-file-ignore key of pyproject.toml names backend/services; parametrize the 'named project for Python 3.13' and 'pinned in the one lock' tests over backend/platform and backend/devops as well.\n- tests/layout/test_folder_readmes.py: drop the OLD_SERVICES transition (backend/services is gone) and add backend/platform and backend/devops to FOLDERS.\n- tests/infra/compose/e2e/helpers.py: BUILT_SERVICES[\"platform\"] = \"backend/platform/Dockerfile\".\n- tests/ci/dependabot/test_dependabot.py: drop the D438 case of LAYOUTS (dependabot.yml no longer lists /backend/services/*); keep the D576, portal and front-end cases.\nThese tests fail until K08 and K09 land.\n\nInterface:\nThe tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "done_when": "uv run pytest tests/layout/test_uv_workspace.py tests/layout/test_folder_readmes.py tests/infra/compose tests/ci/dependabot --collect-only -q exits 0, and uv run ruff check on the four files passes.",
    "interface": "The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "The services' own tests that reach outside their folder, AGPL boundary included",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/platform/tests/image/test_image.py",
      "backend/services/platform/tests/api/test_app_factory.py",
      "backend/services/platform/tests/contracts/test_committed_document.py",
      "backend/services/devops/tests/boundary/helpers.py",
      "backend/services/devops/tests/boundary/test_agpl_boundary_scanner.py"
    ],
    "brief": "Edit the tests of the two services that name or climb to a folder outside the service, so that they hold once K08 moves backend/services/<service>/ to backend/<service>/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). Edit them at their current paths: the move carries them to backend/platform/ and backend/devops/. The AGPL boundary test must keep passing once devops has moved like platform (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). Change nothing else, and keep every test's meaning. Follow AGENT.md, Tests.\n- platform tests/image/test_image.py: DOCKERFILE = \"backend/platform/Dockerfile\", ROOT = Path(__file__).resolve().parents[4].\n- platform tests/api/test_app_factory.py: the refusal-code catalogue is reached as SERVICE_DIR.parent / \"shared\" / \"context\" / \"conf\" / \"catalogs\" / \"refusal_codes.yaml\" (backend/ is now the service folder's parent).\n- platform tests/contracts/test_committed_document.py: the hint command names backend/platform.\n- devops tests/boundary/helpers.py: SOURCE_FILE = \"backend/platform/src/erp_platform/api/app_factory.py\".\n- devops tests/boundary/test_agpl_boundary_scanner.py: the fake AGPL trees use backend/x/src/erp_devops/__init__.py and fake_agpl / \"backend\" / \"devops\" in place of the backend/services forms; first read tests/boundary/agpl_boundary_scanner.py and keep each case testing the same rule.\nThe first three fail until the move.\n\nInterface:\nThe tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "done_when": "uv run --package platform pytest backend/services/platform/tests/image backend/services/platform/tests/api/test_app_factory.py backend/services/platform/tests/contracts --collect-only -q and uv run --package devops pytest backend/services/devops/tests/boundary -n 2 both exit 0 (the boundary scanner tests pass already: they use tmp_path trees), and uv run ruff check on the five files passes.",
    "interface": "The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Front-end test and e2e fixture comments on the moved folders",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/packages/i18n/tests/errors/errorCatalog.test.ts",
      "frontend/devops/e2e/fixtures/intakeApi.ts",
      "frontend/devops/e2e/fixtures/userTicketApi.ts"
    ],
    "brief": "Rewrite the folder paths of the front-end test files that name a service folder, for the move of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). The ticket builds no screen (Screens touched: none), so no new Playwright test is needed: only folder paths change.\n- frontend/packages/i18n/tests/errors/errorCatalog.test.ts: the path segments 'backend/services/platform/conf/catalogs/error_codes.yaml' become 'backend/platform/conf/catalogs/error_codes.yaml'.\n- frontend/devops/e2e/fixtures/intakeApi.ts and userTicketApi.ts: the comments that name backend/services/devops name backend/devops.\nChange nothing else. The i18n test fails until K08 moves the folder.\n\nInterface:\nThe tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "done_when": "pnpm --filter ./frontend/packages/i18n run lint and pnpm --filter ./frontend/devops run lint pass (and run typecheck where the package has it), and grep -n 'backend/services' on the three files prints nothing.",
    "interface": "The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "RetiredLines and RepositoryPaths: the dead-path check",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/paths/__init__.py",
      ".claude/scripts/erp_harness/layout/paths/retired_lines.py",
      ".claude/scripts/erp_harness/layout/paths/repository_paths.py"
    ],
    "brief": "Implement the repository's dead-path check that D576 asks of T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step' and Consequences, 'The paths move with the code'; layout of D438, docs/specs/06-decisions/technical/d438-repository-layout.md; design page docs/technical/architecture/repository-layout.md). It is harness code under TKT-33 (docs/harness/rules/tkt-33.md, AGENT.md 'Harness code'): standard library and yaml only, no module docstring, a Google docstring on every class and method, no module constants (ClassVar), the logger as the last constructor argument, one class per file. It goes in a new sub-package .claude/scripts/erp_harness/layout/paths/, because erp_harness/layout/ already holds 3 of its 5 Python files. Reuse DocumentLinks (.claude/scripts/erp_harness/tickets/tree/documents/document_links.py, the link check of ticket_tree.py docs) for the links: strip_non_prose, then link_problems on each relative target, keeping only the problems of a missing file. Make the tests of K02 pass without changing them: tests/harness/layout/paths/test_retired_lines.py and the fixture tests of tests/layout/test_repository_paths.py. test_the_repository_names_no_dead_path fails until the move (K08) and the documents (K09 to K15) land, so leave it failing, but run it once and report what it prints. If it finds a dead link that predates this ticket, outside the files the move changes, list it in your result.\n\nInterface:\nHarness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).\n\nModule erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):\nclass RetiredLines:\n    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = (\"backend/services\",)\n    OLD_PREFIX: ClassVar[str] = \"backend/services/\"\n    NEW_PREFIX: ClassVar[str] = \"backend/\"\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, \"_\" or \"-\" (\"backend/services/x\", \"`backend/services`\" and \"backend/services.\" count; \"backend/servicesx\" does not)\n    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, \"_\", \"-\", \"<\", \">\", \"*\"), the line names both \"backend/services/<seg>\" and \"backend/<seg>\": a sentence that states the move itself\n    def rewrite_line(self, line: str) -> str  # every \"backend/services/\" followed by a letter, digit, \"_\", \"<\", \"*\" or \"{\" becomes \"backend/\"; a line for which records_move is True is returned unchanged, as is any other text\n\nModule erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):\nclass RepositoryPaths:\n    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = (\"docs/specs\", \"docs/technical\", \"infra\", \"bruno\", \".github/workflows\")\n    SCANNED_FILES: ClassVar[Tuple[str, ...]] = (\"AGENT.md\", \"CLAUDE.md\", \"compose.e2e.yaml\", \".github/dependabot.yml\", \"pyproject.toml\")\n    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = (\"README.md\", \"Dockerfile\", \"package.json\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\",)\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = (\"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\",)\n    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None\n    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with \".\"; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out\n    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href=\"target\" and src=\"target\" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not \"#...\", not starting with \"/\" or \"<\") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its \"does not exist\" problems\n    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level \"services\" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every \"directory\" and \"directories\" entry of \"updates\" without *, ? or [ must be a folder of root (leading \"/\" stripped); package.json: each \"--input <path>\" or \"--input=<path>\" of its \"scripts\" must exist relative to the package.json's folder\n    def retired_path_problems(self) -> List[str]  # \"<path>:<line>: names the retired path <retired>.\" for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out\n    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order\nEvery problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem \"<path>: cannot be read.\" It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).\n\nTests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).",
    "done_when": "uv run pytest tests/harness/layout/paths -n 2 passes; uv run pytest tests/layout/test_repository_paths.py -n 2 -k 'not test_the_repository_names_no_dead_path' passes; uv run pytest tests/conventions -n 2 passes; uv run ruff check .claude/scripts/erp_harness/layout passes.",
    "interface": "Harness package erp_harness (.claude/scripts/ on pytest's pythonpath), standard library and yaml only (TKT-33).\n\nModule erp_harness.layout.paths.retired_lines (.claude/scripts/erp_harness/layout/paths/retired_lines.py):\nclass RetiredLines:\n    RETIRED_PATHS: ClassVar[Tuple[str, ...]] = (\"backend/services\",)\n    OLD_PREFIX: ClassVar[str] = \"backend/services/\"\n    NEW_PREFIX: ClassVar[str] = \"backend/\"\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def names_retired(self, line: str) -> bool  # True when a retired path appears not followed by a letter, digit, \"_\" or \"-\" (\"backend/services/x\", \"`backend/services`\" and \"backend/services.\" count; \"backend/servicesx\" does not)\n    def records_move(self, line: str) -> bool  # True when, for one same segment seg (a run of letters, digits, \"_\", \"-\", \"<\", \">\", \"*\"), the line names both \"backend/services/<seg>\" and \"backend/<seg>\": a sentence that states the move itself\n    def rewrite_line(self, line: str) -> str  # every \"backend/services/\" followed by a letter, digit, \"_\", \"<\", \"*\" or \"{\" becomes \"backend/\"; a line for which records_move is True is returned unchanged, as is any other text\n\nModule erp_harness.layout.paths.repository_paths (.claude/scripts/erp_harness/layout/paths/repository_paths.py):\nclass RepositoryPaths:\n    SCANNED_FOLDERS: ClassVar[Tuple[str, ...]] = (\"docs/specs\", \"docs/technical\", \"infra\", \"bruno\", \".github/workflows\")\n    SCANNED_FILES: ClassVar[Tuple[str, ...]] = (\"AGENT.md\", \"CLAUDE.md\", \"compose.e2e.yaml\", \".github/dependabot.yml\", \"pyproject.toml\")\n    SCANNED_NAMES: ClassVar[Tuple[str, ...]] = (\"README.md\", \"Dockerfile\", \"package.json\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\",)\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    RETIRED_KEPT: ClassVar[Tuple[str, ...]] = (\"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\",)\n    def __init__(self, root: Path, links: Optional[DocumentLinks] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None\n    def scanned_files(self) -> List[str]  # sorted POSIX paths relative to root: every file under SCANNED_FOLDERS, every SCANNED_FILES entry that exists, and every file named as in SCANNED_NAMES anywhere outside a folder whose name starts with \".\"; never a path under LEFT_OUT or with a part in SKIPPED_PARTS; a file that does not decode as UTF-8 is left out\n    def link_problems(self) -> List[str]  # in each scanned .md file, after DocumentLinks.strip_non_prose: every [text](target), href=\"target\" and src=\"target\" whose target is relative (no scheme per DocumentLinks.SCHEME_PATTERN, not \"#...\", not starting with \"/\" or \"<\") and whose file part opens no existing file or folder; reuses DocumentLinks.link_problems(file.parent, relative path, text, target), keeping only its \"does not exist\" problems\n    def build_path_problems(self) -> List[str]  # Dockerfile COPY and ADD sources without --from, relative to root (the build context), options and the destination left out, continuation lines joined, the JSON form read, a source with *, ? or [ having to match at least one path; Compose files (a scanned YAML file with a top-level \"services\" mapping): a build context, relative to the file's folder, must be a folder, and a build dockerfile, relative to the context, a file; .github/dependabot.yml: every \"directory\" and \"directories\" entry of \"updates\" without *, ? or [ must be a folder of root (leading \"/\" stripped); package.json: each \"--input <path>\" or \"--input=<path>\" of its \"scripts\" must exist relative to the package.json's folder\n    def retired_path_problems(self) -> List[str]  # \"<path>:<line>: names the retired path <retired>.\" for each line of a scanned file for which RetiredLines.names_retired is True and records_move is False, the files of RETIRED_KEPT left out\n    def problems(self) -> List[str]  # link_problems() + build_path_problems() + retired_path_problems(), in that order\nEvery problem is one string that starts with the POSIX path, relative to root, of the file that names the dead path. The class raises nothing: a file it cannot parse (YAML, JSON) is one problem \"<path>: cannot be read.\" It reuses erp_harness.tickets.tree.documents.document_links.DocumentLinks (strip_non_prose, link_problems, SCHEME_PATTERN).\n\nTests: tests/harness/layout/paths/test_retired_lines.py (class TestRetiredLines) and tests/layout/test_repository_paths.py (class TestRepositoryPaths: fixture trees in tmp_path, and test_the_repository_names_no_dead_path asserting RepositoryPaths(ROOT).problems() == [] with ROOT = Path(__file__).resolve().parents[2]).",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "ServiceMove codemod and its move_services.py command",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K06"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/moves/__init__.py",
      ".claude/scripts/erp_harness/layout/moves/service_move.py",
      ".claude/scripts/erp_harness/layout/models/__init__.py",
      ".claude/scripts/erp_harness/layout/models/service_move_report.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/__init__.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/se_service_move_error.py",
      ".claude/scripts/erp_harness/layout/commands/__init__.py",
      ".claude/scripts/erp_harness/layout/commands/move_services_command.py",
      ".claude/scripts/layout/move_services.py"
    ],
    "brief": "Implement the harness codemod that moves the services from backend/services/<service>/ to backend/<service>/ and rewrites every path that names them. D576 decides this move (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Choice 'Services' and Consequences 'The paths move with the code'), revising D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); the design page is docs/technical/architecture/repository-layout.md. It is harness code under TKT-33 (docs/harness/rules/tkt-33.md, AGENT.md 'Harness code'): classes in erp_harness, one class per file, the data holder a frozen dataclass in models/, the exception in models/exceptions/ re-exported by its __init__.py, the command class in commands/ subclassing HarnessCommand (.claude/scripts/erp_harness/commands/harness_command.py) with its work in handle(argv), and a command file of the standard shape. Model it on .claude/scripts/docs/readmes.py, which uses parents[1]. The command is idempotent (TKT-23, docs/harness/rules/tkt-23.md): run again, it does nothing twice. It runs anywhere (TKT-24): the default mode needs no git and no GitHub. Use RetiredLines from erp_harness.layout.paths.retired_lines (written by K06) for every line decision, and never define the retired-path rules a second time. Never name a method run: the conventions refuse run on a class with no lifecycle base. Make the tests of K01 pass without changing them: tests/harness/layout/moves/ and tests/harness/layout/commands/. If a harness test that lists the command files fails because of the new one, report it as blocked and do not edit that test. Do not run the command on the repository: K08 does.\n\nInterface:\nHarness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.\n\nModule erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):\n@dataclass(frozen=True)\nclass ServiceMoveReport:\n    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as (\"backend/services/platform\", \"backend/platform\")\n    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root\n    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root\n    remaining: Tuple[str, ...]  # \"<path>:<line>: <text>\" lines that still name a retired path\n\nPackage erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = [\"SEServiceMoveError\"]):\nclass SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/<name> already exists.\n\nModule erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):\nclass ServiceMove:\n    OLD_FOLDER: ClassVar[str] = \"backend/services\"\n    NEW_FOLDER: ClassVar[str] = \"backend\"\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    SCOPE: ClassVar[Tuple[str, ...]] = (\"docs/\", \"backend/\", \"frontend/\", \"infra/\", \"bruno/\", \"tests/layout/\", \"tests/infra/\", \".github/workflows/\", \".github/dependabot.yml\", \"AGENT.md\", \"CLAUDE.md\", \"CONTRIBUTING.md\", \"README.md\", \"compose.e2e.yaml\", \"pyproject.toml\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\", \"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\")\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)\n    def services(self) -> List[str]  # sorted \"backend/services/<name>\" of every visible folder of backend/services/ that holds a Dockerfile\n    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept\n    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/<name> exists; then renames each service folder to backend/<name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move\n    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href=\"target\" and src=\"target\" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted\n    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/<ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is\n    def remaining(self) -> List[str]  # \"<path>:<line>: <text>\" of each line of the files rewrite() covers for which names_retired is True and records_move is False\n    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing\n\nModule erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):\nclass MoveServicesCommand(HarnessCommand):\n    MOVE_TICKET: ClassVar[str] = \"T1.37\"\n    USAGE: ClassVar[str] = \"usage: move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]\"\n    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None\n    def handle(self, argv: List[str]) -> int\n  Default: ServiceMove(root, skipped).apply(); prints \"moved <old> -> <new>\" per move, \"rewritten <n> files\", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/<ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.\nCommand file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).\nDoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].\n\nTests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).",
    "done_when": "uv run pytest tests/harness/layout -n 2 passes; uv run pytest tests/conventions -n 2 passes; uv run ruff check .claude/scripts/erp_harness/layout .claude/scripts/layout passes.",
    "interface": "Harness package erp_harness, standard library only (TKT-33). Builds on erp_harness.layout.paths.retired_lines.RetiredLines (rewrite_line, names_retired, records_move; written by K06) and erp_harness.commands.harness_command.HarnessCommand.\n\nModule erp_harness.layout.models.service_move_report (.claude/scripts/erp_harness/layout/models/service_move_report.py):\n@dataclass(frozen=True)\nclass ServiceMoveReport:\n    moved: Tuple[Tuple[str, str], ...]  # (old folder, new folder), such as (\"backend/services/platform\", \"backend/platform\")\n    relinked: Tuple[str, ...]  # Markdown files whose relative links were rewritten, relative to root\n    rewritten: Tuple[str, ...]  # files whose text was rewritten, relative to root\n    remaining: Tuple[str, ...]  # \"<path>:<line>: <text>\" lines that still name a retired path\n\nPackage erp_harness.layout.models.exceptions (file se_service_move_error.py, re-exported by its __init__.py with __all__ = [\"SEServiceMoveError\"]):\nclass SEServiceMoveError(Exception)  # Raised when a service folder cannot be moved: its target backend/<name> already exists.\n\nModule erp_harness.layout.moves.service_move (.claude/scripts/erp_harness/layout/moves/service_move.py):\nclass ServiceMove:\n    OLD_FOLDER: ClassVar[str] = \"backend/services\"\n    NEW_FOLDER: ClassVar[str] = \"backend\"\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    SCOPE: ClassVar[Tuple[str, ...]] = (\"docs/\", \"backend/\", \"frontend/\", \"infra/\", \"bruno/\", \"tests/layout/\", \"tests/infra/\", \".github/workflows/\", \".github/dependabot.yml\", \"AGENT.md\", \"CLAUDE.md\", \"CONTRIBUTING.md\", \"README.md\", \"compose.e2e.yaml\", \"pyproject.toml\")\n    LEFT_OUT: ClassVar[Tuple[str, ...]] = (\"docs/tickets/\", \"docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\")\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"node_modules\", \".git\", \".venv\", \"__pycache__\", \"dist\", \".graphify\"})\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    def __init__(self, root: Path, skipped: Optional[List[str]] = None, retired: Optional[RetiredLines] = None, logger: Optional[Logger] = None) -> None  # skipped: files, relative to root, left untouched (the files another open ticket holds)\n    def services(self) -> List[str]  # sorted \"backend/services/<name>\" of every visible folder of backend/services/ that holds a Dockerfile\n    def rewrite_text(self, text: str) -> str  # each line through RetiredLines.rewrite_line, line endings kept\n    def move(self) -> List[Tuple[str, str]]  # checks every target first and raises SEServiceMoveError, moving nothing, when one backend/<name> exists; then renames each service folder to backend/<name> with Path.rename; returns the (old, new) pairs sorted; [] when nothing is left to move\n    def relink(self, moves: List[Tuple[str, str]]) -> List[str]  # in every .md file under each new folder, every relative [text](target), href=\"target\" and src=\"target\" is rewritten so that it opens the same file as before the move (a target that was inside a moved folder is mapped to its new place); returns the changed files sorted\n    def rewrite(self, tickets: Optional[List[str]] = None) -> List[str]  # tickets None: rewrites, through rewrite_text, every UTF-8 text file whose path is or starts with an entry of SCOPE, but LEFT_OUT, skipped and SKIPPED_PARTS; tickets given: rewrites only the files of docs/tickets/<ID>/ for those IDs; returns the changed files sorted; a file that does not decode as UTF-8 is left as it is\n    def remaining(self) -> List[str]  # \"<path>:<line>: <text>\" of each line of the files rewrite() covers for which names_retired is True and records_move is False\n    def apply(self) -> ServiceMoveReport  # move(), relink() of those moves, rewrite(), remaining(); a second apply() moves, relinks and rewrites nothing\n\nModule erp_harness.layout.commands.move_services_command (.claude/scripts/erp_harness/layout/commands/move_services_command.py):\nclass MoveServicesCommand(HarnessCommand):\n    MOVE_TICKET: ClassVar[str] = \"T1.37\"\n    USAGE: ClassVar[str] = \"usage: move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]\"\n    def __init__(self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None) -> None\n    def handle(self, argv: List[str]) -> int\n  Default: ServiceMove(root, skipped).apply(); prints \"moved <old> -> <new>\" per move, \"rewritten <n> files\", then each remaining line; exits 0 when nothing remains, 1 when lines remain or on SEServiceMoveError (its message on stderr), 2 on wrong arguments (USAGE on stderr). --open-tickets: rewrites only docs/tickets/<ID>/ of each ticket folder of root that is neither in DoneTickets().done_tickets(root) nor MOVE_TICKET, prints each changed file, exits 0.\nCommand file .claude/scripts/layout/move_services.py: the standard harness command file (shebang, from __future__ import annotations, import sys, from pathlib import Path, and the __main__ block that inserts Path(__file__).resolve().parents[1] on sys.path, then sys.exit(MoveServicesCommand().main(sys.argv[1:]))).\nDoneTickets is erp_harness.tickets.group.done_tickets.DoneTickets, done_tickets(self, main: Path, fetch: bool = False) -> Dict[str, str].\n\nTests: tests/harness/layout/moves/test_service_move.py (class TestServiceMove, fixture trees in tmp_path through tests/harness/layout/moves/conftest.py) and tests/harness/layout/commands/test_move_services_command.py (class TestMoveServicesCommand, running the command file as a child process with --root on a tmp_path tree).",
    "wave": 3
  },
  {
    "id": "K08",
    "title": "Run the move: services under backend/, paths rewritten, workspace and Dockerfiles fixed",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K03",
      "K04",
      "K05"
    ],
    "files": [
      "backend/services/platform/",
      "backend/services/devops/",
      "backend/platform/",
      "backend/devops/",
      "backend/README.md",
      "backend/services/README.md",
      "pyproject.toml",
      "uv.lock",
      "compose.e2e.yaml",
      ".github/dependabot.yml",
      ".github/workflows/python.yml",
      "bruno/platform/collection.bru",
      "frontend/packages/README.md",
      "frontend/packages/api-client/README.md",
      "frontend/packages/api-client/package.json",
      "AGENT.md",
      "CONTRIBUTING.md",
      "README.md",
      "docs/harness/rules/README.md",
      "docs/harness/rules/tkt-16.md",
      "docs/specs/00-vision/roadmap/phases/README.md",
      "docs/specs/00-vision/roadmap/phases/01-p0-foundations.md",
      "docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md",
      "docs/specs/00-vision/roadmap/phases/03-p2-platform-core.md",
      "docs/specs/00-vision/roadmap/phases/04-p3-platform-features.md",
      "docs/specs/00-vision/roadmap/phases/05-p4-customers-and-sales.md",
      "docs/specs/00-vision/roadmap/phases/06-p5-purchasing-and-stock.md",
      "docs/specs/00-vision/roadmap/phases/07-p6-accounting.md",
      "docs/specs/00-vision/roadmap/phases/08-p7-hr-projects-and-legal.md",
      "docs/specs/00-vision/roadmap/phases/09-p8-plugins-and-the-plugin-store.md",
      "docs/specs/00-vision/roadmap/phases/10-p9-growth-and-insight.md",
      "docs/specs/00-vision/roadmap/phases/gantt/parallel-plan.html",
      "docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json",
      "docs/technical/architecture/architecture.md",
      "docs/technical/architecture/configuration.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/delivery/tests-and-traceability.md",
      "docs/technical/interfaces/api.md",
      "frontend/packages/api-client/tests/generate/check-generated.test.ts",
      "docs/technical/delivery/ci-cd-and-stages.md"
    ],
    "brief": "Run the codemod of K07 on the repository to make the move D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: 'Every micro-service sits directly under backend/, as backend/<service>/, and is recognised by its Dockerfile'; Consequences: T1.37 rewrites backend/services/<service> as backend/<service> by script everywhere but in the documents of done tickets, the specifications and the roadmap with its ticket graph included). D576 revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), and devops moves like platform (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The package and import names do not change. Rewriting docs/specs/ is the mechanical path rewrite D576 orders, and nothing else: change no statement of a specification by hand.\nSteps:\n1. python3 .claude/scripts/tickets/ticket_tree.py start --ticket T1.37.\n2. python3 .claude/scripts/layout/move_services.py --skip docs/technical/delivery/ci-cd-and-stages.md. T1.19 holds that file: never touch it. The command moves backend/services/platform and backend/services/devops to backend/platform and backend/devops, fixes the relative links of their Markdown files and rewrites the paths of the files in its SCOPE.\n3. Fix by hand what the codemod leaves:\n- pyproject.toml: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"] and exclude = [\"backend/shared\"]; one per-file-ignore \"backend/*/src/*/api/v1/**\" = [\"D301\"]; its comment no longer names backend/services.\n- backend/platform/Dockerfile: the build stage copies backend/platform/ and backend/devops/pyproject.toml in place of backend/services/, since uv checks every member's manifest.\n- uv lock.\n4. Check what the codemod wrote in backend/devops/Dockerfile, compose.e2e.yaml, frontend/packages/api-client/package.json and .github/workflows/python.yml, and that the second run of the command prints nothing to move.\nDo not edit backend/models/importers.yaml or any .graphify/ folder: they are derived, and integrate or the doc tasks redraw them. Do not edit test files: the tests of K03, K04 and K05 already expect the new paths, and if one is wrong, report it. The lines the command still reports are for the doc tasks K10 to K15, which own those files: backend/README.md, backend/services/README.md, AGENT.md, CONTRIBUTING.md, README.md, the docs/technical pages and the frontend/packages READMEs. Leave those lines, but list them in your result.\n\nInterface:\nThe tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).\n\nPlan change of 2026-11-29 (approved by the person, TKT-11): also own `frontend/packages/api-client/tests/generate/check-generated.test.ts`. It still builds the retired path with `join(repoRoot, 'backend', 'services', 'platform', 'openapi.json')`, which the codemod does not see because the path is split into segments. Change it to `join(repoRoot, 'backend', 'platform', 'openapi.json')`, paths only, so that the api-client test reads the moved document. Never recreate `backend/services/` or copy a file back into it.\n\nPlan completion of 2026-11-29 (the coordinator adds it, as the approved plan's assumptions say once T1.19 is done): also own `docs/technical/delivery/ci-cd-and-stages.md` and rewrite its `backend/services/<service>` paths as `backend/<service>`, paths only.",
    "done_when": "test ! -e backend/services/platform && test ! -e backend/services/devops; a second python3 .claude/scripts/layout/move_services.py --skip docs/technical/delivery/ci-cd-and-stages.md moves nothing and rewrites 0 files; uv lock --check passes; uv run --package platform pytest backend/platform/tests -n 2 and uv run --package devops pytest backend/devops/tests -n 2 pass (the AGPL boundary test included); uv run pytest tests/layout/test_uv_workspace.py tests/infra/compose -n 2 passes; pnpm --filter ./frontend/packages/api-client run check:generated passes; docker build -f backend/platform/Dockerfile . and docker build -f backend/devops/Dockerfile . succeed where Docker is available.",
    "interface": "The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "wave": 4
  },
  {
    "id": "K09",
    "title": "Dependabot, the Python workflow, Compose and the Bruno collection after the move",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K03"
    ],
    "files": [
      ".github/dependabot.yml",
      ".github/workflows/python.yml",
      "compose.e2e.yaml",
      "bruno/platform/collection.bru"
    ],
    "brief": "Finish the CI and API-tool files of the move D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: the services under backend/<service>/, recognised by their Dockerfile; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md). Run python3 .claude/scripts/tickets/ticket_tree.py start --ticket T1.37 first.\n- .github/dependabot.yml: the docker entry lists \"/backend/*\", \"/frontend/*\" and \"/frontend/portals/*\" once each. Remove the duplicate the codemod left and the old D438 glob, and rewrite its comment so that it names the D576 layout only. A folder without a Dockerfile (backend/models, backend/shared) holds no image.\n- .github/workflows/python.yml: the input description names backend/<service> folders.\n- compose.e2e.yaml: platform builds from backend/platform/Dockerfile with context \".\".\n- bruno/platform/collection.bru: regenerate it with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\nThe profiles of infra/compose/, the Helm charts and the Terraform modules name images, not source folders, and stay as they are: do not touch them. Make the tests of K03 (tests/ci/dependabot, tests/infra/compose) pass without changing them.\n\nInterface:\nThe tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "done_when": "uv run pytest tests/ci/dependabot tests/ci/bruno_collection tests/infra/compose -n 2 passes; python3 .github/scripts/api/bruno_collection.py check --service backend/platform exits 0; docker compose -f compose.e2e.yaml config exits 0 with ERP_IMAGE_PREFIX and ERP_IMAGE_TAG set; uv run pytest tests/layout/test_repository_paths.py -n 2 names none of the four files among its problems.",
    "interface": "The tree after the move (D576), on which the tests and the move meet; no Python or TypeScript module is created.\n- Service folders: backend/platform/ and backend/devops/, each with Dockerfile, pyproject.toml, conf/, src/erp_<service>/, tests/, README.md and .graphify/; platform's committed OpenAPI document at backend/platform/openapi.json. No backend/services/ folder is left.\n- Names unchanged: distributions platform and devops, packages erp_platform and erp_devops.\n- pyproject.toml [tool.uv.workspace]: members = [\"backend/models\", \"backend/shared/*\", \"backend/*\", \"plugins/*\", \"sdk\"], exclude = [\"backend/shared\"]; [tool.ruff.lint.per-file-ignores] holds \"backend/*/src/*/api/v1/**\" = [\"D301\"] and no key naming backend/services.\n- uv.lock: editable sources \"backend/devops\" and \"backend/platform\"; uv lock --check passes.\n- compose.e2e.yaml: service platform builds with context \".\" and dockerfile \"backend/platform/Dockerfile\".\n- .github/dependabot.yml: the one docker entry's directories are [\"/backend/*\", \"/frontend/*\", \"/frontend/portals/*\"].\n- backend/platform/Dockerfile: the build stage copies backend/models/, backend/shared/, backend/platform/ and backend/devops/pyproject.toml; the runtime copies backend/platform/conf/. backend/devops/Dockerfile copies backend/platform/pyproject.toml, backend/devops/ and backend/devops/conf/.\n- frontend/packages/api-client/package.json: --input ../../../backend/platform/openapi.json in \"generate\" and \"check:generated\".\n- bruno/platform/collection.bru: regenerated with python3 .github/scripts/api/bruno_collection.py generate --service backend/platform.\n- A test file of a moved service sits one folder higher than before: backend/platform/tests/image/test_image.py reaches the root with parents[4] (was parents[5]), and backend/ is the service folder's parent (SERVICE_DIR.parent).",
    "wave": 5
  },
  {
    "id": "K10",
    "title": "Merge backend/services/README.md into backend/README.md and remove backend/services/",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "backend/README.md",
      "backend/services/README.md",
      "backend/services/.graphify/"
    ],
    "brief": "D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) puts every service directly under backend/, recognised by its Dockerfile, and T1.37 merges backend/services/README.md into backend/README.md (roadmap row T1.37 in docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37). Use the readme skill (.claude/skills/readme/) and TKT-29 (docs/harness/rules/tkt-29.md). backend/ is a container folder: edit its README text, never backend/.graphify/, which integrate redraws.\n- In backend/README.md, replace the services/ row of the Overview table with the two services, platform/ (AGPL-3.0) and the closed devops/ (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), each linking its README and recognised by its Dockerfile.\n- Carry over into backend's Business logic and How it works what backend/services/README.md says that backend/README.md does not: one image per service, regular FastAPI applications (D406), HTTP between services and events through the outbox, a service never imports another, contract tests, and the requirement and decision table with their IDs. Keep every link valid from backend/.\n- Fix the status callout and the relative links that pointed into services/: services/platform/README.md becomes platform/README.md.\n- Update the Mermaid diagram, the Structure tree and the Usage and Testing commands for backend/platform and backend/devops.\n- Rewrite the 'Layout revised (D576)' paragraph to say that T1.37 has moved the services, with T1.38 to T1.44 still to come.\n- Delete backend/services/README.md and backend/services/.graphify/, so that no backend/services/ folder is left. With its README gone the folder is no longer a container, so its graph is no longer a derived file.\nKeep the links to D438 (docs/specs/06-decisions/technical/d438-repository-layout.md): tests/layout/test_folder_readmes.py requires them. Write plain British English with no em dashes.",
    "done_when": "test ! -e backend/services; uv run pytest tests/layout/test_folder_readmes.py -n 2 passes; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/README.md; python3 .claude/scripts/docs/readmes.py check prints nothing about backend/README.md but, at most, its derived graph.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K11",
    "title": "README and graph of backend/platform",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/"
    ],
    "brief": "Update the README of the moved platform service and redraw its graph (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). The service now sits in backend/platform/, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), which revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The codemod has already rewritten its paths and relative links. Read it whole and fix what the codemod could not:\n- the 'Layout revised (D576)' paragraph now says that T1.37 has moved it to backend/platform/, and that T1.41 to T1.43 are still to come;\n- the Structure tree, the How it works steps, the Usage commands (cd backend/platform, uvicorn) and the Testing commands (uv run --package platform pytest backend/platform/tests -n 2), and the export_openapi command naming backend/platform;\n- every link opens its file.\nThen redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/platform. Keep the link to D438, which tests/layout/test_folder_readmes.py requires. Write plain British English with no em dashes.",
    "done_when": "python3 .claude/scripts/docs/readmes.py check --folder backend/platform prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/platform/README.md.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K12",
    "title": "README and graph of backend/devops",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/"
    ],
    "brief": "Update the README of the moved closed devops service and redraw its graph (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). The service now sits in backend/devops/, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and it moved like platform, so the AGPL boundary of D388 still holds (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The codemod has already rewritten its paths and relative links. Read it whole and fix what the codemod could not:\n- the 'Layout revised (D576)' paragraph now says that T1.37 has moved it, and that T1.38 and T1.40 are still to come;\n- the Structure tree, the How it works steps, the Usage commands (cd backend/devops) and the Testing commands (uv run --package devops pytest backend/devops/tests -n 2, the AGPL boundary test);\n- every link opens its file.\nThen redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops. Keep the link to D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), which tests/layout/test_folder_readmes.py requires. Write plain British English with no em dashes.",
    "done_when": "python3 .claude/scripts/docs/readmes.py check --folder backend/devops prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in backend/devops/README.md.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K13",
    "title": "AGENT.md, CONTRIBUTING.md and the root README on the new layout",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "AGENT.md",
      "CONTRIBUTING.md",
      "README.md"
    ],
    "brief": "Bring AGENT.md's Commands, Layout, Mono-repo and Services sections to the layout D576 sets for T1.37 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, Consequences: 'Layout and Mono-repo: backend/<service>/ recognised by its Dockerfile, the layers api, service, storage, the import names (T1.37)'). D576 revises D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); the design page is docs/technical/architecture/repository-layout.md. The codemod has already rewritten the backend/services/<service> paths. Read the sections and write what it could not:\n- a service is backend/<service>/, recognised by its Dockerfile, next to backend/models/ and backend/shared/;\n- the names: folder backend/<service>, distribution <service>, import erp_<service>, or erp_<service>_service when a library already holds that name;\n- the Commands, whose mypy line must name each source folder once (check that the command you write runs);\n- the Mono-repo table row of a service.\nKeep the models layer row and rules, with one sentence saying that T1.41 to T1.43 move the open services' models into erp_models while the closed devops keeps its own. tests/conventions/ still enforces them, and T1.42 changes that section. Then fix the same commands in CONTRIBUTING.md, and in README.md, whose sentence 'T1.37 moves them and updates this page' becomes a statement of the layout today. No line may name backend/services unless it also names the new path (a sentence that states the move). Write plain British English with no em dashes.\n\nPlan change of 2026-11-29 (approved by the person, TKT-11): CLAUDE.md, AGENT.md and .claude/rules/tickets.md must stay within the always-loaded budget of 47,000 bytes (tests/harness/rules). The paragraph 'A service is recognised by its `Dockerfile`...' is left out, since the Mono-repo table row already says it with the import names, and so is the sentence 'T1.41 to T1.43 move the open services' models...'. K13 was integrated before this change, so the coordinator applied this exact trim in the shared checkout.",
    "done_when": "uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in AGENT.md or README.md; grep -n 'backend/services' AGENT.md CONTRIBUTING.md README.md prints only lines that also name backend/<service>; uv run pytest tests/layout/test_readme_quick_start.py -n 2 passes.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K14",
    "title": "The docs/technical pages on the moved services",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/architecture.md",
      "docs/technical/architecture/configuration.md",
      "docs/technical/delivery/tests-and-traceability.md",
      "docs/technical/interfaces/api.md"
    ],
    "brief": "Update the design pages that name the service folders, now that backend/<service>/ holds the services (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step'; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md).\n- docs/technical/architecture/repository-layout.md: the 'Today' section names backend/platform/ and backend/devops/, each with its README, and backend/README.md, which now covers the services; the uv workspace members are those of pyproject.toml. The 'Target design' paragraph says that T1.37 has moved the services and that T1.38 to T1.44 move the rest. Update 'Last reviewed'.\n- The other four pages: the codemod has rewritten their paths. Read each passage it changed, and fix any sentence that now reads wrong, any link that opens nothing and any backend/services/README.md link that became backend/README.md where a service README was meant.\nT1.19 holds docs/technical/delivery/ci-cd-and-stages.md: do not touch it. Write plain British English with no em dashes.",
    "done_when": "uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in the five pages; grep -n 'backend/services' on the five pages prints only lines that also name backend/<service>.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K15",
    "title": "The frontend/packages READMEs on the moved OpenAPI document",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "frontend/packages/README.md",
      "frontend/packages/api-client/README.md",
      "frontend/packages/api-client/.graphify/"
    ],
    "brief": "The api-client package now generates its client from backend/platform/openapi.json (its package.json --input, rewritten by K08), because the services moved under backend/ (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D438 revised, docs/specs/06-decisions/technical/d438-repository-layout.md). Update frontend/packages/api-client/README.md: its How it works, Usage and Structure name backend/platform/openapi.json and the generate and check:generated scripts as they now read, and every link opens its file. Redraw its graph with python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/api-client if readmes.py check finds it stale (TKT-29, docs/harness/rules/tkt-29.md; the readme skill, .claude/skills/readme/). frontend/packages/ is a container: fix its README text where it names the old folder, and never edit frontend/packages/.graphify/. Write plain British English with no em dashes.",
    "done_when": "python3 .claude/scripts/docs/readmes.py check --folder frontend/packages/api-client prints nothing; uv run pytest tests/layout/test_repository_paths.py -n 2 names no problem in the two READMEs.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
