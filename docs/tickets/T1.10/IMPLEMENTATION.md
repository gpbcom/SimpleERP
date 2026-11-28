# T1.10: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- One role, one worktree, one starting commit, and a handoff without its commits and checks is refused (BR-F25-24, BR-F25-25, see [TICKET.md](TICKET.md)).
- A write to a file another role owns is refused and recorded (BR-F25-22), and the same check holds for commits made through Bash, which no write hook sees.
- No mocks, no `Any`, no `|` unions ([`AGENT.md`](../../../AGENT.md)); tests use real git. The harness scripts keep the module-level function style of [`.claude/scripts/tickets/ticket_tree.py`](../../../.claude/scripts/tickets/ticket_tree.py).
- A worker may commit only on `team/<ID>/<role>` branches, never push them (D567, TKT-32).
- T1.07's contract and its gate are reused, not changed.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Rule number | TKT-32 | Reuse TKT-30 named in the brief | Brief's grep on `tkt-30` is not the new rule |
| [D2](#d2) | Exception to "no commit" | One-line exceptions in TKT-5 and TKT-15 | Rewrite the TKT-5 bullet | TKT-5 reads absolute until the exception |
| [D3](#d3) | Contract check | Reuse T1.07's `gate` | Compare state only | Coupled to the gate's signature |
| [D4](#d4) | Starting commit | `git rev-parse --verify` | Trust the stored sha | One git process |
| [D5](#d5) | Idempotence of `start` | Read the team record first | Probe each worktree | A deleted worktree needs the record removed by hand |
| [D6](#d6) | Rollback | Remove only what this run created | Remove every `team/<ID>/*` branch | More bookkeeping |
| [D7](#d7) | Record writes | Sidecar `.lock` with `fcntl.flock` | Lock the data file, or write then rename | Extra file, non-atomic write |
| [D8](#d8) | Git helpers | Import from `ticket_tree` | Re-implement | `sys.path` coupling |
| [D9](#d9) | Write guard cost and failure | Marker lookup at two git tops, broad except before a marker | Narrow exceptions | May hide a bug in the hook |
| [D10](#d10) | Branch name | `TEAM` regex, own refusal | Add `team/` to `GITFLOW` | One more constant |
| [D11](#d11) | Check command | `subprocess.run(shell=True)` | `shlex` split | Command string must be trusted |
| [D12](#d12) | Handoff state | In the numbered file | Separate verdict file | State is rewritten in place |
| [D13](#d13) | File list of a branch | `git diff --no-renames` | `-M` parsing both paths | A rename is two entries |
| [D14](#d14) | Test style | Real git, subprocesses, by-path loading | Mocks, imports, conftest | Slower tests |

## <a id="d1"></a>D1: Rule number

**Chosen:** TKT-32 · **Where:** [`.claude/rules/tickets.md:947`](../../../.claude/rules/tickets.md#L947) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ TKT-32 | TKT-30 and TKT-31 exist, and the wiring test requires numbers without gap or repeat (TKT-22) | The brief's grep for `tkt-30` finds only the old rule |
| Reuse TKT-30 | Matches the brief | Would overwrite the efficiency rule |

**Trade-off:** a mismatch with the brief wording, against a valid rule file.

**Revisit when:** never needed; the number is fixed.

## <a id="d2"></a>D2: Exception to "no commit"

**Chosen:** a one-line exception in TKT-5 ([`tickets.md:178`](../../../.claude/rules/tickets.md#L178)) and TKT-15 ([`tickets.md:442`](../../../.claude/rules/tickets.md#L442)) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Exceptions pointing to TKT-32 | Touches nothing else in those rules | The bullet "No agent runs git commit" reads absolute until the reader reaches the exception |
| Rewrite the TKT-5 bullet | One reading | Changes a rule beyond this ticket |

**Trade-off:** a slightly awkward read, for a minimal change.

**Revisit when:** T1.13 integrates the team and the rules are reworded together.

## <a id="d3"></a>D3: Reuse T1.07's gate

**Chosen:** [`worker_contract.py:40`](../../../.claude/scripts/team/worker_contract.py#L40) · **Source:** K10

| Option | For | Against |
| --- | --- | --- |
| ✅ `contract_lifecycle.gate` | Catches an edit after approval (a test requires it), no second parser | Coupled to the gate's signature; it is called with no labels and status Ready (see follow-ups) |
| `state == "Approved"` only | Simple | Misses a digest mismatch |
| Re-implement the digest check | No coupling | Two copies of one rule |

**Trade-off:** coupling, for one digest rule. **Revisit when:** the CI wiring passes the ticket's real labels.

## <a id="d4"></a>D4: Starting commit resolution

**Chosen:** [`worker_contract.py:47-60`](../../../.claude/scripts/team/worker_contract.py#L47-L60) · **Source:** K10

| Option | For | Against |
| --- | --- | --- |
| ✅ `rev-parse --verify <v>^{commit}` | Full sha from an abbreviation, unknown commits refused | One git process |
| Trust the stored sha | No process | An unknown or abbreviated sha reaches `worktree add` |

**Trade-off:** one git call. **Revisit when:** never needed.

## <a id="d5"></a>D5: Idempotence of start

**Chosen:** [`worker_worktrees.py:144`](../../../.claude/scripts/team/worker_worktrees.py#L144) · **Source:** K12

| Option | For | Against |
| --- | --- | --- |
| ✅ Read the record first: same commit keeps, other commit refused | Simple and safe (TKT-23: a command can run again) | A deleted worktree needs the record removed by hand |
| Probe each worktree and branch | Self-healing | More cases |
| Recreate missing worktrees | Self-healing | Could hide a lost worker's commits |

**Trade-off:** manual repair of a lost worktree. **Revisit when:** T1.13 needs to resume a team after a crash.

## <a id="d6"></a>D6: Rollback

**Chosen:** [`worker_worktrees.py:59`](../../../.claude/scripts/team/worker_worktrees.py#L59) and [`:69`](../../../.claude/scripts/team/worker_worktrees.py#L69) track `(path, branch, made_branch)` · **Source:** K12

| Option | For | Against |
| --- | --- | --- |
| ✅ Remove only what this run created | Never deletes a branch a person made; TKT-27 cleanup | More bookkeeping |
| Remove every `team/<ID>/*` branch | Simple | Could delete earlier work |

**Trade-off:** bookkeeping. **Revisit when:** never needed.

## <a id="d7"></a>D7: Locking the record lists

**Chosen:** [`worker_record.py:139`](../../../.claude/scripts/team/worker_record.py#L139) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Sidecar `.lock`, `fcntl.flock`, rewrite in place | The lock stays valid while the data file is rewritten | An extra file per list; not atomic on a crash |
| Lock the data file | No extra file | Lock lost when the file is replaced |
| Temp file and rename | Atomic | Same lock problem |

**Trade-off:** a crash during a write could leave a partial list. **Revisit when:** a lost entry is ever seen.

## <a id="d8"></a>D8: Reuse `ticket_tree` helpers

**Chosen:** `sys.path` import of `JsonData`, `git`, `common_dir`, `git_dir`, `skip_lfs`, `main_checkout` ([`worker_record.py`](../../../.claude/scripts/team/worker_record.py), [`worker_worktrees.py`](../../../.claude/scripts/team/worker_worktrees.py), [`worker_checks.py`](../../../.claude/scripts/team/worker_checks.py)) · **Source:** K09, K12, K14

| Option | For | Against |
| --- | --- | --- |
| ✅ Import | One source of truth for git paths and the LFS rule (TKT-5) | Coupled to its names and to a `sys.path` insertion, as `check_plan.py` already is |
| Re-implement | No coupling | Two copies to keep equal |

**Trade-off:** coupling. **Revisit when:** `ticket_tree` is split into a package.

## <a id="d9"></a>D9: The write guard

**Chosen:** [`guard_ownership.py:113`](../../../.claude/hooks/guard_ownership.py#L113) looks for the marker at the git top of the target's folder, then of the cwd, and [`main`](../../../.claude/hooks/guard_ownership.py#L130) lets everything through on any error before a marker is found · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ Both tops, broad except | Catches a write that leaves the worktree; the hook never blocks outside team mode | Two git calls per write; the broad except also wraps `judge`, so an error after a marker lets the write through (follow-up) |
| Marker of cwd only | Cheaper | Misses a write that leaves the worktree |
| Narrow exceptions | Visible bugs | A bug could block every local edit |

**Trade-off:** the follow-up above is open and the cost per edit is not measured. **Revisit when:** the follow-ups are done.

## <a id="d10"></a>D10: Allowing team branches

**Chosen:** [`gitflow.py:38`](../../../.claude/scripts/github/gitflow.py#L38), [`:139`](../../../.claude/scripts/github/gitflow.py#L139) · **Source:** K11

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate `TEAM` regex, refused in `pre_push` | Specific refusal reason; GitFlow regex unchanged | One more constant |
| Add `team/` to `GITFLOW` | One regex | Would let a team branch be pushed |
| Check in `pre_commit` only | Smaller | A push could still happen |

**Trade-off:** a constant. **Revisit when:** T1.13 integrates the branches.

## <a id="d11"></a>D11: Running a check

**Chosen:** [`worker_checks.py:62`](../../../.claude/scripts/team/worker_checks.py#L62) · **Source:** K14

| Option | For | Against |
| --- | --- | --- |
| ✅ `shell=True`, output inherited | `&&` and redirects work; output streams live | The string must be trusted |
| Capture and re-print | Can store output | Delays output |
| `shlex` split | No shell | Breaks the contract's commands that use shell features |

**Trade-off:** trust in the command, which comes from the approved contract. **Revisit when:** commands come from a source other than the contract.

## <a id="d12"></a>D12: Handoff state storage

**Chosen:** the verdict is written in the numbered handoff file ([`worker_handoff.py:267`](../../../.claude/scripts/team/worker_handoff.py#L267)) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ In place, latest number decides | Every earlier handoff and verdict stays (E-F25-21) | A worker with Bash could edit it (follow-up) |
| Separate verdict file | Verdict apart from the claim | Extra file |
| One `handoff.json` | Simple | Loses history |

**Trade-off:** stored state is trusted by `accepted`. **Revisit when:** T1.13 integrates.

## <a id="d13"></a>D13: Listing the files of a branch

**Chosen:** [`worker_handoff.py:163`](../../../.claude/scripts/team/worker_handoff.py#L163) with `--no-renames`; the test helper does the same at [`tests/harness/worker_handoff_evidence/helpers.py`](../../../tests/harness/worker_handoff_evidence/helpers.py) · **Source:** review fix K15 and K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `--no-renames` | A `git mv` out of another role's folder shows the deleted path, so it is refused (UC-F25-32 error flow 3e) | A rename is two entries a worker must list |
| `--name-status -M` | One line per rename | Parsing two paths per line |
| `--find-renames=100%` | Fewer entries | Still hides exact renames |

**Trade-off:** a longer file list. **Revisit when:** copy detection needs a test (follow-up).

## <a id="d14"></a>D14: How the tests are built

**Chosen:** real git repositories and worktrees under `tmp_path`, scripts run as subprocesses, modules loaded by path, helpers as functions in `helpers.py` ([`tests/harness/worker_record/helpers.py`](../../../tests/harness/worker_record/helpers.py), [`tests/harness/worker_contract/helpers.py`](../../../tests/harness/worker_contract/helpers.py), [`tests/harness/worker_handoff/helpers.py`](../../../tests/harness/worker_handoff/helpers.py)) · **Source:** K01 to K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Real git, subprocess, path loading | [`AGENT.md`](../../../AGENT.md) bans mocks; proves the real command line and git paths; no `sys.path` pollution | Slower (about 60 ms to 1 s a test) |
| Mocks or fake layouts | Fast | Forbidden; would not prove the common-dir behaviour |
| Importing, `conftest` fixtures | Faster, shorter | Conventions: one class a file; exception identity needs the module cached (`functools.cache` in the contract helpers) |

For the contract fixture, [`worker_contract/helpers.py`](../../../tests/harness/worker_contract/helpers.py) approves through T1.07's real `propose` and `decide`, then swaps in a role-keyed `required_checks` and recomputes the digest, because T1.07's `propose` does not accept that shape.

**Trade-off:** tests depend on `contract_lifecycle.py` and on its public `digest()`. **Revisit when:** T1.07's contract shape changes.

## 📝 Assumptions behind the choices

- The gate is called with no labels and status Ready: supports [D3](#d3).
- TKT-32 is the next free rule number: supports [D1](#d1).
