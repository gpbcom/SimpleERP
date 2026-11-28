# <a id="tkt-13"></a>TKT-13: Hooks format and check before hand-back

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-13).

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
    `.github/scripts/changes/detect_changes.py` selects (the repository tests, the services and packages, every front end a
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
report](../../tickets/HARNESS-EFFICIENCY-P0.md)).

**Check:** the tests of `tests/harness/check_touched/` pass: the selection (`test_check_touched_selection.py`,
`test_check_touched_layout.py`), the clean tree, the loads of tests written first and the open tickets (`runs/`);
`grep -n 'tkt-13' .claude/rules/tickets.md docs/harness/rules/tkt-13.md` finds the index entry and the heading.
