# 🔎 Harness audit: the ticket harness against the 5.5 models

> [!NOTE]
> Audit of 2026-12-09, made with `/claude-api harness-audit`. It read code, rule pages, lessons and the P0 efficiency
> report. It ran no code and called no model, so **no change below has been measured yet**: each one is a hypothesis
> to test before it is relied on.

## 📑 Table of contents

- [Scope and assumptions](#scope-and-assumptions)
- [Summary](#summary)
- [Inventory](#inventory)
- [Findings](#findings)
- [What stays](#what-stays)
- [Proposed diff](#proposed-diff)
- [How to test the changes](#how-to-test-the-changes)
- [Improvements applied](#improvements-applied)

## Scope and assumptions

- **Audited:**
  - the agent definitions of `.claude/agents/`;
  - the two workflows of `.claude/workflows/`;
  - the hooks of `.claude/hooks/` and their classes in `erp_harness/hooks/`;
  - the reusable CI agent workflow `.github/workflows/agent.yml` and the workflows that call it;
  - the limits and models of `qa/`.
- **Target models:** the `opus`, `sonnet` and `haiku` aliases are taken to resolve to Claude Opus 5.5, Claude Sonnet
  5.5 and Claude Haiku 5.5; the CI routes name those models explicitly. The QA research agent runs on Claude Fable 5.2
  and was audited for its limits only. No route calls another provider.
- **No git history:** `.git/config` sets `extensions.worktreeconfig`, with which git can read another configuration
  file, so the audit read no git history. Where a component's origin is known, it comes from code comments, the rule
  pages (`docs/harness/rules/`) and `docs/tickets/LESSONS.md`.
- **Logs and transcripts:** the harness logs token use by billing class
  (`.claude/scripts/erp_harness/reports/progress/transcripts/transcript_reader.py:33-36`); the counts below come from
  [HARNESS-EFFICIENCY-P0.md](HARNESS-EFFICIENCY-P0.md). The repository keeps no transcripts, and those under
  `~/.claude` were not read.
- **Not read:** `.claude/settings.json`, so the events each hook is registered on were not checked. Env, credential
  and key files, coding agents' settings files and MCP server entries were not audited, and any search match in them
  was discarded, so check any setting or model ID kept only there.
- **Prompt text** is out of scope: `/claude-api prompt-audit` covers it.

## Summary

The harness suits the 5.5 models well. Its controls are deterministic code (the check hooks, `checks.py`, the git,
ownership and role guards), it records token use by billing class, and CI and the QA fleet record a limit that was
hit as its own stop reason. Three points are worth acting on:

1. **Ticket-run agents can stop on their turn limit without anyone knowing.** Every agent definition has a
   `maxTurns` limit that the agent is never told. An agent that ends without a result is recorded as "ended without
   its result (most often out of context)". L-62's fixer worked for hours and stopped at about 180k to 210k tokens:
   that fits the 80-turn limit as well as a full context, and the harness records neither.
2. **Each role's effort level dates from the previous generation of models (TKT-7)**, with no measurement on 5.5
   recorded. Claude Opus 5.5 thinks more per turn than Claude Opus 5 at the same level, which matters for the planner
   and the reviewer at `high`. Claude Haiku 5.5 at `low`, with a long prompt, is more likely to stop early or skip a
   check, which matters for the verifier and the doc-writer.
3. **The CI agent routes set no effort level at all.** The `claude_args` of `agent.yml` pass the model, the turn limit
   and the budget, but no effort, so the Claude Opus 5.5 and Claude Sonnet 5.5 routes run at whatever default Claude
   Code applies, and no record says which.

| Group | Findings |
| --- | --- |
| H1: safeguards the model no longer needs | 0 |
| H2: per-model settings | 0 |
| H3: mechanics that break on newer models | 4 |
| H4: problems on any model | 1 (shared with the turn-limit finding) |
| Group 4: request settings and architecture | 1 |

## Inventory

- **Workflow loops:** at most 8 agents at once (TKT-4 and the owner's rule to spare CPU and RAM); at most 2 fix rounds
  after the checks and after the review (TKT-12); one retry of a task that ended without its result (L-62); two
  attempts of a command step whose output came back incomplete (`.claude/workflows/ticket-run.js:167`).
- **Per-agent limits:** `maxTurns` from 4 (runner) to 80 (workers and planner); effort `high` on opus, `medium` on
  sonnet, `low` on haiku (line 6 of each `.claude/agents/*.md`).
- **Tools:** the workers have no tool to start other agents; the runner has Bash only; the planner is read-only. The
  workflow scripts cannot run commands, so the runner agent runs them.
- **Injected text:** `check_touched` sends failures back to the worker at most twice; `format_edited` writes to stderr
  only, which the model never sees; the guards' refusals give the reason and the route that is allowed. Nothing is
  added to every tool result.
- **Context management:** Claude Code's own; the harness edits no conversation history.
- **Session start:** `.claude/hooks/session/sync_branches.py` starts `tickets.py sync` in the background. Running it
  again does no harm: it takes a machine-wide lock, runs detached and only appends to its log.
- **Review stages:** the verifier (haiku) runs the deterministic `checks.py`; the reviewer (opus) checks the diff
  against TICKET.md's acceptance criteria and keeps blocking findings apart from follow-ups.
- **CI:** limits on turns, budget and job time; `agent_run_report.py` records `turn_limit`, `budget` and `timeout` as
  separate stop reasons.
- **QA fleet:** turn, token and time limits enforced in code and recorded as separate stop reasons; models Fable 5.2,
  Opus 5.5, Sonnet 5.5 and Haiku 5.5 (`qa/config/models.yaml`).

## Findings

### 1. 🟣 Effort per role carried over, with no measurement on 5.5 (High · measure)

- **Where:**
  - `high`: `planner.md:6`, `reviewer.md:6`, `efficiency-analyst.md:6`;
  - `medium`: `implementer.md:6`, `test-writer.md:6`, `frontend-implementer.md:6`, `integrator.md:6`,
    `explainer.md:6`, `ticket-writer.md:6`;
  - `low`: `runner.md:6`, `scribe.md:6`, `verifier.md:6`, `doc-writer.md:6` (all in `.claude/agents/`).
- **Assumption:** an effort level means the same amount of thinking on every model generation.
- **Set for:** TKT-7's balanced tier, which records no model version and no measurement.
- **Why it matters:**
  - **Claude Opus 5.5:** its levels no longer match Claude Opus 5's one for one, and at a given level it thinks more
    per turn. The guidance is to start at `medium` and test the levels either side.
  - **Claude Sonnet 5.5:** `medium` is the recommended start for agentic coding, so the workers already sit there;
    the level still needs measuring.
  - **Claude Haiku 5.5:** at `low`, in long agent prompts, it is more likely to skip a search, stop early or skip a
    check. The verifier's prompt is 62 lines long and it decides which task owns each failure.
- **To measure:** for each role, effort against cost per completed task and the failure rate of the check rounds.
  The P0 efficiency report already gives tokens by kind of agent, so it is the baseline. No value is proposed before
  that measurement.
- **Status:** the measurement is set up ([L-83](LESSONS.md#l-83)): each step of the timings records its effort level,
  `efficiency.py effort` compares every role at every level, and TKT-7 states the protocol. The owner chose to measure
  on live tickets, one role's level changed at a time, instead of the sweep of the fixed ticket set below, so no level
  has changed yet. See [Improvements applied](#improvements-applied).

### 2. 🟣 CI agent routes set no effort level (High · measure)

- **Where:** `.github/workflows/agent.yml:193-201`, called with `claude-opus-5-5` by `bug.yml`, `spec-checks.yml`,
  `agent-fix.yml`, `feature-study.yml` and others, with `opus` by `work-contract.yml`, and with `claude-sonnet-5-5` by
  `revisions.yml`.
- **Why it matters:** the Claude Opus 5.5 guidance says to set effort explicitly, since the API default is now
  `medium`, a level lower than before. Claude Code may apply a default of its own, and the run report does not record
  which level ran.
- **To measure:** record the effort level in `.github/scripts/erp_ci/agents/agent_run_report.py`, then compare levels
  for each route on cost and turns per completed run. Check the name of Claude Code's effort option against the pinned
  `claude-code-action` v1.0.295 before using it: this audit did not verify it.
- **Status:** applied ([L-84](LESSONS.md#l-84)): every route sets the level of its model's TKT-7 tier, and the run
  report records it. The pinned action installs Claude Code 2.1.337 (`src/entrypoints/run.ts` of v1.0.295), whose
  binary carries `--effort <level>` with `low`, `medium`, `high`, `xhigh` and `max`: checked in the published package,
  not by a CI run. The levels are compared per route on the run reports before any one changes (TKT-7). See
  [Improvements applied](#improvements-applied).

### 3. 🟡 Turn limits hidden from the agents, and runs that hit them mislabelled (Medium · measure and rewrite)

- **Where:** the `maxTurns` lines (`implementer.md:9` and the others); `.claude/workflows/ticket-run.js:303`
  (`UNFINISHED`), `:621` (the retry prompt) and `:726` (the stop message).
- **Assumptions:** a task always fits in its turn limit; an agent that returns no result has run out of context.
- **Set for:** unknown. No comment or rule page explains the values, and nothing in the harness reads `maxTurns`.
- **Evidence:** [L-62](LESSONS.md#l-62): a fixer worked for hours, stopped at about 180k to 210k tokens and was
  recorded as out of context. Four PROGRESS.md events read "ended without its result". Each such stop costs a retry
  that starts again from the last hand-off.
- **To do:**
  - measure turns per task from the transcripts `progress.py` already reads;
  - have `progress.py` label an agent whose transcript ends at its turn limit as "capped", apart from out of context;
  - stop asserting a cause the harness does not know, in the retry prompt and the stop message (diff below);
  - then test telling each agent its turn limit, as the next change.
- **Status:** all four points are applied: the retry prompt and the stop ([L-80](LESSONS.md#l-80)), the turns
  measured and the capped label ([L-81](LESSONS.md#l-81)), and each agent told its limit ([L-82](LESSONS.md#l-82)).
  See [Improvements applied](#improvements-applied).

### 4. ⚪ The runner copies command output by hand (Low · flag)

- **Where:** `.claude/workflows/ticket-run.js:164-178`.
- **What it is:** a haiku agent that copies every line a command prints into a schema. The step needs no reasoning.
- **Evidence:** in P0, 404 runner steps used 36.64M tokens with the lowest cache hit of any agent (61 %). The comment
  at `:160-163` records a T1.39 gate whose runner returned an empty output, so the gate wrongly reported the plan as
  not approved.
- **To do:** keep the agent call, since workflow scripts cannot run commands; LV-P0-04 already batches each gate's
  commands into one runner step. Further option: have the batch line write the full output to a file and print only
  the step markers and exit codes, so that the runner copies a few lines instead of all of them.

### 5. ⚪ CI turn, budget and time limits have no measurement on 5.5 (Low · flag)

- **Where:** `.github/workflows/agent.yml:98` (`timeout-minutes: 30`); `max_turns` of 30, 40 and 60 in the calling
  workflows and the `*_MAX_TURNS` repository variables; `max_budget_usd`.
- **Already right:** each limit that fires is recorded as its own stop reason (`agent_run_report.py:31-32, 116`).
- **Missing:** without git history, where the values came from is unknown. Measure turns and cost per route on the
  5.5 models.

### 6. ⚪ QA agents may not be told their token and time limits (Low · flag)

- **Where:** `qa/src/qa_orchestrator/agents.py:220-234`.
- **Already right:** the token ceiling, the turn limit and the timeout are enforced in code and recorded separately.
- **Not checked:** whether the persona agents' prompts state these limits. If they do not, the agents cannot plan
  around them.

## What stays

These matched a pattern of the audit but are kept, each for a reason it names:

- the deterministic checks: `check_touched` (at most twice per worker), `checks.py`, the docs check;
- the guards (`guard_git`, `guard_ownership`, `guard_role`): permission boundaries whose refusals name the allowed route;
- the session-start sync: safe to run again, its log a record of every start;
- the reviewer on opus: it checks the written acceptance criteria and reports blocking findings apart from
  follow-ups, as the 5.5 guidance recommends;
- `MAX_PARALLEL = 8` (TKT-4 and the resource rule) and `MAX_FIX_ROUNDS = 2` (TKT-12): rules, not model-tuned values;
- the verifier's Bash timeout of 7,200,000 ms, set from the T0.14 events recorded beside it;
- the token accounting by billing class.

## Proposed diff

One change, labelled behavioural since the retry prompt is read by the model. A harness fix still goes through
TKT-22: the fix, a test that fails without it, and the rule with its enforcers.

```diff
--- a/.claude/workflows/ticket-run.js
+++ b/.claude/workflows/ticket-run.js
@@ -618,7 +618,7 @@
   const again = await runFixers(groups.filter(g => ids.includes(g.task.id)), label,
-    `An earlier attempt of this fix ${UNFINISHED} (most often out of context): its work is carried into your worktree by start. ` +
+    `An earlier attempt of this fix ${UNFINISHED} (out of context or at its turn limit): its work is carried into your worktree by start. ` +
     'Finish it, re-checking rather than redoing it, and hand off after each coherent batch of changes.')
@@ -723,7 +723,7 @@
   return {
-    stopped: `${where}: ${ids.join(', ')} ${UNFINISHED} on its retry too, its agent stopping before it reported (most often out of context)` +
+    stopped: `${where}: ${ids.join(', ')} ${UNFINISHED} on its retry too, its agent stopping before it reported (out of context or at its maxTurns limit; its transcript says which)` +
       (others.length ? `. Also ${others.join(', ')} not done after one retry` : '') + '.',
```

## How to test the changes

This audit did not run the code or the prompts, so it has not measured what any change does on this project. Test
each change before relying on it.

- **One finding at a time**, on a fixed set of tickets: five that P0 found hard, plus two easy ones.
- **Like with like:** the same tickets, models and settings on both sides, except the level or limit under test.
- **More than pass or fail:** cost per completed ticket (every agent and retry counted), failed check rounds, agents
  that ended without a result, and runs that hit a limit.
- **Cost:** P0 used 19.33M tokens per ticket on average, so five tickets at three effort levels is roughly 290M
  tokens. Nothing runs without the owner's approval.
- **On a regression,** read the failing runs' transcripts before reverting.
- **Again at every model release:** re-run this audit and re-measure each value above.

## Improvements applied

What has been done about each finding since the audit. Each change follows TKT-22: the fix, a test that fails without
it, the rule page and its enforcers in `.claude/rules/enforcement.json`, and a lesson in [LESSONS.md](LESSONS.md).

| Finding | Change | Test (fails without it) | Rule and lesson | Branch | Status |
| --- | --- | --- | --- | --- | --- |
| 3. Turn limits hidden and mislabelled | The retry prompt of a fixer and the stop after a second end name both causes, out of context or the turn limit, and send the person to the transcript (`ticket-run.js`, the proposed diff) | `tests/harness/workflows/unfinished/test_unfinished_workers.py`: `test_a_retried_fixer_is_told_its_attempt_may_have_hit_its_turn_limit`, `test_a_stop_after_a_second_end_names_the_turn_limit_and_the_transcript` | [TKT-11](../harness/rules/tkt-11.md), [L-80](LESSONS.md#l-80) | `feature/harness-turn-limit` | 🟢 Applied |
| 3. Turn limits hidden and mislabelled | `progress.py` counts each agent's turns from its transcript and reads its `maxTurns` from its agent file: an agent that ended without its result at its limit shows `🧱 capped at N turns` in the watch and the timings, the rest `ended without its result`. Each step of the timings records its turns and effort level, and `efficiency.py collect` gives each kind of agent and each ticket its turns (median, largest) and agents capped | `tests/harness/progress/test_progress_turns.py` (6 tests), `tests/harness/efficiency/turns/test_efficiency_turns.py`: `test_collect_gives_each_kind_its_turns_and_its_agents_capped` | [TKT-9](../harness/rules/tkt-9.md), [TKT-10](../harness/rules/tkt-10.md), [TKT-30](../harness/rules/tkt-30.md), [L-81](LESSONS.md#l-81) | `feature/harness-turns-effort` | 🟢 Applied |
| 3. Turn limits hidden and mislabelled | Every agent file ends with its own limit, "you have at most N turns", and asks the agent to hand off its work and return its result before it | `tests/harness/wiring/test_agent_definitions.py`: `test_every_agent_is_told_its_own_turn_limit` | [TKT-7](../harness/rules/tkt-7.md), [L-82](LESSONS.md#l-82) | `feature/harness-turns-effort` | 🟢 Applied |
| 1. Effort per role carried over | Measured on live tickets, by the owner's choice: each step's effort level recorded in the timings, `efficiency.py effort` per role and level (runs, median tokens and turns, capped, unfinished, failed rounds), and the TKT-7 protocol (one role at a time on a `feature/harness-*` branch, for a stated number of tickets, compared and recorded in its table of effort decisions) | `tests/harness/efficiency/turns/test_efficiency_turns.py` (3 `effort` tests), `tests/harness/wiring/test_agent_definitions.py`: `test_tkt_7_changes_an_effort_level_only_on_a_measured_comparison` | [TKT-7](../harness/rules/tkt-7.md), [L-83](LESSONS.md#l-83) | `feature/harness-turns-effort` | 🟡 Tooling applied; every level kept until measured on live tickets |
| 2. CI routes set no effort | `agent.yml` takes a required `effort` input, passed as `--effort` after `--model`; every caller sets its model's TKT-7 tier (opus `high`, sonnet `medium`, haiku `low`, a TKT-8 assumption from the balanced tier), `agent-check.yml` lets the person pick it; `agent_run_report.py` records it. `--effort` checked in the binary of Claude Code 2.1.337, which the pinned action installs, not by a CI run | `tests/ci/workflows/agent/test_agent_effort.py` (6 tests), `tests/ci/agent_run_report/test_agent_run_report.py` (2 tests), `tests/ci/workflows/agent/test_agent_workflow.py`: `test_the_inputs_are_exactly_the_agreed_ones` | [TKT-7](../harness/rules/tkt-7.md), [L-84](LESSONS.md#l-84) | `feature/harness-ci-effort` | 🟢 Applied |
| 4. The runner copies command output | None: flagged only | | | | ⚪ Flag |
| 5. CI limits not measured on 5.5 | None: flagged only | | | | ⚪ Flag |
| 6. QA limits may be hidden from the agents | None: flagged only | | | | ⚪ Flag |

- **Not measured:** the applied changes alter only the text an agent and the person read and what the reports measure.
  They change no limit, effort or model, so they cost nothing to run, and no measurement was owed before them.
- **Effort, measured live:** the owner chose to measure each role's level on the tickets the roadmap runs anyway, one
  role's level changed at a time under the TKT-7 protocol, instead of the sweep of about 290M tokens that
  [How to test the changes](#how-to-test-the-changes) costs.
