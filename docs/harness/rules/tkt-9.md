# <a id="tkt-9"></a>TKT-9: Progress every 2 minutes

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-9).

**Rule:** as soon as `/ticket-plan` or `/ticket-run` is launched, the main session arms the Monitor tool with

```bash
python3 .claude/scripts/reports/progress.py watch --every 120 --run <run id>
```

(`timeout_ms` 1800000, re-armed at each expiry until the run ends). Each update is an **exhaustive report with colour
icons**:

| Line | Holds |
| --- | --- |
| Header | ⏳ running, 🏁 ended or ❌ failed; workflow and ticket; 🕒 time; ⏱️ elapsed minutes; 🪙 tokens |
| 📍 Phases | Every phase of the workflow: ✅ done ▸ 🔄 running ▸ ⬜ waiting |
| 👥 Agents | Counts done and running, then one line per agent: ✅ 🔄 ❌ state, label, model (🟣 opus 🔵 sonnet 🟢 haiku 🟠 fable), ⏱️ duration, 🪙 tokens, 📝 result summary |
| 💰 Tokens by model | The tokens of the run per model, to follow the cost tier of TKT-7 |

The session relays each report to the person in full, keeping the icons, and a last one when the run ends, fails or
stalls (⚠️ no change for 20 minutes). The same script with `once` gives the report on demand.

**Every sub-agent, not only the ticket workflows.** Whenever the main session runs work in the background (sub-agents
of the Agent tool, a Workflow, a long shell job, a Monitor), the same 2-minute update lists **each of them, one line
each**:

| Field | Holds |
| --- | --- |
| State | 🔄 working, ✅ finished, ❌ failed, ⚠️ silent (no file changed and no output for 10 minutes) |
| Task | What it was asked to do, in a few words, and the files or folders it owns |
| 🔧 Doing now | Its latest visible action: the last file it changed (path, and how long ago), or the last line of its log |
| 📊 Results so far | Its own counts (items done, confirmed, corrected, left), or the step reached |

and ends with the machine's **🖥️ CPU** (percentage and load) and **🧠 RAM** (used of total, swap), naming any process
that takes more than half the CPU. A sub-agent's activity is read from the files it owns and its own report file,
never by reading its transcript.

**Why:** a ticket run takes from minutes to hours in the background; the person must see it moving without asking.

**Check:** the conversation shows an update at least every 2 minutes for the whole run.
