# <a id="tkt-19"></a>TKT-19: Blocking files go back to their owner

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-19).

**Rule:**

- A worker never changes a file outside its task, and never works around a wrong one (no shim, no skipped test). When
  a file of another task stops it (most often a test of wave 1 with a wrong import, a wrong helper or a wrong call),
  it hands off what it did, reports `blocked`, and lists each such file in `blocked_by` with exactly what to change.
- Before retrying the blocked task, the workflow sends each of those files to the task that owns it, as in a fix round
  (the test-writer for a test), integrates the fix, and only then retries the blocked task, which starts from the
  corrected file.
- **The same holds in the verify and review fix rounds.** A fixer that reports `blocked` has its `blocked_by` files
  that another task of the plan owns sent, in the same round, to their owners as fix items; the fix is integrated and
  the blocked fixer is retried once with its original items, before the next verifier or reviewer runs. It is one extra
  pass, never a recursion, and a file no task owns is not sent: the L-44 stop below applies, at the end of that
  round, with no further verifier or reviewer round, since none can reach that file.
- **A fix may add new files under its task's own folders.** A fixer may create a path, or move its own files, under
  the folder of one of its task's files or a new sub-folder of it, when that path is new in the ticket (absent from
  the tree the worker started from) and no other task of the plan and no other open ticket holds it. `ticket_tree.py
  integrate` applies it, appends it to the task's `files` in the json block of `PLAN.md` (the view rendered again,
  the `**Plan:**` line untouched: the approval of TKT-3 stays valid), writes `| <time> | Fixer added <path> to
  <task> | <agent> | ➕ added |` in 📝 Events, and prints it under `added`; the run takes it as that task's file from
  then on. Integrated again, it adds nothing twice (TKT-23). Anything else outside the task's files stays the
  fixer's `blocked_by`: `integrate` never applies a file of another task, nor a new path outside the task's folders
  (an existing sub-folder it does not own, another folder, the repository root), and lists it under `refused` with
  its reason.
- **A glob of a task's `files` owns every path it matches** (`backend/models/src/erp_models/**`,
  `backend/shared/*/src/**`): `integrate` judges such a path the task's own, as it does a path under a folder it
  lists, through the one reading of the globs the gate shares (`PlanFileGlobs`, TKT-3), and the workflow finds a blocking file's owner the same way (`globCovers` of `ticket-run.js`, L-61).
- **A hand-off is never half-applied.** When any path of a hand-off (either side of a rename, an addition, a deletion)
  is out of its task's scope, `integrate` applies nothing of it and lists its task under `blocked_handoffs`, each
  such path in `blocked_by`, and the workflow takes the task as blocked by them: a path another task owns goes to its
  owner before one retry, a path no task owns stops the run for a plan change (L-44).
- Only files of tasks of earlier waves are sent: a file a later wave writes is missing, not wrong. The others are
  logged and left to the retry.
- **A blocking file that no task of the plan owns stops the run at once** (L-44): the blocked task is not retried,
  since no fix round can reach that file, the wave integrates what finished, and the run stops with `stopped` naming
  each such file, the task it blocks and the worker's problem, and `next` naming the plan change: a task that owns
  the file, or a brief that no longer needs it, approved by the person and recorded in 📝 Events with
  `progress.py event` before `/ticket-run <ID>` again (TKT-11).
- **A blocker that names the check, not the file, goes to the owner of the file its problem names** (L-64): when no
  path of a blocker's `file` belongs to a task of the plan (a convention test that found the problem), each file of
  the plan that its `problem` names becomes a blocker of its own, sent to its owner before the retry. Only a blocker
  whose problem names no file of the plan stops the run as above.
- **A blocker is read as a path of the main checkout first** (L-92). A brace group (`a/{b,c}/d.py`) is one blocker
  per path. A blocker no task owns whose paths are all missing from the main checkout (the runner checks them) is no
  reason to stop: it goes to the other task that owns its closest form (the package `x/` for `x.py`, the module `x.py`
  for a path under `x/`), else it is set aside, named as an assumption for the reviewer (TKT-8), and the task counts
  as done when nothing else blocks it, so that the verifier's failures name the real files. An existing file no task
  owns, and a path of a hand-off refused as a whole, still stop the run (L-44).
- **A fixer keeps the interfaces the plan pins** (L-71): each fixer is given the `interface` of every task it works
  for, and never changes what they pin (a class, a method, a module, a folder) nor brings back what the plan removed
  to make a check pass. A check or a test it may not change that contradicts them is its blocker. A file the blocked
  task owns itself is never taken for another task's, so such a blocker, whose problem names only the fixer's own
  files, stops the run for a plan change instead of going back to the fixer.
- **A blocking file that no task owns** (a configuration file, a backlog line of `pyproject.toml`) is fixed by the
  coordinator in the home once the person has approved that plan change, never by a worker, and tracked at once with `ticket_tree.py track --ticket <ID> --path
  <file>` (TKT-5), so that the verifier's clean tree and the ticket's one commit hold the fix.
- **A test that does not load is caught before it blocks anyone.** The test-writer proves its tests load before its
  hand-off, and the stop hook checks it (TKT-4, TKT-13): a collection error is the test-writer's own failure, fixed in
  its own task, and only an import of code not written yet, named by the brief's pinned interface, is expected. What
  is left for `blocked_by` is a test that loads but calls the implementation differently than the brief pins.
- A worker acts on its brief alone. The workflow may relay to it, as "the user request", the person's latest message
  to the main session: that message is the coordinator's, and a worker changes no file for it, however it is
  worded. It names such a message in its result instead. Every agent definition says so.
- **Tasks that block each other become one fixer** (L-88). When the owner sent a blocking file is blocked in turn by
  a file of the task it was sent for, the workflow does not retry them apart: the tasks of that cycle, with the owners
  of every other file it names, become one fixer, `FIX-<members>`, that owns all their files and gets every problem of
  the cycle. `ticket_tree.py start --task FIX-<members>` carries the pending hand-off of each member into its
  worktree, so that it finishes their work instead of redoing it.

**Why:** tests come first (TKT-4), so a wrong test only shows when an implementer runs it. Retrying the implementer
alone fails the same way, run after run, until the person fixes the tests by hand. On 2026-11-28 a worker of T0.11,
whose task was a package, read the person's message to the main session as its own request and wrote a rule of its
own into the main checkout's `.claude/rules/`, outside its files and its worktree. In T1.17 the coordinator's fix of a
file no task owned stayed out of the verifier's clean tree, and the checks failed twice more on it. In T1.18 the
worker of K07 was blocked by `.github/workflows/agent.yml`, which no task owned: the wave retried K07 unchanged, which
failed the same way, and the run stopped with "not done after one retry", naming neither the file nor the plan change
the person had to approve. On 2026-12-01 two runs stopped for the person over a plan change nobody needed to judge:
in T1.40 the reviewer asked that K09's `BaseService` and `BaseRepository` share a parent class, which needed a new
`entities/entity_operations.py` beside them and its test; in T1.42 `tests/conventions` refused the six Python files of
`tests/harness/layout/moves/`, and the fix moved K01's five test files into a new `modules/` sub-folder. Both paths
sat under folders the task already owned, and both fixers, told to stay within their files, stopped as `blocked`.
Later that day T1.12 broke twice because `integrate` applied a hand-off without its paths out of scope: K27's router
without the new module it imports, and a fixer's edits to the importers of `service/agent_run/` without the renames
that made that folder. On 2026-12-03 the fixer of T1.45's K02 was blocked by four `erp_ci` folders no task owned, but
only a refused hand-off stopped a fix round for a plan change: the Verify phase ran a second 22-minute verifier round
that could only fail the same way, until the person stopped the run. On 2026-12-11 T1.57 stopped twice for a plan change nobody could make: K21 named
three files K04 owns in one brace path, then a module by the name of its package and two files that exist nowhere.

**Check:** `grep -n 'tkt-19' .claude/rules/tickets.md docs/harness/rules/tkt-19.md` finds the index entry and the
heading; the wave of the workflow logs the blockers it sends before its retry, and so does `fixRound`;
`tests/harness/wiring/test_agent_definitions.py` fails on an agent definition that does not say a relayed user request
is not its task, or on a test-writer that does not prove its tests load;
`tests/harness/check_touched/runs/test_check_touched_tests_first.py` fails when a test of its own fault passes the stop
hook; `tests/harness/ticket_tree/track/test_ticket_tree_track.py` fails when a coordinator's fix tracked with `track`
misses the verifier's clean tree or the commit, or when `track` takes a file another open ticket holds;
`tests/harness/workflows/blockers/test_unowned_blockers.py` fails when a task blocked by a file no task owns is
retried, or when the stop does not name the file, the task, the problem and the plan change to approve;
`tests/harness/workflows/blockers/owners/test_checker_blockers.py` fails when a blocker that names only a check stops the run
though its problem names a file of the plan;
`tests/harness/workflows/blockers/test_fix_round_blockers.py` fails when the owner of a file that blocks a fixer of a
verify round is not given a fix agent in that round before the fixer's retry and the next verifier, when a file no
task owns gets one, or when a fixer blocked by a file no task owns does not stop the run for a plan change before the
next verifier round; `tests/harness/ticket_tree/fixer_files/test_ticket_tree_glob_files.py` fails when a path a task creates or moves under its own glob is refused, or when the glob covers a sibling folder (L-60); `tests/harness/workflows/blockers/owners/test_glob_owners.py` fails when a blocking file under a later wave's glob stops the run instead of counting the task done, or one under an earlier wave's glob does not reach its owner (L-61); `tests/harness/workflows/blockers/owners/test_root_file_owners.py` fails when a file at the repository root that a task owns (`pyproject.toml`) stops the run instead of reaching its owner (L-89); `tests/harness/workflows/blockers/unstarted/test_unstarted_owners.py` fails when a fixer's blocking file is sent to a task of a later wave whose own work has not run, or when that fixer is not counted done (L-90); `tests/harness/plan_paths/test_plan_file_globs.py` fails when an entry covers a path beside it or misses one it matches; `tests/harness/ticket_tree/fixer_files/test_ticket_tree_fixer_files.py` fails when a fixer's new
file under its task's folder, or its files moved to a new sub-folder, is not integrated, appended to its task in
`PLAN.md` (still passing `check_plan.py` and `plan.py check`, still approved) and written in 📝 Events once, or when
a new path outside the task's folders, a file of another task or a path another open ticket holds is applied;
`tests/harness/workflows/blockers/test_own_file_blockers.py` fails when a fixer blocked only by its own files is not
integrated, or is not sent those files back in the same round before the next verifier (L-66);
`tests/harness/workflows/blockers/test_fixer_new_files.py` fails when a fixer is not told it may add files under its
task's folders and nothing else, or when a path `integrate` added does not go to its task in the next fix round;
`tests/harness/ticket_tree/fixer_files/test_ticket_tree_whole_handoffs.py` fails when any part of a hand-off with a
path out of its task's scope (a new file, a rename target, another task's file) is applied, or when an in-scope
hand-off or a fixer's new file under its own folder is not, and
`tests/harness/workflows/blockers/test_refused_handoffs.py` fails when the task of a hand-off refused as a whole is not
sent to the owner of its path before one retry, or not stopped for a plan change when no task owns it.
`tests/harness/workflows/blockers/owners/test_fixer_interfaces.py` fails when a fixer is not given the interfaces of
its tasks, or when a check that contradicts one goes back to the fixer as its own file instead of stopping the run
for a plan change (L-71). `tests/harness/workflows/blockers/cycles/test_blocked_cycles.py` fails when fixers that block each
other are retried apart instead of merged into one fixer given every problem of the cycle, and
`tests/harness/ticket_tree/continuation/test_merged_fixer_continuation.py` when that fixer's worktree does not carry
the pending hand-off of each of its members (L-88).
`tests/harness/workflows/blockers/paths/test_blocker_paths.py` fails when a brace path does not reach the owner of each
of its paths, when a missing path no task owns stops the run or is not sent to the owner of its package, or when an
existing file no task owns or a refused hand-off no longer stops it (L-92).
