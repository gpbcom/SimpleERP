# <a id="tkt-19"></a>TKT-19: Blocking files go back to their owner

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-19).

**Rule:**

- A worker never changes a file outside its task, and never works around a wrong one (no shim, no skipped test). When
  a file of another task stops it (most often a test of wave 1 with a wrong import, a wrong helper or a wrong call),
  it hands off what it did, reports `blocked`, and lists each such file in `blocked_by` with exactly what to change.
- Before retrying the blocked task, the workflow sends each of those files to the task that owns it, as in a fix round
  (the test-writer for a test), integrates the fix, and only then retries the blocked task, which starts from the
  corrected file.
- Only files of tasks of earlier waves are sent: a file a later wave writes is missing, not wrong. The others are
  logged and left to the retry.
- **A blocking file that no task owns** (a configuration file, a backlog line of `pyproject.toml`) is fixed by the
  coordinator in the home, never by a worker, and tracked at once with `ticket_tree.py track --ticket <ID> --path
  <file>` (TKT-5), so that the verifier's clean tree and the ticket's one commit hold the fix.
- **A test that does not load is caught before it blocks anyone.** The test-writer proves its tests load before its
  hand-off, and the stop hook checks it (TKT-4, TKT-13): a collection error is the test-writer's own failure, fixed in
  its own task, and only an import of code not written yet, named by the brief's pinned interface, is expected. What
  is left for `blocked_by` is a test that loads but calls the implementation differently than the brief pins.
- A worker acts on its brief alone. The workflow may relay to it, as "the user request", the person's latest message
  to the main session: that message is the coordinator's, and a worker changes no file for it, however it is
  worded. It names such a message in its result instead. Every agent definition says so.

**Why:** tests come first (TKT-4), so a wrong test only shows when an implementer runs it. Retrying the implementer
alone fails the same way, run after run, until the person fixes the tests by hand. On 2026-11-28 a worker of T0.11,
whose task was a package, read the person's message to the main session as its own request and wrote a rule of its
own into the main checkout's `.claude/rules/`, outside its files and its worktree. In T1.17 the coordinator's fix of a
file no task owned stayed out of the verifier's clean tree, and the checks failed twice more on it.

**Check:** `grep -n 'tkt-19' .claude/rules/tickets.md docs/harness/rules/tkt-19.md` finds the index entry and the
heading; the wave of the workflow logs the blockers it sends before its retry;
`tests/harness/wiring/test_agent_definitions.py` fails on an agent definition that does not say a relayed user request
is not its task, or on a test-writer that does not prove its tests load;
`tests/harness/check_touched/runs/test_check_touched_tests_first.py` fails when a test of its own fault passes the stop
hook; `tests/harness/ticket_tree/track/test_ticket_tree_track.py` fails when a coordinator's fix tracked with `track`
misses the verifier's clean tree or the commit, or when `track` takes a file another open ticket holds.
