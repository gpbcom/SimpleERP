# <a id="tkt-7"></a>TKT-7: Models and cost (balanced tier)

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-7).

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
  rule, the planner facts, the writing of `PLAN.md`, `ticket_tree.py prepare` and `integrate`, the documents check,
  the timings) goes to the `runner`, and **all the commands of one gate go in one runner step**: each between its `ERP_STEP=<name>` and
  `ERP_EXIT_CODE=<name>:<code>` lines, its verdict its own exit code, never the runner's reading (L-31, L-40). A
  command that needs others to pass first is guarded in the shell (`prepare` runs only when the status, the plan check
  and the start rule passed). The run gate is one runner step instead of a scribe, two runners and an integrator.
  **A step runs from the repository root** unless it names its own folder, and nothing runs outside a repository.
- **A runner step that reports nothing is retried once and never read as a verdict.** When the runner returns no
  result, an empty output, or lines without the marks of the steps the shell ran, `runSteps` gives the same command
  line to the same runner once more; silent again, the step is reported as not run (the gate stops with "The gate's
  runner returned no output twice"), never as a failed check such as "Plan not approved".
- **A gate prints only what it reads.** The run gate runs `ticket_tree.py status --brief` and `prepare --brief`: the
  integrated tasks, the home and the tree, with the number of the ticket's own files (`path_count`) instead of their
  list. Every other caller keeps the full output.
- **What a gate prints must stay small enough for the runner to relay whole.** `plan.py outline` leaves out the fields
  the gate never reads (`brief`, `done_when` and the pinned `interface`, which the brief already holds): a plan of 30
  tasks with long interfaces prints under 4,000 bytes. A runner that cannot relay its output ends without a result.
- **The sonnet integrator is called only when `ticket_tree.py integrate` stops** (a conflict to resolve by hand, or any
  other refusal), with what it printed, and for `finish`. A wave that applies cleanly is integrated by the runner.
- The planner has 80 turns: its facts are gathered before it runs (TKT-3), so it reads only the code the ticket
  changes, several files a turn, and it stops reading by turn 70 to return its graph.
- **Every agent is told its own turn limit** (L-82): its file ends with "you have at most N turns", N its `maxTurns`,
  and asks it to hand off its work and return its result before it reaches the limit. An agent that reaches it
  anyway shows `🧱 capped at N turns` in the watch and the timings (TKT-9, TKT-10, L-81).
- **An effort level changes only on a measured comparison, on live tickets, one role at a time** (L-83). No level is
  changed by a sweep that runs the same tickets again at several levels:
  1. change one role's level, in its agent file and in the table above, on a `feature/harness-*` branch whose pull
     request states the number of tickets the level is kept for;
  2. keep it for that number of tickets, with no other role's model, effort or `maxTurns` changed meanwhile;
  3. compare with `python3 .claude/scripts/reports/efficiency.py effort --phase P<n>` (one `--phase` per phase the
     tickets ran in): the role's row at the old level against its row at the new one, on the runs, the median tokens,
     the median and largest turns, the agents capped, those that ended without their result and the check or review
     rounds that failed. The timings record each step's level, from its transcript or else its agent file (TKT-10);
  4. record the decision, kept or reverted, with the two rows, in the table of effort decisions below, on a
     `feature/harness-*` branch;
  5. **no level changes without that comparison**, and a level that was reverted is not tried again without a new
     reason recorded beside it.

- **Every CI agent route sets its effort level, from the tier of its model above** (L-84): `.github/workflows/agent.yml`
  takes a required `effort` input and passes it as `--effort` beside `--model`, and each workflow that calls it sets
  `high` for an opus route, `medium` for a sonnet route and `low` for a haiku route (`agent-check.yml` lets the person
  pick it with the model). `agent_run_report.py` records the level beside the run's turns and cost, so the routes are
  compared level by level, under the same protocol, before a route's level changes.

**Effort decisions:**

| Date | Role | From | To | Tickets | Figures (`efficiency.py effort`) | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-09 | every role | | | | none measured yet: the levels above are the ones the audit found (`docs/tickets/HARNESS-AUDIT.md`, finding 1) | kept until measured |

**Why:** cost grows with the number of agents and the size of their context; quality matters most at the plan and
the review. In P0 (`docs/tickets/HARNESS-EFFICIENCY-P0.md`, LV-P0-04 and LV-P0-05) the runner took 404 steps and
36.64M tokens, at least 35k a step for one command, and the integrator 302 steps and 47.98M sonnet tokens of which
0.05 % was output: it mostly ran one command that needed no model. In T1.19 the outline printed every task's pinned interface, 33 KB of which 27.7 KB were interfaces, and the runner
ended without a result twice. In T1.17 the gate printed the list of the ticket's
90 files twice, from `status` and `prepare`, some 40 KB that overflowed the runner. In T1.39 the gate's runner
returned `{"exit_code": 0, "output": []}` and the run stopped on "Plan not approved (no status line)" although the
plan was approved: a relaunch passed the same gate. On 2026-12-08 the re-plans of T1.29 and T1.30, on the devops
service grown by T1.26 and T1.47, used up the planner's 40 turns while still reading and returned no graph (L-75). The same day T1.30's plan checks ran in
`docs/tickets/T1.30/`, where the session had been left, and found no script (L-77). The harness audit of 2026-12-09
(`docs/tickets/HARNESS-AUDIT.md`, findings 1 and 3) found that the effort levels dated from the previous generation of
models with no measurement on 5.5, that no report could compare two levels of one role (L-83), and that no agent but
the planner was told its turn limit (L-82), and that the CI agent routes set no effort level, running at whatever
default Claude Code applies, with no record of it (L-84).

**Check:** the token use per agent is logged in `PROGRESS.md` from the workflow's report. The tests of
`tests/harness/workflows/` pass: the batched steps keep each exit code and skip a guarded step after a failure
(`test_batched_steps.py`), a step without its own folder runs from the repository root and nothing runs outside a
repository (`test_batched_steps.py`), the run gate is one runner step and the integrator is called only on a conflict
(`test_run_gate_and_integration.py`), each run under node with stand-in agents, and the gate's `status` and
`prepare`, as `ticket-run.js` writes them, print under 2,000 bytes for a ticket of 90 files and still give the
integrated tasks, the home and the tree (`gate_output/test_gate_output_size.py`), and the outline of a plan with long interfaces holds only the keys the gate
reads and stays under 4,000 bytes, and the outline of 44 tasks and 300 long paths stays under the runner's 30,000-character limit because `plan.py outline` groups each task's files by folder (`tests/harness/plan/test_plan_outline.py`), which `ticket-run.js` expands again (`tests/harness/workflows/gate_output/test_grouped_outline.py`). The planner's turn limit is the one this page states, in its file and its prompt, and leaves it room to
return its graph (`tests/harness/wiring/test_agent_definitions.py`). A runner step that reports nothing is
retried once and never read as a verdict, in both workflows
(`tests/harness/workflows/unreported/test_unreported_runner_steps.py`). Every agent is told the `maxTurns` of its
file, once, and this page states the protocol that changes an effort level (`tests/harness/wiring/test_agent_definitions.py`);
`efficiency.py effort` gives every role at every level its runs, tokens, turns, agents capped or unfinished and
failed rounds (`tests/harness/efficiency/turns/test_efficiency_turns.py`). `agent.yml` requires the effort and passes
it after the model, every caller sets its model's tier, and the run report records it
(`tests/ci/workflows/agent/test_agent_effort.py`, `tests/ci/agent_run_report/test_agent_run_report.py`).
