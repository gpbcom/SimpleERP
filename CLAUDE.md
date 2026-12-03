# CLAUDE.md

@AGENT.md

## Class layout

- **Async methods MUST always be declared after the sync methods**, within each banner section of a class: under
  "Internal Helpers Methods", the sync helpers then the async helpers; under "Publicly Exposed Methods", the sync
  public methods then the async ones (`AGENT.md`, "File shape"). `tests/conventions/` fails on a sync method declared
  after an async one of the same section.

## Layout

The repository layout is decided in D576 and written in `AGENT.md`, "Layout" and "Mono-repo". The transition is over,
and no code reads the old layout: the back-end services are in `backend/<service>/`, once in `backend/services/<service>`.

## The harness

SimpleERP is an open-source, self-hosted, AI-native ERP (see `README.md`). Its Claude Code harness is versioned with
the code, in `.claude/`.

- **Rules:** the TKT rules are indexed in `.claude/rules/tickets.md`, which every session loads: one entry per rule,
  its statement and its page. **Each rule's full text (Rule, Why, Check) is its page `docs/harness/rules/tkt-<n>.md`:
  read it before you act on the rule or change it.** Every rule names its enforcers in
  `.claude/rules/enforcement.json`. **A gap found in the harness is closed with the fix, a test that fails without
  it, and the rule with its enforcers** (TKT-22).
- **Specifications:** `docs/specs/`, in SimpleERP's own format: one page per item, each with its ID, in the shape of
  its template in `docs/specs/_templates/`. Features `02-functional/fNN-*/` (use cases, screens, business rules, data,
  flows), technical capabilities `03-technical/tNN-*/`, non-functional `05-non-functional/`, decisions
  `06-decisions/`, sectors `08-sectors/`, HTML mock-ups of every screen state in `04-ux/mockups/`. Design pages are in
  `docs/technical/`. A ticket states nothing the specifications or the roadmap do not state (TKT-8).
- **Roadmap:** `docs/specs/00-vision/roadmap/phases/`, one page per phase (P0 to P11) with its epics, sprints and
  tickets, and the ticket graph in `phases/gantt/ticket-graph.json`.
- **Tickets:** the roadmap's tickets, IDs `T<phase>.<nn>` (`T2.04`), are worked by an agent graph under the TKT
  rules. `/ticket-plan <ID>` writes `TICKET.md` and `PLAN.md`, then stops for the person's approval (TKT-3);
  `/ticket-run <ID>` runs the plan, then stops for the person's code review (TKT-18); the next run commits it once
  and opens its pull request to `develop` (TKT-5, TKT-15). Several run at once in the main checkout, on
  `feature/tickets`, under the start rule (TKT-16); `/issue-plan` and `/issue-run` take a group (TKT-20).
- **Commands:** `python3 .claude/scripts/tickets/tickets.py list|prune|branches|sync|setup` (open tickets, cleanup,
  branch verdicts, pruning and rebasing, the git hooks once per clone), `/board` (TKT-17), `/release` (TKT-26), and
  `python3 .claude/scripts/github/publish.py --title "<title>" --body-file <file>` to push a branch with its
  `automerge` pull request (TKT-28).
- **Progress every 2 minutes** (TKT-9): when a ticket workflow starts, arm the Monitor tool with
  `python3 .claude/scripts/reports/progress.py watch --every 120 --run <run id>` and relay each report in full.
- **Customer issues:** the only issues outside the roadmap. A customer's request is labelled `USER-FEATURE-REQUEST` or
  `USER-REPORTED-BUG` (issue forms of `.github/ISSUE_TEMPLATE/`); one created by an agent carries
  `needs-maintainer-approval` and stays in Backlog until a maintainer removes it.
- **GitFlow** (TKT-15, TKT-25, TKT-28): the repository is `gpbcom/SimpleERP`; `develop` and `master` change only
  through pull requests. No commit is made outside the harness unless the person asks; once committed, a branch is
  pushed with automerge without asking; a release and a push to `develop` or `master` still ask.
- **Harness code** (TKT-33): the harness's Python follows `AGENT.md` like the packages (`AGENT.md`, "Harness
  code"): classes in `erp_harness`, thin command files, the backlog in `pyproject.toml`'s per-file ignores.
- **Agents:** `.claude/agents/` (planner and reviewer on opus, workers on sonnet, mechanical work on haiku, TKT-7);
  workflows in `.claude/workflows/`. Clean up after yourself (TKT-27), and write every README like the root one
  (TKT-29, the `readme` skill).
