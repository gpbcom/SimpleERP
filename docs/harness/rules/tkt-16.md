# <a id="tkt-16"></a>TKT-16: Several tickets at once

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-16).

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
    changing the same files. An area is a folder of the layout (`backend/services/<service>`, or `backend/<service>`
    holding a `Dockerfile` in the layout of D576, both found while the services move, `backend/shared/<lib>`,
    `backend/models`, `frontend/<app>`, `frontend/portals/<portal>`, `frontend/packages/<pkg>`, `plugins/<plugin>`,
    `sdk`, `infra/<x>`, `packs/<x>`, `tests/<x>`, `.claude`, `.github`, `docs`), or the bare name of a service or front
    end the graph names (`customers` for `backend/customers`); an area the layout does not know locks
    everything (`*`). **The area of a file of `erp_models` is the areas of the packages that import it**: a plan
    file under `backend/models/src/erp_models/` adds to the ticket's areas those of its importers, as
    `backend/models/importers.yaml` lists them (D576); a module the map does not list yet adds none, the ticket's
    own areas from the graph covering it;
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
    ticket that shares one of its areas or plan files waits for it, as for an open ticket, in `check` too.

  **`check`, `next`, `resolve` and `watch` take one decision**, `StartRule.problems`: an approved ticket may start in
  a group exactly when `check` lets it start and no earlier ticket of the group that may start changes one of its
  areas or plan files. That one is held back with a note (`note: <ID> waits for <other>, which starts now and
  changes ...`), and `watch` prints `▶️ CAN START` only for the tickets `next` returns.

  `/ticket-run <ID> --force` starts anyway, on the person's decision, and logs the problems in `PROGRESS.md`. The verdict is the
  exit code of `tickets.py check`, reported unchanged by the `runner` agent: no agent judges the start rule.
- The checks of each ticket also count, in `structure with open tickets`, the Python files of every source and test
  folder on `HEAD` plus every open ticket's recorded files, and fail, on this ticket's files, when a folder it shares
  with another open ticket goes over the folder limit of `AGENT.md`: each ticket's clean tree holds only its own files,
  so two tickets that each stay within the limit would otherwise break it together, unseen until CI. The worker's stop
  hook runs the same count, and sends back a task that changes a file another open ticket owns, before `integrate`
  refuses it (TKT-13).
- **One end-to-end step at a time on the machine.** The end-to-end step of `checks.py` (TKT-6: `compose up`,
  Playwright, `compose down` and the removal of its images) runs under `fcntl.flock` on
  `<git common dir>/erp/locks/e2e.lock`, which every checkout, worktree and clean tree of the repository shares: two
  tickets' checks run theirs one after the other. The waiting checks log every minute who holds it (its process,
  ticket and start time, written in the file), and the kernel releases the lock when its holder dies, so it never
  deadlocks. Outside a repository the step runs without it, with a warning (TKT-24).
- `finish` commits the lock files rebuilt from the ticket's own files, never the shared checkout's (TKT-5).
- **The derived files belong to no ticket**: `backend/models/importers.yaml` (written by `python3
  .github/scripts/models/importers.py write`) and the graph (`.graphify/`) of each container folder, a folder whose
  README sits above other READMEs and that holds no project of its own (`backend`, `backend/shared`, `frontend`,
  `frontend/packages`, `infra`, `packs`...). No plan holds them, so they lock nothing; `ticket_tree.py integrate`
  never applies nor records them from a hand-off, and writes them again in the shared checkout once the hand-offs
  are in (`derived`); `checks.py` writes them again in its clean tree before the checks, and `finish` commits them
  written from the ticket's own files, as it does the lock files; `follow-develop` takes `develop`'s version of one
  both changed, then writes it again. A container's README text stays a file of the ticket that changes it.
- **The shared branch follows `develop` while tickets run.** When `develop` already holds every commit of
  `feature/tickets` (the tickets committed on it are merged), `python3 .claude/scripts/tickets/ticket_tree.py
  follow-develop --ticket <ID>` moves the branch to `origin/develop`, so a harness fix merged on `develop` reaches the
  running tickets. Their uncommitted work stays: a file only `develop` changed is updated, a file both changed gets a
  three-way merge, and nothing changes at all when one of them conflicts. **The main checkout then matches the new
  branch for every path `develop` deleted or moved away**: both paths of a moved file count (`git diff
  --no-renames`), so the old path is removed with the stale `__pycache__` bytecode of a removed Python file and the
  folders left empty, and the output lists them (`removed`, `cleaned`). A running ticket's own uncommitted file is
  never touched: a ticket's new file in such a folder stays, a moved file a ticket changed conflicts, and a file a
  ticket moved is never brought back. While the branch cannot move, `checks.py` still checks each ticket's own
  changes merged onto `origin/develop`, as CI will (TKT-6).
- `python3 .claude/scripts/tickets/tickets.py list` shows the open tickets and the files each owns; `prune` removes the
  worktrees of tickets started before this rule once they are merged, and puts the main checkout back on `develop`
  once no ticket is open and `feature/tickets` is merged. VS Code's Source Control shows the uncommitted work of every
  running ticket at once, in the one checkout.
- At most 8 agents run per ticket (TKT-4); the person keeps the number of tickets open to what they can review
  ([⛓️ Parallel plan](../../specs/00-vision/roadmap/phases/parallel-plan.md)).

**Why:** most tickets do not need each other ([⛓️ Parallel plan](../../specs/00-vision/roadmap/phases/parallel-plan.md)):
running them one at a time leaves the agents idle while the person reviews. Area locks keep two tickets from changing
the same code, so their pull requests merge without conflicts. In P0, T0.09, T0.10 and T0.12 each added a library at
once: the shared `uv.lock` held all three, which none could commit, and T0.03, T0.05, T0.09, T0.10 and T0.12 stopped
on review findings about it (LV-P0-02 of [the P0 report](../../tickets/HARNESS-EFFICIENCY-P0.md)). After #942,
`follow-develop` left in the main checkout the old paths of the files moved out of `api/http/` (a rename named only
its new path), untracked leftovers that confused the hooks, the scanners and later runs. And `next` held T1.15 back
while `check` let it start, since `check` did not count a run at its gate and `watch` offered two tickets of one area
where `next` returned one: the coordinator started it on `check`'s word. The layout refactor of D576 (T1.37 to T1.44)
moves the services to `backend/<service>/` and every model into `erp_models`, while tickets keep running: the start
rule must find a service in both layouts, and once every package's models sit in one library, a change to one model
reaches the packages that import it, which the areas of the graph alone do not say. Every ticket that changes code
also makes `importers.yaml` and the graphs of the folders above it stale: held by the tickets, these few files would
put every ticket of the shared checkout behind one file lock. On 2026-12-01 two end-to-end steps of T1.40 ran at
once on one machine of 22 cores and 30 GiB: the load reached about 90 with under 3 GiB free, and 33 Playwright tests
failed on timeouts only, which the fixers then tried to get past by editing the tests.

**Check:** the tests of `tests/harness/tickets/` and `tests/harness/ticket_tree/` pass, among them
`tests/harness/tickets/file_lock/test_tickets_file_lock_lock_files.py` (a manifest holds its lock file),
`tests/harness/checks/gaps/test_checks_structure_across_tickets.py` and
`tests/harness/check_touched/runs/test_check_touched_open_tickets.py` (the folder limit across tickets, in the verifier
and in the worker), `tests/harness/checks/e2e_load/test_checks_e2e_lock.py` (the whole end-to-end step holds the lock
in git's common directory, a second step waits for the first and says so, a killed holder releases it),
`tests/harness/ticket_tree/test_ticket_tree_follow_develop.py` (nothing `develop` deleted or
moved stays behind, a ticket's own files untouched),
`tests/harness/tickets/start_rule/test_tickets_next_agrees_with_check.py` (`next`, `watch` and `check` agree on every
ticket of a fixture graph and of the real ticket graph), `tests/harness/tickets/file_lock/test_tickets_file_lock_derived.py`
(a model module locks the areas of its importers, a derived file holds no plan, a service folder of either layout holds
`uv.lock`), `tests/harness/ticket_tree/derived/test_ticket_tree_derived.py` (`integrate`, `finish` and
`follow-develop` on a derived file), `tests/harness/layout/` (both layouts, the importers' areas, the container
folders) and `tests/ci/models/test_model_importers.py` (`importers.yaml` matches the imports).
