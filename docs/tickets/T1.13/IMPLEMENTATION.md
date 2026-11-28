# T1.13: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The integration never merges, pushes or deploys, and the base branch stays unchanged (BR-F25-05, criterion 8 of [TICKET.md](TICKET.md)).
- A conflict is never resolved by the release engineer: the pick is aborted and the architect gets it (BR-F25-26, criteria 2 and 5).
- No worker resumes before a maintainer approves the changed contract (BR-F25-23, criterion 6), judged by T1.07's gate.
- Commits are applied in dependency order from the contract's starting commit (BR-F25-24, criterion 4).
- It is built on the harness of `.claude`, with no second set of agents (D567, TKT-31, [TICKET.md](TICKET.md)).
- Temporary worktrees are removed whatever happens (TKT-27).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the code lives | A new module of `.claude/scripts/team/`, called by `ticket_tree.py` | A class in `erp_harness` | Breaks the TKT-33 backlog rule, to be fixed later |
| [D2](#d2) | How commits are applied | Cherry-pick of each handoff commit in a temporary worktree | Merge of each role branch | Commit ids change; the source ids are kept in the record |
| [D3](#d3) | How the contract's approval is judged | T1.07's `ContractLifecycle.gate` | Read the `state` field only | Labels and status are not seen by the gate |
| [D4](#d4) | What a conflict does | Abort, write `conflict.json`, send the contract back to Draft | Stop and leave the contract Approved | The contract file is edited directly, outside the audit list |
| [D5](#d5) | Continuing after an approved revision | Keep the picks already applied when they are the first of the new order | Rebuild the branch from the starting commit | Refuses a branch it cannot prove consistent |

## <a id="d1"></a>D1: Where the code lives

**Chosen:** a module file with functions · **Where:** [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) · **Source:** read from the diff, and the review note

| Option | For | Against |
| --- | --- | --- |
| ✅ Module in `.claude/scripts/team/`, imported by [`ticket_tree.py`](../../../.claude/scripts/tickets/ticket_tree.py#L20) | Beside the other team scripts, which are also on the backlog ([`pyproject.toml:70`](../../../pyproject.toml#L70)); the roadmap says "built on `ticket_tree.py integrate`" | No class, no logging, a plain error and a `sys.path` insert; the backlog line grows against TKT-33 |
| Classes in `erp_harness` | Follows AGENT.md and the converted contract code ([`contract_lifecycle.py`](../../../.claude/scripts/erp_harness/contracts/contract_lifecycle.py)) | Reason it was not done: open point; the review note says only that the ticket began before the rule |

**Trade-off:** the ticket works and passes its checks, at the cost of a debt listed in the follow-ups.

**Revisit when:** the conversion to `erp_harness` is ticketed (TKT-33).

## <a id="d2"></a>D2: How commits are applied

**Chosen:** cherry-pick · **Where:** [`../../../.claude/scripts/team/integration.py:272`](../../../.claude/scripts/team/integration.py#L272) · **Source:** UC-F25-33 and the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Cherry-pick each commit of the handoff | The handoff lists commits, so the order inside a role is kept; a failure aborts one pick cleanly | Each pick gets a new commit id, so the record keeps `source_commit` and `commit` |
| Merge each role's branch | Keeps original ids | A merge is the release engineer's forbidden act (BR-F25-05) and a conflict would leave a merge to resolve |

**Trade-off:** new ids, recorded beside the source ids.

**Revisit when:** verification needs the original ids on the candidate.

## <a id="d3"></a>D3: Judging the approval

**Chosen:** `ContractLifecycle.gate` · **Where:** [`../../../.claude/scripts/team/integration.py:154`](../../../.claude/scripts/team/integration.py#L154) · **Source:** review note

| Option | For | Against |
| --- | --- | --- |
| ✅ `gate` with empty labels and a Ready status | Checks state, approval record, version and digest, so a contract set to Approved by hand or edited later is refused (tests in [`test_team_integration_refusals.py:145-157`](../../../tests/harness/team_integration/test_team_integration_refusals.py#L145-L157)) | It never sees a `needs-maintainer-approval` label put back on the ticket |
| Read `state == "Approved"` only | Simple | A hand-edited contract would pass (BR-F25-23) |

**Trade-off:** the label and status part of the gate is always satisfied.

**Revisit when:** the caller has the real ticket labels and status.

## <a id="d4"></a>D4: What a conflict does to the contract

**Chosen:** back to Draft at the same version, approval cleared · **Where:** [`../../../.claude/scripts/team/integration.py:320`](../../../.claude/scripts/team/integration.py#L320) · **Source:** BR-F25-26, review note

| Option | For | Against |
| --- | --- | --- |
| ✅ Back to Draft, `approval` set to null | The gate then refuses any run until a new approval (criterion 6) | Written directly to the file, not through a lifecycle transition, so no audit entry |
| Leave the contract Approved | No edit | The architect's change would need no approval, against BR-F25-23 |

**Trade-off:** no audit entry for this move; the cause is in `conflict.json` and the events.

**Revisit when:** the audit of E-F25-10 is brought by a later ticket (open point: none is named).

## <a id="d5"></a>D5: Continuing after a revision

**Chosen:** keep applied picks that are the first of the new order, and refuse otherwise · **Where:** [`../../../.claude/scripts/team/integration.py:230`](../../../.claude/scripts/team/integration.py#L230) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Reuse the branch | Keeps work already applied and tested ([`test_team_integration_conflict.py:168`](../../../tests/harness/team_integration/test_team_integration_conflict.py#L168)) | A branch with no record is refused, including one left after a git failure |
| Recreate the branch every run | No such state | Reason to reject it is not recorded: open point |

**Trade-off:** a refusal needs a person to delete the branch.

**Revisit when:** the failed-creation follow-up is fixed.

## 📝 Assumptions behind the choices

- Extending `.claude` with no second set of agents: supports [D1](#d1).
- Running the checks and recording the candidate are part of this ticket: supports [D2](#d2) and the result record.
- Re-approval is T1.07's approval: supports [D3](#d3) and [D4](#d4).
