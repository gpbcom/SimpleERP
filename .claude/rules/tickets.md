# Ticket rules

These rules apply to every ticket of the SimpleERP roadmap (`docs/specs/00-vision/roadmap/phases/`), worked by the
agent graph of `.claude/agents/` and `.claude/workflows/`. They apply to the person and to every agent.

## How this file works

- Each rule has an ID (`TKT-<n>`) that never changes. New rules are added at the end with the next free ID.
- Each rule has the same parts: **Rule**, **Why**, **Check**.
- Each rule is listed in `.claude/rules/enforcement.json` with what enforces it (TKT-22).
- **A gap found in the harness is closed with three things:** the fix, a test that fails without it, and the rule that
  makes it a gap (a new rule or a changed one), with its enforcers in `.claude/rules/enforcement.json`.

## What the rules work on

| What | Where |
| --- | --- |
| Product and repository | SimpleERP, the GitHub repository named in `.claude/harness.json` (`repo`: `gpbcom/SimpleERP`), which every harness script reads instead of a name written in its code |
| Board | The GitHub project **SimpleERP roadmap** (`project_title` of `.claude/harness.json`) |
| Roadmap | One page per phase, `docs/specs/00-vision/roadmap/phases/NN-pK-<slug>.md` (`01-p0-foundations.md` to `11-p10-hosted-services.md`: phases P0 to P10, however many there are), their overview `phases/README.md`, the ticket graph `phases/gantt/ticket-graph.json`, and the generated parallel plan `phases/parallel-plan.md` and `phases/gantt/parallel-plan.html` |
| Tickets | `T<phase>.<number>`, such as `T0.07` or `T10.03`; epics `E<phase>.<number>`; phases `P<phase>` |
| Specifications | `docs/specs/`, written to the templates of `docs/specs/_templates/`: features `F6`, use cases `UC-F6-01`, screens `S-F6-01`, business rules `BR-F6-01`, entities `E-F6-01`, flows `FL-F6-01`, technical requirements `REQ-T01-01`, decisions `D123` |
| Layout | The repository layout of decision D438 ([d438-repository-layout.md](../../docs/specs/06-decisions/technical/d438-repository-layout.md)): `backend/models`, `backend/shared/<lib>`, `backend/services/<service>`, `frontend/backoffice`, `frontend/portals/<portal>`, `frontend/mobile`, `frontend/packages/<pkg>`, `plugins/<plugin>`, `sdk`, `infra/{compose,helm,terraform}`, `packs/`, `tests/` |
| Code rules | `AGENT.md` at the repository root |
| Toolchains | uv (Python 3.13: ruff, mypy, pytest), pnpm (Node 22: the front ends, Vitest, Playwright), terraform and helm |

| ID | Rule |
| --- | --- |
| [TKT-1](#tkt-1) | A ticket is a roadmap ticket, with one folder in `docs/tickets/<ID>/` |
| [TKT-2](#tkt-2) | `TICKET.md` states what to deliver and how it is accepted, from the specifications only |
| [TKT-3](#tkt-3) | `PLAN.md` is a task graph, and nothing is built before the person approves it |
| [TKT-4](#tkt-4) | Tasks are split to run in parallel as much as possible |
| [TKT-5](#tkt-5) | Every worker runs in its own worktree and hands its changes off uncommitted; the ticket is committed once, when it is done, and reaches `develop` through its pull request |
| [TKT-6](#tkt-6) | A ticket is done when checks, review and documents are complete |
| [TKT-7](#tkt-7) | Each agent has a fixed model and effort, chosen for cost and quality |
| [TKT-8](#tkt-8) | Agents never invent facts; assumptions are recorded and reviewed |
| [TKT-9](#tkt-9) | The person gets a progress update every 2 minutes while a ticket workflow runs |
| [TKT-10](#tkt-10) | `PROGRESS.md` records the elapsed time of every step and of the whole ticket, and the tokens consumed |
| [TKT-11](#tkt-11) | Running a ticket again continues where it stopped |
| [TKT-12](#tkt-12) | The review converges: only blocking findings are fixed, later rounds only confirm the fixes |
| [TKT-13](#tkt-13) | Hooks format the edited files and check the touched layer before a task is handed back |
| [TKT-14](#tkt-14) | `EXPLAIN.md` explains how the work works, file by file and line by line; `IMPLEMENTATION.md` justifies each choice against its alternatives |
| [TKT-15](#tkt-15) | GitFlow on GitHub: the tickets' branch `feature/tickets`, a pull request merged once CI passes, hooks that refuse the rest |
| [TKT-16](#tkt-16) | Several tickets run at once in the main checkout, on one shared branch, under a start rule and area locks |
| [TKT-17](#tkt-17) | The GitHub board mirrors the roadmap and every ticket's state, in Claude Code and VS Code too |
| [TKT-18](#tkt-18) | The person reviews the code before anything is committed or pushed |
| [TKT-19](#tkt-19) | A worker blocked by another task's file reports it, and that task's owner fixes it before the retry |
| [TKT-20](#tkt-20) | A GitHub issue with its child issues, or a group of issues, is planned at once, approved once and run as fast as the start rule allows |
| [TKT-21](#tkt-21) | A ticket that changes a front end lists the screens it builds and plans a Playwright test for them |
| [TKT-22](#tkt-22) | Every rule names what enforces it, and more than a reading alone |
| [TKT-23](#tkt-23) | "Done" has one definition, and every harness command can run again safely |
| [TKT-24](#tkt-24) | Harness scripts run anywhere: a shallow CI checkout, no local develop, no GitHub |
| [TKT-25](#tkt-25) | A branch lives as long as its work: only a live branch is rebased, the rest is deleted after a backup, and `master` is never rewritten |
| [TKT-26](#tkt-26) | A release reaches `master` by itself, with its changelog, its release notes and its test reports |
| [TKT-27](#tkt-27) | The harness cleans up after itself: every temporary file, folder and worktree goes when its run ends, even a killed one |
| [TKT-28](#tkt-28) | Every branch of the person's work is pushed with its pull request labelled `automerge`, without asking first |
| [TKT-29](#tkt-29) | Every folder's README is as professional as the root one, with a Mermaid diagram, a fresh graphify graph and the prose of how it works |
| [TKT-30](#tkt-30) | When a phase is done, the harness-efficiency analysis writes `docs/tickets/HARNESS-EFFICIENCY-P<n>.md`, with its ranked levers, before the next phase starts |
| [TKT-31](#tkt-31) | In the CI, each agent acts as its role, with that role's tools only, and no role merges, deploys, sets Ready or removes the approval label |

## <a id="tkt-1"></a>TKT-1: Roadmap tickets, one folder each

**Rule:** the ID is the roadmap ticket ID (`T1.07`). The folder `docs/tickets/T1.07/` holds:

| File | Holds | Written by |
| --- | --- | --- |
| `TICKET.md` | What to deliver, links, acceptance criteria | ticket-writer |
| `PLAN.md` | The task graph, its waves, the approval status | planner (content), scribe (file) |
| `PROGRESS.md` | 📝 Events (decisions, merges, verdicts, stops) with their time, and ⏱️ Timings with the tokens consumed (TKT-10) | scribe, progress script |
| `EXPLAIN.md` | How the delivered work works, the files and lines changed, how to test it (TKT-14) | explainer |
| `IMPLEMENTATION.md` | Each implementation choice against its alternatives, with the trade-off (TKT-14) | explainer |
| `REVIEW.md` | The reviewer's short review note for the person (TKT-6) | scribe, from the reviewer's note |
| `tests-evidences/` | Outputs of the checks, test reports, Playwright reports | verifier, scribe |

**Why:** one place per ticket for the person and every agent, traceable to the roadmap.

**Check:** the folder exists with these files before a ticket is called done.

## <a id="tkt-2"></a>TKT-2: TICKET.md

**Rule:** `TICKET.md` follows the template `.claude/skills/ticket/templates/TICKET.md`. It has, in order: title and
status; roadmap link (phase page, phase and ticket anchor), sprint, epic; the features, use cases, business rules,
entities and flows it delivers (links with IDs); the technical requirements, design pages and decisions it builds on; the screens it touches (`Screens touched`) and the
budgets it touches (`Budgets touched`: pages of `docs/specs/05-non-functional/`, or none); acceptance criteria (the
ticket's "done when" plus the Given/when/then criteria of the use cases and rules it closes); out of scope. It states nothing that the specifications or the roadmap do not state.

**`TICKET.md`, `PLAN.md` and `PROGRESS.md` always refer to the specification:** `TICKET.md` links at least one
specification page (a feature `F6`, a use case `UC-F6-01`, a screen `S-F6-01`, a business rule `BR-F6-01`, an entity
`E-F6-01`, a flow `FL-F6-01`, a technical requirement `REQ-T01-01`, a decision `D123`) or a design page of
`docs/technical/`, each link resolving. When the
roadmap row names none, the ticket-writer links the specification sections that settle what the ticket builds (its
paths, layers, tools and terms), each with one line quoting what that section says for the ticket. When no section
does, the ticket is not planned: the specification is written first. `python3 .claude/scripts/tickets/ticket_refs.py sync`
copies these links into a generated **📚 Specifications** section of `PLAN.md` and `PROGRESS.md`, and every task
brief links the pages it applies.

**Why:** the plan and the review are only as good as the ticket they start from.

**Check:** `python3 .claude/scripts/tickets/ticket_refs.py check --ticket <ID>` prints nothing (run by `/ticket-plan` and by
the verifier's `checks.py`). `python3 .claude/skills/ticket/scripts/check_ticket.py <ID>` prints nothing when every
specification ID resolves to its page (`.claude/skills/ticket/scripts/spec_ids.py`), every link resolves, and the
sections are in order; `/ticket-plan` runs it. A ticket
that fails goes back to the ticket-writer once, then the run stops. The reviewer compares the delivered work with
`TICKET.md`.

## <a id="tkt-3"></a>TKT-3: The plan and its approval

**Rule:** `PLAN.md` starts with `**Plan:** 🟡 Awaiting approval`. Its ` ```json ` block, folded at the end of the
page, is the only source of the task graph and the one the workflow reads. `python3 .claude/scripts/tickets/plan.py render
--ticket <ID>` writes from it, for the person, the waves table, a Mermaid dependency graph and one section per task
with every field; that view is never edited by hand, and `plan.py check` prints nothing when it is up to date. Each task has: `id` (`K01`...), `title`, `agent` (an agent of
`.claude/agents/`), `depends_on`, `files` (the files it alone may change), `brief`, `done_when`, and `interface`. The waves are computed
from `depends_on`. **The person approves by changing the line to `**Plan:** 🟢 Approved`**; `/ticket-run` refuses any
other status.

- **The planner starts from facts, not from a search.** Before the planner runs, `/ticket-plan` writes
  `docs/tickets/<ID>/tests-evidences/planner-facts.md` with
  `python3 .claude/scripts/tickets/planning/planner_facts.py --ticket <ID>`, read from git and the files, never by a
  model: the open tickets and the files each holds (and the tickets committed on `feature/tickets`, not merged), the
  shared files (lock files, root manifests, the pages of `docs/technical/`, the READMEs of container folders) with
  their holder, the folders of the ticket's areas at or near the folder limit of `AGENT.md`, and the public interface
  (modules, classes, fields, signatures) of each prerequisite of the ticket graph. The planner uses them as they are.
- **The tests and the code meet on a pinned interface.** Each `test-writer` task, and each `implementer` or
  `frontend-implementer` task that creates a Python or TypeScript module, holds in `interface` the module paths,
  classes, signatures and exceptions the tests are written against, the same text for both, and `/ticket-plan` copies
  it into their briefs, which the workers read. A plan written before `interface` existed (no task carries it) keeps
  the check it was approved under, so that a ticket already running continues (TKT-11).

**Why:** the person's single gate is the plan: once approved, the graph runs to the end without supervision. In P0
(`docs/tickets/HARNESS-EFFICIENCY-P0.md`, LV-P0-03 and LV-P0-06) each plan cost 3.83M opus tokens, much of it finding
again what a script reads in a second, 21 plans were changed later, mostly for a file another ticket owned, and 25
rounds sent 49 test files back because the tests and the code had each guessed the interface.

**Check:** `/ticket-run` reads the status first and stops when it is not approved. `python3 .claude/skills/ticket/scripts/check_plan.py <ID>`
prints nothing (graph, waves, file ownership, tests first, and the pinned interfaces): `/ticket-plan` runs it after
writing `PLAN.md`, and `/ticket-run` runs it at the gate. The tests of `tests/harness/check_plan/test_check_plan_interfaces.py`
(a test-writer or an implementer that pins no interface is refused, a plan from before is not),
`tests/harness/planner_facts/test_planner_facts.py` (each fact is read from a fixture repository) and
`tests/harness/workflows/test_plan_facts_and_interfaces.py` (the planner is given the facts and the interface reaches
both briefs) pass.

## <a id="tkt-4"></a>TKT-4: Parallel by design

**Rule:**

- Tasks are as small and as independent as possible: one concern, one layer or one package each.
- Tests come first: `test-writer` tasks are in the first wave, and each implementation task depends on its tests.
- **Tests written first load before their hand-off.** The test-writer proves it on the files it wrote:
  `uv run --all-packages pytest --collect-only -q <files>` for Python, the app's type check (`vue-tsc --noEmit`) for
  TypeScript, `playwright test --list` for Playwright. A collection error is its own failure to fix; the only expected
  one is an import of code not written yet that the brief's pinned interface names, which it reports. The SubagentStop
  hook runs the same collection on a change made only of tests (TKT-13), and sends it back on any other error.
- Within a wave, a file belongs to one task only; a task that needs a file owned by another waits for the next wave.
- At most **8 agents run at once** (balanced tier).
- Documentation and specification updates are separate tasks running beside the code.

**Why:** the person's review is the bottleneck ([⛓️ Parallel plan](../../docs/specs/00-vision/roadmap/phases/parallel-plan.md));
the more of a ticket runs in parallel, the more tickets each sprint can close. In P0, tests that did not load were
found only by the implementer that ran them: 25 rounds sent 49 files back to their owner, with 65 fix steps of the
test-writer (LV-P0-03 of [the P0 report](../../docs/tickets/HARNESS-EFFICIENCY-P0.md)).

**Check:** the workflow moves any task that shares a file with another of its wave to the next wave, and logs it; the
tests of `tests/harness/check_touched/runs/test_check_touched_tests_first.py` (code not written yet is expected, a
test of its own fault sends the test-writer back) and `tests/harness/wiring/test_agent_definitions.py` (the
test-writer runs the three loads) pass.

## <a id="tkt-5"></a>TKT-5: Worktrees, hand-offs and one commit per ticket

**Rule:**

- Every running ticket works in the **main checkout**, its *home*, on the branch `feature/tickets` that they all share
  (TKT-15, TKT-16). `python3 .claude/scripts/tickets/ticket_tree.py prepare` puts the main checkout on it (from
  `origin/develop` when no other ticket runs) and records the ticket's own files in `.git/erp/<ID>/state.json`,
  starting with `docs/tickets/<ID>/`, where its documents stay.
- **No intermediate commit.** Until the ticket is done, its work (code, tests, documents) stays **uncommitted** in the
  main checkout, beside the other running tickets' work. No agent runs `git commit`, `git merge`, `git rebase`, `git
  stash`, `git reset` or `git push`: the PreToolUse hook `.claude/hooks/guard_git.py` refuses them on `feature/tickets`
  and in a worker's worktree. It judges the branch of the folder the git write runs in (its `git -C`, else the last
  `cd` before it), not only the session's: a `feature/harness-*` worktree commits while tickets run, and a `cd` into
  the tickets' checkout is refused; a read-only command named like a write (`git merge-base`) passes. It reads the
  command as the shell does: split on new lines, `&&`, `||`, `;`, `|` and `&`, with heredoc bodies, comment lines and
  `\` continuations removed, and with the variables the command itself assigns (`NAME=value`, `export NAME=value`)
  expanded in a `git -C` or a `cd`; a variable it cannot expand keeps the session's folder. Every step goes
  through
  `ticket_tree.py`, which compares git *trees* (never commits) on a temporary index.
- Every worker runs in its own git worktree and changes only its task's files:
  - its first step, `ticket_tree.py start`, moves the worktree to the home's commit if `develop` moved since, copies
    the ticket's uncommitted work (earlier waves, `TICKET.md`, `PLAN.md`) into it and records the tree it starts from;
    before anything else, it turns the Git LFS filter off in the worker's own config (`extensions.worktreeConfig`)
    when its LFS files are pointers, so that no git command of the worker runs `git-lfs` or downloads an image,
    and the main checkout keeps its filter;
  - its last step, `ticket_tree.py handoff --task <task id>`, saves its own changes since that tree as a patch in the
    shared git directory (`.git/erp/<ID>/pending/`).
- After each wave, the **integrator** runs `ticket_tree.py integrate` with the wave's task ids in task order: it applies
  each patch to the main checkout, adds the files it changes to the ticket's own files, stops at the first conflict for
  the integrator to resolve, removes the integrated worktrees and records the task ids (TKT-11). `ticket_tree.py diff`,
  `changes` and `docs`, and the verifier's `checks.py`, look at the ticket's own files only.
- When the ticket is done (TKT-6), the documents are written first, and the run stops for the person's code review
  (TKT-18). Once the person approves the push, the next run checks the code again, then the integrator runs
  `ticket_tree.py finish`:
  **one commit** on `feature/tickets`, titled with the title of `TICKET.md`, holding **only the ticket's own files**
  (the other running tickets stay uncommitted), pushed, and the pull request of `feature/tickets` opened or updated
  (TKT-15). One finish at a time: a lock in `.git/erp/` serialises them. The commit and the push are the last writes
  of the run, so `PROGRESS.md` does not record them: git and the pull request do. Without a remote, `finish` merges the
  branch into `develop` locally with `--no-ff`.
- **Lock files are rebuilt for the commit.** When the ticket changed a `pyproject.toml` or a `package.json` (or the
  lock itself), `finish` commits `uv.lock` and `pnpm-lock.yaml` rebuilt with `uv lock` and `pnpm install
  --lockfile-only` in a clean tree of `HEAD` holding only the ticket's own files, never the shared checkout's lock,
  which holds every running ticket's changes; the working copy is left as it is for them. A lock that cannot be
  rebuilt stops the commit with the tool's output; a missing `uv` or `pnpm` leaves the lock as it is, with a note
  (TKT-24).
- A ticket that stops keeps its work uncommitted in its home, and `/ticket-run` continues it (TKT-11).
- **Only `finish` pushes**, and only `feature/tickets`. Nothing is ever pushed to `develop` or `master` by hand
  (TKT-15).

**Why:** the history of `develop` gets one readable commit per ticket and its merge, instead of one commit per task
and one merge per wave, and a ticket that stops halfway leaves nothing half-finished in the history. Parallel agents
never edit the same checkout; parallel tickets share one, but each commits only its own files.

**Check:** `git log develop` shows one commit per ticket and its merge; `python3 .claude/scripts/tickets/ticket_tree.py status
--ticket <ID>` lists the tasks integrated so far; the tests of `tests/harness/ticket_tree/` pass, among them
`finish_locks/` (the committed `uv.lock` and `pnpm-lock.yaml` hold the ticket's package and not the other ticket's,
and a missing tool leaves the lock with a note).

## <a id="tkt-6"></a>TKT-6: Done

**Rule:** a ticket is done when:

1. the **verifier** reports every applicable check passing, as decided and run by `.claude/scripts/tickets/checks.py`
   (deterministic, not a model's judgement): the tools of `AGENT.md` on the changed project code (ruff, mypy and
   pytest through uv; lint, type checks and Vitest through pnpm; `terraform validate`; `helm lint`); a check whose
   target does not exist yet is not applicable, never failed.
   **The checks run in a clean temporary worktree of the shared branch's commit that holds only the ticket's own
   changes**, never in the shared checkout: `uv` and `pnpm -r` read the whole workspace, and the other running
   tickets' work is half built by design (tests first, TKT-4), so it would fail this ticket. **The clean worktree is
   made with the Git LFS filter off**: its images are LFS pointers, because no check reads an image and downloading
   the mock-ups of `docs/specs/` took minutes at every check round. mypy runs with every source folder on `MYPYPATH`, as CI
   gives each project its own, so that no file is found under two module names; mypy and pytest run with every
   workspace member installed (`uv run --all-packages`), as CI installs them (`uv sync --locked --all-packages`), since the
   workspace root is no package; and package tests, like the repository's, need no docstrings (ruff `D` off in
   `**/tests/**`), as `AGENT.md` says;
2. the **reviewer** approves the diff against `TICKET.md`, the specifications (citing the decisions `Dnnn` it applies)
   and the rules (`AGENT.md`, TKT), and returns a short review note, written to `REVIEW.md`;
3. `EXPLAIN.md`, `IMPLEMENTATION.md` (TKT-14), `REVIEW.md` and `PROGRESS.md` are written, with the evidence in
   `tests-evidences/`;
4. a ticket that changes a front end has Playwright tests for every screen it lists (TKT-21);
5. the person has reviewed the code and approved the push (TKT-18);
6. the work and these documents are committed once and merged into `develop` (TKT-5).

A failed check or a requested change goes back to the agent that owns the files, at most twice; then the ticket
stops and the person is told. A check that fails because of the environment (a missing tool or third-party module, flagged
`environment` by `checks.py`) goes to no agent: the run stops at once and the person fixes the environment. A
missing module of the project itself (`tests.…`, a service or a package of the repository) is a wrong import in the
ticket's code, and goes to its owner like any failure. Each failure names the file the tool reports it in (not the first
file the tool was given), so that it goes to the owner of that file. A failed test under `<package>/tests/image/` also
goes to the owner of `<package>/Dockerfile`, since an image test fails as often from the image as from the test, and a
file named without an extension (a `Dockerfile`, a `Makefile`) gets an owner like any other file
(`namesAFile` of `.claude/workflows/ticket-run.js`).

The repository's own tests judge the layout from its files, never from a list written by hand: what a change to a
folder's `README.md` selects in CI follows the marker files present in that folder (`pyproject.toml`,
`package.json`, `Dockerfile`, `Chart.yaml`), so a ticket that fills a folder of the layout does not break a test of
another ticket.

Each image folder the ticket changes is built from the clean tree and scanned with the `trivy image` command of
`.github/workflows/images.yml` (checks `docker build <folder>` and `trivy <folder>`); the image is always removed
(TKT-27), a failure goes to the folder's `Dockerfile`, and a missing `docker` or `trivy` makes the scan not
applicable. **A ticket that changes an image folder, `compose.e2e.yaml` or a front end also runs CI's end-to-end job
before the push** (LV-P0-11: #888, #894 and #900 failed a check only after it): `compose up` starts the stack of
`compose.e2e.yaml` from the clean tree, its images built from it and named after the checks' process, on free ports
under its own project name, then each front end with an `e2e/` folder runs `playwright test` against it with
`ERP_E2E_BASE_URL` set to its own port (checks `compose up`, `playwright install <app>`, `playwright <app>`); the
stack, its volumes and the images it built are always removed (TKT-27). A stack that does not start fails on
`compose.e2e.yaml`, a failing screen on the spec it names; without `docker` or `compose.e2e.yaml` the check is not
applicable, and without `pnpm` its Playwright part is.

**A verdict that passed is reused while the code is unchanged** (LV-P0-13): `checks.py` records it in
`.git/erp/<ID>/verified.json` with the key of what it judged (the git tree of `HEAD` with the ticket's own changes
outside `docs/tickets/<ID>/`, written on a temporary index as `ticket_tree.py` writes its trees; the files changed,
their base, `checks.py` itself, the tools on the `PATH` and the other open tickets' files). A later run with the same
key prints that verdict with `reused` and runs only the checks of the ticket's documents (`ticket refs`, `plan
view`), which change between runs; one byte changed in the code, a failed verdict or `--no-reuse` runs every check. The verifier runs `checks.py` in the foreground, in one Bash call with a timeout of 600000 ms; a round that
needs longer runs in the background with its output to a file, and the verifier waits on the process id it recorded
(`kill -0`), never with `pgrep -f` on a pattern, which matches its own wait loop.

**Why:** "done" must mean merged code that works and that someone else can understand.

**Check:** `/ticket-run` ends with the verifier's and the reviewer's verdicts in `PROGRESS.md`; the tests of
`tests/harness/checks/` pass, one of them proving that another ticket's uncommitted change never reaches the clean
tree, those of `tests/harness/checks/pre_push/` that the stack and Playwright run before the push and are removed
(`test_checks_e2e.py`) and that a verdict is reused only on unchanged code (`test_checks_reuse.py`).

## <a id="tkt-7"></a>TKT-7: Models and cost (balanced tier)

**Rule:** each agent's model and effort are set in its file and changed only here:

| Agent | Model | Effort | Why |
| --- | --- | --- | --- |
| planner, reviewer, efficiency-analyst | opus | high | Errors here cost the most: a bad plan or a missed defect wastes whole waves, and a wrong lever (TKT-30) steers a whole phase |
| implementer, test-writer, frontend-implementer, integrator, ticket-writer, explainer | sonnet | medium | Most coding work, at a fraction of opus's cost; explaining the work and its trade-offs needs to read code, which haiku does poorly; the integrator only resolves a conflict and finishes the ticket |
| doc-writer, scribe, verifier, runner | haiku | low | Mechanical work: documents, running checks; the runner runs the fixed commands of one gate in one command line and reports each exit code |

- Workers of one wave share the same tools and folder, so their prompt prefix is cached across the wave.
- Agents read only what their brief names, and report in a few lines (the schema of the workflow).
- **A fixed command never costs a model's judgement, and one gate costs one agent.** The workflow API runs no shell
  command without an agent, so every deterministic command (the done check, the ticket and plan checks, the start
  rule, the planner facts, `ticket_tree.py prepare` and `integrate`, the documents check, the timings) goes to the
  `runner`, and **all the commands of one gate go in one runner step**: each between its `ERP_STEP=<name>` and
  `ERP_EXIT_CODE=<name>:<code>` lines, its verdict its own exit code, never the runner's reading (L-31, L-40). A
  command that needs others to pass first is guarded in the shell (`prepare` runs only when the status, the plan check
  and the start rule passed). The run gate is one runner step instead of a scribe, two runners and an integrator.
- **The sonnet integrator is called only when `ticket_tree.py integrate` stops** (a conflict to resolve by hand, or any
  other refusal), with what it printed, and for `finish`. A wave that applies cleanly is integrated by the runner.
- The planner has 40 turns: its facts are gathered before it runs (TKT-3), so it reads only the code the ticket
  changes, several files a turn.

**Why:** cost grows with the number of agents and the size of their context; quality matters most at the plan and
the review. In P0 (`docs/tickets/HARNESS-EFFICIENCY-P0.md`, LV-P0-04 and LV-P0-05) the runner took 404 steps and
52.56M tokens, at least 71k a step for one command, and the integrator 302 steps and 64.39M sonnet tokens of which
0.19 % was output: it mostly ran one command that needed no model.

**Check:** the token use per agent is logged in `PROGRESS.md` from the workflow's report. The tests of
`tests/harness/workflows/` pass: the batched steps keep each exit code and skip a guarded step after a failure
(`test_batched_steps.py`), the run gate is one runner step and the integrator is called only on a conflict
(`test_run_gate_and_integration.py`), each run under node with stand-in agents.

## <a id="tkt-8"></a>TKT-8: No invented facts

**Rule:** an agent that meets a question the specifications do not answer does not guess silently: it takes the
most conservative option, records it as an **assumption** in its result, and the scribe lists every assumption in
`PROGRESS.md`. The reviewer checks each assumption against the specifications and rejects any that contradicts them.

**Why:** the person approves the plan, not every detail; assumptions must stay visible.

**Check:** the reviewer's verdict lists the assumptions it accepted.

## <a id="tkt-9"></a>TKT-9: Progress every 2 minutes

**Rule:** as soon as `/ticket-plan` or `/ticket-run` is launched, the main session arms the Monitor tool with

```bash
python3 .claude/scripts/reports/progress.py watch --every 120 --run <run id>
```

(`timeout_ms` 1800000, re-armed at each expiry until the run ends). Each update is an **exhaustive report with colour
icons**:

| Line | Holds |
| --- | --- |
| Header | ⏳ running, 🏁 ended or ❌ failed; workflow and ticket; 🕒 time; ⏱️ elapsed minutes; 🪙 tokens |
| 📍 Phases | Every phase of the workflow: ✅ done ▸ 🔄 running ▸ ⬜ waiting |
| 👥 Agents | Counts done and running, then one line per agent: ✅ 🔄 ❌ state, label, model (🟣 opus 🔵 sonnet 🟢 haiku 🟠 fable), ⏱️ duration, 🪙 tokens, 📝 result summary |
| 💰 Tokens by model | The tokens of the run per model, to follow the cost tier of TKT-7 |

The session relays each report to the person in full, keeping the icons, and a last one when the run ends, fails or
stalls (⚠️ no change for 20 minutes). The same script with `once` gives the report on demand.

**Every sub-agent, not only the ticket workflows.** Whenever the main session runs work in the background (sub-agents
of the Agent tool, a Workflow, a long shell job, a Monitor), the same 2-minute update lists **each of them, one line
each**:

| Field | Holds |
| --- | --- |
| State | 🔄 working, ✅ finished, ❌ failed, ⚠️ silent (no file changed and no output for 10 minutes) |
| Task | What it was asked to do, in a few words, and the files or folders it owns |
| 🔧 Doing now | Its latest visible action: the last file it changed (path, and how long ago), or the last line of its log |
| 📊 Results so far | Its own counts (items done, confirmed, corrected, left), or the step reached |

and ends with the machine's **🖥️ CPU** (percentage and load) and **🧠 RAM** (used of total, swap), naming any process
that takes more than half the CPU. A sub-agent's activity is read from the files it owns and its own report file,
never by reading its transcript.

**Why:** a ticket run takes from minutes to hours in the background; the person must see it moving without asking.

**Check:** the conversation shows an update at least every 2 minutes for the whole run.

## <a id="tkt-10"></a>TKT-10: Elapsed time and tokens in PROGRESS.md

**Rule:** at the end of every ticket workflow (plan, run, re-run), whether it finishes or stops, the workflow runs,
in a runner step (or the integrator, just before the ticket's commit),

```bash
python3 .claude/scripts/reports/progress.py timings --ticket <ID> --write
```

which writes, between the `<!-- timings -->` markers of `PROGRESS.md`, measured from the agents' transcripts:

- the **overall ticket time** (first start to last activity), the time with agents working, the time between runs
  (approvals, fixes) and the number of runs;
- the **tokens consumed**: input, output, cache write and cache read, in total and **by model**;
- per run: per phase and **per step**, the start, end, elapsed time and tokens.

The 📝 Events table above it holds what the timings cannot measure: approvals, decisions, merges, verdicts, stops,
each with its time. **Its rows are written by a command, never by hand** (LV-P0-09: the scribe spent 136 steps and
29.38 million tokens in P0, most of them on these rows): `python3 .claude/scripts/reports/progress.py event --ticket
<ID> --step <event> --by <who> --result <result>`, or one `--row "| <event> | <by> | <result> |"` per row as the
workflows note them. It times each row (`--at`, else the current minute), makes the table when it is missing, and
never writes the same row twice (TKT-23). **The workflows run it themselves**, in the runner step that ends a wave
stop, a run (with the timings) and a plan (with the references, the timings and the board): `ticket-run.js` writes
every row it noted, the stop and the wait for the code review included, and `ticket-plan.js` the `Plan written` and
`Plan check failed` rows. **Each `--row` is one shell word in single quotes, each `'` written `'\''`**
(`shellQuote()` of both workflows), so that the quotes, `$` and backticks a row holds reach the script unchanged; a row
is put on one line first. A checkout whose `progress.py` has no `event` command yet (a ticket started before it,
TKT-11) exits non-zero, and the scribe writes the same rows. The scribe keeps what needs writing rather than
appending: `TICKET.md`'s status, `PLAN.md` and its Push line, `REVIEW.md`, the review state and the follow-ups; a run
with none of them calls no scribe. `--file` names another `PROGRESS.md` than the ticket's, for `timings` too: a
harness worktree that measures finished tickets again writes its own copy, never the main checkout's.

What the timings measure, they measure once and in full:

- **each API call counts once.** A transcript writes one row per content block of a reply, each with the reply's
  whole usage; summing the rows counted the tokens of P0 about 2.4 times (200 transcripts). The rows of one message
  id are one call. Figures written before 2026-11-28 are higher for it, until `timings --write` runs again;
- **📦 the context of each step's first call** (smallest, median, largest): what a step reads before it does
  anything (system prompt, tools, instruction files, brief), the fixed context every step pays (LV-P0-15);
- **the person's code review** (TKT-18): `progress.py review --ticket <ID> --start` when the person starts reading
  the diff and `--end` when they are done, two events timed to the second, each written once;
- **the coordinator's work** (TKT-30): `progress.py coordinator --phase P<n> --write` writes
  `docs/tickets/HARNESS-WORK-P<n>.md`, the active time and the tokens of the main session and of the agents it
  started outside the ticket workflows, by the branch they worked on (harness and fix branches, the tickets' branch,
  the rest), from the first ticket of the phase.

**Why:** the person decides the cost tier (TKT-7) and the pace of the roadmap from real durations and consumption.

**Check:** `PROGRESS.md` of every ticket has the timings block, updated after its last run; the tests of
`tests/harness/progress/` pass (event rows written once and in order, a table made when missing, each API call
counted once, the first-call context, the code review events, the coordinator's work split by branch, the timings
written into `--file`), and those of `tests/harness/workflows/events/` (the workflows write their rows with
`progress.py event` and the scribe appends none, a row with quotes, `$` and backticks reaches the table unchanged, a
checkout without the command gets its rows from the scribe).

## <a id="tkt-11"></a>TKT-11: Re-running continues

**Rule:** `/ticket-run <ID>` skips every task that `python3 .claude/scripts/tickets/ticket_tree.py status --ticket <ID>` lists
as integrated (the integrator records it when it applies the task's hand-off, TKT-5), and starts from the first wave
with work left. For a ticket started before TKT-5 dropped intermediate commits, a task with a commit
`<ID> <task id>:` on `ticket/<ID>` counts as integrated too. A change to an approved plan (a task's brief or check) is approved by the person
and recorded in 📝 Events before the re-run.

**Why:** a stop in wave 3 must not pay again for waves 1 and 2.

**Check:** the re-run's timings show no step for the skipped tasks.

## <a id="tkt-12"></a>TKT-12: The review converges

**Rule:**

- The reviewer classifies every finding as **blocking** (wrong behaviour, security or safety, an unmet acceptance
  criterion, a rule violation that breaks the checks, a budget missed) or **follow-up** (everything else). When in
  doubt, it is a follow-up.
- Only blocking findings go to the fixers. Follow-ups are listed in `PROGRESS.md` (and `EXPLAIN.md`) under
  **🔜 Follow-ups** and never hold the merge; the person may turn them into tickets.
- Round 1 is a **full review**. Every later round only **confirms the fixes**: it checks that each previous blocking
  finding is resolved and looks only at the diff of the fixes for blocking defects they introduced.
- The ticket is approved when no blocking finding is left. If blocking findings remain after the fix rounds of TKT-6,
  the run stops and the person decides; there is never a new full review in the same run.
- **A re-run continues the review; it does not start it again.** Every run that reviews writes
  `docs/tickets/<ID>/tests-evidences/review-findings.json`: the blocking findings left open and the tree the last
  review saw (`{"tree": ..., "blocking": [...]}`, an empty list once approved). The gate of the next run reads it;
  when it holds blocking findings, the review of that run starts in **confirm-only** mode on them, over the diff from
  that tree (what the person or the fixers changed since), with the fix rounds of TKT-6. Only a ticket with no open
  finding (a first run, or one whose last review approved) gets a full review. A file that is missing or does not
  parse means no open finding, as for a ticket started before this rule.

**Why:** a fresh full review finds new things every time; without severity and a confirm-only mode, a ticket never
converges and every round costs an opus review. In P0 (`docs/tickets/HARNESS-EFFICIENCY-P0.md`, LV-P0-07) 25 tickets
had 33 full reviews: the 8 extra were re-runs after a stop on blocking findings, each a new full opus review of 1.76M
tokens that found new things instead of confirming the old ones.

**Check:** `PROGRESS.md` shows at most one full review per run, and the merge happens with follow-ups open. The tests
of `tests/harness/workflows/test_review_continues.py` pass: a re-run after blocking findings sends the reviewer only a
confirm-only review of them, from the tree it saw; a first run, an approved review or an unreadable file gives a full
review; the findings left open are written for the next run.

## <a id="tkt-13"></a>TKT-13: Hooks format and check before hand-back

**Rule:**

- The PostToolUse hook `.claude/hooks/format_edited.py` formats only the edited file, with the formatter of its language
  listed in `.claude/hooks/formatters.json`.
- The SubagentStop hook `.claude/hooks/check_touched.py` runs, in a worker's worktree only, the checks of the layers the
  task touched (`.claude/hooks/layer-checks.json`). Failures go back to the agent at most twice; after that the verifier
  decides.
- **What fails in the verifier fails in the worker first.** The hook runs its checks as the verifier does (TKT-6), and
  reuses `checks.py`'s functions for it:
  - in a **clean tree** of `HEAD` holding the worker's tree (the ticket's earlier waves and its own files) without its
    ignored files, so that a built output or a lock missing from a clean checkout fails here (`isolated_tree`,
    removed whatever happens, TKT-27); a failure names the worker's folder, never the clean tree's;
  - the **tests the change selects**, whole folders as the verifier and CI run them: `tests/` and each changed
    package's `tests/` (`checks.py`'s `test_folders`: every package for a shared change), and what
    `.github/scripts/detect_changes.py` selects (the repository tests, the services and packages, every front end a
    shared package reaches); a failure only in the tests of the ticket's other tasks (written first, in the tree the
    worker started from) is theirs, not the worker's;
  - `mypy` with the source folder as its own module root (`MYPYPATH`), as CI does; `pnpm install --frozen-lockfile`
    before the front-end checks, so that a `pnpm-lock.yaml` out of date fails here;
  - and two checks of the shared checkout (TKT-16): a file of the task that **another open ticket owns** (`integrate`
    would refuse it), and a folder that goes **over the limit of AGENT.md once the open tickets are merged**
    (`structure with open tickets`).
- Changes made only of tests (Markdown aside) do not run the tests, because the tests come first (TKT-4): the hook
  **loads** them instead (`pytest --collect-only`, the type check, `playwright test --list`). An import of code not
  written yet (a first-party module or name, or a project module of TypeScript) is expected; any other error sends the
  test-writer back.
- A missing tool is not a failure: the hook reports it and lets the task finish, as the environment check of TKT-6 does.

**Why:** style never reaches the person's review, the bottleneck of the roadmap, and a task comes back green. In P0,
39 of 97 verify rounds failed and 17 runs stopped on checks the worker never ran: another ticket's repository test
the change selected (T0.02, T0.10), a folder over five files once two tickets added to it (T0.08, T0.19, T0.24), a
`pnpm-lock.yaml` out of date (T0.07), a build output missing in a clean checkout (T0.15), and a `mypy` that found a
file under two module names (T0.05), which the hook's own `mypy` did too (LV-P0-01 of [the P0
report](../../docs/tickets/HARNESS-EFFICIENCY-P0.md)).

**Check:** the tests of `tests/harness/check_touched/` pass: the selection (`test_check_touched_selection.py`,
`test_check_touched_layout.py`), the clean tree, the loads of tests written first and the open tickets (`runs/`);
`grep -n 'tkt-13' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-14"></a>TKT-14: EXPLAIN.md and IMPLEMENTATION.md

**Rule:** when the ticket is done, before its single commit (TKT-5), the **explainer** writes two documents in
`docs/tickets/<ID>/`, from the templates of `.claude/skills/ticket/templates/`:

- **`EXPLAIN.md`: how it works.** What the ticket delivers; how the mechanism works, step by step in the order it runs,
  each step linked to the file and line that does it; the files and lines changed; how to test it; the evidence; the
  assumptions accepted and the follow-ups. The table of files and line ranges is written between the
  `<!-- changes -->` markers by `python3 .claude/scripts/tickets/ticket_tree.py changes --ticket <ID> --write`, never by
  hand, and leaves out the ticket's own folder.
- **`IMPLEMENTATION.md`: why this way.** The constraints any solution had to respect, then one section per decision:
  the option chosen, its real alternatives, what speaks for and against each in this repository (a rule, a budget, an
  acceptance criterion, the existing code), the trade-off accepted and when to revisit it.
- **Every file and every line they mention is a clickable link**, relative to `docs/tickets/<ID>/`:
  `[`path/file.py:42`](../../../path/file.py#L42)` for a line, `#L42-L50` for a range, no fragment for a whole file.
  A path in plain text or in backticks alone is refused; paths in fenced command blocks are commands and stay as they
  are. A deleted file, which has no line left to open, is the one exception.
- The decisions come from the workers, who report each choice where a reasonable alternative existed (choice,
  alternatives, trade-off, file and line), from `PLAN.md`, and from the explainer's reading of the diff. The reviewer
  checks them with the assumptions. Nothing is invented: an unknown reason is written as an open point (TKT-8).

**Why:** the person reviews in under an hour, the pace the roadmap counts on, and the next developer, person or agent,
inherits the code: one needs to know where things are and how they work, the other why
they are this way and what changing them would cost.

**Check:** `python3 .claude/scripts/tickets/ticket_tree.py docs --ticket <ID>` prints nothing before the commit (the changes
table is up to date, no placeholder is left, every file and line is a link, and every link opens an existing file at a
line inside it); `ticket_tree.py finish` refuses to commit otherwise, and the workflow sends its problems back to the
explainer once. Both files have every section of their template, and `grep -n 'tkt-14' .claude/rules/tickets.md` finds the summary row
and the heading.

## <a id="tkt-15"></a>TKT-15: GitFlow on GitHub

**Rule:**

- The repository is the one of `.claude/harness.json` (`gpbcom/SimpleERP`) on GitHub. `master` holds the releases, `develop` the next one (the default
  branch). Work happens on GitFlow branches only: `feature/<name>` (the roadmap tickets share `feature/tickets`,
  TKT-16; harness work is `feature/harness-<name>`), `bugfix/<name>`, `release/<version>`, `hotfix/<name>`.
- `develop` and `master` change **only through pull requests**, merged with a merge commit (squash and rebase merges
  are turned off). The pull request of `feature/tickets` goes to `develop`: one commit and one `Closes #<issue>` per
  finished ticket, titled with the ticket's `TICKET.md` title when it holds one ticket
  (`T0.10: Observability base`), `Tickets T0.10, T0.12` when it holds several. A release goes `release/<version>` →
  `master`, tagged `v<version>`, then back to `develop` by its own pull request, all by itself (TKT-26); a hotfix the
  same way.
- `ticket_tree.py finish` labels the ticket's pull request `automerge`: the workflow `.github/workflows/automerge.yml`
  merges it once every check of CI and `gitflow` has passed on its head commit, each check judged by its latest run
  only (check runs by app and name, commit statuses by context, the highest id deciding), so a failure that a later
  run of the same check passed no longer holds the merge and a latest run still queued keeps it waiting. Then
  `.github/scripts/close_done.py` **closes the issues the pull request closes** (those GitHub links to it and those
  its body names, `Closes #<issue>`), then every epic and phase whose sub-issues are all closed, then every milestone
  left with no open issue: GitHub closes the issues a pull request names only when a person merges it, never when
  the workflow's `GITHUB_TOKEN` does, and never closes a parent issue or a milestone at all. The workflow then
  deletes the head branch unless it moved since (TKT-25). A failing check leaves it open for the person.
- `.github/workflows/gitflow.yml` checks every pull request: the branch is a GitFlow branch, it targets the right base,
  and a ticket's title starts with its ID.
- The git hooks of `.githooks/` (`python3 .claude/scripts/tickets/tickets.py setup`, once per clone) refuse a commit on
  `develop` or `master`, a commit by a worker, a branch outside GitFlow, a ticket commit without its ID, and a push to
  `develop` or `master`. `ERP_GITFLOW_BYPASS=1` is the person's own bypass, for one command typed in their terminal:
  the first push of `develop` and `master` to GitHub, or a release tag pushed by hand; an agent never sets it. The
  PreToolUse hook
  `.claude/hooks/guard_git.py` refuses `--no-verify` everywhere and asks before any push to `develop` or `master`.
- Commits carry the identity configured for this repository (`git config user.email`), never another one.

**Why:** pull requests give every merge its CI run, its review trail and its issue; GitFlow keeps releases apart from
the work in progress. A private repository of a free account has no branch protection, so the hooks and the
`automerge` and `gitflow` workflows hold the rules instead.

**Check:** the tests of `tests/harness/gitflow/`, `tests/ci/workflows/test_gitflow_workflows.py` and
`tests/ci/close_done/` (the issues, epics, phases and milestones a merge finished are closed) pass;
`git log --merges develop` shows a merge of a pull request per ticket.

## <a id="tkt-16"></a>TKT-16: Several tickets at once

**Rule:**

- Every running ticket lives in the **main checkout**, on the shared branch `feature/tickets` (TKT-5), with its
  documents in `docs/tickets/<ID>/`. `/ticket-plan` and `/ticket-run` of several tickets run at the same time; each
  touches only its own files, recorded in `.git/erp/<ID>/state.json`, and commits only those when it finishes. A
  ticket started before this rule keeps its own worktree on `feature/<ID>` until it is merged.
- **Start rule**, checked by `python3 .claude/scripts/tickets/tickets.py check --ticket <ID>` at the gate of `/ticket-run`:
  - every prerequisite of the ticket in `docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json` is **done**: merged on
    `origin/develop` (its `EXPLAIN.md` is there), or committed on `feature/tickets` (finished, its pull request open),
    since the shared branch already holds its code;
  - no open ticket changes one of the same areas: **area lock**, which keeps two tickets of the same checkout from
    changing the same files. An area is a folder of the layout (`backend/services/<service>`, `backend/shared/<lib>`,
    `backend/models`, `frontend/<app>`, `frontend/portals/<portal>`, `frontend/packages/<pkg>`, `plugins/<plugin>`,
    `sdk`, `infra/<x>`, `packs/<x>`, `tests/<x>`, `.claude`, `.github`, `docs`), or the bare name of a service or front
    end the graph names (`customers` for `backend/services/customers`); an area the layout does not know locks
    everything (`*`);
  - no open ticket, nor a ticket committed on `feature/tickets` and not merged yet, changes a file of this ticket's
    plan (the `files` of the tasks in the json block of `PLAN.md`, or a file under a folder listed there), such as
    `uv.lock`, `pnpm-lock.yaml` or a page of `docs/technical/` that no area covers: **file lock**, named with each
    shared file and the other ticket. `tickets.py next` never returns a ticket held by a file lock, nor two tickets
    whose plans share a file. **A manifest holds its lock file**, named in the plan or not: a `pyproject.toml` (or a
    Python package folder of the layout) holds `uv.lock`, a `package.json` (or a front-end folder) `pnpm-lock.yaml`,
    so that a lock file has one owner and the shared checkout's lock never holds two tickets' packages;
  - a ticket whose acceptance needs an external item (a partner, a real company, a certification), and whose work
    only exists once that item has happened (its `field` entry in the graph), waits for it.

  - a ticket whose `ticket-run` workflow is live (read from the workflows' journals under `CLAUDE_CONFIG_DIR`)
    counts as running even before its `prepare` records it: `next` and `watch` never offer it again, and an approved
    ticket that shares one of its areas or plan files waits for it, as for an open ticket.

  `/ticket-run <ID> --force` starts anyway, on the person's decision, and logs the problems in `PROGRESS.md`. The verdict is the
  exit code of `tickets.py check`, reported unchanged by the `runner` agent: no agent judges the start rule.
- The checks of each ticket also count, in `structure with open tickets`, the Python files of every source and test
  folder on `HEAD` plus every open ticket's recorded files, and fail, on this ticket's files, when a folder it shares
  with another open ticket goes over the folder limit of `AGENT.md`: each ticket's clean tree holds only its own files,
  so two tickets that each stay within the limit would otherwise break it together, unseen until CI. The worker's stop
  hook runs the same count, and sends back a task that changes a file another open ticket owns, before `integrate`
  refuses it (TKT-13).
- `finish` commits the lock files rebuilt from the ticket's own files, never the shared checkout's (TKT-5).
- **The shared branch follows `develop` while tickets run.** When `develop` already holds every commit of
  `feature/tickets` (the tickets committed on it are merged), `python3 .claude/scripts/tickets/ticket_tree.py
  follow-develop --ticket <ID>` moves the branch to `origin/develop`, so a harness fix merged on `develop` reaches the
  running tickets. Their uncommitted work stays: a file only `develop` changed is updated, a file both changed gets a
  three-way merge, and nothing changes at all when one of them conflicts.
- `python3 .claude/scripts/tickets/tickets.py list` shows the open tickets and the files each owns; `prune` removes the
  worktrees of tickets started before this rule once they are merged, and puts the main checkout back on `develop`
  once no ticket is open and `feature/tickets` is merged. VS Code's Source Control shows the uncommitted work of every
  running ticket at once, in the one checkout.
- At most 8 agents run per ticket (TKT-4); the person keeps the number of tickets open to what they can review
  ([⛓️ Parallel plan](../../docs/specs/00-vision/roadmap/phases/parallel-plan.md)).

**Why:** most tickets do not need each other ([⛓️ Parallel plan](../../docs/specs/00-vision/roadmap/phases/parallel-plan.md)):
running them one at a time leaves the agents idle while the person reviews. Area locks keep two tickets from changing
the same code, so their pull requests merge without conflicts. In P0, T0.09, T0.10 and T0.12 each added a library at
once: the shared `uv.lock` held all three, which none could commit, and T0.03, T0.05, T0.09, T0.10 and T0.12 stopped
on review findings about it (LV-P0-02 of [the P0 report](../../docs/tickets/HARNESS-EFFICIENCY-P0.md)).

**Check:** the tests of `tests/harness/tickets/` and `tests/harness/ticket_tree/` pass, among them
`tests/harness/tickets/file_lock/test_tickets_file_lock_lock_files.py` (a manifest holds its lock file),
`tests/harness/checks/gaps/test_checks_structure_across_tickets.py` and
`tests/harness/check_touched/runs/test_check_touched_open_tickets.py` (the folder limit across tickets, in the verifier
and in the worker).

## <a id="tkt-17"></a>TKT-17: The board

**Rule:**

- The GitHub project **SimpleERP roadmap** (`.claude/harness.json`) mirrors the roadmap: one issue per phase (P0 to
  P11), epic and ticket, the tickets as
  sub-issues of their epic and the epics of their phase, one milestone per phase, a **Blocked by** link per
  prerequisite of the ticket graph, the labels `phase:P0` to `phase:P11`. `python3 .claude/scripts/github/board.py
  bootstrap` creates them once (resumable) and records them in `.claude/github.json`; it finds the phases from the
  phase pages, however many there are, and stops with a clear message while the roadmap has none.
- Every ticket sits in one column: 📥 Backlog (a prerequisite is open), ✅ Ready, 📝 Planned (`/ticket-plan`),
  🔄 Running (`/ticket-run`), 👀 In review (pull request open), 🏁 Done (merged). The workflows move the card;
  `board.py sync` recomputes every column from the repository. An epic or a phase takes its column from its
  children: 🏁 Done when all are, 🔄 Running while one is planned, running or in review or once some are done, ✅ Ready
  when one can start, 📥 Backlog otherwise; a parent whose children only wait never shows as Running.
- **What is done is closed on GitHub**, so that a phase never looks open once its work is merged: a merged ticket's
  issue, an epic whose tickets are all done, a phase whose epics are all done, and the milestone of a done phase.
  `automerge.yml` closes them at the merge (TKT-15); `board.py sync` closes whatever is still open, the milestones
  included, and closes each once.
- **Moving a card never changes a tracked file.** `.claude/github.json` records only what exists on GitHub (the
  project, the issues, the links, the milestones, the cards' ids); each card's column and the closed issues change at
  every run, so they live in the local cache `.git/erp/board-items.json`. Otherwise every run would leave the tracked
  state changed, and `ticket_tree.py prepare` would refuse to start the next ticket.
- **The board follows the specifications.** Whenever the roadmap pages, the ticket graph or the specifications they
  cite change on `develop`, `python3 .claude/scripts/github/board.py refresh` is run (`--dry-run` first): it creates
  the new issues and links, and updates every issue whose title, body or roadmap labels differ from the pages, and
  every milestone's dates, keeping the labels a person added.
- The board shows in three places: the project's board view on GitHub, `python3 .claude/scripts/github/board.py show` (and
  `/board`) in a terminal, and the Claude Code status line (`.claude/scripts/reports/statusline.py`), which reads the local
  cache `.git/erp/board.json` and never waits for GitHub.

**Why:** with several tickets running, the person needs one place that says what runs, what waits for review and what
can start next, from GitHub, from VS Code and from the terminal alike.

**Check:** the tests of `tests/harness/statusline/` and `tests/harness/board/test_board_sync.py` (the milestone of a
done phase is closed, once) pass; `board.py bootstrap --dry-run` counts every phase, epic and ticket of the roadmap,
on a fixture roadmap of eleven phases.

## <a id="tkt-18"></a>TKT-18: The person reviews the code before the push

**Rule:**

- The run that completes a ticket (checks passing, review approved, `EXPLAIN.md` and `IMPLEMENTATION.md` written)
  **commits nothing and pushes nothing**. It stops and writes, on its own line under the plan's status line of
  `PLAN.md`:

  ```markdown
  **Push:** 🟡 Awaiting code review
  ```

- The person reviews the code where it lies, uncommitted in the main checkout (`python3 .claude/scripts/tickets/ticket_tree.py
  diff --ticket <ID>` shows only this ticket's files; VS Code's Source Control shows every running ticket), with
  `EXPLAIN.md` as the guide. They may change it.
- The person's review is timed: `python3 .claude/scripts/reports/progress.py review --ticket <ID> --start` when they
  start reading, `--end` when they are done, run by the person or by the coordinator on their word (TKT-10). The
  harness-efficiency report reads the time it took (TKT-30).
- **The person approves by changing the line to `**Push:** 🟢 Approved`**, then runs `/ticket-run <ID>` again. That run
  skips the waves and the review already done, runs the checks again (the person may have changed the code), checks
  the documents, then commits and pushes with the pull request (TKT-5, TKT-15). **When the code is unchanged since the
  last verify that passed, the checks reuse that verdict** instead of running again (`checks.py`, TKT-6, LV-P0-13):
  only the ticket's documents are checked again; a change of one byte, even the person's, runs every check.
- An approval written before every task is integrated does not count: the run does the work and stops for review
  again.

**Why:** the person answers for what reaches `develop`. Seeing the code before it leaves the machine costs one look at
a diff, and a pushed pull request is merged by GitHub as soon as CI passes (TKT-15), with no other chance to stop it.

**Check:** the workflow returns `awaitingReview` and makes no commit while `PLAN.md` does not say `**Push:** 🟢
Approved`; the tests of `tests/harness/checks/pre_push/test_checks_reuse.py` (an unchanged tree reuses the verdict,
one byte changed runs every check) and `tests/harness/progress/records/test_progress_review.py` pass; `grep -n
'tkt-18' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-19"></a>TKT-19: Blocking files go back to their owner

**Rule:**

- A worker never changes a file outside its task, and never works around a wrong one (no shim, no skipped test). When
  a file of another task stops it (most often a test of wave 1 with a wrong import, a wrong helper or a wrong call),
  it hands off what it did, reports `blocked`, and lists each such file in `blocked_by` with exactly what to change.
- Before retrying the blocked task, the workflow sends each of those files to the task that owns it, as in a fix round
  (the test-writer for a test), integrates the fix, and only then retries the blocked task, which starts from the
  corrected file.
- Only files of tasks of earlier waves are sent: a file a later wave writes is missing, not wrong. The others are
  logged and left to the retry.
- **A test that does not load is caught before it blocks anyone.** The test-writer proves its tests load before its
  hand-off, and the stop hook checks it (TKT-4, TKT-13): a collection error is the test-writer's own failure, fixed in
  its own task, and only an import of code not written yet, named by the brief's pinned interface, is expected. What
  is left for `blocked_by` is a test that loads but calls the implementation differently than the brief pins.
- A worker acts on its brief alone. The workflow may relay to it, as "the user request", the person's latest message
  to the main session: that message is the coordinator's, and a worker changes no file for it, however it is
  worded. It names such a message in its result instead. Every agent definition says so.

**Why:** tests come first (TKT-4), so a wrong test only shows when an implementer runs it. Retrying the implementer
alone fails the same way, run after run, until the person fixes the tests by hand. On 2026-11-28 a worker of T0.11,
whose task was a package, read the person's message to the main session as its own request and wrote a rule of its
own into the main checkout's `.claude/rules/`, outside its files and its worktree.

**Check:** `grep -n 'tkt-19' .claude/rules/tickets.md` finds the summary row and the heading; the wave of the workflow
logs the blockers it sends before its retry; `tests/harness/wiring/test_agent_definitions.py` fails on an agent
definition that does not say a relayed user request is not its task, or on a test-writer that does not prove its tests
load; `tests/harness/check_touched/runs/test_check_touched_tests_first.py` fails when a test of its own fault passes
the stop hook.

## <a id="tkt-20"></a>TKT-20: An issue with its child issues, or a group of issues

**Rule:**

- A group of tickets is named by **references**: an issue number (`#12`: a ticket issue, or an epic or a phase issue
  with every ticket under it, through the sub-issues recorded in `.claude/github.json`), a ticket ID (`T0.10`), an epic
  ID (`E0.4`) or a phase ID (`P1`), several separated by spaces. `python3 .claude/scripts/tickets/tickets.py resolve <refs>`
  lists the tickets, every prerequisite before the tickets that need it, each with its state. **Done sub-issues are
  left out**: merged on `develop` (their `EXPLAIN.md` is there) or closed on GitHub. Running `/issue-plan` or
  `/issue-run` again on the same references never plans or starts them twice; `tickets.py next` never returns a
  ticket that is running, in review or done.
- **`/issue-plan <refs>`** plans every ticket of the group that has no `PLAN.md` yet, all at once (one `ticket-plan`
  workflow each), then stops. While the plans are written, `tickets.py watch <refs>` shows each ticket whose
  `ticket-plan` workflow still runs as 🛠️ plan being written, read from the workflows' journals under
  `CLAUDE_CONFIG_DIR` (TKT-24), and keeps reporting every 2 minutes (TKT-9) until no plan is being written; a run
  whose agents have all returned, or whose files have not changed for 20 minutes, no longer counts.
- **One approval for the group:** the person reads the plans, then runs `python3 .claude/scripts/tickets/tickets.py approve
  <refs>`, which approves every plan of the group that awaits approval and passes `check_plan.py`, records it in each
  `PROGRESS.md` and moves the cards. The PreToolUse hook asks the person before Claude runs it: the approval stays
  theirs (TKT-3).
- **A new phase is rehearsed with its pilots first** (LV-P0-10: the harness changed twelve times while P0 ran, most
  of them for the first ticket of a kind, and #878 held T0.03 and T0.05). `python3
  .claude/scripts/reports/roadmap_gantt.py pilots --phase P<n>` lists, from the ticket graph, one pilot per kind of
  new area of the phase (an area no earlier phase names: a new service image, a front end, Compose, Helm, Terraform,
  the harness...): the ticket of that kind with the fewest prerequisites of the phase before it. `/issue-run` starts
  only those pilots, fixes each harness gap they meet the harness way (TKT-22), and starts the rest of the phase once
  `pilots` prints `no pilot left` (each kind has a merged ticket); the person may skip it.
- **`/issue-run <refs>`** starts, at once, every approved ticket of the group that the start rule allows
  (`tickets.py next`), with no fixed number of lanes; it follows the group with `tickets.py watch <refs>` (a report
  every 2 minutes, TKT-9) and starts each ticket as soon as its `▶️ CAN START` line appears, until the group is merged.
  A ticket that stops is reported and the others go on; each still stops for the person's code review (TKT-18).

**Why:** an epic or a phase is the unit the person thinks in; planning and approving it in one go, and letting the
start rule pace the runs, keeps the agents busy while the person reviews ([⛓️ Parallel
plan](../../docs/specs/00-vision/roadmap/phases/parallel-plan.md)).

**Check:** the tests of `tests/harness/tickets/test_groups.py` pass, among them the watch that keeps going while the
plans of the group are written, and those of `tests/harness/roadmap_gantt/test_roadmap_gantt_pilots.py` (one pilot per
kind of new area, none once a ticket of that kind is merged); `grep -n 'tkt-20' .claude/rules/tickets.md` finds the
summary row and the heading.

## <a id="tkt-21"></a>TKT-21: Front-end tickets list their screens and test them with Playwright

**Rule:**

- A ticket that changes a front end (its area in `docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json`, or its
  Where, names `frontend/`) lists under **Screens touched** of `TICKET.md` every screen it builds, as links to the
  screen pages `docs/specs/02-functional/fNN-<slug>/screens/<flow>/s-fNN-MM-<slug>.md`, the link text showing the
  screen's ID (`S-F6-01`). When it really builds none, it says why, on its own line: `- ➖ No screen: <why>`.
- Every screen already has its HTML mock-ups, one per state, in `docs/specs/04-ux/mockups/src/fNN-<slug>/states/`:
  they are the picture the front end builds. Nothing is captured, and no mock-up is deleted.
- Its plan holds a **Playwright test task** (agent `test-writer`) that tests those screens in `frontend/<app>/e2e/`,
  in the first wave like every test task (TKT-4), and the front-end tasks depend on it. The tests run against the
  real images started by `compose.e2e.yaml` (`AGENT.md`).
- The reviewer checks that the list is complete, that each screen matches the states of its screen page and mock-ups,
  and that the Playwright tests cover them; a weak `➖ No screen` reason is a blocking finding.

**Why:** a screen described only in the specification drifts from the app as soon as the code changes. Naming the
screens in the ticket that builds them, and testing them in the browser against the real images, keeps the
specification and the product the same as the tickets merge, not in a catch-up at the end of the phase.

**Check:** `check_ticket.py` refuses a front-end ticket that lists no screen and gives no reason, or a screen link that
does not resolve; `check_plan.py` refuses its plan without a Playwright test task for those screens; the tests of
`tests/harness/check_ticket/test_check_ticket_front_end.py` and `tests/harness/check_plan/test_check_plan_screens.py`
pass.

## <a id="tkt-22"></a>TKT-22: Every rule names what enforces it

**Rule:**

- Every rule of this file (TKT) has an entry in `.claude/rules/enforcement.json`: the tests, scripts, hooks,
  workflows, CI jobs and agents that enforce it, each with what it checks, and every file it names exists.
- At least one enforcer of each rule is not an agent's reading: a test, a script, a hook, a workflow or a CI job. A
  rule checked by reading only is a wish.
- An obligation a specification puts on the code is enforced where the code is built: in the ticket harness. The
  screens of a front-end ticket are checked by the ticket check, the plan check and the reviewer (TKT-21).
- A new rule, or a gap closed, adds its entry in the same change.
- **No check counts the rules by hand.** The rules are numbered TKT-1 to TKT-n without a gap or a repeat, each with its
  heading, and the tests read that from the file: a ticket that adds a rule (with the next free ID) changes no test.

**Why:** a rule without an enforcer is found missing only when it has already failed: a front-end ticket would merge
with its screens untested, and nobody would see it before the next phase.

**Check:** `tests/harness/wiring/test_enforcement.py` fails when a rule has no entry, an entry names a rule that does
not exist or a file that does not exist, a rule has only agents as enforcers, or the rules are not numbered TKT-1 to
TKT-n with their headings; it passes, unchanged, on a rules file with one more rule.

## <a id="tkt-23"></a>TKT-23: One definition of done, and commands that can run again

**Rule:**

- **Done is defined once**, by `done_tickets()` in `.claude/scripts/tickets/tickets.py`: a ticket merged on `origin/develop`
  (its `EXPLAIN.md` is there) or whose issue is closed on GitHub. A ticket **finished** has its commit on
  `feature/tickets`, its pull request open. Every script that needs it (`tickets.py`, `board.py`) uses that function.
- `/ticket-plan` (`tickets.py done`) and `/ticket-run` (`tickets.py check`) refuse a ticket done or finished, even with
  `--force`; `/issue-plan`, `/issue-run`, `tickets.py approve` and `tickets.py next` leave such tickets out.
- **Every harness command can run again on the same input** and does nothing twice: a resumed bootstrap counts what
  GitHub already holds as made, a re-run ticket continues where it stopped (TKT-11), a group skips what is done.
  Each such command has a test that runs it again, or on finished work.
- **`ticket_tree.py finish` picks up a push that failed.** It commits, then pushes: when the push fails, the commit
  stays on the shared branch and a second `finish` publishes it (push, pull request, card) instead of refusing with
  nothing to commit. A push refused once is tried again after `git fetch --prune`, so a remote branch that
  `automerge` deleted meanwhile is simply made again.

**Why:** on 2026-11-28 T1.06's push hit the moment `automerge` merged and deleted `feature/tickets`; the commit stayed
local, every `finish` after it refused, and the agents may not push by hand, so the ticket and the three tickets behind
its locks were stuck. Before that, groups knew only merged tickets, not closed ones; `approve` would have approved the plan of a finished
ticket; the bootstrap stopped on a link it had made just before a stop; and `/ticket-run` would have run a merged
ticket again. Each came from a command that assumed it ran once, on fresh input.

**Check:** the tests of `tests/harness/ticket_tree/test_ticket_tree.py` (`finish` run again after a failed push
publishes the commit it made, and still refuses once the ticket is published), the tests of
`tests/harness/tickets/test_groups.py` (done tickets never planned, approved or run again)
and of `tests/harness/board/test_board.py` (resume) pass; `grep -n 'done_tickets' .claude/scripts/github/board.py` finds the
board using it.

## <a id="tkt-24"></a>TKT-24: Harness scripts run anywhere

**Rule:** a harness script never needs, unless it is its purpose:

- a local `develop` branch (CI checks out a pull request alone): it finds `develop`, then `origin/develop`, then
  `HEAD` (`roadmap_gantt.develop_ref()`);
- the full history (CI's checkout is shallow): a date or a commit it cannot find falls back to `HEAD`;
- GitHub (CI has no login, a dry run touches nothing): reading GitHub is optional and a missing answer means "nothing
  known", never a stop;
- Claude Code's configuration folder at `~/.claude`: a script that reads the transcripts (`progress.py`) reads them
  under `CLAUDE_CONFIG_DIR` when it is set, as it is when the project runs on another Claude account, and under
  `~/.claude` only without it.

**Why:** a pull request can fail in CI again and again on these assumptions, which every local run meets. When the
project runs on its own Claude account (`CLAUDE_CONFIG_DIR`), the progress reports and the timings would read the
other account's folder and find no run.

**Check:** the tests of `tests/harness/board/test_board.py` (a dry run with a `gh` that always fails, `develop_ref`
without `develop`) and of `tests/harness/progress/test_progress.py` (the transcripts of `CLAUDE_CONFIG_DIR`) pass, and CI
runs every harness test in its own shallow checkout.

## <a id="tkt-25"></a>TKT-25: A branch lives as long as its work

**Rule:**

- Every branch, local and on GitHub, has one verdict against `origin/develop`, printed by `python3
  .claude/scripts/tickets/tickets.py branches`:

  | Verdict | Means | What happens |
  | --- | --- | --- |
  | 🔒 protected | `develop`, `master` | Never rebased, reset, force-pushed or deleted. `master` moves only through a release or a hotfix pull request (TKT-15) |
  | 🔄 open | The branch checked out in the main checkout, an open ticket's branch, `feature/tickets` and the workers' `worktree-*` branches while a ticket is open | Left alone |
  | 🧹 merged | An ancestor of `develop` | Deleted |
  | 🧹 integrated | Every change already in `develop` under other commits (`git cherry`), as after a history rewrite | Deleted |
  | 🧹 superseded | A worker's or a ticket's branch whose own commits all belong to done tickets (TKT-23): attempts `develop` replaced; a leftover `<repo>-tickets/<ID>` folder of a done ticket | Deleted, **never rebased** |
  | 🌱 live | Commits of its own | **The only branches rebased onto `develop`** |

- **"Rebase the branches" means the 🌱 live ones.** A 🧹 branch is never rebased: its rebase would bring back code
  that `develop` replaced, or replay commits already there.
- `tickets.py prune` deletes every 🧹 branch, locally and on GitHub, with its worktree, once the tickets are merged.
  **Nothing is deleted without a backup:** it first writes one bundle in `.git/erp/backups/` holding every branch it
  deletes and, under `refs/erp-backup/`, the uncommitted work of every worktree and folder it removes. It prints the
  command that restores them. `prune --dry-run` says what it would delete and changes nothing.
  The backup reads each worktree with the Git LFS filter off: it keeps the pointers a worker holds, and never runs
  `git-lfs` on every file of the checkout, which made the prune of P0's 60 workers outlast its timeout.
- A worker's worktree and branch never outlive the ticket: `ticket_tree.py integrate` removes them once integrated,
  and `prune` removes what a stopped run left.

**Why:** after a few weeks of parallel tickets, a repository holds many local branches, merged branches on GitHub and
worker worktrees, most of them with no work of their own. Worker branches hold first attempts that later fix rounds
replaced, and worktrees hold uncommitted copies: rebasing them puts old code back on top of `develop`, and deleting
them by hand loses it with no way back. `master`, far behind, would be rewritten outside GitFlow.

**Check:** the tests of `tests/harness/tickets/test_branches.py` (verdicts, backup before deletion, dry run, workers
kept while a ticket is open, GitHub branches, leftover folders) and of `tests/harness/gitflow/test_gitflow.py` (the
PreToolUse hook `.claude/hooks/guard_git.py` refuses a rebase, a reset or a forced push of `develop` or `master`; the
pre-push hook refuses deleting them) pass; `grep -n 'tkt-25' .claude/rules/tickets.md` finds the summary row and the
heading.

## <a id="tkt-26"></a>TKT-26: A release reaches master by itself

**Rule:**

- A release is started on `develop`, by the person, with `/release` or `gh workflow run release.yml --ref develop [-f
  version=x.y.z]` (the next minor version after the last `v*` tag by default, `0.1.0` first). Nobody commits by hand
  after that, and nobody merges by hand.
- `.github/workflows/release.yml` runs **every suite of CI** on that commit, with every service, package and front end
  selected. Only when all of them pass does it write, with `.github/scripts/release_notes.py`, on `release/<version>`:

  | File | Holds |
  | --- | --- |
  | `CHANGELOG.md` | A new section on top: one line per commit of each pull request merged since the last release, grouped by kind (tickets, harness, specifications, CI/CD and fixes, other) |
  | `docs/releases/v<version>/RELEASE_NOTES.md` | The tickets delivered with the features, use cases and business rules they deliver (`F6`, `UC-F6-01`, `BR-F6-01`), the test summary, the changes by kind |
  | `docs/releases/v<version>/TEST_REPORT.md` | One row per test suite (passed, failed, skipped, time) and the verdict |
  | `docs/releases/v<version>/tests/` | The raw reports: the JUnit XML of pytest and the reports of Vitest and Playwright |

  then opens the pull request to `master`, labelled `automerge`. **No release reaches `master` without its test
  reports:** `release_notes.py write` refuses to write anything when CI left no report.
- Every CI run keeps its test reports as `test-report-*` artifacts, failed runs included.
- `.github/workflows/automerge.yml` merges the release into `master` once every check passed (merge commit), tags
  `v<version>`, publishes the GitHub release with the release notes, and opens the way back to `develop`, which it
  merges the same way, then deletes `release/<version>` (TKT-25). GitHub deletes the release branch itself when a
  person's token merges it into `master`; `automerge.yml` then recreates it at the released commit for the way back.
  Only `release/` and `hotfix/` go to `master`.
- The secret `RELEASE_TOKEN` (a token of the repository with contents, pull requests and workflows in write) does what
  `GITHUB_TOKEN` may not: its pull requests start CI, and its merge into `master` may carry `.github/workflows/`.
  Without it, the release stops at once and says so.
- Starting a release is the person's decision: the PreToolUse hook asks before Claude runs it.

**Why:** when a release needs a person to branch, write the notes, merge into `master`, tag and merge back by hand,
`master` stays far behind `develop`. A release by hand is late, and its
notes and test reports are whatever someone remembers to write.

**Check:** the tests of `tests/ci/release/` (the release workflow, the reports of every suite, and `automerge.yml` run
under bash with a stand-in `gh`: the merge into `master`, the tag, the way back, the token) and of
`tests/ci/release_notes/` (version, changelog, release notes, test report, no release without reports) pass;
`grep -n 'tkt-26' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-27"></a>TKT-27: The harness cleans up after itself

**Rule:**

- Every temporary file, folder and worktree that a harness command or an agent makes is removed by the same run when
  it ends, whether it passes, fails or stops. Nothing is left for the person to clean.
- A run can be killed before its cleanup (a command timeout). What it leaves is removed by the next run of the same
  command, before that run makes its own: `checks.py` names each clean tree after its process
  (`erp-checks-<pid>-…`), removes every tree whose process is gone (or, named before this rule, untouched for an
  hour), and prunes git's list of worktrees. A tree still in use by a running process is kept.
- A clean tree that cannot be made or filled leaves no folder and no worktree behind.
- Test reports written at the repository root (`reports/`, pytest's `--junitxml`) are ignored by git (`/reports/`,
  anchored so that `.claude/scripts/reports/` stays tracked), so that no run's leftovers can be committed.
- The clean trees, pytest's temporary files beside them and the sweep of stale trees live on disk, in
  `<parent>/.<repository>-erp-checks/` beside the main checkout, never in `/tmp` (a memory file system with a quota for
  each user) and never under `.git`, where git would take a test's folders for part of the repository.
- Test tools keep their temporary files with the run that makes them: in a clean tree, pytest writes them beside the
  tree (`--basetemp`), and they are removed with it, never left in `/tmp/pytest-of-<user>`.
- An agent that makes a scratch worktree, branch or file for its own work removes it when that work is done; the
  workers' worktrees go with their integration (TKT-25).

**Why:** `/tmp` is a memory file system with a quota for each user. On 2026-11-28 the leftovers of the harness (the
clean tree of a killed check run, 929 MB, and pytest's old folders, 954 MB) filled it, and two tickets stopped on
checks that could not write their files.

**Check:** the tests of `tests/harness/checks/test_checks_cleanup.py` pass (a killed run's tree is removed, a running
one is kept, a tree that cannot be made leaves nothing, pytest's folder goes with the tree);
`grep -n 'tkt-27' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-28"></a>TKT-28: Always push with automerge

**Rule:**

- Once committed, every branch of the person's work is pushed and its pull request opened with the `automerge`
  label, without asking the person first: the tickets' `feature/tickets` by `ticket_tree.py finish` (TKT-5, after
  the code review of TKT-18), every other `feature/`, `bugfix/` and `hotfix/` branch (harness fixes, dependency
  fixes) by `python3 .claude/scripts/github/publish.py --title "<title>" --body-file <file>`, run from the branch's
  checkout. It opens the pull request to `develop` (`master` for a hotfix), or labels the open one.
- `automerge.yml` then merges it once every check has passed (TKT-15). Nobody merges by hand, except a pull request
  that changes `.github/workflows/`, which `automerge.yml` labels `needs-person`.
- `publish.py` refuses `develop`, `master`, `main`, `feature/tickets` and any branch outside GitFlow, before it pushes
  anything.
- Starting a release (TKT-26) and a push to `develop` or `master` still ask the person.

**Why:** the person asked on 2026-11-28: "Always push with auto merge." Asking before each push of a reviewed fix
held the tickets that waited for it (a dependency advisory held #888 and three tickets behind it).

**Check:** the tests of `tests/harness/publish/test_publish.py` pass (a branch is pushed and its pull request opened
with `automerge` to the right base, an open one is labelled, a protected, shared or non-GitFlow branch is refused
before any push); `grep -n 'tkt-28' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-29"></a>TKT-29: Every README explains its folder like the root one

**Rule:**

- Every `README.md` of a folder (a service, a shared library, a front end, a package, an infra module, a pack,
  `plugins/`, `sdk/`, and every folder above them) is as professional as the root `README.md`: its header, its status
  callout, its table of contents, and the sections 🔭 Overview, 💼 Business logic, ⚙️ How it works, 🕸️ Code graph and
  📁 Structure, in this order, from the template of the `readme` skill (`.claude/skills/readme/`). The root README and
  those of `docs/`, `.claude/` and `.github/` are left out.
- Its prose explains how the folder works: the **technical** mechanism step by step, each step linked to its file; the
  **business logic**, the rules it enforces and why a company needs them, with the specification IDs; the
  **tree** of the folder. How it works holds at least one **Mermaid** diagram.
- Code graph shows the folder's **graphify** graph, `.graphify/graph.svg`, drawn from its code without its tests by
  `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` with a pinned graphify, and stamped with the digest
  of its sources and its node count. When the graph is empty (no code yet, or only Terraform), the line
  `> No code graph: <why>` replaces the image.
- A ticket that adds a package writes its README; a ticket that changes a folder's code updates its README and
  redraws its graph and the graphs of the folders above it. The planner gives that work to a `doc-writer` task, the
  reviewer reads the READMEs against the code, and the verifier's `checks.py` checks every README above a changed
  file (`readmes`).
- Nothing is invented (TKT-8): what the code does not do yet is said to come, with the phase or the ticket that brings
  it.

**Why:** the person asked on 2026-11-28 that every README added be as professional as the root one, with a graphify
graph, a Mermaid graph and prose explaining how it works, technical and business logic and tree. The READMEs of P0 were
from 7 to 126 lines, some a single sentence: a new developer, an operator or a reviewer opening a folder on GitHub
could not tell what it did, nor why. A graph drawn by hand goes stale; one stamped with the digest of its sources tells
when it has.

**Check:** `python3 .claude/scripts/docs/readmes.py check` prints nothing; the tests of
`tests/harness/docs/test_readmes.py` (the shape, the diagram, a missing, stale or empty graph, and every README of the
repository) and of `tests/harness/checks/gaps/test_checks_readmes.py` (the READMEs above a changed file are checked)
pass; `grep -n 'tkt-29' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-30"></a>TKT-30: A harness-efficiency report after each phase

**Rule:**

- A **phase** is a milestone of the board (`P0: Foundations`, `P1`...; the `milestones` of `.claude/github.json`). It is
  **done** when every ticket of the ticket graph in that phase is done (`done_tickets()`, TKT-23); its milestone then
  closes.
- As soon as a phase is done, the **harness-efficiency analysis** runs and writes
  `docs/tickets/HARNESS-EFFICIENCY-P<n>.md`, one file per phase, next to the tickets' folders:
  1. `python3 .claude/scripts/reports/efficiency.py collect --phase P<n>` gathers the facts deterministically, from
     the repository only: every ticket's `PROGRESS.md` (the timings of TKT-10: overall, agent and waiting time, runs,
     tokens by model, every phase and step; the events: plans, approvals, waves, blocked files, verify rounds and
     stops, review rounds and blocking findings, the person's decisions; the follow-ups), `REVIEW.md`, `PLAN.md`,
     `tests-evidences/`, the ticket graph (dependencies, size estimates) and the first-parent history of
     `origin/develop` (the merge of each ticket, and the harness, CI and fix merges during the phase and after it:
     the harness gaps it met). With `gh` logged in, it adds each pull request's open-to-merge time and the check runs
     of the tickets' pushed commits and whether a pull request was left to a person (`needs-person`, TKT-15);
     without it, those are "not known" (TKT-24). It also reads what `progress.py` records besides the timings (TKT-10):
     the person's code review time, the context of each step's first call, and the coordinator's work of
     `docs/tickets/HARNESS-WORK-P<n>.md`, which `progress.py coordinator --phase P<n> --write` writes first, on the
     machine that holds the transcripts.
  2. The `harness-efficiency` skill (`.claude/skills/harness-efficiency/`), run by the `efficiency-analyst` agent
     (TKT-7), writes the report from its template: header and status callout, 📑 Table of contents, 📊 Phase at a
     glance, ⏱️ Where the time went, 🪙 Where the tokens went, 🔁 Rework, 🧱 Harness gaps met during the phase, 👤 The
     person's load, 🎛️ Levers to improve the harness, 📎 Data sources, in this order, exhaustive and colourised with
     icons. **Every number comes from the collector's output**; what it cannot know is written as not known (TKT-8).
  3. The **🎛️ Levers** table ranks what would make the next phase cheaper or faster: one row per lever, with its ID
     (`LV-P<n>-01`...), its evidence (numbers and files), its expected gain (time, tokens, rework), its cost, the rule
     or file to change and its priority (🔴 before the next phase, 🟡 during it, 🟢 when convenient). The person
     turns the levers into harness changes; the next report measures them.
  4. `python3 .claude/scripts/reports/efficiency.py check --phase P<n>` prints nothing: every section in order, a
     status callout, every lever with an ID of its phase and a priority, no placeholder left.
- **The trigger:** `/issue-run` runs the analysis when the group it watches finishes a phase. **The gate:** the start
  rule (`tickets.py check`, TKT-16) refuses every ticket of a later phase while a done phase has no valid report,
  in the main checkout or committed on `origin/develop`, and names the command to run; `--force` starts it anyway, on
  the person's decision, and logs the problem. `efficiency.py check` with no phase also names the missing report of
  every done phase.
- The report is published like any harness change, on a `feature/harness-*` branch (TKT-28), with its
  `HARNESS-WORK-P<n>.md`. Once a phase is done, its measured agent time recalibrates the estimates of the next ones:
  `python3 .claude/scripts/reports/roadmap_gantt.py calibrate --from-phase P<n> --write` sets `hours.agent` of the
  ticket graph (the median of a size with at least three tickets, else its estimate times the phase's ratio of measured
  to estimated time) and records the calibration in `hours.calibration`; `roadmap_gantt.py build` then redraws the
  parallel plan (LV-P0-14).

**Why:** the person asked on 2026-11-28: "After each milestone is over create a detailed harness efficiency markdown
file, colourised, exhaustive, with icons [...] The idea is to have the list of levers to improve the harness." P0 ran
25 tickets in 115 workflow runs and about 846 million tokens, and the harness changed twelve times while it ran, and more
just after: without a measured account at the end of each phase, the next one repeats the same costs, and no change
to the harness can be shown to have paid off.

**Check:** `python3 .claude/scripts/reports/efficiency.py check` prints nothing; the tests of
`tests/harness/efficiency/` pass (the collector on fixture tickets, a report without its sections or with a
placeholder refused, a done phase without its report named, the start rule refusing a ticket of the next phase until
the report is valid in the checkout or on `develop`, `--force` passing, every report of the repository valid, and the
code review time, the first-call context, the coordinator's work and the pull requests left to a person read), those
of `tests/harness/progress/test_progress_coordinator.py` and `tests/harness/roadmap_gantt/test_roadmap_gantt_calibrate.py`
pass;
`grep -n 'tkt-30' .claude/rules/tickets.md` finds the summary row and the heading.

## <a id="tkt-31"></a>TKT-31: In the CI, each agent acts as its role

**Rule:**

- The six roles of D567 are the records of E-F25-20 in `.claude/roles.json`: Architect, Backend Engineer, Frontend
  Engineer, Test Engineer, Code Reviewer (read only) and Release Engineer. They map onto the agents of `.claude/agents/`:
  planner as Architect, implementer as Backend Engineer, frontend-implementer as Frontend Engineer, test-writer and
  verifier as Test Engineer, reviewer as Code Reviewer, integrator as Release Engineer. No second set of agents is made,
  and `.claude/roles.json` changes only through a reviewed change.
- The CI mode is `.claude/ci/settings.json`. The workflow of the CI passes it with `--settings`, with
  `ERP_HARNESS_MODE=ci` and the job's `ERP_AGENT_ROLE`.
- Its PreToolUse hook `.claude/hooks/guard_role.py` refuses, for every role, a merge, `gh pr ready`, a move of a card,
  the removal of `needs-maintainer-approval` and a deployment (BR-F25-05). It also refuses a tool outside the role's
  record, a write for a role that does not write, and any Bash outside the Code Reviewer's read-only commands
  (E-F25-20). A call with no known role is refused.
- The local harness is unchanged: `ERP_HARNESS_MODE` and `ERP_AGENT_ROLE` are unset there, so the hooks of this file
  behave as before.

**Why:** the agents that run in the CI act on the repository without a person in the loop, so each one must hold only
the rights of its role, and no agent may merge or deploy (BR-F25-05, D435, the
[permissions page](../../docs/specs/02-functional/f25-devops-agents/permissions.md)). A role that is refused by the
hook stays refused even when a prompt asks for more.

**Check:** the tests of `tests/harness/roles/`, `tests/harness/guard_role/` and `tests/harness/ci_mode/` pass, and
`grep -n 'tkt-31' .claude/rules/tickets.md` finds the summary row and the heading.
