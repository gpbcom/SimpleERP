# <a id="tkt-11"></a>TKT-11: Re-running continues

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-11).

**Rule:** `/ticket-run <ID>` skips every task that `python3 .claude/scripts/tickets/ticket_tree.py status --ticket <ID>` lists
as integrated (the integrator records it when it applies the task's hand-off, TKT-5), and starts from the first wave
with work left. For a ticket started before TKT-5 dropped intermediate commits, a task with a commit
`<ID> <task id>:` on `ticket/<ID>` counts as integrated too. A change to an approved plan (a task's brief or check) is approved by the person
and recorded in 📝 Events before the re-run. **A task whose `brief` or `done_when` changed since its own work was
integrated runs again** (L-94): `integrate` records the print (SHA-256) of the task's brief when its own work is
integrated, never on a fix, and `status` leaves out every task whose print no longer matches `PLAN.md`, listing it under
`changed_briefs`. A task integrated before its print was recorded is taken out by hand with
`ticket_tree.py reopen --ticket <ID> --task <task id>`. A new path a fixer adds under its task's own folders is no such change:
`integrate` appends it to the task's files and records it in 📝 Events, and the approval stays (TKT-19).

**A task taken again continues its earlier attempt** (L-62). Every worker starts with `ticket_tree.py start --ticket
<ID> --task <task id>`, and hands off after each coherent batch of changes, not only at the end. When an earlier attempt
of the task left work (its pending hand-off under `.git/erp/<ID>/pending/<task>.patch`, a task ID's `+` or `/` written
`_`, and its worktree, which is handed off again first), `start` applies it on top of the ticket's work and prints it
under `continued`; the worktree is removed once its work is carried. The new worker finishes that work, re-checking
rather than redoing it, and its hand-off replaces the pending one, so that `integrate` applies it once. A hand-off
already integrated or refused is never continued, and one that no longer applies is copied for the worker to read. A fix
task made of several tasks lists them in plan order (`FIX-K03+K10`, other IDs after them by string), its agent the first
one's, so that the same owners always make the same ID and a fresh run finds its hand-off. In `ticket-run.js`, a worker
or a fixer whose agent ends without its result (the runtime throws: out of context, or at the `maxTurns` limit of its
agent file, L-80) is a task not finished, never a failed run: a wave task gets the wave's one retry, a fixer one retry
at once in the same round, each from its last hand-off, and a retry that ends the same way stops the run with `stopped`
and `next`, before the next verifier or reviewer round. The fixer's retry prompt and the stop name both causes, never
one as the likely one: the stop sends the person to the agent's transcript, which says which.

**Why:** a stop in wave 3 must not pay again for waves 1 and 2. But a task whose brief changed must not be skipped:
on 2026-12-11 the approved fifth plan change of T1.57 gave K20 a new brief, K20 was already listed as integrated, every
later run skipped it, and three verify rounds failed on the test that wanted its new work. And a stop for a plan change must be one the person
needs to judge: on 2026-12-01 T1.40 and T1.42 each stopped for a new path under a folder its task already owned. On
2026-12-04 a fixer of T1.46 that owned the files of ten tasks worked for hours, then ended without its result, out of
context: the runtime threw and the whole run failed, four times, and each fresh run started the fixer again from the
integrated work, so it redid the same work and ran out again.

**Check:** the re-run's timings show no step for the skipped tasks;
`tests/harness/ticket_tree/brief_changes/test_changed_briefs.py` fails when a task whose brief or `done_when` changed
since its own work was integrated is still listed by `status` or `prepare`, when its own work integrated again under
the new brief does not count, when a file added to the task runs it again, or when `reopen` does not take a task
integrated before its print out, once;
`tests/harness/ticket_tree/fixer_files/test_ticket_tree_fixer_files.py` fails when a path a fixer added under its
task's folders leaves `PLAN.md` failing `check_plan.py` or `plan.py check`, or without its approval;
`tests/harness/ticket_tree/continuation/test_ticket_tree_continuation.py` fails when `start --task` does not carry the
last hand-off and the files an earlier attempt changed after it, when the continued work is integrated twice, or when
an integrated task is continued; `tests/harness/workflows/unfinished/test_unfinished_workers.py` fails when a worker or
a fixer that ends without its result fails the run, is not retried once from its last hand-off, or, ending so again,
does not stop the run with `stopped` and `next` before the next verifier, or when the same owners named in another
order make another FIX ID (`mergeTasks` sorts them in plan order, so a fresh run continues the earlier fixer).
