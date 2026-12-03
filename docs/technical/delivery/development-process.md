# Development process

How a change goes from a roadmap ticket to a release, with the Claude Code harness versioned in `.claude/`. The rules
are in [docs/harness/rules/](../../harness/rules/README.md), one page per rule, indexed in
[.claude/rules/tickets.md](../../../.claude/rules/tickets.md), and `CLAUDE.md` sums them up.

## Tracking

- Work follows the roadmap of `docs/specs/00-vision/roadmap/phases/`: phases P0 to P11, each made of epics and
  tickets. A ticket's ID is `T<phase>.<nn>` (`T2.04`), an epic's `E<phase>.<n>`, a phase's `P<n>`; the prerequisites
  of each ticket are in `phases/gantt/ticket-graph.json`.
- The GitHub project **SimpleERP roadmap** mirrors it (TKT-17): one issue per phase, epic and ticket, the tickets as
  sub-issues of their epic and the epics of their phase, one milestone per phase, a **Blocked by** link per
  prerequisite. `python3 .claude/scripts/github/board.py bootstrap` creates them once.
- Every ticket sits in one column: 📥 Backlog (a prerequisite is open), ✅ Ready, 📝 Planned, 🔄 Running, 👀 In review,
  🏁 Done. The workflows move the cards; `/board` shows the board in the terminal, and the Claude Code status line the
  open tickets and the counts.
- **Customer issues** are the only issues outside the roadmap: a customer's request, from the issue forms or brought
  by the DevOps agents (F25), is labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`. One created by an agent
  carries `needs-maintainer-approval` and stays in Backlog until a maintainer removes the label. The workflow
  `.github/workflows/approval-guard.yml` and its script `.github/scripts/agents/approval_guard.py` enforce it
  ([D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md),
  [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)): when anyone
  but a repository maintainer (U47, a collaborator with the admin or maintain role,
  [D452](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)) removes the label, the guard
  puts it back and reports it in a comment on the issue and in the job summary, and the Apps of the agents and of the
  intake are never maintainers. While the label is on, any card moved out of 📥 Backlog is moved back. The guard runs on
  the label events, on the `projects_v2_item` event forwarded as a `repository_dispatch`, and on a sweep every hour (a sweep every 5 minutes would use up the 2,000 free minutes a month of a private repository). Only a status move that no event reports waits for the sweep.
  It needs the secret `PROJECT_TOKEN` to reach the board, and fails with a message naming it when the secret is missing.
  The decisions are [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md) and
  [UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md).
- A ticket's working folder `docs/tickets/<ID>/` holds `TICKET.md`, `PLAN.md`, `PROGRESS.md` (events, timings and
  tokens), then `EXPLAIN.md`, `IMPLEMENTATION.md`, `REVIEW.md` and `tests-evidences/` (TKT-1).

## A ticket's life

```mermaid
flowchart TD
    A[Roadmap ticket, ✅ Ready] --> B["/ticket-plan: TICKET.md, task graph in PLAN.md, 📝 Planned"]
    B -->|"the person: **Plan:** 🟢 Approved"| C["/ticket-run: start rule checked, 🔄 Running"]
    C --> D["parallel waves in worktrees: tests first, then code, handed off uncommitted"]
    D --> E[integration on feature/tickets, checks, review, EXPLAIN.md and IMPLEMENTATION.md]
    E -->|"the person reviews the code: **Push:** 🟢 Approved"| F["one commit, pushed with its pull request to develop, 👀 In review"]
    F -->|"every check passed"| G["automerge merges it, the issue closes, 🏁 Done"]
```

- **Plan** (TKT-2, TKT-3, TKT-4): `TICKET.md` states what to deliver and how it is accepted, from the specifications
  only, every link resolving. `PLAN.md` splits the work into tasks that run in parallel as much as possible. Nothing is
  built before the person approves the plan.
- **Run** (TKT-5, TKT-16): every worker runs in its own worktree and hands its changes off uncommitted. Every running
  ticket lives in the main checkout, on the shared branch `feature/tickets`, and owns only its own files. The start
  rule lets a ticket run once its prerequisites are done and no open ticket changes the same service, front end or
  package. `/ticket-run <ID> --force` starts anyway, on the person's decision.
- **Done** (TKT-6, TKT-12, TKT-14): the checks pass, the review converges, and `EXPLAIN.md` and `IMPLEMENTATION.md`
  explain the work and its choices. A ticket that changes a front end lists its screens and has its Playwright tests
  (TKT-21).
- **Push** (TKT-18, TKT-15): nothing is committed or pushed before the person has reviewed the code. The ticket is then
  one commit on `feature/tickets`, with its own `Closes #<issue>`, and its pull request to `develop` is merged by
  `automerge.yml` once every check passed.
- **Groups** (TKT-20): `/issue-plan <refs>` plans an issue with its child issues, or a group of tickets, epics and
  phases, in one go; the person approves the group once; `/issue-run <refs>` runs it as fast as the start rule
  allows.
- **Progress** (TKT-9, TKT-10): a report every 2 minutes while a ticket workflow runs, and the time and tokens of
  every step in `PROGRESS.md`.
- **Release** (TKT-26): `/release` starts `release.yml` on `develop`; the release reaches `master` by itself
  ([CI/CD and stages](ci-cd-and-stages.md#releases)).

## Agent team (CI mode)

The DevOps agent team of [FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
builds an approved ticket in the CI, one role at a time in parallel ([D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)):

- `.claude/scripts/team/worker_worktrees.py` gives each working role one worktree and one local `team/<ID>/<role>`
  branch, all from the contract's starting commit, never from the latest head (BR-F25-24, UC-F25-31).
- `.claude/scripts/team/worker_checks.py` records each check a worker runs, with its command, exit code and commit
  (UC-F25-32, BR-F25-25).
- `.claude/scripts/team/worker_handoff.py` submits a worker's handoff and checks it. Each handoff is **Accepted**,
  **Refused** or **Blocked** (BR-F25-25); only the Accepted handoffs are listed for integration, which is built in
  T1.13.

The local `/ticket-run` is a different path: it keeps its hand-offs uncommitted in the main checkout (TKT-5), and TKT-30
holds the rule that a phase ends with its efficiency report.

## Rules

| File | IDs | About |
|---|---|---|
| `AGENT.md` | | How code is written: layout, layers, file shape, typing, naming, docstrings, exceptions, logging, models, tests |
| `.claude/rules/tickets.md` | TKT | The index of the ticket rules, loaded into every session: one entry per rule |
| `docs/harness/rules/tkt-<n>.md` | TKT | Each rule in full: tickets, plans, worktrees, done, models and cost, reviews, GitFlow, the board, releases |
| `.claude/rules/enforcement.json` | | What enforces each rule, more than a reading alone (TKT-22) |

**A gap found in the harness is closed with three things:** the fix, a test that fails without it, and the rule that
makes it a gap, with its enforcers.

## Hooks

| Event | Hook | Does |
|---|---|---|
| PreToolUse (Bash) | `.claude/hooks/guard_git.py` | Refuses `--no-verify`, a rebase, reset or forced push of `develop` or `master`, and asks before a push to them or a release |
| PreToolUse (Edit, Write, MultiEdit, NotebookEdit) | `.claude/hooks/guard_ownership.py` | In a team worker's worktree, refuses a write outside its role's files and records it as a blocker (BR-F25-22) |
| PostToolUse (Edit, Write) | `.claude/hooks/format_edited.py` | Formats only the edited file, with the formatter of its language (TKT-13) |
| SubagentStop | `.claude/hooks/check_touched.py` | Runs, in a worker's worktree, the checks of the layers its task touched (TKT-13) |
| SessionStart | `.claude/hooks/session/sync_branches.py` | Starts `tickets.py sync` in the background: fetch, prune the 🧹 branches and unused worker worktrees after a backup, rebase the 🌱 live ones onto `origin/develop` (TKT-25) |
| git pre-commit, commit-msg, pre-push | `.githooks/` | Refuse a commit or push on `develop` or `master`, a branch outside GitFlow and a ticket commit without its ID (TKT-15). The pre-commit hook then formats the staged Python files and redraws the stale graphs above them (`tidy_staged.py`, TKT-13). The agent team's `team/<ID>/<role>` branches are local: no script of `.claude/scripts/team/` pushes them |

Last reviewed: 2026-11-28 (T1.10)
