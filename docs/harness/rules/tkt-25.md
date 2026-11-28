# <a id="tkt-25"></a>TKT-25: A branch lives as long as its work

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-25).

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
pre-push hook refuses deleting them) pass; `grep -n 'tkt-25' .claude/rules/tickets.md docs/harness/rules/tkt-25.md`
finds the index entry and the heading.
