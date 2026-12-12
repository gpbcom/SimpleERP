# <a id="tkt-9"></a>TKT-9: Progress every 2 minutes

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-9).

**Rule:** while a workflow or any background work runs, the main session arms the Monitor tool (`timeout_ms`
1800000, **re-armed at each 30-minute expiry** until the watch ends) with the harness's own watch, never a script of
its own:

| Started by | Watch |
| --- | --- |
| `/ticket-plan`, `/ticket-run` | `python3 .claude/scripts/reports/progress.py watch --every 120 --run <run id>` |
| `/issue-plan`, `/issue-run` | `python3 .claude/scripts/tickets/tickets.py watch <refs> --every 120` |

Both print **one report, in one fixed format**, built by one class, `ProgressReport`
([`progress_report.py`](../../../.claude/scripts/erp_harness/reports/progress/report/progress_report.py)): a header
`# 📋 <milestone> report · 🕒 HH:MM`, then six sections, always in this order. The template, an example and the
sources of each line are in [the progress report](../progress-report.md).

| Section | Holds |
| --- | --- |
| 🧭 Milestone | 🏁 bar of the tickets done, the counts by state, each ticket not approved nor done on its line, `▶️ CAN START <ID>`, 📊 the weekly usage when `ERP_USAGE_CACHE` names its file |
| ✋ Waiting tickets | Every approved ticket, with ⛓️ what it waits for and ✋ what holds it |
| 👥 Live runs | Per live run: run id, elapsed, tokens; 📶 steps bar, 🧩 tasks bar; a table of every agent (✅ 🔄 ⛔ ❌ 🧱, 🟢 🔵 🟣 model, time, tokens, result and blocked reasons; 🧱 and `🧱 capped at N turns` for an agent that ended without its result at its file's `maxTurns`, L-81); 💰 tokens by model |
| 🌿 Worktrees, background branches and pull requests | The worktrees in use and left over, each background branch with its files, commits and last edit, the main checkout's uncommitted files, every open pull request with its labels and CI counts |
| 🖥️ Machine | CPU and load, RAM, swap, Claude processes, containers, 💾 disk of `/` and `/tmp` |
| ⏱️ Running for | Per running ticket: first `ticket-run`, runs, time worked (`progress.py timings`) |

The session **relays each report whole, as printed**: its Markdown, its icons, every line, never summarised, never
rewritten, and a last one when the watch ends, fails or stalls (⚠️ no change for 20 minutes). A source that fails
prints one ⚠️ line in its own section, and the report still prints. `progress.py once` and `tickets.py watch <refs>
--once` give the report on demand.

**A run stopped by hand is recorded at once** (L-72): the session that stops a workflow with the TaskStop tool runs
`python3 .claude/scripts/reports/progress.py stopped --run <run id>`, since TaskStop writes no end event and the run
would show live, its ticket 🔄 running and its files held by the start rule, until it stalls 20 minutes later.

**Every sub-agent, not only the ticket workflows.** Background work the harness does not watch (sub-agents of the
Agent tool, a long shell job) is added to the relay one line each: 🔄 working, ✅ finished, ❌ failed, ⚠️ silent; its
task and the files it owns; what it is doing now (the last file it changed and how long ago, or its log's last line);
its results so far. It is read from the files it owns and its own report file, never from its transcript. A worker
on a background branch already shows in 🌿 with its files and last edit.

**Why:** a ticket run takes from minutes to hours in the background, and the person must see it moving without
asking. The owner asked for this report again and again, each time because the update fell short of it: on
2026-11-27 ("2 minutes updates, colourized, exhaustive, with icons", the CPU and RAM, what each agent does, the
tickets left in the milestone and how long it has run); on 2026-11-28 during `/issue-plan P1` and twice during
`/issue-run P1` ("The updates you give me every 2 minutes MUST be exhaustive, colourized, with icons", "It must always
give a status of where we are and what remains in the milestone", and a relay summarised in two lines was a failure);
on 2026-11-29 (the time each running ticket has run, the free disk); and on 2026-12-01 (progress bars of each
ticket's steps, then "Always give me 2 minutes updates (colourized, well-organized, exhaustive & with icons)"). Each
time the session improvised the report in a shell script of its scratchpad, lost with it. The harness now prints the
report itself, in one format, so the person never has to ask for it again.

**Check:** `tests/harness/progress/report/` fails when the report lacks its header or one of its six sections, or
prints them out of order; when a bar has not ten cells, its colour or its percentage; when the Waves step does not
count as done once every task of the plan is integrated, or a fix task fills the tasks bar; when a blocked agent does
not say why, or a stopped run is listed as live, or a run whose agent waits on one long tool call within its
`timeout` (the verifier's `checks.py`) is not, or a run whose agent failed and is retried (L-62) is not, or a run
started by its script path is not read as its workflow with every step and its timings, or a working agent
blocked in one long tool call does not show the time since it started (L-67); when a failing milestone or an
offline `gh` costs more than its one ⚠️ line, or stops the sections after it; when a cache counts as the last edit
of a worktree; when the usage line shows without `ERP_USAGE_CACHE`, or not with it.
`tests/harness/tickets/test_groups.py` checks the milestone lines of `tickets.py watch` (`▶️ CAN START`, 🛠️ plan
being written, ✋ waiting for the person, ⏸️ stopped for an open ticket whose run is not live, L-70, and 🔄 running,
neither 🔍 awaiting the code review nor waiting for the person, for a ticket whose `PLAN.md` an earlier run left
awaiting the code review while a new run of it is live, L-96). The conversation shows the whole report at least
every 2 minutes for the whole run.
`tests/harness/progress/stopped/test_stopped_run.py` fails when a run recorded with `progress.py stopped` is
still live, or when recording it again changes its journal (L-72). `tests/harness/progress/test_progress_turns.py`
fails when an agent that ended without its result at its file's `maxTurns` is not shown 🧱 `capped at N turns`, or one
below it is (L-81). `tests/harness/progress/report/test_runs_section.py` fails when tasks that block each other, each
waiting on a file of the other, show no ⛔ deadlocked line, when a task blocked once and done later still counts, or
when an agent whose transcript ended on its result three minutes ago, which the journal has not recorded, shows 🔄
instead of ⚠️ (L-88), or when an agent that returned while its `check_touched.py` hook (TKT-13), or a process the hook
started, still works in its worktree shows ⚠️ and raises an alarm instead of 🔄 with its checks running (L-95).
