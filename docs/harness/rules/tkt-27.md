# <a id="tkt-27"></a>TKT-27: The harness cleans up after itself

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-27).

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
`grep -n 'tkt-27' .claude/rules/tickets.md docs/harness/rules/tkt-27.md` finds the index entry and the heading.
