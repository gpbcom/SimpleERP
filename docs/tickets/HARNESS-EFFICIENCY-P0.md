<div align="center">

# 🎛️ Harness efficiency: P0 Foundations

**How well the ticket harness delivered phase P0, where its time and tokens went, and the levers that would make the
next phase cheaper and faster.**

![Phase](https://img.shields.io/badge/phase-P0-475569) ![Tickets](https://img.shields.io/badge/tickets-25%2F25%20merged-15803d) ![Tokens](https://img.shields.io/badge/tokens-483.25M-6d28d9) ![Wall time](https://img.shields.io/badge/wall%20time-8h37m-0e7490) ![Levers](https://img.shields.io/badge/levers-15%2F15%20done-15803d) ![Rule](https://img.shields.io/badge/rule-TKT--30-1d4ed8)

</div>

> [!NOTE]
> 🟡 **P0 is delivered, at a high price in rework.** All 25 tickets merged in 8h37m35s of wall time with at most 5
> ticket runs at once, but 39 of 97 verify rounds failed, 7 runs stopped on blocking review findings, 40 workflow
> runs went beyond the minimum of three per ticket, and the harness itself was changed 12 times while the phase ran.
> The ticket workflows used **483.25M tokens**, and the coordinator's main session **754.30M** more. Written on
> 2026-11-28 by the `harness-efficiency` skill from
> `python3 .claude/scripts/reports/efficiency.py collect --phase P0` (TKT-30), and measured again the same day once
> the token count was corrected. Every number below comes from that output; what it could not know is written as
> **not known** (TKT-8).

> [!IMPORTANT]
> ✏️ **Corrections.** The first version of this report gave **845.75M tokens** for P0. That figure counted most
> replies about twice: a transcript writes one row per content block of a reply (thinking, text, each tool call), and
> each of those rows carries the whole usage of the reply, so summing the rows counted one reply once per block.
> [#914](https://github.com/gpbcom/SimpleERP/pull/914) counts each message id once (`api_calls()` of
> `.claude/scripts/reports/progress.py`), and every P0 ticket's timings were written again with
> `progress.py timings --ticket T0.NN --write`. The true figure is **483.25M**, 1.75 times less: 🟣 opus 183.98M →
> 87.25M (2.11 times), 🔵 sonnet 504.75M → 301.08M (1.68 times), 🟢 haiku 157.04M → 94.92M (1.65 times). The 2.4 of
> #914's note was the average number of rows per reply over 200 transcripts, not the ratio of the tokens. Counts
> and verdicts did not change; the agent time grew by about half a minute a ticket (16h01m19s in all, was
> 15h51m24s), most of it in the Finish phase (1h05m07s, was 55m10s): the timings code reads the moments as before,
> so why the transcripts now hold longer steps is **not known**. Every lever is now done
> (✅, with its pull request).

## 📑 Table of contents

- [📊 Phase at a glance](#-phase-at-a-glance)
- [⏱️ Where the time went](#️-where-the-time-went)
- [🪙 Where the tokens went](#-where-the-tokens-went)
- [🔁 Rework](#-rework)
- [🧱 Harness gaps met during the phase](#-harness-gaps-met-during-the-phase)
- [👤 The person's load](#-the-persons-load)
- [🎛️ Levers to improve the harness](#️-levers-to-improve-the-harness)
- [📎 Data sources](#-data-sources)

Legend: 🟢 good · 🟡 to watch · 🔴 to fix | models 🟣 opus 🔵 sonnet 🟢 haiku 🟠 fable | ⏱️ time · 🪙 tokens ·
🔁 rework · ❌ failure · 🧱 harness gap · 🔜 follow-up · 👤 the person.

## 📊 Phase at a glance

| | Measure | Value | Verdict |
| --- | --- | --- | --- |
| 🎫 | Tickets merged | **25 of 25** (T0.01 to T0.25) | 🟢 the whole phase in one night |
| 🕒 | Wall time, first ticket started to last ticket merged | **8h37m35s** (2026-11-27 18:07:04 to 2026-11-28 02:44:39) | 🟢 |
| 🤖 | Wall time with at least one workflow run working | 7h07m28s, so **1h30m07s** with no run at all | 🟡 83 % busy |
| 🧮 | Sum of agent time over the tickets' runs | 16h01m19s, **38m27s per ticket** on average | 🟢 |
| ⏸️ | Sum of time between runs (approvals, reviews, fixes, waiting for a turn) | 99h35m38s, summed over tickets that overlap | 🟡 see [👤](#-the-persons-load) |
| 🔁 | Workflow runs | **115**: 25 `ticket-plan`, 90 `ticket-run`, **4.6 per ticket** | 🔴 the minimum is 3 per ticket (plan, run, push run), so 40 runs were extra |
| ⛓️ | Most tickets in flight at once (plan started to merge) | 25 | 🟢 one group plan for the phase |
| 🏃 | Most `ticket-run` workflows at once | **5** | 🟡 the area and file locks kept the rest waiting |
| 🧭 | Critical path of the ticket graph, by agent time | T0.01 → T0.03 → T0.06 → T0.09 → T0.14 → T0.21 → T0.22 → T0.23 = **6h01m15s** | 🟡 the wall time is 1.43 times it |
| 🪙 | Tokens of the ticket workflows (input, output, cache write, cache read) | **483.25M**, 19.33M per ticket on average | 🟡 83.4 % of them cache reads |
| 🧭 | Tokens of the coordinator's main session and its helper agents, P0 start to P1 start | **754.30M** in 13h14m30s active | 🔴 1.56 times the ticket workflows |
| ❌ | Verify rounds failed | **39 of 97** | 🔴 |
| 🧱 | Harness, CI and fix merges while the phase ran | **12** (11 harness, 1 fix), and 14 more after it | 🔴 |

```mermaid
pie showData
    title P0 tokens of the ticket workflows by model (millions)
    "🔵 sonnet" : 301.08
    "🟢 haiku" : 94.92
    "🟣 opus" : 87.25
```

The collector's phase table, as printed:

| Measure | Value |
| --- | --- |
| Tickets in the graph | 25 |
| Tickets merged | 25 |
| First ticket started | 2026-11-27 18:07:04 |
| Last ticket merged | 2026-11-28 02:44:39 |
| Wall time (first start to last merge) | 8h37m35s |
| Most tickets in flight at once (start to merge) | 25 |
| Most workflow runs at once (plan or run) | 25 |
| Most ticket-run workflows at once | 5 |
| Wall time with at least one run working | 7h07m28s |
| Sum of overall ticket times | 115h37m10s |
| Sum of agent time (runs) | 16h01m19s |
| Sum of time between runs (approvals, reviews, fixes) | 99h35m38s |
| Workflow runs | 115 (25 ticket-plan, 90 ticket-run) |
| Runs per ticket | 4.6 |
| Tokens | 483.25M |
| Critical path by agent time | T0.01 → T0.03 → T0.06 → T0.09 → T0.14 → T0.21 → T0.22 → T0.23 = 6h01m15s |

## ⏱️ Where the time went

**By workflow phase** (summed over every run, so parallel runs add up):

| Workflow · phase | Time |
| --- | --- |
| ticket-run · Waves | 5h34m23s |
| ticket-plan · Plan | 2h55m49s |
| ticket-run · Verify | 2h15m48s |
| ticket-run · Review | 2h04m36s |
| ticket-run · Finish | 1h05m07s |
| ticket-run · Gate | 1h02m21s |
| ticket-plan · Write | 32m58s |
| ticket-plan · Ticket | 20m10s |
| ticket-plan · Check | 3m22s |

```mermaid
pie showData
    title P0 agent time by workflow phase (minutes)
    "ticket-run · Waves" : 334
    "ticket-plan · Plan" : 176
    "ticket-run · Verify" : 136
    "ticket-run · Review" : 125
    "ticket-run · Finish" : 65
    "ticket-run · Gate" : 62
    "ticket-plan · Write, Ticket, Check" : 56
```

- ⏱️ **The waves are a third of the time** (5h34m23s of 15h54m34s, 35 %): the tests first, then the code, as TKT-4
  wants.
- 🟣 **Planning is the second item**: 25 planner steps took 2h55m49s, 7 minutes a plan, before any code was written.
- 🟢 **Verify takes 2h15m48s** for 115 verifier steps, 71 seconds a step: the checks of `checks.py` run in a clean
  tree, as TKT-6 wants, and the verifier waits for them.
- 🟡 **The gate takes 1h02m21s**, 41.6 seconds on average for each of the 90 `ticket-run` runs: four steps (gate, plan
  check, start rule, integrator prepare) that only ran fixed commands.

**By agent kind** (agent time is the sum of each step's own elapsed time):

| Kind | Model | Steps | ❌ Failed | 🔁 Fixes | Agent time | Tokens | Share | Output | Cache hit | Smallest step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| test-writer | 🔵 sonnet | 241 | 17 | 65 | 4h29m12s | 94.47M | 20 % | 1.21M | 88 % | 119k |
| implementer | 🔵 sonnet | 181 | 35 | 25 | 3h18m21s | 79.33M | 16 % | 779k | 89 % | 162k |
| frontend-implementer | 🔵 sonnet | 95 | 24 | 16 | 1h58m11s | 54.02M | 11 % | 441k | 92 % | 121k |
| reviewer | 🟣 opus | 50 | 0 | 0 | 1h29m39s | 48.53M | 10 % | 459k | 91 % | 134k |
| integrator | 🔵 sonnet | 302 | 0 | 0 | 1h14m16s | 47.98M | 10 % | 25k | 76 % | 76k |
| planner | 🟣 opus | 25 | 0 | 0 | 2h55m49s | 38.70M | 8 % | 1.13M | 93 % | 919k |
| runner | 🟢 haiku | 404 | 0 | 0 | 46m55s | 36.64M | 8 % | 274k | 61 % | 35k |
| scribe | 🟢 haiku | 136 | 0 | 0 | 1h09m34s | 29.38M | 6 % | 832k | 75 % | 76k |
| doc-writer | 🟢 haiku | 38 | 3 | 0 | 31m27s | 16.87M | 3 % | 196k | 89 % | 208k |
| ticket-writer | 🔵 sonnet | 34 | 0 | 9 | 18m38s | 13.36M | 3 % | 155k | 86 % | 124k |
| verifier | 🟢 haiku | 115 | 0 | 0 | 1h59m12s | 11.67M | 2 % | 33k | 71 % | 74k |
| explainer | 🔵 sonnet | 26 | 0 | 0 | 30m12s | 11.53M | 2 % | 274k | 83 % | 282k |

Steps in all: 1647.

**The slowest tickets:**

| | By overall time (first start to last activity) | By agent time | By runs |
| --- | --- | --- | --- |
| 1 | 🔴 T0.23 Error messages on screen, 8h31m03s | 🔴 T0.23, 1h11m16s | 🔴 T0.21 Compose stack, 8 runs |
| 2 | T0.24 Bruno collection scaffold, 7h43m42s | T0.14 Platform service skeleton and image, 1h09m03s | T0.07 Design tokens package, 7 runs |
| 3 | T0.20 Typed API client package, 7h24m40s | T0.13 Test helpers library, 57m04s | T0.23, T0.13, T0.08, 6 runs each |
| 4 | T0.25 Laptop profile check, 7h11m09s | T0.03 Shared base model and enums, 49m09s | |
| 5 | T0.22 Playwright scaffold, 7h07m08s | T0.17 Back-office app shell, 48m18s | |

The overall time of the last tickets is long because they waited for their prerequisites and their locks: T0.24 had
only 26m31s of agent time in 7h43m42s.

**The critical path against the wall time:**

```mermaid
flowchart LR
  T001[T0.01<br/>28m12s] --> T003[T0.03<br/>49m09s] --> T006[T0.06<br/>31m41s] --> T009[T0.09<br/>48m14s] --> T014[T0.14<br/>1h09m03s] --> T021[T0.21<br/>38m13s] --> T022[T0.22<br/>25m27s] --> T023[T0.23<br/>1h11m16s]
```

The chain holds 6h01m15s of agent time, the wall time was 8h37m35s: 2h36m20s of the phase was spent on the critical
path waiting (between runs, for a lock, for a harness fix), not working.

**The estimates of the ticket graph against the measured agent time:** the graph's `hours.agent` was recalibrated
from P0 by [#914](https://github.com/gpbcom/SimpleERP/pull/914) (LV-P0-14): S 0.28 h, M 0.57 h, L 0.8 h, the median
agent time of each size, where they were S 0.4 h, M 0.8 h and L 1.6 h during the phase (22h24m00s for P0). At the new
sizes P0 adds up to 14h35m24s, against 16h01m19s measured (1.10 times the estimate): a median per size leaves out the
long tail, and 16 tickets went over their new estimate, most by a few minutes, T0.08 (S, 37m35s), T0.13 (M, 57m04s),
T0.14 (L, 1h09m03s) and T0.23 (M, 1h11m16s) by far.

| Ticket | Size | Estimate | Agent time | Overall | Between runs | Runs | Tokens | Tasks · waves | Retries | Merge |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T0.01 Mono-repo folders and workspaces | M | 34m12s | 28m12s | 1h02m43s | 34m30s | 4 | 13.19M | 14 · 3 | 0 | #877 2026-11-27 19:11 |
| T0.02 Conventions for the shared libraries and the front ends | M | 34m12s | 20m22s | 1h40m17s | 1h19m55s | 4 | 10.27M | 13 · 3 | 0 | #879 2026-11-27 19:51 (GitHub default title) |
| T0.03 Shared base model and enums | M | 34m12s | 49m09s | 2h59m40s | 2h10m30s | 5 | 22.61M | 17 · 4 | 0 | #886 2026-11-27 21:08 |
| T0.04 SE exceptions and error codes | M | 34m12s | 23m14s | 3h16m14s | 2h52m59s | 3 | 10.64M | 10 · 5 | 0 | #887 2026-11-27 21:25 |
| T0.05 Lifecycle and factories library | M | 34m12s | 34m49s | 2h50m48s | 2h15m59s | 5 | 13.24M | 9 · 4 | 0 | #885 2026-11-27 20:59 |
| T0.06 Logging and configuration library | M | 34m12s | 31m41s | 3h20m47s | 2h49m06s | 3 | 14.76M | 20 · 5 | 1 | #888 2026-11-27 22:03 (GitHub default title) |
| T0.07 Design tokens package | M | 34m12s | 36m23s | 1h49m08s | 1h12m44s | 7 | 18.13M | 15 · 4 | 2 | #881 2026-11-27 19:57 |
| T0.08 Terraform module skeletons | S | 16m48s | 37m35s | 1h33m54s | 56m18s | 6 | 16.61M | 16 · 6 | 2 | #879 2026-11-27 19:51 (GitHub default title) |
| T0.09 Company context and rights middleware | L | 48m00s | 48m14s | 4h24m17s | 3h36m02s | 5 | 28.58M | 19 · 7 | 2 | #892 2026-11-27 22:35 |
| T0.10 Event outbox library | M | 34m12s | 38m58s | 4h15m53s | 3h36m55s | 5 | 19.59M | 13 · 5 | 1 | #891 2026-11-27 22:26 |
| T0.11 Metering client | M | 34m12s | 39m05s | 6h53m52s | 6h14m46s | 5 | 21.04M | 16 · 5 | 1 | #899 2026-11-28 01:06 |
| T0.12 Country-pack rules library | M | 34m12s | 45m47s | 4h32m21s | 3h46m34s | 5 | 20.95M | 18 · 8 | 1 | #893 2026-11-27 22:43 |
| T0.13 Test helpers library | M | 34m12s | 57m04s | 6h20m27s | 5h23m22s | 6 | 29.95M | 21 · 5 | 5 | #895 2026-11-28 00:32 |
| T0.14 Platform service skeleton and image | L | 48m00s | 1h09m03s | 5h31m35s | 4h22m31s | 4 | 21.41M | 20 · 7 | 1 | #894 2026-11-28 00:12 (GitHub default title) |
| T0.15 Base UI components | L | 48m00s | 43m03s | 2h45m55s | 2h02m52s | 5 | 30.79M | 20 · 6 | 6 | #884 2026-11-27 20:54 |
| T0.16 Internationalisation base | M | 34m12s | 23m51s | 2h10m34s | 1h46m43s | 3 | 13.50M | 18 · 4 | 2 | #883 2026-11-27 20:19 |
| T0.17 Back-office app shell | L | 48m00s | 48m18s | 3h22m37s | 2h34m19s | 4 | 25.82M | 18 · 6 | 4 | #888 2026-11-27 22:03 (GitHub default title) |
| T0.18 OpenAPI generation and contract check | M | 34m12s | 36m40s | 6h00m55s | 5h24m15s | 4 | 21.01M | 17 · 5 | 1 | #894 2026-11-28 00:12 (GitHub default title) |
| T0.19 Helm umbrella chart skeleton | M | 34m12s | 34m32s | 5h59m13s | 5h24m41s | 5 | 17.15M | 20 · 4 | 1 | #894 2026-11-28 00:12 (GitHub default title) |
| T0.20 Typed API client package | M | 34m12s | 24m39s | 7h24m40s | 7h00m00s | 3 | 12.75M | 12 · 5 | 1 | #901 2026-11-28 01:38 |
| T0.21 Compose stack and its profiles | M | 34m12s | 38m13s | 6h48m18s | 6h10m04s | 8 | 17.91M | 11 · 5 | 3 | #899 2026-11-28 01:06 |
| T0.22 Playwright scaffold against the real images | M | 34m12s | 25m27s | 7h07m08s | 6h41m41s | 3 | 12.29M | 8 · 2 | 1 | #900 2026-11-28 01:18 |
| T0.23 Error messages on screen | M | 34m12s | 1h11m16s | 8h31m03s | 7h19m46s | 6 | 45.36M | 24 · 7 | 6 | #903 2026-11-28 02:44 |
| T0.24 Bruno collection scaffold | S | 16m48s | 26m31s | 7h43m42s | 7h17m11s | 3 | 12.42M | 14 · 3 | 0 | #902 2026-11-28 01:58 (GitHub default title) |
| T0.25 Laptop profile check and memory measure | M | 34m12s | 29m13s | 7h11m09s | 6h41m55s | 4 | 13.28M | 14 · 5 | 2 | #900 2026-11-28 01:18 |

## 🪙 Where the tokens went

**The ticket workflows:**

| Model | Input | Output | Cache write | Cache read | Total | Share | Cache hit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🔵 sonnet | 1k | 3.32M | 39.93M | 257.82M | 301.08M | 62 % | 87 % |
| 🟢 haiku | 0k | 1.60M | 26.78M | 66.50M | 94.92M | 20 % | 71 % |
| 🟣 opus | 0k | 1.62M | 6.92M | 78.73M | 87.25M | 18 % | 92 % |

- 🟣 **opus is 18 %** (87.25M) for 75 steps only: 25 plans (38.70M, **1.55M a plan**, the smallest 919k) and 50
  reviews (48.53M, 0.97M a review). These are the costliest tokens of the tier of TKT-7.
- 🔵 **sonnet is 62 %** (301.08M): the workers (test-writer 94.47M, implementer 79.33M, frontend-implementer
  54.02M) and the **integrator, 47.98M for 302 steps that wrote 25k tokens of output** (0.05 % of its tokens).
- 🟢 **haiku is 20 %** (94.92M), with the lowest cache hit (71 %): the runner (404 steps, 36.64M, 61 % cache hit),
  the scribe (136 steps, 29.38M) and the verifier (115 steps, 11.67M).
- 🔁 **Output is 1.4 % of the tokens** (6.54M of 483.25M); cache reads are 83.4 % (403.05M), cache writes 73.63M.
  The cache hit over the whole phase is 85 %.
- 🧱 **Every step pays a fixed context.** The first call of a step (system prompt, tools, instruction files and
  brief, `📦` of the timings) is 34k tokens at the smallest, 37k for the median of the tickets' medians and 68k at
  the largest; the smallest whole step of a kind is 35k (runner) to 919k (planner), and 1,647 steps ran. The
  instruction files loaded into every session weighed 100,814 bytes during P0 (at `080d2a4b4`), two thirds of them the
  TKT rules, and weigh **124,463 bytes** on `origin/develop` now that the rules grew by the gaps P0 found:

| File | Bytes during P0 (`080d2a4b4`) | Bytes on `origin/develop` |
| --- | --- | --- |
| `CLAUDE.md` | 6260 | 6761 |
| `AGENT.md` | 28338 | 28338 |
| `.claude/rules/tickets.md` | 66216 | 89364 |
| **All** | 100814 | 124463 |

This analysis's own agent received all three files in its context. The token share of that fixed context per step
is **not known** (the transcripts give tokens per call, not per source).

**Per ticket:** the costliest were T0.23 (45.36M), T0.15 (30.79M), T0.13 (29.95M), T0.09 (28.58M) and T0.17
(25.82M); the cheapest T0.02 (10.27M), T0.04 (10.64M) and T0.22 (12.29M). Cost in money is **not known**: the
repository holds no price list, so the cost tier is read from the tokens per model above.

**The coordinator's work** ([`HARNESS-WORK-P0.md`](HARNESS-WORK-P0.md), measured by
`progress.py coordinator --phase P0 --until 2026-11-28T18:52:28 --write`, LV-P0-15): the main sessions and the
agents they started outside the ticket workflows, from P0's first ticket to P1's first ticket.

| Work | Active time | Tokens | Share of the phase's ticket tokens |
| --- | --- | --- | --- |
| 🧰 harness and fix branches | 1h15m09s | 93.47M | 19 % |
| 🎫 the tickets' branch (`feature/tickets`) | 8h41m38s | 475.08M | 98 % |
| ⚪ other branches (`develop`, worker worktrees, none) | 3h17m42s | 185.75M | 38 % |
| **All** (2 main sessions, 15 helper agents) | 13h14m30s | **754.30M** | 156 % |

- 🔴 **The coordinator used 1.56 times the tokens of all 115 ticket workflows**, 475.08M of them while the main
  checkout was on `feature/tickets`, that is while it drove the ticket runs. What the session did with them (relaying
  the reports of TKT-9, starting runs, the hand fixes of [👤](#-the-persons-load)) is **not known**: the file splits
  the work by branch, not by task, and its model split is not in it. P0's whole bill is 1,237.55M tokens (483.25M plus
  754.30M).
- 🧱 The harness fixes of the phase cost 93.47M tokens and 1h15m09s of active time, which the first version of this
  report could not know.

## 🔁 Rework

| Ticket | Verify ❌/all | Check stops | Env stops | Blocked rounds (files) | Wave stops | Reviews full/confirm | Blocking | Review stops | Plan changes | Waits (ticket/harness) | Person actions | Plan wait | Code review wait | Code review (person) | Follow-ups (harness) | Assumptions | Evidence files |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T0.01 | 1/3 | 0 | 0 | 0 (0) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 12m00s | 17m00s | not known | 7 (0) | 10 | 11 |
| T0.02 | 1/3 | 1 | 0 | 0 (0) | 0 | 1/0 | 0 | 0 | 0 | 1/0 | 1 | 14m00s | 2m00s | not known | 4 (0) | 2 | 11 |
| T0.03 | 3/6 | 1 | 0 | 0 (0) | 0 | 2/2 | 3 | 1 | 1 | 0/1 | 1 | 8m00s | 3m00s | not known | 12 (1) | 5 | 10 |
| T0.04 | 0/2 | 0 | 0 | 0 (0) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 14m00s | 3m00s | not known | 7 (0) | 6 | 9 |
| T0.05 | 3/6 | 1 | 0 | 0 (0) | 0 | 2/2 | 3 | 1 | 0 | 0/1 | 2 | 14m00s | 3m00s | not known | 9 (0) | 5 | 8 |
| T0.06 | 0/2 | 0 | 0 | 1 (1) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 11m00s | 4m00s | not known | 8 (0) | 4 | 11 |
| T0.07 | 4/6 | 1 | 0 | 1 (1) | 1 | 1/0 | 0 | 0 | 1 | 1/0 | 1 | 10m00s | 3m00s | not known | 6 (0) | 9 | 7 |
| T0.08 | 1/3 | 1 | 0 | 1 (1) | 2 | 1/0 | 0 | 0 | 3 | 0/0 | 0 | 12m00s | 3m00s | not known | 4 (0) | 9 | 38 |
| T0.09 | 1/4 | 1 | 0 | 1 (3) | 0 | 2/2 | 3 | 1 | 1 | 0/0 | 1 | 10m00s | 3m00s | not known | 9 (0) | 3 | 13 |
| T0.10 | 1/4 | 1 | 0 | 1 (1) | 0 | 2/2 | 3 | 1 | 0 | 0/0 | 1 | 14m00s | 3m00s | not known | 9 (2) | 7 | 12 |
| T0.11 | 2/4 | 1 | 0 | 0 (0) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 13m00s | 4m00s | not known | 8 (0) | 5 | 17 |
| T0.12 | 1/4 | 1 | 0 | 1 (1) | 0 | 2/2 | 3 | 1 | 1 | 0/0 | 0 | 11m00s | 3m00s | not known | 6 (0) | 9 | 14 |
| T0.13 | 1/3 | 1 | 0 | 2 (5) | 2 | 1/1 | 1 | 0 | 2 | 0/0 | 0 | 9m00s | 6m00s | not known | 8 (0) | 0 | 16 |
| T0.14 | 3/5 | 1 | 0 | 1 (2) | 0 | 1/0 | 0 | 0 | 2 | 0/0 | 0 | 11m00s | 3m00s | not known | 9 (0) | 6 | 15 |
| T0.15 | 3/5 | 1 | 0 | 3 (10) | 0 | 1/0 | 0 | 0 | 1 | 0/0 | 0 | 12m00s | 26m00s | not known | 8 (0) | 3 | 7 |
| T0.16 | 0/2 | 0 | 0 | 1 (3) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 15m00s | 8m00s | not known | 5 (0) | 8 | 7 |
| T0.17 | 0/2 | 0 | 0 | 3 (6) | 1 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 9m00s | 2m00s | not known | 8 (0) | 6 | 7 |
| T0.18 | 1/4 | 0 | 0 | 0 (0) | 0 | 2/0 | 0 | 0 | 2 | 0/0 | 0 | 13m00s | 3m00s | not known | 12 (0) | 7 | 8 |
| T0.19 | 3/5 | 1 | 0 | 0 (0) | 1 | 1/0 | 0 | 0 | 2 | 0/0 | 0 | 11m00s | 3m00s | not known | 6 (0) | 5 | 10 |
| T0.20 | 0/2 | 0 | 0 | 1 (2) | 0 | 1/0 | 0 | 0 | 0 | 0/0 | 0 | 15m00s | 4m00s | not known | 8 (0) | 5 | 11 |
| T0.21 | 6/8 | 3 | 1 | 3 (3) | 1 | 1/0 | 0 | 0 | 2 | 0/0 | 0 | 17m00s | 4m00s | not known | 6 (0) | 5 | 7 |
| T0.22 | 0/2 | 0 | 0 | 1 (3) | 0 | 1/1 | 2 | 0 | 0 | 0/0 | 0 | 16m00s | 4m00s | not known | 6 (0) | 1 | 11 |
| T0.23 | 4/8 | 1 | 0 | 3 (6) | 0 | 3/4 | 10 | 2 | 1 | 0/0 | 3 | 13m00s | 4m00s | not known | 16 (0) | 4 | 8 |
| T0.24 | 0/2 | 0 | 0 | 0 (0) | 0 | 1/1 | 1 | 0 | 1 | 0/0 | 0 | 15m00s | 4m00s | not known | 7 (0) | 1 | 9 |
| T0.25 | 0/2 | 0 | 0 | 1 (1) | 1 | 1/0 | 0 | 0 | 1 | 0/0 | 0 | 15m00s | 2m00s | not known | 4 (0) | 5 | 8 |
| **All** | 39/97 | 17 | 1 | 25 (49) | 9 | 33/17 | 29 | 7 | 21 | 2/2 | 10 | 5h14m00s over 25 | 2h04m00s over 25 | not known | 192 (3) | 130 | 285 |

Columns: verify rounds failed over all rounds; runs stopped on failing checks; runs stopped on the environment;
rounds that sent blocking files back to their owner (TKT-19) and the files sent; runs stopped in a wave; full and
confirm-only reviews (TKT-12); blocking findings; runs stopped on blocking findings left; plan changes approved; runs
that waited for another ticket or a harness fix; the person's actions; waits for the plan approval and for each code
review; the person's own code review time (`progress.py review`, recorded from P1 on); follow-ups (those naming a
harness file); assumptions accepted in `REVIEW.md`; evidence files.

- ❌ **39 of 97 verify rounds failed (40 %)**, and **17 runs stopped on failing checks**, in 15 tickets (T0.21 three
  times). The causes the events name are mostly not the ticket's own code: a repository test of another ticket
  (`tests/ci/detect_changes/test_repository_layout.py`, which hard-coded the front ends, in
  [T0.02](T0.02/PROGRESS.md) and [T0.10](T0.10/PROGRESS.md)), a folder over five Python files once two tickets added
  to it ([T0.08](T0.08/PROGRESS.md), [T0.19](T0.19/PROGRESS.md), [T0.24](T0.24/PROGRESS.md)), a lock file out of date (`pnpm-lock.yaml`,
  [T0.07](T0.07/PROGRESS.md)), a build output missing in a clean checkout (`dist/tokens.css`,
  [T0.15](T0.15/PROGRESS.md)), the checks' own temporary folder ([T0.11](T0.11/PROGRESS.md), [T0.21](T0.21/PROGRESS.md)).
- 🔁 **25 rounds sent 49 blocking files back to their owner** (TKT-19), and **9 runs stopped in a wave**. The steps
  show **115 fix steps** (test-writer 65, implementer 25, frontend-implementer 16, ticket-writer 9), **79 failed
  worker steps** and **43 retries** of a task in the same run: tests written first imported or called what the
  implementation then did differently.
- 🧐 **33 full reviews and 17 confirm-only reviews for 25 tickets**: TKT-12 allows one full review per run, so a
  re-run after a stop paid a second full review (8 extra). **29 blocking findings**, 10 of them in T0.23, and **7 runs
  stopped** with blocking findings left (T0.03, T0.05, T0.09, T0.10, T0.12 once each, T0.23 twice). T0.03, T0.05,
  T0.09, T0.10 and T0.12 each had 3 blocking findings: the events of [T0.10](T0.10/PROGRESS.md) name the cause, a
  `uv.lock` rewritten by other running tickets in the shared checkout.
- 📝 **21 plan changes** were approved during the runs, most to give a task a file the plan had not given anyone
  (`uv.lock`, `.gitignore`, `tests/ci/detect_changes/test_repository_layout.py`) or to keep a folder at five files.
- 🌩️ **1 environment stop** (T0.21: the clean worktree's file was missing).
- 🚦 **CI after the push:**

| Ticket | PR | Commits pushed | Open to merge | Check runs | Failing checks | Left to a person |
| --- | --- | --- | --- | --- | --- | --- |
| T0.01 | #877 | 1 | 2m00s | skipped=2 success=8 | none | no |
| T0.02 | #879 | 2 | 11m00s | skipped=4 success=38 | none | yes (needs-person) |
| T0.03 | #886 | 1 | 2m00s | skipped=2 success=23 | none | no |
| T0.04 | #887 | 1 | 2m00s | skipped=2 success=23 | none | no |
| T0.05 | #885 | 1 | 2m00s | skipped=2 success=23 | none | no |
| T0.06 | #888 | 2 | 36m00s | cancelled=1 failure=5 skipped=10 success=99 | images / scan-dependencies, python / repository, result | no |
| T0.07 | #881 | 1 | 1m00s | skipped=2 success=20 | none | no |
| T0.08 | #879 | 2 | 11m00s | skipped=4 success=38 | none | yes (needs-person) |
| T0.09 | #892 | 1 | 4m00s | skipped=2 success=30 | none | no |
| T0.10 | #891 | 1 | 3m00s | skipped=2 success=29 | none | no |
| T0.11 | #899 | 2 | 11m00s | skipped=2 success=72 | none | no |
| T0.12 | #893 | 1 | 4m00s | skipped=2 success=31 | none | no |
| T0.13 | #895 | 1 | 4m00s | skipped=1 success=35 | none | no |
| T0.14 | #894 | 3 | 34m00s | cancelled=4 failure=3 skipped=3 success=95 | images / e2e, images / image, images / image (backend/services/platform, platform), images / publish, images / scan-dependencies, result | yes (needs-person) |
| T0.15 | #884 | 1 | 2m00s | skipped=2 success=22 | none | no |
| T0.16 | #883 | 1 | 2m00s | skipped=2 success=21 | none | no |
| T0.17 | #888 | 2 | 36m00s | cancelled=1 failure=5 skipped=10 success=99 | images / scan-dependencies, python / repository, result | no |
| T0.18 | #894 | 3 | 34m00s | cancelled=4 failure=3 skipped=3 success=95 | images / e2e, images / image, images / image (backend/services/platform, platform), images / publish, images / scan-dependencies, result | yes (needs-person) |
| T0.19 | #894 | 3 | 34m00s | cancelled=4 failure=3 skipped=3 success=95 | images / e2e, images / image, images / image (backend/services/platform, platform), images / publish, images / scan-dependencies, result | yes (needs-person) |
| T0.20 | #901 | 1 | 6m00s | skipped=1 success=37 | none | no |
| T0.21 | #899 | 2 | 11m00s | skipped=2 success=72 | none | no |
| T0.22 | #900 | 2 | 4m00s | cancelled=3 failure=1 skipped=1 success=70 | images / e2e, images / image (frontend/backoffice, backoffice), images / publish, result | no |
| T0.23 | #903 | 1 | 6m00s | skipped=1 success=37 | none | no |
| T0.24 | #902 | 1 | 7m00s | skipped=1 success=37 | none | yes (needs-person) |
| T0.25 | #900 | 2 | 4m00s | cancelled=3 failure=1 skipped=1 success=70 | images / e2e, images / image (frontend/backoffice, backoffice), images / publish, result | no |

Distinct pull requests: 19 · commits pushed: 25 · with a failing check run: 3 (#888, #894, #900) · open to merge: 2h23m00s in all, 36m00s at most.

  Three pull requests failed a check after the push: [#888](https://github.com/gpbcom/SimpleERP/pull/888) (T0.06,
  T0.17: `python / repository` and `images / scan-dependencies`), [#894](https://github.com/gpbcom/SimpleERP/pull/894)
  (T0.14, T0.18, T0.19: the platform image, its e2e and its scan) and
  [#900](https://github.com/gpbcom/SimpleERP/pull/900) (T0.22, T0.25: the back-office image and the e2e). The first
  two were the slowest from open to merge (36 and 34 minutes), and T0.18 changed its plan to fix the image (drop pip
  and apply Debian's security updates so that the Trivy scan of #894 passes, in [T0.18](T0.18/PROGRESS.md)).

🔜 **Follow-ups:** 192 follow-ups were left in the tickets' `PROGRESS.md`, 3 of them naming a harness file in their
file column; 130 assumptions were accepted by the reviewer. They never held a merge (TKT-12).

## 🧱 Harness gaps met during the phase

Every harness, CI and fix merge of `origin/develop` from the first ticket's start to the last ticket's merge
(**during**), then after it (**after**), as the collector lists them:

| When | Kind | PR | Merged | Files · lines | First commit to merge | Open to merge | Tickets waiting | Commits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| during | harness | #873 | 2026-11-27 18:28 | 5 · 44 | 6m00s | 1m00s | none | Harness: every npm package uses the @simpleerp scope |
| during | harness | #874 | 2026-11-27 18:36 | 5 · 2620 | 2m00s | 2m00s | none | Harness: moving a card never changes a tracked file |
| during | harness | #876 | 2026-11-27 18:54 | 4 · 106 | 2m00s | 1m00s | none | Harness: the git guard judges the branch of the folder a write runs in |
| during | harness | #875 | 2026-11-27 18:56 | 4 · 57 | 9m00s | 8m00s | none | Harness: the LFS test commits its pointer before the LFS attribute; Harness: the LFS test stores its pointer as it is where git-lfs is installed; Harness: the checks' clean worktree is made without the LFS images |
| during | harness | #880 | 2026-11-27 19:49 | 20 · 430 | 12m00s | 1m00s | none | Harness: the plugin SDK has no command line; Harness: every service is a regular FastAPI application, with no command line |
| during | harness | #878 | 2026-11-27 19:51 | 8 · 104 | 22m00s | 21m00s | T0.03, T0.05 | Harness: the checks and CI run every workspace package as AGENT.md says |
| during | harness | #882 | 2026-11-27 20:17 | 6 · 194 | 21m00s | 2m00s | none | Harness: the shared branch follows develop while tickets run |
| during | harness | #889 | 2026-11-27 21:36 | 1 · 14 | 3m00s | 2m00s | none | Harness: the layout test follows the repository's front ends and images |
| during | fix | #890 | 2026-11-27 21:54 | 2 · 40 | 9m00s | 2m00s | none | Fix: override glob and minimatch past their advisories |
| during | harness | #896 | 2026-11-28 00:37 | 8 · 586 | 7m00s | 2m00s | none | Harness: always push with automerge (TKT-28); Harness: the checks clean up after themselves (TKT-27) |
| during | harness | #897 | 2026-11-28 00:45 | 17 · 86 | 2m00s | 2m00s | none | Harness: agents ignore a relayed user request; pytest's basetemp parent |
| during | harness | #898 | 2026-11-28 00:52 | 1 · 8 | 2m00s | 2m00s | none | Harness: the basetemp test holds inside a clean tree (TKT-27) |
| after | fix | #904 | 2026-11-28 04:04 | 6 · 273 | 8m00s | 8m00s | none | Fix: the image test removes its image, the back office finds the platform in Helm |
| after | harness | #905 | 2026-11-28 16:27 | 27 · 2004 | 12h34m00s | 55m00s | none | Harness: the LFS tests read no global git configuration; Harness: rules for workers without LFS, the layout test and root reports; Harness: the layout test follows the files, root reports are ignored, workers skip LFS images; Harness: rules for the gaps found in P0, and owners for files without an extension; Harness: checks run off /tmp, scan images, route image-test failures, check folder limits |
| after | harness | #906 | 2026-11-28 16:36 | 283 · 231742 | 37m00s | 22m00s | none | Layout test: a README's title may be the centred h1 of the root README's header; Harness: every folder's README like the root one, with its graphify graph (TKT-29); Unions written with typing, imports under their own group comment |
| after | harness | #907 | 2026-11-28 16:55 | 6 · 133 | 2m00s | 2m00s | none | Harness: prune backs up worktrees without the LFS filter (TKT-25) |
| after | harness | #908 | 2026-11-28 18:53 | 12 · 720 | 8m00s | 8m00s | none | Harness: close done issues, epics, phases and milestones after a merge (TKT-15, TKT-17) |
| after | harness | #909 | 2026-11-28 19:05 | 5 · 130 | 2m00s | 2m00s | none | Harness: the group watch keeps going while its plans are written (TKT-20) |
| after | harness | #910 | 2026-11-28 19:14 | 17 · 2335 | 4m00s | 2m00s | none | Harness: harness-efficiency report after each milestone (TKT-30) |
| after | harness | #911 | 2026-11-28 19:32 | 3 · 53 | 3m00s | 2m00s | none | Harness: no test counts the rules by hand (TKT-22) |
| after | harness | #912 | 2026-11-28 19:41 | 17 · 1763 | 3m00s | 2m00s | none | Harness: cheaper gates, integration, planning and re-reviews (LV-P0-03 to 07, TKT-3, TKT-7, TKT-12) |
| after | harness | #914 | 2026-11-28 19:45 | 25 · 2535 | 3m00s | 2m00s | none | Harness: event script, pilots, pre-push checks and new measures (LV-P0-09 to 15) |
| after | harness | #915 | 2026-11-28 19:46 | 17 · 1556 | 3m00s | 2m00s | none | Harness: catch rework in the workers (LV-P0-01 to 03, TKT-13, TKT-16, TKT-19) |

- 🧱 **12 merges during the phase** changed 81 files and 4,289 lines, and **14 more after it**: the harness learnt as
  it ran. That harness work cost **93.47M tokens and 1h15m09s** of the coordinator's active time on the harness and
  fix branches ([`HARNESS-WORK-P0.md`](HARNESS-WORK-P0.md)), from P0's start to P1's.
- ⏸️ **[#878](https://github.com/gpbcom/SimpleERP/pull/878) held two tickets**: T0.03 and T0.05 waited for it ("the
  checks ran pytest and mypy without the workspace members installed and without MYPYPATH"), and it was open 21
  minutes. T0.02 and T0.07 waited for another ticket's file instead (T0.08, T0.02).
- 🧭 The gaps found **after** the phase close most of the rework above:
  [#905](https://github.com/gpbcom/SimpleERP/pull/905) "the start rule keeps apart tickets whose plans share a file",
  "check folder limits across tickets", "checks run off /tmp, scan images, route image-test failures" and "automerge
  judges each check by its latest run"; [#904](https://github.com/gpbcom/SimpleERP/pull/904) the image test and Helm;
  [#906](https://github.com/gpbcom/SimpleERP/pull/906) the READMEs (283 files, most of them graph drawings);
  [#907](https://github.com/gpbcom/SimpleERP/pull/907) prune without LFS; [#908](https://github.com/gpbcom/SimpleERP/pull/908)
  done issues and milestones closed after a merge. [#912](https://github.com/gpbcom/SimpleERP/pull/912),
  [#914](https://github.com/gpbcom/SimpleERP/pull/914) and [#915](https://github.com/gpbcom/SimpleERP/pull/915) are
  the levers of this report. P1's report will show whether they paid off.

## 👤 The person's load

| | What | Count | Time |
| --- | --- | --- | --- |
| 🟢 | Plan approvals | 25, given at once (group approval, TKT-20) | 5h14m00s summed over the 25 plans, 8 to 17 minutes each from the plan written to its approval |
| 🟢 | Push approvals after the code review (TKT-18) | 28 (26 waits for a code review) | 2h04m00s summed over 25 waits: 2 to 4 minutes for 21 of them, then 6, 8, 17 and 26 minutes |
| 🟡 | Plan changes approved during the runs | 21 | not known |
| 🟡 | Decisions, hand fixes and waits logged by the person or the coordinator | 10 | not known |
| 🟡 | Pull requests merged with GitHub's default title, not `automerge.yml`'s | 4: [#879](https://github.com/gpbcom/SimpleERP/pull/879), [#888](https://github.com/gpbcom/SimpleERP/pull/888), [#894](https://github.com/gpbcom/SimpleERP/pull/894), [#902](https://github.com/gpbcom/SimpleERP/pull/902) (8 tickets); #879, #894 and #902 are labelled `needs-person` (they change `.github/workflows/`, TKT-15) | not known |

- 👀 **The code review was not a real bottleneck in P0**: 24 lines of the tickets' `PROGRESS.md` are signed "P0 standing order" or
  "P0 approval of 2026-11-27", the person's order to run P0 without stopping for each approval. A review of 2 to 4
  minutes is an approval, not a reading; how long the person really read the code is **not known** (`progress.py
  review` records it from P1 on, LV-P0-15).
- ✋ The person's or the coordinator's own work:

- T0.02 · 2026-11-27 19:21 Waits for T0.08: the failing test is T0.01's `tests/ci/detect_changes/test_repository_layout.py`, which hard-codes the front ends; T0.08's K11 owns its fix (plan change of 19:19), and T0.02 runs again once T0.08 is …
- T0.03 · 2026-11-27 19:33 Waits for the harness fix #878: the checks ran pytest and mypy without the workspace members installed and without MYPYPATH, and ruff asked for docstrings in package tests; runs again once `feature/tickets` holds the fix
- T0.05 · 2026-11-27 19:33 Waits for the harness fix #878: the checks ran mypy without MYPYPATH, so a library file was found under two module names; runs again once `feature/tickets` holds the fix
- T0.05 · 2026-11-27 20:49 Person's decision (P0 approval): `uv.lock` reset to T0.05's own hunks only (regenerated with `uv lock` on HEAD plus T0.05's files; `uv lock --check` passes); T0.03's erp-models hunk returns with T0.03 once T0.05 is …
- T0.07 · 2026-11-27 19:33 Waits for T0.02: `pnpm-lock.yaml` and `docs/technical/architecture/frontend.md` are T0.02's own files, so K07's lock update and K15's page change were refused; T0.07 runs again once T0.02 is committed, and K07 …
- T0.09 · 2026-11-27 21:46 Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.09 continues it
- T0.10 · 2026-11-27 22:17 Lock fix by the coordinator: uv.lock set to develop's lock plus erp-outbox only (uv lock in a clean tree of 972c4aaa6); T0.09's and T0.12's libraries parked in .git/erp/parked/ until T0.10 is committed, so that no uv …
- T0.23 · 2026-11-28 02:16 Decision on the blocking review finding (criterion 4): the real platform image answers the refused call with CONTEXT-COMPANY-01 (not PLATFORM-ROUTE-01), so the test's code stays. The test did not load under Node (JSON …
- T0.23 · 2026-11-28 02:29 Decision on the blocking review finding (nginx upstream): option 1. This ticket introduced the /v1/ proxy, so the fixed `http://platform:8000` upstream, which stops the image where no host is called platform (Helm), is …
- T0.23 · 2026-11-28 02:38 Evidence: tests-evidences/playwright-refused-call.txt replaced by the verbatim output of the same checks, run by the coordinator (the back-office image alone stays up and serves / with 200; under compose.e2e.yaml the …

- ⏸️ The 99h35m38s between runs is summed over 25 tickets that waited at the same time: the wall time with no run at
  all was 1h30m07s.

## 🎛️ Levers to improve the harness

Ranked by priority, then by expected gain. Gains are drawn from the evidence: an upper bound when the lever removes
the whole cost, **not known** when nothing measures it. Every lever stays in the table once done, so that P1's report
can measure it.

| ID | Lever | Evidence (numbers and files) | Expected gain | Cost | Rule or file to change | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **LV-P0-01** | 🧪 Make the checks that failed in Verify fail in the worker first: run the repository tests a change selects (`detect_changes`), the folder limit across open tickets and a clean-checkout build in the SubagentStop hook of the task that touches them | 39 of 97 verify rounds failed, 17 check stops in 15 tickets, 40 runs beyond the minimum; causes named in the events of T0.02, T0.07, T0.08, T0.10, T0.11, T0.15, T0.19, T0.21, T0.24 | 🔁 up to 17 stopped runs and their re-runs; ⏱️ part of the 2h15m48s of Verify and of the 1h02m21s of gates | M | TKT-13, `.claude/hooks/check_touched.py`, `.claude/hooks/layer-checks.json` | 🔴 | ✅ Done, [#915](https://github.com/gpbcom/SimpleERP/pull/915) |
| **LV-P0-02** | 🔒 Check in P1 that shared files have one owner: the file lock and the folder limit across tickets of [#905](https://github.com/gpbcom/SimpleERP/pull/905), and rebuild `uv.lock` and `pnpm-lock.yaml` from the ticket's clean tree at `finish` | 7 review stops; T0.03, T0.05, T0.09, T0.10, T0.12 each 3 blocking findings, `uv.lock` named in T0.10's events and follow-ups; 21 plan changes, most for an unowned file | 🔁 up to 7 review stops and 15 blocking findings; 🟣 the reviews of those rounds | S (measure) to M (lock rebuild) | TKT-16, `.claude/scripts/tickets/ticket_tree.py` (`finish`), `.claude/scripts/tickets/tickets.py` | 🔴 | ✅ Done, [#915](https://github.com/gpbcom/SimpleERP/pull/915) |
| **LV-P0-03** | 🧩 Pin the interface the tests are written against, and let the test-writer prove its tests load (`pytest --collect-only`, `vue-tsc --noEmit`) before its hand-off | 25 rounds sent 49 blocking files back; 115 fix steps (test-writer 65); 79 failed worker steps; 43 retries; 9 wave stops | 🔁 most of the 115 fix steps; 🪙 part of the test-writer's 94.47M and the implementers' 133.35M | M | TKT-4, TKT-19, `.claude/agents/test-writer.md`, `.claude/agents/planner.md` | 🔴 | ✅ Done: the planner's pinned interface in [#912](https://github.com/gpbcom/SimpleERP/pull/912), the test-writer's load check in [#915](https://github.com/gpbcom/SimpleERP/pull/915) |
| **LV-P0-04** | 🏃 Run the fixed commands of the workflows (done check, plan check, start rule, docs check, `integrate` without conflict) as plain command steps, or in one runner step per gate, instead of one haiku agent each | runner: 404 steps, 36.64M tokens, 46m55s, at least 35k tokens a step for one command; gate phase 1h02m21s over 90 runs | 🪙 up to 36.64M (8 %); ⏱️ up to 46m55s | M | TKT-7, `.claude/workflows/ticket-run.js`, `.claude/workflows/ticket-plan.js`, `.claude/agents/runner.md` | 🟡 | ✅ Done, [#912](https://github.com/gpbcom/SimpleERP/pull/912) |
| **LV-P0-05** | 🔵 Call the sonnet integrator only on a conflict; let a command step or haiku run `ticket_tree.py integrate` otherwise | integrator: 302 steps, 47.98M sonnet tokens, 25k of output (0.05 %); 156 "Integrate (Waves)" events, those of T0.10 all "0 blocked" | 🪙 most of 47.98M sonnet tokens | S | TKT-7, `.claude/workflows/ticket-run.js`, `.claude/agents/integrator.md` | 🟡 | ✅ Done, [#912](https://github.com/gpbcom/SimpleERP/pull/912) |
| **LV-P0-06** | 🟣 Give the planner its facts ready (the open tickets' files, the shared files, the folders near five files, the interfaces of the prerequisites) and fewer turns | 25 plans, 2h55m49s, 38.70M opus tokens, 1.55M a plan, the smallest 919k; 21 plan changes later | 🪙 part of 38.70M opus; 🔁 fewer plan changes | S | TKT-3, TKT-7, `.claude/workflows/ticket-plan.js`, `.claude/agents/planner.md` | 🟡 | ✅ Done, [#912](https://github.com/gpbcom/SimpleERP/pull/912) |
| **LV-P0-07** | 🧐 Continue the confirm-only review on a re-run when the previous run stopped on blocking findings, instead of a new full review | 33 full reviews for 25 tickets (8 extra), 17 confirm rounds; reviewer 48.53M opus, 0.97M a review | 🪙 up to 8 full reviews of opus, about 7.8M | S | TKT-12, `.claude/workflows/ticket-run.js` | 🟡 | ✅ Done, [#912](https://github.com/gpbcom/SimpleERP/pull/912) |
| **LV-P0-08** | 📚 Shrink the context every session loads: keep a short index of the TKT rules in `.claude/rules/` and move the long rule text where agents read it on demand | 100,814 bytes loaded into every session during P0, 66,216 of them `.claude/rules/tickets.md`, and 124,463 (89,364) on `origin/develop` now; 1,647 steps; a step's first call 34k tokens at the smallest | 🪙 not known (no measure of tokens per source); every one of the 1,647 steps pays it | M | TKT-22, `.claude/rules/tickets.md`, `CLAUDE.md` | 🟡 | ✅ Done, in the pull request of the rules index after [#919](https://github.com/gpbcom/SimpleERP/pull/919): the index `.claude/rules/tickets.md` fell from 93,659 to 10,291 bytes, and what every session loads from 128,758 to 42,436, each rule in full in `docs/harness/rules/tkt-<n>.md` |
| **LV-P0-09** | 🧾 Let a script write the scribe's event rows (`progress.py event`), and keep the scribe for the review note | scribe: 136 steps, 29.38M haiku tokens, 1h09m34s | 🪙 up to 29.38M; ⏱️ up to 1h09m34s | S | TKT-10, `.claude/scripts/reports/progress.py`, `.claude/agents/scribe.md` | 🟡 | ✅ Done: the command in [#914](https://github.com/gpbcom/SimpleERP/pull/914), the workflows' event rows written by it in [#919](https://github.com/gpbcom/SimpleERP/pull/919) |
| **LV-P0-10** | 🧱 Rehearse the harness before a phase: run one pilot ticket of each new kind (service image, front end, Compose, Helm, Terraform) and fix its gaps before the group starts | 12 harness and fix merges during P0 (81 files, 4,289 lines), 14 after; [#878](https://github.com/gpbcom/SimpleERP/pull/878) held T0.03 and T0.05; the harness work cost 93.47M tokens | 🔁 the stops each mid-phase gap caused; ⏱️ not known | M | TKT-20, `.claude/skills/issue-run/SKILL.md` | 🟡 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914) |
| **LV-P0-11** | 🚦 Check in P1 that the image build, the scan and the e2e run before the push: [#905](https://github.com/gpbcom/SimpleERP/pull/905) added the image scan and its routing to `checks.py` after P0 | 3 of 19 pull requests failed a check after the push (#888, #894, #900), 36 and 34 minutes open for the first two | 🔁 up to 3 post-push failures; ⏱️ up to 1h10m of pull requests open | S (measure) | TKT-6, `.claude/scripts/tickets/checks.py` | 🟡 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914) |
| **LV-P0-12** | 🤖 Find why 4 pull requests were merged outside `automerge.yml`, now that it judges each check by its latest run ([#905](https://github.com/gpbcom/SimpleERP/pull/905)) | #879, #888, #894, #902 carry GitHub's default merge title (8 tickets); #879, #894 and #902 are `needs-person`; #888 had a failing check | 👤 the person's manual merges | S | TKT-15, TKT-28 | 🟢 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914): three changed `.github/workflows/` (`needs-person` by design), #888 waited on stale failures that #905 no longer counts |
| **LV-P0-13** | ⏩ Skip the re-verify of the push run when the ticket's tree has not changed since the last verify that passed | 28 push approvals, each followed by a verify of about a minute (71 seconds a verifier step) | ⏱️ up to about 28 verifier steps | S | TKT-18, `.claude/scripts/tickets/checks.py` | 🟢 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914) |
| **LV-P0-14** | 📏 Recalibrate `hours.agent` of the ticket graph from the measured agent time | 22h24m00s estimated during P0, 15h51m24s measured then (0.71); at the new sizes 14h35m24s against 16h01m19s (1.10), 16 tickets over | 📅 a truer parallel plan | S | `docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json`, `.claude/scripts/reports/roadmap_gantt.py` | 🟢 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914) (S 0.28, M 0.57, L 0.8 h) |
| **LV-P0-15** | 📊 Measure what this report could not: the person's real review time (a start and an end event), the coordinator's harness work (time and tokens), the tokens of the fixed context | the code review waits of 2 to 4 minutes were approvals under the P0 standing order; the coordinator's 754.30M tokens, and the double count of the first version, were unknown until it | 📈 the next report can rank LV-P0-08 and LV-P0-10 on numbers | S | TKT-10, TKT-30, `.claude/scripts/reports/efficiency.py` | 🟢 | ✅ Done, [#914](https://github.com/gpbcom/SimpleERP/pull/914) |

**Why the 🔴 levers came first.**

- **LV-P0-01** attacks the largest rework: 17 of the 90 `ticket-run` runs stopped on checks, and each stop costs a
  re-run with its gate, its verify and often a new full review. Measure in P1: verify rounds failed over all rounds
  (P0: 39 of 97) and check stops (P0: 17).
- **LV-P0-02** was mostly closed by [#905](https://github.com/gpbcom/SimpleERP/pull/905), and
  [#915](https://github.com/gpbcom/SimpleERP/pull/915) did the rest. Measure in P1: review stops (P0: 7) and plan
  changes for an unowned file (P0: most of 21).
- **LV-P0-03** is the price of writing the tests first (TKT-4) without a pinned contract. Measure in P1: blocked
  rounds (P0: 25 for 49 files), fix steps (P0: 115) and retries (P0: 43).

**What the corrected figures change.** The coordinator's 754.30M tokens are now the largest item P0 measured, and no
lever of this table addresses them: P1's report should rank one, once it can say what the main session spent them on.
Among the levers done, the opus ones (LV-P0-06, LV-P0-07) weigh less than the first version said (87.25M of opus in
all, not 183.98M), and the haiku ones (LV-P0-04, LV-P0-09) weigh 66.02M together, not 108.97M.

## 📎 Data sources

- **Command:** `python3 .claude/scripts/reports/efficiency.py collect --phase P0` (and `--json`), run again on
  2026-11-28 on `origin/develop` at `39aa82ae5`, with GitHub known (`gh` logged in): the pull requests' open-to-merge
  times, the `needs-person` labels and the check runs of every commit of the tickets' pull requests come from it.
  The first version ran at `080d2a4b4`.
- **Measured again before it:** `python3 .claude/scripts/reports/progress.py timings --ticket T0.NN --write` for T0.01
  to T0.25 (each API call counted once, [#914](https://github.com/gpbcom/SimpleERP/pull/914)), and
  `python3 .claude/scripts/reports/progress.py coordinator --phase P0 --until 2026-11-28T18:52:28 --write`, the start
  of P1's first ticket, so that the coordinator's figures hold P0 and its harness fixes but no P1 work. Both read the
  transcripts under `CLAUDE_CONFIG_DIR` (TKT-24).
- **Files read:** `docs/tickets/T0.01/` to `docs/tickets/T0.25/` (`PROGRESS.md`: the ⏱️ Timings block written by
  `progress.py timings`, the 📝 Events and the 🔜 Follow-ups; `REVIEW.md`; `PLAN.md`; `tests-evidences/`),
  [`HARNESS-WORK-P0.md`](HARNESS-WORK-P0.md), the ticket graph
  `docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json` (dependencies, sizes, `hours.agent`), the
  first-parent merges of `origin/develop` and the commits they brought, and the sizes of `CLAUDE.md`, `AGENT.md` and
  `.claude/rules/tickets.md`.
- **Computed here from the collector's figures:** the ratios and shares (each names its two figures), the idle wall
  time (wall time minus busy time), the critical path's waiting (wall time minus its agent time), the 40 extra runs
  (115 minus 3 per ticket), the averages per ticket, per plan and per step, the ratios of the corrections (first
  version over this one), and P0's whole bill (the ticket workflows plus the coordinator).
- **Limits:** the times of `PROGRESS.md` are the local times of the machine that wrote them, and git dates are read in
  this machine's local time; token figures are summed from the rounded values of `PROGRESS.md` (k: thousand, M:
  million); the agent time of a kind adds up steps that ran in parallel; the time between runs is summed over tickets
  that waited at the same time; the person's reading time and money are not in the repository and are written as not
  known; the coordinator's work is split by branch, not by task or model.
