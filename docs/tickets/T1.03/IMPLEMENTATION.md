# T1.03: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Only a maintainer (U47) removes the label, every App is reverted, and Backlog is the only status while the label is on ([BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md), [D452](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)).
- Acceptance criteria 1 to 5 of [TICKET.md](TICKET.md): both events are covered by tests.
- The label is restored "within a minute", read as a target for the reaction time (assumption of [TICKET.md](TICKET.md)).
- The repository is private and has 2,000 free Actions minutes a month, which the sweep must not use up (round 1 of the review, see [D1](#d1)).
- Python rules of [AGENT.md](../../../AGENT.md): one class per file, no nested function, no `Any`, no `|` in types, no underscore attribute, sync methods before async ones. The script lives in `.github/scripts/`, where no layer or models package exists.
- A workflow of `.github/workflows/` is covered by [`tests/ci/workflows/test_workflow_security.py:23`](../../../tests/ci/workflows/test_workflow_security.py#L23).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Frequency of the fallback sweep | Hourly, `23 * * * *` | Every 5 minutes | A move that no event reports waits up to an hour |
| [D2](#d2) | One report per revert | One comment, posted after the label and before the card moves | A comment per action, or after the moves | The text says the card was moved before it is |
| [D3](#d3) | Idempotence of a label removal | Read labels and cards in the same query | Put the label back and comment every time | Needs the project token to be quiet on a re-run |
| [D4](#d4) | How a maintainer is told | A permission call, 404 means no | Treat any permission error as fatal | A failed lookup counts as not a maintainer |
| [D5](#d5) | JSON typing in the script | `Json` alias and `_dict`/`_list` helpers | `assert isinstance` chains, Pydantic | An odd payload is a no-op, not an error |
| [D6](#d6) | Board ids | Read once, cached, owner type by placeholder | Read per move, two query constants | One string substitution |
| [D7](#d7) | Workflow shape | One guard job, label filter in `if` | One job per trigger, filter in the script | Job skipped at no cost, one place for the logic |
| [D8](#d8) | Stand-in `gh` in the tests | Stateful Python script over `world.json` | Canned replies, the release helpers' jq stand-in | A larger fake |
| [D9](#d9) | Test data and cases | Builder functions, parametrized cases | Inline JSON, a fixture file, one test per case | Builders follow the protocol |
| [D10](#d10) | Test of the sweep schedule | Fixed minute, hour not a step below 1 | A full cron parser | Exotic crons are not caught |
| [D11](#d11) | How the guard's rule is documented | An extended Tracking bullet | A new sub-section | A long, dense bullet |

## <a id="d1"></a>D1: Frequency of the fallback sweep

**Chosen:** `23 * * * *` · **Where:** [`.github/workflows/approval-guard.yml:15`](../../../.github/workflows/approval-guard.yml#L15) · **Source:** reviewer round 1, applied by the fix of K04, K05 and K02; read from the diff against [PLAN.md](PLAN.md), which still says every 5 minutes

| Option | For | Against |
| --- | --- | --- |
| ✅ Hourly, minute 23 | About 720 runs a month against 8,640, which fits the free minutes. Minute 23 avoids the load peak at the top of the hour. The label and forwarded status events keep the one-minute target | A status move no event reports waits up to an hour |
| Every 5 minutes (the plan) | Smallest delay for a missed move | 8,640 runs a month would use up the 2,000 free minutes of the private repository and stop all CI (the blocking finding of round 1) |
| Every 6 hours, daily | Cheaper still | Named as alternatives by the worker, but a longer wait than hourly for no gain the review asked for |

**Trade-off:** a delay of up to an hour on the one path that has no native trigger, for keeping CI alive.

**Revisit when:** the repository is public or moves to a plan with more minutes, or the forwarder of `projects_v2_item` (a follow-up, not built here) makes the sweep a true fallback.

## <a id="d2"></a>D2: One report per revert

**Chosen:** one comment, covering the label and the cards, posted after the label is put back and before the cards move · **Where:** [`.github/scripts/approval_guard.py:230-240`](../../../.github/scripts/approval_guard.py#L230-L240) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ One comment before the moves | The tests expect one comment; the report exists even if a move then fails | The text says the card was moved before it is: a follow-up of the review |
| A comment per label and per card | Each text is exact | Several comments on one issue for one event |
| Report after the moves | The text is always true | A failed move leaves no report |

**Trade-off:** a report that can be untrue if the board lacks its Backlog option, against a report that is never lost.

**Revisit when:** the follow-up on `_revert` is done: move first and report a failure, or report the failed move.

## <a id="d3"></a>D3: Idempotence of a label removal

**Chosen:** the labels are read in the same `projectItems` query as the cards · **Where:** [`.github/scripts/approval_guard.py:260-265`](../../../.github/scripts/approval_guard.py#L260-L265) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Labels with the cards (one query) | No extra call; a re-run writes nothing | Without the project token the labels cannot be read |
| Always put back and comment | Needs no read | A re-run comments again |
| A repository-token call to read the labels | Works without the project token | One more call per event |

**Trade-off:** without `PROJECT_TOKEN` the guard puts the label back unconditionally and exits 1, which is the required fallback.

**Revisit when:** the guard must stay quiet with no board token.

## <a id="d4"></a>D4: How a maintainer is told

**Chosen:** `_run` without raising for the permission call; a 404 means not a maintainer, other calls use `_gh` which stops · **Where:** [`.github/scripts/approval_guard.py:181-189`](../../../.github/scripts/approval_guard.py#L181-L189) · **Source:** K03; the conservative reading of the assumption in [TICKET.md](TICKET.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ A failure means not a maintainer | The stand-in's 404 for a stranger leads to a revert; only `admin` and `maintain` count | A real outage of the API reverts a maintainer's removal |
| Treat any permission error as fatal | A maintainer is never wrongly reverted | A stranger's 404 would stop the guard |
| One wrapper with a flag | One helper | Less direct than two small helpers |

**Trade-off:** it errs towards reverting, which is the safe side for an approval gate.

**Revisit when:** a team or a list of logins replaces the role check (open point of the specifications).

## <a id="d5"></a>D5: JSON typing in the script

**Chosen:** a `Json` alias and the helpers `_dict` and `_list` · **Where:** [`.github/scripts/approval_guard.py:134-140`](../../../.github/scripts/approval_guard.py#L134-L140) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ `Json` and helpers | Same alias as `close_done.py`; no assertions; a wrong shape becomes an empty value | A malformed payload is silently a no-op |
| `assert isinstance` chains | The style of `close_done.py` | Assertions in the code |
| Pydantic models | Strict validation | They must live in a models layer, which `.github/scripts` does not have |

**Trade-off:** tolerance over strictness.

**Revisit when:** the script moves under a service with a models layer.

## <a id="d6"></a>D6: Board ids

**Chosen:** read once and cached in `self.board`; the owner type is a placeholder replaced in the query · **Where:** [`.github/scripts/approval_guard.py:204-221`](../../../.github/scripts/approval_guard.py#L204-L221) · **Source:** K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Cache and placeholder | One call per sweep that moves several cards; one query for `user` and `organization` | A string substitution |
| Read for every move | No state | One call per move |
| Two query constants | No substitution | A duplicated query |

**Trade-off:** a small state and a substitution for fewer calls.

**Revisit when:** the board query changes shape.

## <a id="d7"></a>D7: Workflow shape

**Chosen:** a single guard job calling the script, the label filter in `if` · **Where:** [`.github/workflows/approval-guard.yml:27`](../../../.github/workflows/approval-guard.yml#L27) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ One job, filter in `if` | A label event of another label skips the job at no cost; all logic in one tested script | The `if` is tied to the label name |
| One job per trigger | Each trigger is explicit | Logic spread over jobs |
| Filter in the script | One place | The job runs for nothing on every label event |

**Trade-off:** a filter in two places (the `if` and the script's own check at [`:252`](../../../.github/scripts/approval_guard.py#L252)).

**Revisit when:** another event needs its own permissions.

## <a id="d8"></a>D8: Stand-in `gh` in the tests

**Chosen:** a Python script written to `bin/gh` over a `world.json`, matching the markers of each query · **Where:** [`tests/ci/approval_guard/helpers.py:26`](../../../tests/ci/approval_guard/helpers.py#L26) · **Source:** K01

| Option | For | Against |
| --- | --- | --- |
| ✅ A stateful world | Tests assert the final label and status, and that a second sweep writes nothing; an unknown call exits 2 | A larger fake that must track the protocol |
| Canned replies per call | Simple | Cannot show the end state or idempotence |
| The jq-based stand-in of the release helpers | Existing | Not stateful (reason given by the worker) |

**Trade-off:** a bigger fake for tests that read as behaviour. AGENT.md prefers real things to mocks, and this is a real process on the path.

**Revisit when:** the GraphQL queries change.

## <a id="d9"></a>D9: Test data and cases

**Chosen:** builder functions (`world`, `add_issue`, `label_event`, `status_event`), a `Guarding` result with query methods, and parametrized cases · **Where:** [`tests/ci/approval_guard/helpers.py:132-176`](../../../tests/ci/approval_guard/helpers.py#L132-L176) and [`tests/ci/approval_guard/test_status_event.py:47-58`](../../../tests/ci/approval_guard/test_status_event.py#L47-L58) · **Source:** K01

| Option | For | Against |
| --- | --- | --- |
| ✅ Builders and `parametrize` | Bad cases differ by one argument; AGENT.md says to parametrize cases of one behaviour; a failure names its case by id | Builders track the protocol |
| Inline JSON in each test | No helper | Long and repeated |
| A fixture file | Data apart | Tests read less as sentences |
| One test per case | Simple names | Against the AGENT.md rule |

**Trade-off:** helpers to maintain for short tests.

**Revisit when:** the event payloads change.

## <a id="d10"></a>D10: Test of the sweep schedule

**Chosen:** the minute is a fixed number and the hour is not a step below 1 · **Where:** [`tests/ci/approval_guard/test_approval_guard_workflow.py:30-34`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py#L30-L34) · **Source:** the fix round; K02 for the environment check at [`:54-56`](../../../tests/ci/approval_guard/test_approval_guard_workflow.py#L54-L56), done at job level across steps so it is not tied to the step layout

| Option | For | Against |
| --- | --- | --- |
| ✅ Two simple checks | No dependency; catches `*/5 * * * *` and any step on the minute | Misses a comma list of minutes; the second assertion is always true (follow-up) |
| A full cron parser | Computes the real interval | A dependency or code for one test |

**Trade-off:** a check that catches the failure that happened, not every cron.

**Revisit when:** the schedule gets a more complex form.

## <a id="d11"></a>D11: How the guard's rule is documented

**Chosen:** one extended bullet of the Tracking list, with links relative to the page · **Where:** [`docs/technical/delivery/development-process.md:19-30`](../../../docs/technical/delivery/development-process.md#L19-L30) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Extend the bullet | Keeps the page's shape and the brief's scope | Long and dense |
| A new sub-section | Easier to read | Changes the page's structure |
| Absolute GitHub URLs or bare IDs | No path to keep | URLs break locally, bare IDs are not links |

**Trade-off:** relative links break if the page moves folder.

**Revisit when:** the page is reorganised.

## 📝 Assumptions behind the choices

- The hourly sweep is enough for S05's "within a minute" target, because the native label and status events keep it: supports [D1](#d1).
- Only the repository maintainers count, every App and other actor is reverted: supports [D4](#d4).
