# <a id="tkt-22"></a>TKT-22: Every rule names what enforces it

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-22).

**Rule:**

- Every rule (TKT) has an entry in `.claude/rules/enforcement.json`: the tests, scripts, hooks,
  workflows, CI jobs and agents that enforce it, each with what it checks, and every file it names exists.
- At least one enforcer of each rule is not an agent's reading: a test, a script, a hook, a workflow or a CI job. A
  rule checked by reading only is a wish.
- An obligation a specification puts on the code is enforced where the code is built: in the ticket harness. The
  screens of a front-end ticket are checked by the ticket check, the plan check and the reviewer (TKT-21).
- A new rule, or a gap closed, adds its entry in the same change.
- **No check counts the rules by hand.** The rules are numbered TKT-1 to TKT-n without a gap or a repeat, each with its
  page, and the tests read that from the files: a ticket that adds a rule (with the next free ID) changes no test.
- **The rules are a short index and one page per rule** (LV-P0-08). The index `.claude/rules/tickets.md`, which every
  session loads, holds one entry per rule: its anchor `tkt-<n>`, its ID linked to its page, its title and a statement
  of at most three lines. The full text, **Rule**, **Why** and **Check**, is the page `docs/harness/rules/tkt-<n>.md`,
  under the heading `# <a id="tkt-<n>"></a>TKT-<n>: <title>`, read when the rule is applied;
  `docs/harness/rules/README.md` says what the rules work on and how they change. A rule that changes changes its
  page, and its statement when the change is one the statement says.
- **What every session loads stays under a byte budget:** `CLAUDE.md`, `AGENT.md` and every `.claude/rules/*.md`
  together at most **48,500 bytes**, and the index at most **12,000**. The budget was set at about a tenth above their
  size when the index was made (42,436 bytes, the index 10,291), at 47,000, and raised to 48,500 on 2026-11-29 by
  T1.38 for the D576 rules of `AGENT.md` (one `enums.py` per folder, grouped exceptions, `test_enums.py`), once their
  transition text was trimmed. A change that would pass it shortens what it adds to those files, or raises the budget
  here with its reason.

**Why:** a rule without an enforcer is found missing only when it has already failed: a front-end ticket would merge
with its screens untested, and nobody would see it before the next phase. Every session, the main one and each of the
1,647 agent steps of P0, loaded the whole text of the rules: 100,814 bytes of instructions during P0, 66,216 of them
the rules, and 128,758 (93,659) once the levers of P0 were merged, read whether or not a rule applied
([the P0 report](../../tickets/HARNESS-EFFICIENCY-P0.md), LV-P0-08).

**Check:** `tests/harness/wiring/test_enforcement.py` fails when a rule has no entry, an entry names a rule that does
not exist or a file that does not exist, a rule has only agents as enforcers, or the rules are not numbered TKT-1 to
TKT-n with their pages; it passes, unchanged, on an index with one more rule. `tests/harness/rules/test_rules_index.py`
fails when the files every session loads pass their byte budget, an index entry links no page or a page of another
rule, a page has no entry, a page lacks its heading, its Rule, its Why or its Check, or a statement is longer than
three lines.
