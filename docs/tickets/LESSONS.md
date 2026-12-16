# 🧠 Harness lessons

Every problem the ticket harness has caused or let through, while planning or running the tickets of the
roadmap. The rules are in [`.claude/rules/tickets.md`](../../.claude/rules/tickets.md); this page keeps what
happened, so that each problem is closed once and never met twice
([TKT-22](../../.claude/rules/tickets.md#tkt-22)).

## How this page works

- **`lessons.py` writes this page, and nothing else does**: `python3 .claude/scripts/reports/lessons.py add`
  records a lesson the day it is met, `update` changes it, and `check` (run by CI) refuses a page in another
  shape, or a lesson the harness cites that is not here.
- One lesson per problem, with an ID (`L-<nn>`) that never changes and is never reused. The lessons the
  harness cites from the project it was copied from keep the IDs they had there, so the IDs have gaps.
- Each lesson has the same parts: **Status**, **Seen**, **What happened**, **Cause**, **Fix**, then
  **Test** and **Rule** once it is fixed.
- A lesson is closed (🟢) only with the three things the harness asks of every gap: the fix, a test that
  fails without it, and the rule that lists that test among its enforcers in
  [`.claude/rules/enforcement.json`](../../.claude/rules/enforcement.json) (TKT-22).

| Status | Means |
| --- | --- |
| 🔴 Open | Not fixed. The next run can meet it again |
| 🟡 Worked around | Handled by hand or by a habit of the session, with no test or rule behind it |
| 🟢 Closed | Fixed, tested and ruled |
| ⚪ By design | Expected behaviour, recorded so nobody "fixes" it |

## <a id="summary"></a>📑 Summary

| ID | Date | Problem | Status |
| --- | --- | --- | --- |
| [L-22](#l-22) | 2026-11-20 | A ticket's checks fail on the half-built work of the other tickets in the shared checkout | 🟢 Closed |
| [L-28](#l-28) | 2026-11-20 | A wrong import of the project's own code was taken for a missing tool, so no fixer was sent | 🟢 Closed |
| [L-30](#l-30) | 2026-11-20 | `gh pr edit` fails on the deprecated Projects (classic), so `finish` could not update the pull request | 🟢 Closed |
| [L-31](#l-31) | 2026-11-20 | The start rule is read by a model, which reported the ticket's test errors as a refusal | 🟢 Closed |
| [L-32](#l-32) | 2026-11-20 | A failing check was sent to the owner of the first file it was given, not of the file it failed on | 🟢 Closed |
| [L-34](#l-34) | 2026-11-23 | A fix round of one ticket changed another running ticket's files, and took them as its own | 🟢 Closed |
| [L-35](#l-35) | 2026-11-23 | The runner `cd`-ed into the JSON that `ticket_tree.py home` prints | 🟢 Closed |
| [L-36](#l-36) | 2026-11-23 | `finish` pushed the commit, then failed on `gh pr edit` and left the ticket open | 🟢 Closed |
| [L-37](#l-37) | 2026-11-23 | A task blocked only by files a later wave writes stopped the ticket | 🟢 Closed |
| [L-38](#l-38) | 2026-11-23 | Continuing a ticket hit the area lock of a ticket admitted with it | 🟢 Closed |
| [L-40](#l-40) | 2026-11-26 | The runner read a warning as a refusal: it guessed the exit code | 🟢 Closed |
| [L-41](#l-41) | 2026-11-26 | A review finding in the ticket's own TICKET.md went to code tasks, which could not change it | 🟢 Closed |
| [L-42](#l-42) | 2026-11-26 | Finishing one ticket made the next one's changes table stale, and its finish refused | 🟢 Closed |
| [L-43](#l-43) | 2026-11-26 | The ticket checks run pytest on one worker, CI on two: a test only CI refuses passed every check | 🟢 Closed |
| [L-44](#l-44) | 2026-11-29 | A task blocked by a file no task of the plan owns was retried unchanged, then the run stopped vaguely | 🟢 Closed |
| [L-45](#l-45) | 2026-12-01 | A convention test's offenders reached the fixers one file per verification round | 🟢 Closed |
| [L-46](#l-46) | 2026-11-28 | A worker acted on the user message relayed to every agent of its run | 🟢 Closed |
| [L-47](#l-47) | 2026-11-28 | The /tmp quota filled up and broke the ticket checks | 🟢 Closed |
| [L-48](#l-48) | 2026-11-28 | An agent told to remove its scratch files emptied the session's whole scratchpad | 🟡 Worked around |
| [L-49](#l-49) | 2026-11-29 | A specification merged to develop stayed invisible to the ticket tools on feature/tickets | 🟡 Worked around |
| [L-50](#l-50) | 2026-12-01 | An old Claude process kept driving the ticket runs after a VS Code reload | 🟡 Worked around |
| [L-51](#l-51) | 2026-12-02 | A named workflow ran the copy loaded at session start, not the merged one | 🟡 Worked around |
| [L-52](#l-52) | 2026-12-03 | The worker worktrees of the ticket workflows piled up while any ticket was open | 🟢 Closed |
| [L-53](#l-53) | 2026-12-03 | finish committed a rewritten executable file with mode 100644 | 🟢 Closed |
| [L-54](#l-54) | 2026-12-03 | A merge by automerge starts no CI on develop, so no Playwright or image publish follows it | 🔴 Open |
| [L-55](#l-55) | 2026-12-03 | A GitHub runner drew the backend graph otherwise than a laptop, so the graph check failed | 🟢 Closed |
| [L-56](#l-56) | 2026-12-03 | The harness cited lessons that no page of this repository held | 🟢 Closed |
| [L-57](#l-57) | 2026-12-03 | A ticket's finish drew graphs with an older drawer than develop's, so CI's full graph check failed | 🟡 Worked around |
| [L-58](#l-58) | 2026-12-03 | A redrawn code graph ran Playwright | 🟢 Closed |
| [L-59](#l-59) | 2026-12-03 | The stale-plan-path gate refused what a task creates under its glob | 🟢 Closed |
| [L-60](#l-60) | 2026-12-03 | Integrate refused what a task creates under its glob | 🟢 Closed |
| [L-61](#l-61) | 2026-12-04 | The workflow found no owner for a file under a task's glob | 🟢 Closed |
| [L-62](#l-62) | 2026-12-04 | A fixer that ran out of context failed the whole run and lost its work | 🟢 Closed |
| [L-63](#l-63) | 2026-12-04 | The session-start sync pruned the worktree of an unfinished task | 🟢 Closed |
| [L-64](#l-64) | 2026-12-04 | A blocker that named the check stopped the run for a plan change | 🟢 Closed |
| [L-65](#l-65) | 2026-12-04 | The report lost a live run after one agent failed | 🟢 Closed |
| [L-66](#l-66) | 2026-12-04 | A fixer blocked by its own file lost its work and its round | 🟢 Closed |
| [L-67](#l-67) | 2026-12-04 | A working agent's time stayed at one second | 🟢 Closed |
| [L-68](#l-68) | 2026-12-04 | The local image scan reused a cached OS package upgrade | 🟢 Closed |
| [L-69](#l-69) | 2026-12-04 | Fixers undid a merge the plan pins and deleted its tests | 🟢 Closed |
| [L-70](#l-70) | 2026-12-04 | A stopped ticket showed as running | 🟢 Closed |
| [L-71](#l-71) | 2026-12-04 | A fixer undid the plan's interface to pass a check no task owned | 🟢 Closed |
| [L-72](#l-72) | 2026-12-04 | A run stopped by hand showed live for 20 minutes | 🟢 Closed |
| [L-73](#l-73) | 2026-12-04 | A ticket between its commit and its pull request showed #null | 🟢 Closed |
| [L-74](#l-74) | 2026-12-04 | A plan started by its script path was taken for a ticket with no plan | 🟢 Closed |
| [L-75](#l-75) | 2026-12-08 | The planner ran out of turns before returning its graph | 🟢 Closed |
| [L-76](#l-76) | 2026-12-08 | The scribe cut the task graph it was asked to copy | 🟢 Closed |
| [L-77](#l-77) | 2026-12-08 | A runner step ran in the folder its session was left in | 🟢 Closed |
| [L-78](#l-78) | 2026-12-08 | finish promised a rebase on origin/develop that no code did | 🟢 Closed |
| [L-79](#l-79) | 2026-12-09 | approve skipped the changed plan of a stopped ticket | 🟢 Closed |
| [L-80](#l-80) | 2026-12-09 | an unfinished agent was said to be most often out of context, when its maxTurns limit ends it the same way | 🟢 Closed |
| [L-81](#l-81) | 2026-12-09 | an agent stopped at its maxTurns limit was reported as any agent that ended without its result, and no report counted turns | 🟢 Closed |
| [L-82](#l-82) | 2026-12-09 | no agent was told its turn limit, so none could hand off its work before it | 🟢 Closed |
| [L-83](#l-83) | 2026-12-09 | each role's effort level was carried over from the previous models, with no way to measure a change | 🟢 Closed |
| [L-84](#l-84) | 2026-12-09 | the CI agent routes set no effort level, and no run report said which one ran | 🟢 Closed |
| [L-85](#l-85) | 2026-12-09 | tickets.py approve printed nothing right after a plan was written | 🟢 Closed |
| [L-86](#l-86) | 2026-12-09 | a ticket planned again showed as approved, and the watch ended during its planning | 🟢 Closed |
| [L-87](#l-87) | 2026-12-10 | A service's image was never started outside its tests | 🟢 Closed |
| [L-88](#l-88) | 2026-12-10 | Tasks that block each other were retried until the run stopped | 🟢 Closed |
| [L-89](#l-89) | 2026-12-10 | A file at the repository root had no owner, and the run stopped for a plan change | 🟢 Closed |
| [L-90](#l-90) | 2026-12-10 | A fix of a task whose own work had not run marked it integrated, and its wave never ran | 🟢 Closed |
| [L-91](#l-91) | 2026-12-11 | A re-run of the failed image jobs left e2e without the images that had passed | 🟢 Closed |
| [L-92](#l-92) | 2026-12-11 | A blocker's brace path or missing path stopped a ticket run for a plan change | 🟢 Closed |
| [L-93](#l-93) | 2026-12-11 | The verifier routed 6 failures of a cut verdict, and checks.py kept 10 files per check | 🟢 Closed |
| [L-94](#l-94) | 2026-12-11 | A task whose brief changed after its integration was never run again | 🟢 Closed |
| [L-95](#l-95) | 2026-12-12 | A worker whose check hook still ran was reported stuck | 🟢 Closed |
| [L-96](#l-96) | 2026-12-12 | A ticket re-run while it awaited its code review was counted as waiting for the person | 🟢 Closed |
| [L-97](#l-97) | 2026-12-16 | An agent of 20 seconds was shown working for 82 hours | 🟢 Closed |
| [L-98](#l-98) | 2026-12-16 | A plan outline whose last line shared an item with its closing mark stopped a run | 🟢 Closed |
| [L-99](#l-99) | 2026-12-16 | Two tickets that share only a README or a manifest ran one after the other | 🟢 Closed |
| [L-100](#l-100) | 2026-12-16 | Tickets of one service waited for each other on its whole folder | 🟢 Closed |
| [L-101](#l-101) | 2026-12-16 | Pull requests ready at the same moment were left unmerged | 🟢 Closed |

## <a id="lessons"></a>📋 Lessons

### <a id="l-22"></a>L-22: A ticket's checks fail on the half-built work of the other tickets in the shared checkout

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: `/issue-run P0`, verification of T0.10 at 14:40, with T0.12,
  T0.13 and T0.14 running beside it.
- **What happened:** T0.10's 18 tasks were integrated, then its checks failed 7 times, and 5 fix rounds could not help.
  None of the failures was in T0.10's files: `services/simulator` (T0.13) and `services/fleet` (T0.12) held only their
  tests, written first, and no `pyproject.toml` yet. The uv workspace glob `services/*` then broke every `uv run`: ruff,
  ruff format, mypy and pytest; `pnpm -r` linted, type-checked and tested `packages/ts/ui`, whose tests (T0.14, wave 1)
  wait for code not written yet. The fixers were sent files of other tickets, rightly refused to touch them
  ([TKT-19](../../.claude/rules/tickets.md#tkt-19)), and the run stopped.
- **Cause:** every running ticket shares the main checkout ([TKT-16](../../.claude/rules/tickets.md#tkt-16)). The
  verifier's `checks.py` picks the checks from the ticket's own files, but the tools themselves (`uv`, `pnpm -r`) read
  the whole workspace, other tickets' uncommitted work included. Tests come first
  ([TKT-4](../../.claude/rules/tickets.md#tkt-4)), so another ticket is red by design for most of its run.
- **Fix:** [`checks.py`](../../.claude/scripts/tickets/checks.py) runs every check in a clean temporary worktree of the
  shared branch's commit, into which it copies only the ticket's own changes (and deletes the files the ticket deleted),
  then removes it; Cargo shares the main checkout's build folder. Run on T0.10's real work beside the three other
  tickets, the same 51 files passed all 15 checks that had failed 7 times in the shared checkout. The test
  `test_the_checks_run_on_a_clean_tree_of_the_ticket_s_own_work_only` of
  [`tests/harness/checks/test_checks.py`](../../tests/harness/checks/test_checks.py) fails without it.
- **Test:** `tests/harness/checks/test_checks.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6), [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-28"></a>L-28: A wrong import of the project's own code was taken for a missing tool, so no fixer was sent

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: `/issue-run P0`, checks of T0.12 at 15:23, once [L-22](#l-22)
  and [L-27](#l-27) were out of the way.
- **What happened:** pytest could not collect 7 test files: the `swarm-rest` tests import `tests.api.…`, which does not
  resolve from the repository root, and `tests/postgres/test_postgres_fixture.py` imports `POSTGRES_APP_ROLE` from a
  `conftest` that resolves to the one of `swarm-nats`. Those are mistakes in the ticket's code. The run stopped as an
  environment problem, which goes to no agent ([TKT-6](../../.claude/rules/tickets.md#tkt-6)), so nobody was asked to
  fix them, and every re-run would have stopped the same way.
- **Cause:** `checks.py` flagged any output holding `ModuleNotFoundError` or `No module named` as the environment's
  fault, whatever the module.
- **Fix:** [`checks.py`](../../.claude/scripts/tickets/checks.py) flags a missing module as the environment's only when
  it is not the project's own code (`tests`, `conftest`, a folder of the repository, a package of `services/*/src` or
  `packages/python/*/src`). The parametrised test
  `test_a_missing_module_of_the_project_is_the_code_s_fault_not_the_environment_s` of
  [`tests/harness/checks/test_checks.py`](../../tests/harness/checks/test_checks.py) fails without it.
- **Test:** `tests/harness/checks/test_checks.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-30"></a>L-30: `gh pr edit` fails on the deprecated Projects (classic), so `finish` could not update the pull request

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: `/issue-run P0`, the finish of T0.14 at 15:39, on pull request
  #388 that T0.10 had opened.
- **What happened:** the commit of T0.14 was made and pushed, but `ticket_tree.py finish` stopped: `gh pr edit` failed
  with the GraphQL error "Projects (classic) is being deprecated" on `repository.pullRequest.projectCards`. The pull
  request kept T0.10's title and had no `Closes` line for T0.14, so merging it would not have closed issue #89.
- **Cause:** the installed `gh` reads the classic project cards of a pull request before editing it, and GitHub now
  refuses that query. Creating a pull request does not hit it, so the first ticket of a branch passes and the second
  fails.
- **Fix:** worked around by hand: the title and body were written with `gh api -X PATCH repos/gpbcom/swarm/pulls/388 -f
  title=... -f body=...`, exactly as `finish` builds them. To do: `pull_request()` in
  [`ticket_tree.py`](../../.claude/scripts/tickets/ticket_tree.py) updates the pull request with the REST API and adds
  the label with `gh api .../issues/<n>/labels`, with a test using a stand-in `gh`. Closed: 2026-11-26, refactor phase
  1. Enforced by [`test_ticket_tree.py`](../../tests/harness/ticket_tree/test_ticket_tree.py): `finish` updates an open
  pull request through the REST API.
- **Test:** `tests/harness/ticket_tree/test_ticket_tree.py`
- **Rule:** [TKT-15](../../.claude/rules/tickets.md#tkt-15), [TKT-24](../../.claude/rules/tickets.md#tkt-24)

### <a id="l-31"></a>L-31: The start rule is read by a model, which reported the ticket's test errors as a refusal

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: `/issue-run P0`, relaunch of T0.13 at 15:41.
- **What happened:** the run stopped at its gate with "The start rule refuses this ticket for now (TKT-16)". The problem
  it listed was a pytest collection error of T0.13's own tests, which the start rule never looks at. `python3
  .claude/scripts/tickets/tickets.py check --ticket T0.13` printed nothing and exited 0: the rule passed. The run was
  launched again at once. Seen again: relaunch of T0.13 at 17:20, after `develop` was merged into `feature/tickets`. The
  agent even wrote that `tickets.py check` exited 0 and printed nothing, and still returned the ticket's own pytest
  failures as a refusal. T0.13 was started with `--force`, on the person's decision.
- **Cause:** the gate of [`ticket-run.js`](../../.claude/workflows/ticket-run.js) asks an agent of type `verifier` to
  "run exactly" `tickets.py check`. The verifier's own instructions are to run `checks.py`: it ran the ticket's checks
  and returned their failures in the start rule's schema. A deterministic decision went through a model, and through an
  agent made for another job.
- **Fix:** every step of [`ticket-run.js`](../../.claude/workflows/ticket-run.js) and
  [`ticket-plan.js`](../../.claude/workflows/ticket-plan.js) that runs one deterministic command (the plan check, the
  start rule, the done check, the `TICKET.md` and `PLAN.md` checks, the documents check) goes to a new `runner` agent
  ([`runner.md`](../../.claude/agents/runner.md), haiku, Bash only), which runs exactly that command and reports its
  exit code and output. The workflow's `runExactly` decides from the exit code; the `verifier` only runs `checks.py`.
  The tests `test_a_command_run_exactly_goes_to_the_runner_and_the_exit_code_decides` and
  `test_the_start_rule_is_run_by_the_runner_never_the_verifier` of
  [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py) fail without it.
- **Test:** `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16), [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-32"></a>L-32: A failing check was sent to the owner of the first file it was given, not of the file it failed on

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: `/issue-run P0`, the last check rounds of T0.12, at 15:37.
- **What happened:** ruff found three `PLW1510` errors (`subprocess.run` without `check=`), in
  `services/missions/tests/api/cli/test_missions_console_scripts.py`, its migrate-command test and
  `packages/python/swarm-storage/tests/storage/postgres/migrations/test_alembic_migrator.py`. The failure named
  `packages/python/swarm-rest/src/swarm_rest/__init__.py`, the first file ruff was given, so it went to K18, which owns
  it, found nothing wrong there and changed nothing. The rounds ran out and the run stopped.
- **Cause:** `Checks.check` in [`checks.py`](../../.claude/scripts/tickets/checks.py) recorded the `file` it was called
  with (`files[0]`), whatever the tool's output said.
- **Fix:** `failing_files()` reads the ticket's files the output names (ignoring lines that list many of them, such as
  an echoed command), and the check records one failure per file named, each with its lines, so each goes to its owner.
  The test `test_a_failure_goes_to_the_file_the_tool_names_not_to_the_first_file_it_was_given` of
  [`tests/harness/checks/test_checks.py`](../../tests/harness/checks/test_checks.py) fails without it. Run on T0.12's
  real ruff output, it names the three files.
- **Test:** `tests/harness/checks/test_checks.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-34"></a>L-34: A fix round of one ticket changed another running ticket's files, and took them as its own

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.12, run `wf_86814e91-ecb`, 2026-11-23 at 13:23, with T0.13
  running beside it.
- **What happened:** the import-groups rule (#395) failed T0.12's checks on the root `tests/` folder. The fix brief said
  "Files you may change: tests", so the fix agent also regrouped the imports of five test files of T0.13
  (`tests/simulator/test_command_isolation.py`, `tests/deploy/images/test_simulator_image.py`, ...). The integrator
  added them to T0.12's own files. T0.12's clean check tree then held a simulator test without the simulator service or
  its helpers: pytest could not collect it, the failure was flagged `environment`, and the run stopped. Seen again: the
  same day, T0.13's failures (import groups in `services/simulator`) were reported against the folder `tests` pytest was
  given, so the fix went to a task allowed to change `tests/` only: it reported `blocked` twice and the run stopped.
  T0.12's review fixes were blocked three rounds running because the tests the reviewer asked for were outside each fix
  task's files, and a blocked fix is never integrated. Worked around: the main session regrouped the simulator imports
  on the person's decision, T0.12 got a new task K33 owning every file of the fix, and the import-only changes to
  T0.10's and T0.14's committed files went into a commit of their own. To do as well: a failure names the files it
  failed on (from the test ids or messages), never only the folder given to the tool, and a review finding whose fix
  needs files of several tasks becomes one fix task owning all of them.
- **Cause:** the fix brief names a folder (`tests`), not files, and `ticket_tree.py integrate` adds every file of a
  hand-off to the ticket's own files without checking that another open ticket already owns it. The collection error of
  a project module was also taken for a missing tool (TKT-6 says it is not).
- **Fix:** worked around by removing the five files from `.git/swarm/T0.12/state.json` (they stay T0.13's) and running
  T0.12 again. To do: `integrate` refuses a file another open ticket owns, the fix brief lists files and never another
  ticket's, and `checks.py` does not flag a collection error of a repository module as `environment`, each with its test
  under `tests/harness/`. Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_ticket_tree.py`](../../tests/harness/ticket_tree/test_ticket_tree.py) (`integrate` refuses another open
  ticket's file), [`test_checks_environment.py`](../../tests/harness/checks/failures/test_checks_environment.py),
  [`test_checks_failing_files.py`](../../tests/harness/checks/failures/test_checks_failing_files.py) and
  [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py) (no fix task from a folder, one fix
  task for several owners).
- **Test:** `tests/harness/ticket_tree/test_ticket_tree.py`, `tests/harness/checks/failures/test_checks_environment.py`,
  `tests/harness/checks/failures/test_checks_failing_files.py`, `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16), [TKT-6](../../.claude/rules/tickets.md#tkt-6),
  [TKT-5](../../.claude/rules/tickets.md#tkt-5), [TKT-12](../../.claude/rules/tickets.md#tkt-12),
  [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-35"></a>L-35: The runner `cd`-ed into the JSON that `ticket_tree.py home` prints

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.12, run `wf_bf707eb0-e5b`, 2026-11-23 at 14:31.
- **What happened:** the plan check stopped the run with `cd: {"home": "/home/.../swarm"}: No such file or directory`.
  `check_plan.py T0.12` itself prints nothing and exits 0.
- **Cause:** `runExactly` in [`ticket-run.js`](../../.claude/workflows/ticket-run.js) puts the `WHERE` prefix ("run
  `ticket_tree.py home`, then work from there") in front of the one command the haiku runner must run. The runner ran
  two commands, and `home` prints JSON, not a bare path, so it `cd`-ed into the JSON text.
- **Fix:** running it again failed the same way (`wf_3c322a8f-137`): the `runner` agent, new with #394, does it every
  time. Worked around in this session's copy of the script only: the plan check runs with no prefix, as the start rule
  already does (`wf_e1adbb8b-cbf`). To do: `ticket-run.js` gives the runner `cd <path> && <command>` as its one command
  and never the `WHERE` prefix, with a test in `tests/harness/wiring/`. Closed: 2026-11-26, refactor phase 1. Enforced
  by [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py): the runner gets one command,
  with its folder as a `cd`.
- **Test:** `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-36"></a>L-36: `finish` pushed the commit, then failed on `gh pr edit` and left the ticket open

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.12, run `wf_87d5bcc7-3a2`, 2026-11-23 at 15:19; most likely
  T0.14 on 2026-11-20 too, whose `.git/swarm/T0.14/` was still there three days after its commit.
- **What happened:** the commit `T0.12: Service skeletons with row-level security` was pushed, then `gh pr edit` failed
  with "GraphQL: Projects (classic) is being deprecated (repository.pullRequest.projectCards)". Pull request #388 kept
  the title "Tickets T0.10, T0.14" and no `Closes` line for T0.12, and `finish` stopped before removing the ticket's
  state, so `tickets.py list` still shows the ticket as open.
- **Cause:** `pull_request()` in [`ticket_tree.py`](../../.claude/scripts/tickets/ticket_tree.py) updates the pull
  request with `gh pr edit`, whose GraphQL query reads the deprecated classic project cards and fails on this
  repository. The ticket's state is removed only after that step.
- **Fix:** worked around by setting the title and the body with `gh api -X PATCH repos/gpbcom/swarm/pulls/388` once
  T0.13 was pushed too. To do: `pull_request()` updates through the REST API (`gh api -X PATCH`, labels through `gh api
  .../issues/<n>/labels`), and `finish` removes the ticket's state once the commit is pushed, whatever the pull request
  step does, with tests under `tests/harness/ticket_tree/` using a stand-in `gh` that fails `pr edit`. Closed:
  2026-11-26, refactor phase 1. Enforced by
  [`test_ticket_tree.py`](../../tests/harness/ticket_tree/test_ticket_tree.py): the REST API update, and the state
  removed once pushed even when the pull request step fails.
- **Test:** `tests/harness/ticket_tree/test_ticket_tree.py`
- **Rule:** [TKT-5](../../.claude/rules/tickets.md#tkt-5), [TKT-15](../../.claude/rules/tickets.md#tkt-15)

### <a id="l-37"></a>L-37: A task blocked only by files a later wave writes stopped the ticket

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.15, run `wf_160ff812-f00`, 2026-11-23 at 18:46.
- **What happened:** K09 (wave 2) finished its work and handed it off, but reported `blocked` twice: first by the schema
  bundle `swarm_models.schema.json`, which K14 regenerates in wave 3; then also by the `swarm-i18n` package, which K13
  scaffolds in wave 3. The workflow sends only earlier-wave files to their owners (TKT-19). It retried K09 once, and
  stopped the ticket with "K09 not done after one retry".
- **Cause:** a worker treats any failing check as a blocker, even when the failure comes from a file the plan has a
  later task write. The workflow then counts a task reported `blocked` as not done, whatever blocks it.
- **Fix:** worked around by running `ticket_tree.py integrate --ticket T0.15 --task K09` and running T0.15 again. In the
  session copy of `ticket-run.js`, `laterOnly` now counts a task as done when every file in its `blocked_by` is owned by
  tasks of later waves, and the retry brief says such a failure does not block. To do: the same in
  [`ticket-run.js`](../../.claude/workflows/ticket-run.js) and in the workers' instructions, with a test in
  `tests/harness/wiring/`. Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py): a task blocked only by later-wave
  files counts as done.
- **Test:** `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-38"></a>L-38: Continuing a ticket hit the area lock of a ticket admitted with it

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.18, run `wf_1c999bba-f76`, 2026-11-23 at 19:01.
- **What happened:** T0.11 and T0.18 were started together at 18:40, when `tickets.py next P0` let both start. When
  T0.18 ran again to continue from wave 4 (TKT-11), `tickets.py check` refused it: T0.11, open and stopped at its
  checks, changes `services/gateway`. The person had to allow `--force` for T0.18, and for T0.11's next run.
- **Cause:** The start rule's area lock only looks at which tickets are open now. It does not see that the ticket being
  run is already open itself, admitted at the same time as the other one. `next` let both start because neither was open
  yet, while their plans both change `services/gateway` ([L-13](#l-13)).
- **Fix:** worked around with `--force`, on the person's decision, logged in each `PROGRESS.md`. To do: `tickets.py
  check` applies the area lock only to a ticket that is not open yet; an open ticket continuing its run passes it;
  `next` never starts together two tickets whose areas or plan files overlap. Each with its test in
  `tests/harness/tickets/`. Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_tickets_area_lock.py`](../../tests/harness/tickets/test_tickets_area_lock.py): an open ticket passes the area
  lock, and `next` never starts two overlapping tickets.
- **Test:** `tests/harness/tickets/test_tickets_area_lock.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16), [TKT-11](../../.claude/rules/tickets.md#tkt-11)

### <a id="l-40"></a>L-40: The runner read a warning as a refusal: it guessed the exit code

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.18, run `wf_272b02d1-0b0`, 2026-11-26.
- **What happened:** the gate ran `tickets.py check --ticket T0.18 --force`. With `--force`, the script prints the
  area-lock problem as a warning and exits 0. The `runner` agent reported exit code 1, and the run stopped as if the
  start rule had refused the ticket.
- **Cause:** the Bash tool shows no exit code when a command succeeds. The haiku runner inferred one from the text,
  which reads like a refusal. [L-31](#l-31) moved the decision to the exit code, but the exit code itself still came
  from a model's reading.
- **Fix:** Worked around in the session copy of `ticket-run.js`: `runExactly` appends `; echo "SWARM_EXIT_CODE=$?"` to
  the command, and the number it prints decides, whatever the runner says. To do: the same in
  [`ticket-run.js`](../../.claude/workflows/ticket-run.js) and `ticket-plan.js`, with a test in `tests/harness/wiring/`.
  Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py): the exit code the command prints
  decides.
- **Test:** `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6), [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-41"></a>L-41: A review finding in the ticket's own TICKET.md went to code tasks, which could not change it

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.15, run `wf_700b1ad6-598`, 2026-11-26 at 16:45.
- **What happened:** the reviewer's only blocking finding was the `➖ No screen` reason in
  `docs/tickets/T0.15/TICKET.md`, which had become false once K18 and K20 changed the shells and the frames. `ownersOf`
  sent it to K18 and K20, the tasks the finding names, and both reported `blocked`: neither owns `TICKET.md`.
- **Cause:** no task of a plan owns the ticket's own `TICKET.md` and `PLAN.md`, which the ticket-writer and the scribe
  write. A finding on them has no owner the fix round can reach.
- **Fix:** Worked around: the main session corrected both lines in the reviewer's words before the confirm round. To do:
  `fixRound` sends a finding on `docs/tickets/<ID>/TICKET.md` to the `ticket-writer`, and one on `PLAN.md` to the
  `scribe`, never to the code tasks it names, with a test in `tests/harness/wiring/`. Closed: 2026-11-26, refactor phase
  1. Enforced by [`test_ticket_workflows.py`](../../tests/harness/wiring/test_ticket_workflows.py): findings on
  `TICKET.md` and `PLAN.md` go to the ticket-writer and the scribe.
- **Test:** `tests/harness/wiring/test_ticket_workflows.py`
- **Rule:** [TKT-12](../../.claude/rules/tickets.md#tkt-12), [TKT-2](../../.claude/rules/tickets.md#tkt-2)

### <a id="l-42"></a>L-42: Finishing one ticket made the next one's changes table stale, and its finish refused

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: T0.11, T0.15 and T0.18, pushed together in #396, 2026-11-26.
- **What happened:** after `finish --ticket T0.11` committed the shared files (`uv.lock` among them), `finish --ticket
  T0.15` refused: its `EXPLAIN.md` changes table was out of date. The same happened to T0.18 after T0.15's commit.
- **Cause:** the changes table is the ticket's diff against `HEAD`, so a commit of another ticket that takes a shared
  file changes it. `finish` checks the table but does not rewrite it.
- **Fix:** Worked around: `ticket_tree.py changes --ticket <ID> --write` before each `finish`. To do: `finish` rewrites
  the table when the only change comes from shared files another ticket committed, with a test in
  `tests/harness/ticket_tree/`. Better still: no two open tickets share a file ([L-13](#l-13), [L-29](#l-29),
  [L-38](#l-38)). Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_ticket_tree_finish_documents.py`](../../tests/harness/ticket_tree/test_ticket_tree_finish_documents.py):
  `finish` rewrites a stale changes table.
- **Test:** `tests/harness/ticket_tree/test_ticket_tree_finish_documents.py`
- **Rule:** [TKT-14](../../.claude/rules/tickets.md#tkt-14), [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-43"></a>L-43: The ticket checks run pytest on one worker, CI on two: a test only CI refuses passed every check

- **Status:** 🟢 Closed
- **Seen:** In the harness SimpleERP's was copied from: #396 (T0.11, T0.15, T0.18), 2026-11-26, job `python / services
  (gateway)`.
- **What happened:** `test_caller.py` of T0.11 parametrised tests with `uuid4()` values computed at collection time.
  With `pytest -n 2`, as CI runs it, the two xdist workers collected different test ids and pytest refused the run.
  Every check of the ticket had passed, because `checks.py` runs `uv run pytest -q`, on one worker.
- **Cause:** `checks.py` does not run pytest the way CI does.
- **Fix:** Fixed in the test (`0f67ac9`, the person's go-ahead): fixed UUIDs. To do: `checks.py` runs pytest with `-n 2`
  as AGENT.md and CI do, with a test in `tests/harness/checks/`. Closed: 2026-11-26, refactor phase 1. Enforced by
  [`test_checks_python.py`](../../tests/harness/checks/runs/test_checks_python.py): pytest runs with `-n 2`.
- **Test:** `tests/harness/checks/runs/test_checks_python.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-44"></a>L-44: A task blocked by a file no task of the plan owns was retried unchanged, then the run stopped vaguely

- **Status:** 🟢 Closed
- **Seen:** T1.18: worker K07 blocked by `.github/workflows/agent.yml`.
- **What happened:** The task was retried unchanged and the run stopped with a vague "not done after one retry", naming
  neither the file nor the change it needed.
- **Cause:** A blocking file that no task of the plan owns, in no wave, has no owner to fix it, so the retry could not
  change anything.
- **Fix:** Such a task is no longer retried: the wave integrates what finished, then the run stops naming each file, the
  task it blocks, the worker's problem and the plan change the person must approve before the re-run (TKT-11).
  Earlier-wave blockers keep the fix round and the retry. Commit 63a2a1ec4.
- **Test:** `tests/harness/workflows/blockers/test_unowned_blockers.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-45"></a>L-45: A convention test's offenders reached the fixers one file per verification round

- **Status:** 🟢 Closed
- **Seen:** T1.40, its verification rounds.
- **What happened:** A convention test that lists several offending files sent the fixers one file per round, so the
  rounds ran out before the list did.
- **Cause:** pytest under `-q` cut the middle of the list, `FailingFiles` read a line naming several changed files as a
  list rather than a failure, and `ticket-run.js` routed a failure by its file field only.
- **Fix:** `checks.py` and the hand-back hook run pytest with `-o verbosity_assertions=2`. `FailingFiles` gives each
  named file its own failure, opening on its offence. `ticket-run.js` splits a failure into one item per path a task
  owns, and the verifier returns one failure per offending file. Commit c3d2711ad.
- **Test:** `tests/harness/checks/failures/test_checks_offender_lists.py`,
  `tests/harness/workflows/offenders/test_offender_routing.py`, `tests/harness/wiring/test_agent_definitions.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-46"></a>L-46: A worker acted on the user message relayed to every agent of its run

- **Status:** 🟢 Closed
- **Seen:** T0.11, worker K09 (the metering package), launched in the turn of an unrelated instruction of the person.
- **What happened:** The person's "Clean up your self next time. Add that in the harness rules." reached every agent of
  the run as its request. K09 wrote its own TKT-27 into the main checkout's `.claude/rules/` with a test, outside its
  files and its worktree. It clashed with the real TKT-27 and blocked `follow-develop` until removed.
- **Cause:** The Workflow tool gives each agent the user message of the turn that launched the run, framed as the
  request that wins over its task, and nothing told the workers it was the coordinator's.
- **Fix:** Every agent definition says that a relayed user request is addressed to the coordinator: the agent acts only
  on its brief and reports what the message seems to ask.
- **Test:** `tests/harness/wiring/test_agent_definitions.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-47"></a>L-47: The /tmp quota filled up and broke the ticket checks

- **Status:** 🟢 Closed
- **Seen:** T0.13's checks: git "unable to write file" and unrelated automerge test failures.
- **What happened:** `checks.py` built each clean tree under `/tmp/erp-checks-*`. `/tmp` is a 16 GB tmpfs with a
  per-user quota, which filled up while `df` still showed free space.
- **Cause:** The clean trees and Claude Code's own caches shared the one quota of `/tmp`, and leftovers of killed runs
  were never removed.
- **Fix:** The clean trees live beside the main checkout, never in `/tmp` or `.git`, and the next run of `checks.py`
  removes what a killed one left.
- **Test:** `tests/harness/checks/gaps/test_checks_folder.py`
- **Rule:** [TKT-27](../../.claude/rules/tickets.md#tkt-27)

### <a id="l-48"></a>L-48: An agent told to remove its scratch files emptied the session's whole scratchpad

- **Status:** 🟡 Worked around
- **Seen:** A helper agent of the coordinator, briefed "Remove any scratch file you make (TKT-27)".
- **What happened:** The agent deleted the coordinator's 2-minute report scripts while the monitor still ran them.
- **Cause:** The scratchpad is shared by the session and every agent it starts, and "your scratch files" was read
  loosely.
- **Fix:** Each agent brief names a scratch sub-folder of its own, the only one it may delete. This is a habit of the
  session: no test or rule holds it.

### <a id="l-49"></a>L-49: A specification merged to develop stayed invisible to the ticket tools on feature/tickets

- **Status:** 🟡 Worked around
- **Seen:** D577 merged to develop (PR #989) while T1.44's ticket was being written.
- **What happened:** `check_ticket.py T1.44` failed on "unknown D577": the ticket-writer works in the main checkout on
  `feature/tickets`, which did not hold D577 yet.
- **Cause:** `feature/tickets` only catches up with `develop` when a run's `ticket_tree.py finish` refreshes it, and the
  guard forbids merging it by hand while runs are live.
- **Fix:** Before writing or planning a ticket that cites a new specification, wait until `origin/develop` is an
  ancestor of the main checkout's HEAD. A habit of the session.

### <a id="l-50"></a>L-50: An old Claude process kept driving the ticket runs after a VS Code reload

- **Status:** 🟡 Worked around
- **Seen:** A VS Code window restart while ticket runs were live.
- **What happened:** The previous process of the same conversation kept running with no window: its workflows, verifiers
  and report loops went on, relaunched `checks.py` when the resumed session stopped it, and the load reached 100 to 150.
- **Cause:** Two copies of one session drove the same tickets in the same checkout, and nothing tells a resumed session
  that its old process lives.
- **Fix:** After a resume or a reload, list the agents first and ask a busy twin session to stop its workflows and
  monitors. A habit of the session.

### <a id="l-51"></a>L-51: A named workflow ran the copy loaded at session start, not the merged one

- **Status:** 🟡 Worked around
- **Seen:** T1.44's run after PR #1023 changed `ticket-run.js` and `plan.py outline` together.
- **What happened:** The run failed with `t.files.join is not a function`: the workflow still expected the old outline
  while `plan.py`, read from disk, printed the new one.
- **Cause:** A named workflow is resolved from what the session loaded at its start, while the scripts it calls are read
  from disk at run time, so a merged harness change splits them.
- **Fix:** Until the session restarts, launch runs by `scriptPath` after a change to `.claude/workflows/` lands. A habit
  of the session.

### <a id="l-52"></a>L-52: The worker worktrees of the ticket workflows piled up while any ticket was open

- **Status:** 🟢 Closed
- **Seen:** The main checkout's `.claude/worktrees/`: about 110 `wf_*` worktrees.
- **What happened:** Every worker worktree and its `worktree-wf_*` branch was kept, long after its run had stopped.
- **Cause:** The branch judge kept every worker branch while any ticket was open, instead of judging it by its own run.
- **Fix:** A worker branch is judged by its own run: once that run has stopped, it is pruned with a backup by
  `tickets.py sync`, which each session start runs in the background.
- **Test:** `tests/harness/tickets/sync/test_worker_branches.py`
- **Rule:** [TKT-25](../../.claude/rules/tickets.md#tkt-25)

### <a id="l-53"></a>L-53: finish committed a rewritten executable file with mode 100644

- **Status:** 🟢 Closed
- **Seen:** The pre-commit tidy work, when `DerivedFiles` rewrote files at finish.
- **What happened:** A file `finish` rewrote, such as a formatted executable script, lost its executable bit in the
  ticket's commit.
- **Cause:** `ticket_tree.py finish` writes its commit with `git commit-tree` and added each rewritten blob with a fixed
  mode.
- **Fix:** `finish` keeps the mode the index gives each file, and uses 100644 only for a new one.
- **Test:** `tests/harness/ticket_tree/finish_modes/test_finish_modes.py`
- **Rule:** [TKT-13](../../.claude/rules/tickets.md#tkt-13)

### <a id="l-54"></a>L-54: A merge by automerge starts no CI on develop, so no Playwright or image publish follows it

- **Status:** 🔴 Open
- **Seen:** The design of PR #1033: no CI run on `develop` after a bot merge since 2026-12-02.
- **What happened:** `automerge.yml` merges with `GITHUB_TOKEN`. The push to `develop` it makes starts no workflow: no
  post-merge Playwright run and no image published from `develop`.
- **Cause:** GitHub starts no workflow for an event made with `GITHUB_TOKEN`, to avoid loops. Only `workflow_run`
  triggers and pushes made with another token start one.
- **Fix:** None yet.

### <a id="l-55"></a>L-55: A GitHub runner drew the backend graph otherwise than a laptop, so the graph check failed

- **Status:** 🟢 Closed
- **Seen:** The `graphs` job of PR #1033, on the first redraw on a runner.
- **What happened:** `readmes.py verify` found `backend/.graphify/graph.svg` not the graph graphify draws, while the
  laptop drew it byte for byte. Its report matched.
- **Cause:** From 500 nodes, `spring_layout` minimises with SciPy's L-BFGS-B. NumPy and OpenBLAS pick their kernels from
  the CPU and OpenBLAS splits its sums over the machine's cores, and the layout turned the last bit of their rounding
  into another picture.
- **Fix:** The drawer pins NumPy and holds it to its baseline kernels, and OpenBLAS to its Nehalem kernel on one thread.
  The `graphs` job uploads a graph it draws otherwise.
- **Test:** `tests/harness/docs/drawer/test_graph_drawer_environment.py`
- **Rule:** [TKT-29](../../.claude/rules/tickets.md#tkt-29)

### <a id="l-56"></a>L-56: The harness cited lessons that no page of this repository held

- **Status:** 🟢 Closed
- **Seen:** The runner agent and `ticket-run.js`, `ticket-plan.js`, `enforcement.json`, three rule pages and several
  harness classes, while bringing a lessons page to SimpleERP.
- **What happened:** The harness explained sixteen of its checks by a lesson ID (`L-22` to `L-45`) of a
  `docs/tickets/LESSONS.md` that did not exist here. Fourteen were the lessons of the harness this one was copied from.
  Two, L-44 and L-45, were coined in SimpleERP commits and recorded nowhere, with IDs that name other lessons there.
- **Cause:** The lessons page was written by hand in the harness this one was copied from and not brought along, and
  nothing checked that a cited lesson exists.
- **Fix:** `lessons.py` writes `docs/tickets/LESSONS.md` and `lessons.py check` fails on a lesson the harness cites that
  the page does not hold. The lessons the harness cites were brought here with their IDs, and L-44 and L-45 rebuilt from
  their commits.
- **Test:** `tests/harness/lessons/test_lessons_checker.py`
- **Rule:** [TKT-22](../../.claude/rules/tickets.md#tkt-22)

### <a id="l-57"></a>L-57: A ticket's finish drew graphs with an older drawer than develop's, so CI's full graph check failed

- **Status:** 🟡 Worked around
- **Seen:** The push run of PR #1037, whose new branch has no base, so the `graphs` job redrew every graph.
- **What happened:** `frontend` and `frontend/devops` were not the graphs the pinned drawer draws: T1.33's finish
  (#1036) had redrawn them on `feature/tickets` a few hours before #1033 brought the NumPy and OpenBLAS pins to
  `develop`. The pull request run, which only redraws what a change reaches, passed.
- **Cause:** `feature/tickets` ran an older harness than `develop` (as in L-49), and a change to the drawer changes the
  bytes of every large graph drawn before it, while their stamp stays fresh.
- **Fix:** The two graphs were redrawn with the pinned drawer in #1037. A change to the drawer should redraw every graph
  in the same change; nothing enforces that yet.

### <a id="l-58"></a>L-58: A redrawn code graph ran Playwright

- **Status:** 🟢 Closed
- **Seen:** #1037, 2026-12-03: its commit redrawing frontend/.graphify and frontend/devops/.graphify started two images
  / e2e jobs of over 30 minutes each.
- **What happened:** CI's change detection read a .graphify/ file under frontend/devops as a change to that front end:
  it selected its TypeScript checks, built and scanned the console's image and ran Playwright, for a picture no image
  holds and no test reads.
- **Cause:** ChangeSelector selected a folder for any path under it, and knew nothing of the code graphs, which the
  graphs job of ci.yml redraws and compares on every run anyway.
- **Fix:** ChangeSelector leaves every path under a .graphify/ folder to the graphs job: a graph-only change selects
  nothing, and a graph changed beside code selects what the code does.
- **Test:** `tests/ci/detect_changes/e2e/test_e2e_changes.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-59"></a>L-59: The stale-plan-path gate refused what a task creates under its glob

- **Status:** 🟢 Closed
- **Seen:** T1.46, run wf_40c581ba-8ad, 2026-12-03
- **What happened:** The gate stopped T1.46 on 10 paths that K16 and K19 create by moving files, although both tasks own
  those folders through files globs such as backend/models/src/erp_models/records/**.
- **Cause:** StalePlanPaths compared each files entry with its trailing /** still on, so no path under a glob ever
  counted as created.
- **Fix:** A files entry owns the folder left once its trailing parts that hold a * are removed: records/** owns
  records, and a path under it is one the task may create.
- **Test:** `tests/harness/plan_paths/test_stale_plan_paths.py`
- **Rule:** [TKT-3](../../.claude/rules/tickets.md#tkt-3)

### <a id="l-60"></a>L-60: Integrate refused what a task creates under its glob

- **Status:** 🟢 Closed
- **Seen:** T1.46, run wf_18884b12-e19, 2026-12-03
- **What happened:** Integrate refused all 152 paths of K10's hand-off as a new path outside the folders of K10,
  although each lies under K10's own files glob backend/models/src/erp_models/**.
- **Cause:** TaskScope compared each files entry as a literal prefix, so a glob covered nothing; L-59 had fixed the same
  reading in the gate only.
- **Fix:** One reading of the files entries, PlanFileGlobs, shared by the gate (StalePlanPaths) and integrate
  (TaskScope): a glob covers every path it matches.
- **Test:** `tests/harness/ticket_tree/fixer_files/test_ticket_tree_glob_files.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-61"></a>L-61: The workflow found no owner for a file under a task's glob

- **Status:** 🟢 Closed
- **Seen:** T1.46, run wf_e95e5fe4-7d7, 2026-12-04
- **What happened:** Wave 4 stopped for a plan change: K16 was blocked by schema enums that K17 creates in wave 5, and
  the stop said no task owns them, although K17 owns backend/models/src/erp_models/schema/requests/**.
- **Cause:** ownersOf in ticket-run.js compared each files entry as a literal path or prefix, so a glob owned nothing;
  L-59 and L-60 had fixed the same reading in the Python checks only.
- **Fix:** globCovers reads a files glob as PlanFileGlobs does (** any number of folders, * any part of one name), so a
  file under a later wave's glob counts the blocked task as done (L-37) and one under an earlier wave's glob goes to its
  owner.
- **Test:** `tests/harness/workflows/blockers/owners/test_glob_owners.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-62"></a>L-62: A fixer that ran out of context failed the whole run and lost its work

- **Status:** 🟢 Closed
- **Seen:** T1.46, four runs, 2026-12-04
- **What happened:** A fix task merged from the files of ten tasks (FIX-K20+K21+K22+K13+K16+K17+K19+K23+K10+K03) worked
  for hours, then ended without calling StructuredOutput at about 180k to 210k tokens. The Workflow runtime threw and
  the whole run failed. Each fresh run started the fixer again from the integrated work, redid the same work and ran out
  again; only resuming the workflow, which reused the same worktree, made progress.
- **Cause:** ticket-run.js awaited each worker and fixer agent call bare, so a call that threw ended the run, and its
  retries never ran. A worker handed off only at its end, and ticket_tree.py start copied only the integrated work, so
  the work of an attempt that ended early stayed in its worktree.
- **Fix:** workerAgent in ticket-run.js takes a worker or fixer that ends without its result as a task not finished: the
  wave retries it once, a fix round retries it once at once, and a retry that ends the same way stops the run with
  stopped and next. Every worker starts with start --task and hands off after each coherent batch of changes; start
  --task hands the earlier attempt's worktree off again and applies the task's pending hand-off on top of the ticket's
  work, and the new hand-off replaces it, so integrate applies it once. mergeTasks sorts the tasks of a fix task in plan
  order (K03 before K10, other IDs after by string), its agent the first one's, so the same owners always make the same
  FIX ID and a fresh run finds the earlier fixer's hand-off: the two runs of T1.46 had named the same ten owners
  FIX-K20+K21+...+K03 and FIX-K13+K16+...+K03.
- **Test:** `tests/harness/workflows/unfinished/test_unfinished_workers.py`,
  `tests/harness/ticket_tree/continuation/test_ticket_tree_continuation.py`
- **Rule:** [TKT-11](../../.claude/rules/tickets.md#tkt-11)

### <a id="l-63"></a>L-63: The session-start sync pruned the worktree of an unfinished task

- **Status:** 🟢 Closed
- **Seen:** T1.46, 2026-12-04
- **What happened:** The tickets.py sync of a new session pruned the worktree of the fixer of run wf_09cb0bb6-7e8 as
  merged, with two others; the fixer had ended without its hand-off, so its 149 files were only there, and came back
  only from the backup bundle.
- **Cause:** A worker's branch was in use only while its worktree was locked, its run still ran or a pending hand-off
  named it; a worker that ended without its result is none of these, though since L-62 the next attempt continues from
  its worktree.
- **Fix:** WorkerUsage keeps the last worktree of each task of an open ticket not integrated yet
  (WorkerContinuation.unfinished_workers), read from its erp-ticket and erp-task markers.
- **Test:** `tests/harness/tickets/sync/test_worker_branches.py`
- **Rule:** [TKT-25](../../.claude/rules/tickets.md#tkt-25)

### <a id="l-64"></a>L-64: A blocker that named the check stopped the run for a plan change

- **Status:** 🟢 Closed
- **Seen:** T1.46, 2026-12-04
- **What happened:** K27 named three convention tests, in one comma-separated string, as its blocker; no task owns them,
  so the run stopped for a plan change after 3 minutes, though its problem named a devops test file that K19 owns.
- **Cause:** The workflow judged a blocker by the paths of its file field only; a worker may name the check that finds
  the problem instead of the files that hold it.
- **Fix:** ownedBlockersOf in ticket-run.js: when no path of a blocker's file belongs to a task of the plan, each file
  of the plan its problem names becomes a blocker of its own, sent to its owner.
- **Test:** `tests/harness/workflows/blockers/owners/test_checker_blockers.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-65"></a>L-65: The report lost a live run after one agent failed

- **Status:** 🟢 Closed
- **Seen:** T1.46, run wf_cb63dcde-ed8, 2026-12-04 12:20 to 13:47
- **What happened:** The 2-minute P1 report showed no live run for over an hour while T1.46 verified, listed the run as
  'workflow' with three steps, and its Running for line said no timing yet: the report did not follow its template
  (TKT-9).
- **Cause:** The readers took the journal's 'failed' event of one agent (a fixer that ran out of context, retried by
  L-62) for the end of the whole run. The run, started by its script path, had no copy of its script under
  workflows/scripts/, the only place its workflow and phases were read from.
- **Fix:** An agent's 'failed' event naming a started agent marks that agent ❌ and returns it, never ends the run
  (RunReader, LiveWorkflows); a run with no copy of its script is matched to the repository's workflow whose phases hold
  every phase of its journal (ProgressPaths._meta_from_journal).
- **Test:** `tests/harness/progress/report/test_runs_section.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-66"></a>L-66: A fixer blocked by its own file lost its work and its round

- **Status:** 🟢 Closed
- **Seen:** T1.46, run wf_cb63dcde-ed8, verify rounds 2 and 3, 2026-12-04 13:21 to 13:55
- **What happened:** The fixer FIX-K13+K16+K17+K19+K20+K23 changed 21 files, then named the missing final newline of
  utils/entities/entity_operations.py, a file under its own backend/devops/src/erp_devops/**, as its blocker. Its work
  was not integrated and nobody was sent the file: verify round 3 ran 22 minutes on the same tree, found the same 7
  failures, and the run stopped.
- **Cause:** integrate applies only hand-offs whose status is done, and blockersOf leaves out the files a fixer owns
  itself, so a fixer blocked only by its own files had no path forward in its round.
- **Fix:** fixRound counts a fixer blocked only by its own files as done, integrates its hand-off, and sends those files
  back to it once in the same round, told the file is its own (fixOwnFiles in ticket-run.js).
- **Test:** `tests/harness/workflows/blockers/test_own_file_blockers.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-67"></a>L-67: A working agent's time stayed at one second

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_b5bc177c-8be, P1 report of 14:24
- **What happened:** The verifier of T1.46 ran checks.py for 16 minutes, and its row in the P1 report showed 0m01s, so
  the report broke its template (TKT-9).
- **Cause:** An agent's time was the span between the first and the last row of its transcript, and an agent blocked in
  one long tool call writes no row until the call returns.
- **Fix:** A working agent's time runs from its first row to now; a finished one keeps the span of its rows
  (run_reader.py, AgentStats.started).
- **Test:** `tests/harness/progress/report/test_runs_section.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-68"></a>L-68: The local image scan reused a cached OS package upgrade

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_b5bc177c-8be, verifier round 1
- **What happened:** The trivy checks of backend/devops and backend/platform failed on an openssl that Debian had
  already fixed, and the fixers could change nothing to fix it.
- **Cause:** checks.py built each image without OS_PACKAGES_REFRESH, which CI's images job sets on every run, so Docker
  reused the cached layer of the apt-get upgrade.
- **Fix:** TrivyChecks passes --build-arg OS_PACKAGES_REFRESH=<pid>-<time>, new on every build.
- **Test:** `tests/harness/checks/gaps/test_checks_trivy.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-69"></a>L-69: Fixers undid a merge the plan pins and deleted its tests

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_b5bc177c-8be, verifier round 3
- **What happened:** K20 merged budget_notice/ into budget/ and copy_read/ into copy/, as the plan pins, but one fixer
  brought budget_notice/ and copy_read/ back and a later one deleted test_budget_notices.py and test_copy_reads.py,
  which K02 had written first. The last check of the last round failed on the twin folders and the run stopped.
- **Cause:** integrate judged a fixer's paths only against its tasks' files, and K20's glob
  backend/devops/tests/storage/** covered the tests K02 wrote first, so their deletion was applied.
- **Fix:** TaskScope refuses a hand-off that deletes or moves a file a test-writer task lists, its owner that task, even
  under a glob of the hand-off's own task.
- **Test:** `tests/harness/ticket_tree/fixer_files/test_ticket_tree_tests_first.py`
- **Rule:** [TKT-4](../../.claude/rules/tickets.md#tkt-4)

### <a id="l-70"></a>L-70: A stopped ticket showed as running

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_b5bc177c-8be, after its stop at verifier round 3
- **What happened:** For the 20 minutes the person was deciding how to go on, every P1 report said 🔄 running for T1.46
  in its Milestone section, beside 💤 no workflow run is live.
- **Cause:** TicketGroups.rows called every open ticket running, whether its ticket-run was live or not.
- **Fix:** An open ticket whose run is not live is ⏸️ stopped, waits for you: counted, listed with its tasks and files,
  and in Running for, but no longer moving, so the watch ends with ✋. Its run is read from every live run's agents
  (LiveWorkflows.run_tickets), so that a run started by its script path, which has no copy in workflows/scripts/, counts
  as live: the first version took T1.46 for stopped while its K28 worked.
- **Test:** `tests/harness/tickets/test_groups.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-71"></a>L-71: A fixer undid the plan's interface to pass a check no task owned

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_1d5a3e32-2be, verifier round 1, after K28
- **What happened:** tests/conventions/entities/entity_layer_scanner.py, written in T1.39 and owned by no task, still
  allowed a repository only the five CRUD methods. The merged fixer FIX-K13+K16+K17+K19+K20+K23+K28 began splitting
  budget_notice/ and copy_read/ out of BudgetRepository and CopyRepository again, the merge K20 and K28 deliver as the
  plan pins it and D581 requires. The main session stopped the run before its hand-off.
- **Cause:** a fixer was given no interface of its tasks, so nothing told it the check was wrong rather than the code.
  Had it reported the check as its blocker, L-64 would have sent the repository it owns back to it as another task's
  file, and the loop would have gone on.
- **Fix:** every fixer is given the interfaces of its tasks and told to report a check that contradicts them as blocked;
  a file the blocked task owns itself never counts as another task's, so such a blocker stops the run for a plan change
  (here K29, the scanner following D581).
- **Test:** `tests/harness/workflows/blockers/owners/test_fixer_interfaces.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-72"></a>L-72: A run stopped by hand showed live for 20 minutes

- **Status:** 🟢 Closed
- **Seen:** T1.46 run wf_1d5a3e32-2be, stopped by the main session at 16:23
- **What happened:** after the main session stopped the run with the TaskStop tool, every P1 report still showed it
  live, its fixer 🔄 working, and T1.46 🔄 running, and the start rule would have held its re-run on its own files.
- **Cause:** TaskStop writes no end event in the run's journal, and nothing links the stopped task to its run, so a run
  counted as live until its files stayed untouched for 20 minutes.
- **Fix:** `progress.py stopped --run <run id>` appends the end event `{"type": "killed"}` to the run's journal, once,
  and TKT-9 has the session that stops a run record it at once.
- **Test:** `tests/harness/progress/stopped/test_stopped_run.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-73"></a>L-73: A ticket between its commit and its pull request showed #null

- **Status:** 🟢 Closed
- **Seen:** 2026-12-04, P1 report of 18:54, T1.46 in review
- **What happened:** The milestone line of tickets.py watch showed `#null ✅0 ❌0 ⏳0 ⏭️0` for T1.46 while its integrator
  had committed and not yet opened its pull request.
- **Cause:** With no open pull request on the branch, the `--jq` filter of GroupReport reads the number and head of a
  missing entry and gh prints `null null`; the guard only refused a bare `null`.
- **Fix:** GroupReport.pull_request_line shows the line only for a pull request number.
- **Test:** `tests/harness/tickets/group/test_group_report.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-74"></a>L-74: A plan started by its script path was taken for a ticket with no plan

- **Status:** 🟢 Closed
- **Seen:** 2026-12-04, T1.47 report of 20:20, ticket-plan run wf_b0da1768-624
- **What happened:** tickets.py watch T1.47 showed T1.47 as no plan, waiting for the person, and ended at its first
  report while its ticket-plan run wrote TICKET.md.
- **Cause:** LiveWorkflows.live_tickets found a workflow's runs only through the copy of their script in
  workflows/scripts/, which a run started by scriptPath does not leave; L-70 had fixed run_tickets only.
- **Fix:** live_tickets reads every live run and keeps those whose workflow ProgressPaths.workflow_meta names, from the
  script copy or from the phases of the journal.
- **Test:** `tests/harness/tickets/test_groups.py`
- **Rule:** [TKT-20](../../.claude/rules/tickets.md#tkt-20)

### <a id="l-75"></a>L-75: The planner ran out of turns before returning its graph

- **Status:** 🟢 Closed
- **Seen:** 2026-12-08, re-plans of T1.29 and T1.30, runs wf_e330be9d-ede and wf_e2427baa-ffe
- **What happened:** Both planners ended after about 10 minutes and 85 tool calls without calling StructuredOutput, and
  the workflow failed with no plan.
- **Cause:** The planner had 40 turns, set when the devops service was smaller; on the service grown by T1.26 and T1.47
  it was still reading code when the limit came.
- **Fix:** The planner has 80 turns, the same in its file, its prompt and TKT-7, and its prompt has it stop reading by
  turn 70 to return its graph.
- **Test:** `tests/harness/wiring/test_agent_definitions.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-76"></a>L-76: The scribe cut the task graph it was asked to copy

- **Status:** 🟢 Closed
- **Seen:** /ticket-plan T1.29 and T1.30, 2026-12-08; T1.28, 2026-12-02
- **What happened:** Given T1.29's graph of 286,000 characters to copy into PLAN.md, the haiku scribe wrote one task of
  26 and the plan check failed. For T1.30 it dropped K15's done_when and changed a word of K01's brief. On 2026-12-02 it
  had shortened 19 of T1.28's 33 briefs. Each plan was rebuilt by hand from the run's journal.
- **Cause:** ticket-plan.js gave the planner's whole graph to a haiku agent to copy word for word: an agent's output is
  limited, and it rewrites what it copies.
- **Fix:** plan.py write --ticket <ID> writes PLAN.md from the planner's answer in the run's journal, with its waves and
  its pinned interfaces, and renders it. The workflow runs it in a runner step, and no agent copies the graph. The
  planner's schema also refuses an empty title, brief or done_when and a task without a file, as check_plan.py does.
- **Test:** `tests/harness/plan/test_plan_write.py`
- **Rule:** [TKT-3](../../.claude/rules/tickets.md#tkt-3)

### <a id="l-77"></a>L-77: A runner step ran in the folder its session was left in

- **Status:** 🟢 Closed
- **Seen:** /ticket-plan T1.30, 2026-12-08
- **What happened:** The plan checks of T1.30's run exited 2. The session had been left in docs/tickets/T1.30/, the
  runner's shell started there, and python3 found no .claude/scripts. The plan was sound: the same checks passed from
  the repository root.
- **Cause:** A runner step without its own folder ran its commands in whatever folder the shell started in.
- **Fix:** batchLine starts every step without a folder with a cd to the root that git rev-parse --show-toplevel gives,
  in both workflows. Outside a repository nothing runs, and the step is reported as not run.
- **Test:** `tests/harness/workflows/test_batched_steps.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-78"></a>L-78: finish promised a rebase on origin/develop that no code did

- **Status:** 🟢 Closed
- **Seen:** T1.28, PR #1076, 2026-12-08
- **What happened:** T1.28's commit sat on feature/tickets while #1075 redrew the generated graphs on develop. PR #1076
  conflicted on backend/.graphify and backend/devops/.graphify, and nothing in the harness could rebuild the branch:
  sync and rebase-branches.yml skip feature/tickets by design, follow-develop refuses a branch with commits of its own,
  and the git guard refuses a hand-run rebase there.
- **Cause:** The usage of ticket_tree.py finish said it rebased the commit on origin/develop when develop moved, but no
  code did: finish pushed the branch as it was. Two versions of a graph never merge, since each carries the digest of
  the sources it was drawn from.
- **Fix:** finish and the new ticket_tree.py refresh --ticket <ID> share TicketRefresh: they fetch origin and rebuild
  the branch's own commits on origin/develop on git trees, with their message and author. A lock, importers.yaml or a
  graph both sides changed is taken from develop and written again in a clean worktree. The main checkout follows with
  every uncommitted file kept (SharedBranch.move, the path of follow-develop), and the push uses --force-with-lease on
  the remote commit read. A conflict on any other file changes nothing, and a second run does nothing.
- **Test:** `tests/harness/ticket_tree/refresh/test_ticket_tree_refresh.py`
- **Rule:** [TKT-5](../../.claude/rules/tickets.md#tkt-5)

### <a id="l-79"></a>L-79: approve skipped the changed plan of a stopped ticket

- **Status:** 🟢 Closed
- **Seen:** T1.35, 2026-12-09
- **What happened:** After a TKT-19 stop, T1.35's plan was changed and set back to Awaiting approval. tickets.py approve
  T1.35 printed nothing, exited 0 and approved nothing.
- **Cause:** PlanApprovals.awaiting kept only rows in the planned state, and an open ticket whose run stopped shows as
  stopped whatever its plan line says.
- **Fix:** awaiting also keeps a stopped ticket whose plan_state is planned.
- **Test:** `tests/harness/tickets/test_groups.py`
- **Rule:** [TKT-20](../../.claude/rules/tickets.md#tkt-20)

### <a id="l-80"></a>L-80: an unfinished agent was said to be most often out of context, when its maxTurns limit ends it the same way

- **Status:** 🟢 Closed
- **Seen:** harness audit, 2026-12-09
- **What happened:** The harness audit (docs/tickets/HARNESS-AUDIT.md, finding 3) read the L-62 retry prompt and stop of
  ticket-run.js. Both said an agent that ended without its result was most often out of context. Every agent file sets
  maxTurns, which ends a run the same way, and nothing measured which cause is the usual one.
- **Cause:** L-62 was written from one T1.46 fixer that ran out of context. The text took that one cause for the likely
  one, so a run stopped at its turn limit sent the person to split a task that only needed more turns.
- **Fix:** The fixer's retry prompt says out of context or at its turn limit, and the stop says out of context or at its
  maxTurns limit, its transcript saying which.
- **Test:** `tests/harness/workflows/unfinished/test_unfinished_workers.py`
- **Rule:** [TKT-11](../../.claude/rules/tickets.md#tkt-11)

### <a id="l-81"></a>L-81: an agent stopped at its maxTurns limit was reported as any agent that ended without its result, and no report counted turns

- **Status:** 🟢 Closed
- **Seen:** harness audit, 2026-12-09
- **What happened:** The harness audit (docs/tickets/HARNESS-AUDIT.md, finding 3) found that nothing in the harness read
  maxTurns or counted an agent's turns. The watch showed every agent that ended without its result as failed, the
  timings showed it as still running, and efficiency.py could not say how often a kind of agent reached its limit.
- **Cause:** progress.py read each transcript's tokens and times, never its number of replies, and the journal's failed
  event does not say why the agent stopped (L-62, L-80).
- **Fix:** progress.py counts each agent's turns (its replies, each counted once) and reads its maxTurns from its file
  in .claude/agents/. An agent that ended without its result at its limit shows 🧱 capped at N turns in the watch and the
  timings, the rest ended without its result. Each step of the timings records its turns and effort level, and
  efficiency.py collect gives each kind of agent and each ticket its median and largest turns and its agents capped
  (tests/harness/efficiency/turns/test_efficiency_turns.py).
- **Test:** `tests/harness/progress/test_progress_turns.py`
- **Rule:** [TKT-10](../../.claude/rules/tickets.md#tkt-10)

### <a id="l-82"></a>L-82: no agent was told its turn limit, so none could hand off its work before it

- **Status:** 🟢 Closed
- **Seen:** harness audit, 2026-12-09
- **What happened:** The harness audit (docs/tickets/HARNESS-AUDIT.md, finding 3) found that every agent file sets
  maxTurns, from 4 for the runner to 80 for the workers, and that only the planner's prompt stated its own (L-75). An
  agent that reaches its limit stops without its result, and its retry starts again from its last hand-off.
- **Cause:** maxTurns was set in the frontmatter, which the agent does not see, and no check tied a stated limit to the
  file's.
- **Fix:** Every agent file ends with its own limit, you have at most N turns, and asks the agent to hand off its work
  and return its result before it reaches it. A test checks that the number stated is the file's maxTurns.
- **Test:** `tests/harness/wiring/test_agent_definitions.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-83"></a>L-83: each role's effort level was carried over from the previous models, with no way to measure a change

- **Status:** 🟢 Closed
- **Seen:** harness audit, 2026-12-09
- **What happened:** The harness audit (docs/tickets/HARNESS-AUDIT.md, finding 1) found that the effort levels of TKT-7
  date from the previous generation of models, and that no measurement on the 5.5 models was recorded. The timings did
  not record the level a step ran at, so no report could compare two levels of one role.
- **Cause:** TKT-7 fixed each role's model and effort once, with no protocol to change them and no figure per level.
- **Fix:** Each step of the timings records its effort level, from its transcript or else its agent file. efficiency.py
  effort gives, for every role at every level, the runs, the median tokens and turns, the agents capped or unfinished
  and the check or review rounds that failed. TKT-7 states the protocol: one role's level changed at a time on a
  feature/harness-* branch, kept for a stated number of tickets, compared with efficiency.py effort and recorded, and no
  level changed without that comparison (tests/harness/wiring/test_agent_definitions.py).
- **Test:** `tests/harness/efficiency/turns/test_efficiency_turns.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-84"></a>L-84: the CI agent routes set no effort level, and no run report said which one ran

- **Status:** 🟢 Closed
- **Seen:** harness audit, 2026-12-09
- **What happened:** The harness audit (docs/tickets/HARNESS-AUDIT.md, finding 2) found that the claude_args of
  .github/workflows/agent.yml passed the model, the turn limit and the budget but no effort, so the Claude Opus 5.5 and
  Sonnet 5.5 routes ran at whatever default Claude Code applies, and agent_run_report.py did not record it.
- **Cause:** agent.yml was written before Claude Code took an effort option, and TKT-7's tiers were applied to the local
  agents only.
- **Fix:** agent.yml takes a required effort input, passed as --effort after --model. Every caller sets the effort of
  its model's TKT-7 tier (opus high, sonnet medium, haiku low); agent-check.yml lets the person pick it.
  agent_run_report.py records it in GITHUB_OUTPUT and the step summary. Claude Code 2.1.337, which the pinned
  claude-code-action v1.0.295 installs, carries the --effort option with the five levels in its binary; no CI run has
  used it yet (tests/ci/agent_run_report/test_agent_run_report.py).
- **Test:** `tests/ci/workflows/agent/test_agent_effort.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-85"></a>L-85: tickets.py approve printed nothing right after a plan was written

- **Status:** 🟢 Closed
- **Seen:** T1.49, 2026-12-09
- **What happened:** The ticket-plan run of T1.49 wrote and checked PLAN.md, and the approval ran at once: tickets.py
  approve T1.49 printed nothing, approved nothing and exited 0. A second try a minute later did the same, and only a
  third, 90 seconds after the run's last agent returned, approved the plan.
- **Cause:** A finished workflow writes no end event in its journal, so LiveWorkflows kept the run live until its
  journal had been quiet for 90 seconds. Meanwhile the ticket's state was planning, and PlanApprovals.awaiting left it
  out without a word.
- **Fix:** A ticket-plan run has done its work once its last step, check PLAN.md, has returned with every other agent
  (LiveWorkflows.LAST_STEPS), so approve works at once. approve prints one line for every ticket of the group not done:
  approved now, already approved, still being written, or no plan yet, and exits 1 when a plan is still being written,
  has no plan or fails its check.
- **Test:** `tests/harness/tickets/group/test_live_plan_runs.py`
- **Rule:** [TKT-20](../../.claude/rules/tickets.md#tkt-20)

### <a id="l-86"></a>L-86: a ticket planned again showed as approved, and the watch ended during its planning

- **Status:** 🟢 Closed
- **Seen:** T1.29, 2026-12-09
- **What happened:** T1.29, T1.30 and T1.31 were planned again under D585 to D587 while their old plans were approved.
  tickets.py watch showed them as approved, not as plans being written, and once T1.30 and T1.31 were done it ended with
  every ticket waiting for the person while T1.29's planner still worked.
- **Cause:** TicketGroups.rows made a ticket planning only when it had no plan or a plan awaiting approval. A
  ticket-plan run rewrites PLAN.md only at its Write step, so the old approved plan was read until then, and an approved
  ticket held by the start rule does not keep a watch going.
- **Fix:** A live ticket-plan run makes its ticket planning whatever its old plan says, so the watch goes on and next
  lists it nowhere. The start rule (tickets.py check) refuses a ticket whose ticket-plan run is live: wait for it to
  end, then approve the new plan.
- **Test:** `tests/harness/tickets/group/test_live_plan_runs.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-87"></a>L-87: A service's image was never started outside its tests

- **Status:** 🟢 Closed
- **Seen:** The owner's code review of T1.52
- **What happened:** The devops image answered 500 to every write: its user could not create /app/data. Its chart was
  the only way to run it.
- **Cause:** No rule asked for a Compose stack, and no test or check started the image, so nothing ran it from T1.06 on.
- **Fix:** D595: what a ticket delivers also runs with the one Compose file. check_plan.py refuses a plan that changes
  an image or a chart without its Compose side, or the reason it needs none.
- **Test:** `tests/harness/check_plan/test_check_plan_compose.py`
- **Rule:** [TKT-34](../../.claude/rules/tickets.md#tkt-34)

### <a id="l-88"></a>L-88: Tasks that block each other were retried until the run stopped

- **Status:** 🟢 Closed
- **Seen:** T1.53, runs 2 to 5 (2026-12-10)
- **What happened:** K42 was blocked by the test seeds of K12 and K13, whose fixers were blocked by K42's api/app.py,
  which only K42's blocked hand-off repaired. Four runs over five hours stopped with "Wave 9: K42 not done after one
  retry". The report showed six ⛔ rows and no word of the loop, and once a K42 that had returned as 🔄 working for five
  minutes.
- **Cause:** Each fix round sent each blocking file to its owner and retried the blocked task once: nothing looked for
  an owner blocked back by the task it was sent for. The report read each agent alone, and took the journal's word for
  an agent still working.
- **Fix:** ticket-run.js merges the tasks of such a cycle, and the owners of every other file it names, into one fixer
  owning all their files (FIX-<members>), whose worktree carries each member's pending hand-off (ticket_tree.py start).
  The report shows a ⛔ deadlocked line for tasks that block each other, and ⚠️ for an agent whose transcript ended on
  its result that the journal has not recorded for 3 minutes.
- **Test:** `tests/harness/workflows/blockers/cycles/test_blocked_cycles.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-89"></a>L-89: A file at the repository root had no owner, and the run stopped for a plan change

- **Status:** 🟢 Closed
- **Seen:** T1.53
- **What happened:** On 2026-12-10 K47 was blocked by pyproject.toml, which K42 owned in the approved plan. The run said
  no task of the plan owned it and stopped for a plan change.
- **Cause:** pathsOf in ticket-run.js kept only names with a '/', so a file at the repository root (pyproject.toml,
  uv.lock) never reached its owner.
- **Fix:** pathsOf keeps a bare name that a task of the plan owns (isRootFileOfPlan); a root file no task owns still
  stops the run.
- **Test:** `tests/harness/workflows/blockers/owners/test_root_file_owners.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-90"></a>L-90: A fix of a task whose own work had not run marked it integrated, and its wave never ran

- **Status:** 🟢 Closed
- **Seen:** T1.53
- **What happened:** On 2026-12-10 wave 10's fix round sent backend/devops/Dockerfile, which blocked K01's fixer, to
  K43, a task of a later wave. K43's fix was integrated, ticket_tree.py status listed K43 as integrated, every later run
  skipped its wave, and its chart and Compose changes were never made. Two 27-minute verifier rounds then failed on
  K14's tests, sent back to K14, which had nothing to change.
- **Cause:** blockersOf in ticket-run.js sent a fixer's blocking file to its owner whatever its wave, while the wave
  loop already sends only files of earlier waves (L-37): a file a later wave writes is missing, not wrong.
- **Fix:** blockersOf sends no file whose owner has not done its own work (ownWorkDone), and a fixer blocked only by
  such files counts as done (unstartedOnly), so its hand-off is integrated and the owner writes the files in its own
  wave.
- **Test:** `tests/harness/workflows/blockers/unstarted/test_unstarted_owners.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-91"></a>L-91: A re-run of the failed image jobs left e2e without the images that had passed

- **Status:** 🟢 Closed
- **Seen:** T1.53
- **What happened:** On 2026-12-11 the Sigstore transparency log answered 500 to cosign sign, and three image jobs of
  #1136 failed. "Re-run failed jobs" rebuilt only those images, under attempt 3, and e2e failed with not found on
  ghcr.io/gpbcom/simpleerp-platform:run-48755552290-3: platform had passed in attempt 1 and was pushed as
  run-48755552290-1 only. Only a full re-run, rebuilding every image, could pass.
- **Cause:** images.yml tagged each image run-<run id>-<attempt>, so each attempt of a run looked for its own tag, while
  a partial re-run pushes only the images it rebuilds.
- **Fix:** RUN_TAG is run-<run id>: every attempt of a run shares one tag, a rebuilt image replaces its own, and e2e and
  publish find the images an earlier attempt kept. cosign sign and cosign attest also try COSIGN_ATTEMPTS times, waiting
  longer after each failure, as Sigstore advises during such an outage.
- **Test:** `tests/ci/workflows/checks/test_images_workflow.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-92"></a>L-92: A blocker's brace path or missing path stopped a ticket run for a plan change

- **Status:** 🟢 Closed
- **Seen:** T1.57
- **What happened:** On 2026-12-11 K21 of T1.57 named
  backend/shared/common-storage-lib/tests/tables/{devops/copy/masked,source/copy/company_source,outbox}/conftest.py as
  its blocker. K04 owns the three files through its globs, but the run stopped for a plan change. On the re-run K21
  named tables/base.py, where the module is the package tables/base/, and two migrations/*/versions/revision_0001.py, a
  name only a conventions-test fixture writes in tmp_path: the run stopped again, for a plan change that could fix
  nothing.
- **Cause:** ticket-run.js read a blocker's file as it was written: pathsOf split the brace group at its commas into
  pieces no task owns, and a path that does not exist has no owner, so both fell under the L-44 stop for a file no task
  of the plan owns.
- **Fix:** ownedBlockersOf expands brace groups into one blocker per path before it looks for owners (expandBraces).
  Before a blocker no task owns can stop the run, settledBlockersOf asks the runner which of its paths are missing from
  the main checkout: a missing path goes to the other task that owns its closest form (the package x/ for x.py, the
  module x.py for a path under x/), else it is set aside as an assumption for the reviewer and the task counts as done
  when nothing else blocks it, so that the verifier's failures name the real files. An existing file no task owns, and a
  hand-off refused as a whole, still stop the run (L-44).
- **Test:** `tests/harness/workflows/blockers/paths/test_blocker_paths.py`
- **Rule:** [TKT-19](../../.claude/rules/tickets.md#tkt-19)

### <a id="l-93"></a>L-93: The verifier routed 6 failures of a cut verdict, and checks.py kept 10 files per check

- **Status:** 🟢 Closed
- **Seen:** T1.57
- **What happened:** On 2026-12-11, in run wf_c2071621-51d of T1.57, checks.py found 51 ruff errors, 26 failed tests in
  tests/, 8 failed and 1 error in backend/devops and 5 mypy errors, but two Verify rounds in a row the verifier returned
  6 failures, each saying the tool output was truncated. Only those 6 reached their owners: the tasks already
  integrated, which only re-run through routed failures, never got theirs, and the run could not converge within
  MAX_FIX_ROUNDS = 2.
- **Cause:** The verdict is the last line checks.py prints, one JSON line of every failure, and the verifier returned
  what its Bash tool showed of it: a long output is cut, and ticket-run.js routed from the verifier's reading. checks.py
  itself kept the first 10 files of each check (FAILING_FILES_MAX), and routed a pytest output as a whole, so a failed
  test whose report named none of the ticket's files went to no file as soon as another test named one
  (test_database_packages.py, test_service_entities.py, test_environment.py).
- **Fix:** checks.py also writes its whole verdict to docs/tickets/<ID>/tests-evidences/verdict.json, removing the last
  one when it starts, and verdict.py page prints it in pages of at most 9,000 bytes, a header with the count, then one
  JSON line per failure. After a failed verify, ticket-run.js reads every page, each in its own runner call, refuses a
  page relayed short and reads it once more, and routes from the file; without a file, or with a page it cannot read,
  the verifier's own failures are kept. Fixers read each failure's whole detail in verdict.json. FailingFiles keeps
  every file a check names, and reads a pytest output one failed test at a time: the files its report names, else its
  test file (a test file before the cause of a chained traceback). On T1.57's evidence that gives 51 ruff, 2 mypy and
  110 pytest failures, every failed test reaching a file.
- **Test:** `tests/harness/workflows/offenders/test_whole_verdict.py`
- **Rule:** [TKT-6](../../.claude/rules/tickets.md#tkt-6)

### <a id="l-94"></a>L-94: A task whose brief changed after its integration was never run again

- **Status:** 🟢 Closed
- **Seen:** T1.57
- **What happened:** The approved fifth plan change of T1.57 gave K20 a new brief (wrap SEDatabaseError into
  SEVulnerabilityCaseStorageError), but K20 was already listed as integrated: every later run skipped it (TKT-11), and
  three verify rounds failed on the alert-job test that wanted the wrap.
- **Cause:** ticket_tree.py status listed every task ever integrated, whatever its brief had become: nothing tied an
  integration to the brief it was done under.
- **Fix:** integrate records the print (SHA-256) of a task's brief and done_when when its own work is integrated, never
  on a fix; status and prepare leave out a task whose print no longer matches PLAN.md (changed_briefs), so the next run
  does its work again; ticket_tree.py reopen takes out by hand a task integrated before its print.
- **Test:** `tests/harness/ticket_tree/brief_changes/test_changed_briefs.py`
- **Rule:** [TKT-11](../../.claude/rules/tickets.md#tkt-11)

### <a id="l-95"></a>L-95: A worker whose check hook still ran was reported stuck

- **Status:** 🟢 Closed
- **Seen:** T1.57
- **What happened:** While the SubagentStop hook check_touched.py (TKT-13) ran pytest backend/devops/tests in a fixer's
  worktree for 5 to 6 minutes, the watch showed '⚠️ FIX-K17+K19+K20 implementer (fix): returned 5 min ago, its result
  not recorded by the workflow: the run may be stuck' and 'held: 1 alarms'. The fixer was not stuck: its result was
  recorded once the hook ended.
- **Cause:** RunReader raised ⚠️ (L-88) for every agent whose transcript ended on its structured result 3 minutes before
  the journal recorded it, but Claude Code writes that row before it runs the SubagentStop hook and hands the result to
  the workflow only once the hook ends, so a hook still checking looked like a lost result.
- **Fix:** CheckHooks reads /proc for a live check_touched.py, or a process it started, working in the worktree the
  agent's meta file names (worktreePath, now in AgentStats); RunReader then keeps the agent 🔄 with '🧪 returned N min
  ago, its check hook (TKT-13) still runs its checks in its worktree', and no alarm; without such a hook the ⚠️ stays.
- **Test:** `tests/harness/progress/report/test_runs_section.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-96"></a>L-96: A ticket re-run while it awaited its code review was counted as waiting for the person

- **Status:** 🟢 Closed
- **Seen:** T1.57
- **What happened:** T1.57's PLAN.md still said '**Push:** 🟡 Awaiting code review' from an earlier run while a new
  ticket-run re-ran its reopened tasks: the 🧭 Milestone counted it '🔍 awaits your code review 1 · running 0' and listed
  it under '✋ Waiting for the person', while 👥 Live runs showed its run.
- **Cause:** TicketGroups.rows read the push line before asking whether the ticket's run was live, so the code_review
  state of the earlier run hid the live run.
- **Fix:** rows takes an open ticket whose run is live as running first; the push line makes it code_review only while
  no run of it is live.
- **Test:** `tests/harness/tickets/test_groups.py`
- **Rule:** [TKT-9](../../.claude/rules/tickets.md#tkt-9)

### <a id="l-97"></a>L-97: An agent of 20 seconds was shown working for 82 hours

- **Status:** 🟢 Closed
- **Seen:** T1.75
- **What happened:** On 2026-12-16 the first report of T1.75 showed its gate, started seconds before, at '4955m59s'; the
  timings of PROGRESS.md read the same moments.
- **Cause:** Claude Code copies the person's earlier messages as attachment rows at the top of an agent's transcript,
  each with its own moment, and TranscriptReader took the oldest row as the agent's start.
- **Fix:** TranscriptReader leaves out the attachment rows a transcript opens with before it reads the agent's moments.
- **Test:** `tests/harness/progress/test_progress_clock.py`
- **Rule:** [TKT-10](../../.claude/rules/tickets.md#tkt-10)

### <a id="l-98"></a>L-98: A plan outline whose last line shared an item with its closing mark stopped a run

- **Status:** 🟢 Closed
- **Seen:** T1.75
- **What happened:** T1.75's run stopped at the gate after 31 s with 'The plan outline or the integrated tasks could not
  be read', although the three runners had returned the whole outline.
- **Cause:** One runner reported the JSON line and 'ERP_EXIT_CODE=outline:0' in one item of its output; parseSteps read
  the exit code from it and dropped the rest.
- **Fix:** parseSteps splits every item on its line breaks in ticket-run.js and ticket-plan.js.
- **Test:** `tests/harness/workflows/test_batched_steps.py`
- **Rule:** [TKT-7](../../.claude/rules/tickets.md#tkt-7)

### <a id="l-99"></a>L-99: Two tickets that share only a README or a manifest ran one after the other

- **Status:** 🟢 Closed
- **Seen:** T1.75
- **What happened:** With T1.75 running, every approved ticket of backend/devops waited for another: the file lock held
  a ticket for a README, a graph or uv.lock, the area lock read an area written as paths as its whole layout folder, and
  a plan quoting the approval line counted as approved.
- **Cause:** Every running ticket lived in one checkout, where two versions of one file cannot stand side by side, and
  AreaResolver widened each path to its layout folder.
- **Fix:** Brought from Harness-Scaffold: a ticket that shares only mergeable files (MergeableFiles) gets its own
  worktree and pull request (OwnHome), an area written as paths is locked as written, and only the status lines of a
  plan approve it.
- **Test:** `tests/harness/ticket_tree/own_home/test_ticket_tree_own_home.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-100"></a>L-100: Tickets of one service waited for each other on its whole folder

- **Status:** 🟢 Closed
- **Seen:** T1.75
- **What happened:** T1.29, T1.31 and T1.55 each locked all of backend/devops, and the twelve P2 tickets ready after P1
  all of frontend/backoffice, infra/compose or infra/helm, so their areas did not say which files really clash.
- **Cause:** The ticket graph named layout folders, a change to one model added each importing package whole, and
  api/dependencies.py and the OpenAPI snapshot, which every new route changes, were not mergeable.
- **Fix:** The graph names the paths of these tickets, an importing package is locked at the paths the ticket names in
  it, and the two files are merged by what they hold (ProvidersMerge, JsonDocumentMerge). So are the back office's
  routes and navigation items, the Compose file, the umbrella chart and its values (TypescriptBlocksMerge,
  YamlBlocksMerge), and no area names a mergeable file. The devops migrations still clash.
- **Test:** `tests/harness/tickets/start_rule/test_start_rule_roadmap_areas.py`
- **Rule:** [TKT-16](../../.claude/rules/tickets.md#tkt-16)

### <a id="l-101"></a>L-101: Pull requests ready at the same moment were left unmerged

- **Status:** 🟢 Closed
- **Seen:** PR #1146
- **What happened:** Eleven Dependabot pull requests with every check passed were merged by as many runs of
  automerge.yml at once: GitHub refused six with 'Base branch was modified', the runs failed, and nothing tried them
  again.
- **Cause:** The concurrency group of automerge.yml is per branch, so two branches merge at once, and the merge step
  stopped at the first refusal.
- **Fix:** The merge step tries again, up to 8 times, a merge refused because develop moved, and only that one.
- **Test:** `tests/ci/release/test_automerge.py`
- **Rule:** [TKT-15](../../.claude/rules/tickets.md#tkt-15)
