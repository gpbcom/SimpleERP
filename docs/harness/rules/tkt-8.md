# <a id="tkt-8"></a>TKT-8: No invented facts

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-8).

**Rule:** an agent that meets a question the specifications do not answer does not guess silently: it takes the
most conservative option, records it as an **assumption** in its result, and the scribe lists every assumption in
`PROGRESS.md`. The reviewer checks each assumption against the specifications and rejects any that contradicts them.

**Why:** the person approves the plan, not every detail; assumptions must stay visible.

**Check:** the reviewer's verdict lists the assumptions it accepted.
