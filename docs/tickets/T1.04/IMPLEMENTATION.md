# T1.04: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- One run is active per repository, a second waits and the first is not cancelled; a run stops at 30 minutes or at its turn limit and says so (BR-F25-30, acceptance criteria 2 and 3 of [TICKET.md](TICKET.md)).
- Runs happen on the isolated runner set, which reaches only GitHub and the AI gateway (D442, [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md)).
- Bash is limited to the test, lint and specs-check commands, the full output is off, and the stable prompt comes first (D437, acceptance criterion 4).
- The model route is the T7 gateway once it exists and the listed provider with a vault key until then (REQ-T07-02, D440, acceptance criterion 5).
- Runs are metered and audited without echoing message text (BR-F25-11).
- T1.02's test requires the `allowed_bots` of every Claude action step to equal the list of [`.github/apps/allowed-bots.json`](../../../.github/apps/allowed-bots.json).
- [`AGENT.md`](../../../AGENT.md): one class per file, at most five Python files per folder, no `|` in types, no module-level code outside `__all__`.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How a stop is reported | A script reading the execution file, plus a separate `report` job | Judging only the step outcome | The script runs from a workspace the agent can edit (follow-up) |
| [D2](#d2) | Where the model key and endpoint come from | OIDC vault read and `AGENTS_MODEL_BASE_URL` | A literal provider host or a repository secret | The vault must be reachable from the runners |
| [D3](#d3) | What the agent may run | Exact allow-list, web tools refused | Bare Bash or a broader list | `uv run --package` is not usable by the agent |
| [D4](#d4) | How a second run is held | One concurrency group, no cancel | Cancelling the running one | Only one run waits until T1.15 |
| [D5](#d5) | How the check of the phase risk runs | A manual `agent-check.yml` | A scheduled or per-push check | Needs a person, once |
| [D6](#d6) | How the App token is minted | A step of its own in `agent.yml` | T1.02's composite action | The scope sits in two places (follow-up) |
| [D7](#d7) | Where the runner label is set | A repository variable | A literal label | A wrong value goes unnoticed (follow-up) |

## <a id="d1"></a>D1: How a stop is reported

**Chosen:** `agent_run_report.py run` in the agent job, and a `report` job with `if: always()` · **Where:** [`.github/scripts/agent_run_report.py:97-151`](../../../.github/scripts/agent_run_report.py#L97-L151), [`.github/workflows/agent.yml:134-165`](../../../.github/workflows/agent.yml#L134-L165) · **Source:** PLAN.md (assumption on the second job), read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Script plus separate job | The result element gives turn limit and budget stops exactly. The second job still runs after the 30-minute timeout kills the first. Only `subtype`, `num_turns` and `total_cost_usd` are read, so no message text reaches a log (BR-F25-11) | The report step runs from the workspace the agent has Edit and Write on. `verdict` returns 0 on `completed` whatever the job result |
| Step outcome only | No script | Cannot tell turn limit from budget from error |

**Trade-off:** the integrity gap is accepted for now and listed as a follow-up in [EXPLAIN.md](EXPLAIN.md).

**Revisit when:** the audit of BR-F25-11 is built (T1.12), or before agents get write access to anything that matters.

## <a id="d2"></a>D2: Where the model key and endpoint come from

**Chosen:** a key read from OpenBao by `hashicorp/vault-action` with GitHub OIDC, and the endpoint from `AGENTS_MODEL_BASE_URL`, refused when empty · **Where:** [`.github/workflows/agent.yml:60-84`](../../../.github/workflows/agent.yml#L60-L84), [`.github/workflows/agent.yml:105-123`](../../../.github/workflows/agent.yml#L105-L123) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Vault key, variable endpoint | Matches "key from the vault" of the roadmap row and [`docs/technical/security/security.md`](../../../docs/technical/security/security.md). The same variable moves to the T7 gateway later with no code change. An empty value stops the run, so nothing goes to an unlisted endpoint | The vault, the provider and the package mirrors are not allowed by T1.01's egress yet (follow-up). `vault-action` also exports the key to the environment |
| Literal provider host in the workflow | No variable to set | D440 names no provider yet and a literal would change at the gateway; the tests refuse literals |
| A repository secret for the key | Simpler | The roadmap row asks for the vault |

**Trade-off:** the first manual check will fail until T1.01's egress is settled.

**Revisit when:** T7 lands, or `exportEnv: false` is set.

## <a id="d3"></a>D3: What the agent may run

**Chosen:** an exact allow-list (Read, Glob, Grep, Edit, Write, and Bash for pytest, ruff, mypy, `pnpm -r` lint, typecheck and test, the ticket checks and `readmes.py check`), with WebFetch and WebSearch disallowed · **Where:** [`.github/workflows/agent.yml:132-133`](../../../.github/workflows/agent.yml#L132-L133) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Exact list | D437 and the build study say only the test, lint and specs-check commands. D442 allows no outbound access but GitHub and the gateway | The plan left `uv run --package <service> pytest` out, because its prefix would allow any command, so service tests need another form |
| Bare Bash | Fewer failures | Refused by D437 and by a test |

**Trade-off:** a narrower agent in exchange for a bounded one.

**Revisit when:** T1.05's CI mode refines the list.

## <a id="d4"></a>D4: How a second run is held

**Chosen:** one concurrency group per repository with `cancel-in-progress: false` · **Where:** [`.github/workflows/agent.yml:48-50`](../../../.github/workflows/agent.yml#L48-L50) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Group, no cancel | Meets acceptance criterion 2 with no new code | GitHub keeps one pending run, and a third replaces the second |
| Cancel in progress | Never more than one pending | Breaks BR-F25-30: the first run would be cancelled |

**Trade-off:** a deeper queue is not available yet.

**Revisit when:** T1.15 adds checkpoints and resume.

## <a id="d5"></a>D5: How the phase risk is checked

**Chosen:** a manual `workflow_dispatch` workflow that calls `agent.yml` once with a prompt that changes no file · **Where:** [`.github/workflows/agent-check.yml:5-45`](../../../.github/workflows/agent-check.yml#L5-L45) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Manual check | It costs a model run only when a person starts it. D437 asks to check the action on self-hosted runners first | CI cannot prove acceptance criteria 1 and 2, which need a real pod |
| Build the Claude Agent SDK fallback now | No dependency on the action | D437 keeps it only if the check fails |

**Trade-off:** the answer comes from one manual run.

**Revisit when:** the run fails: then build the SDK fallback.

## <a id="d6"></a>D6: How the App token is minted

**Chosen:** a `create-github-app-token` step inside `agent.yml` · **Where:** [`.github/workflows/agent.yml:85-93`](../../../.github/workflows/agent.yml#L85-L93) · **Source:** read from the diff, review

| Option | For | Against |
| --- | --- | --- |
| ✅ Own step | Self-contained, scoped to this repository by default, permissions match T1.02 | The review notes T1.02 ships [`.github/actions/agents-token/action.yml`](../../../.github/actions/agents-token/action.yml) for this job: two places define the scope, with two action versions |
| T1.02's composite action | One definition | It needs a checkout first. The reason the worker did not use it is not recorded: open point |

**Trade-off:** duplication, listed as a follow-up.

**Revisit when:** the follow-up is done.

## <a id="d7"></a>D7: Where the runner label is set

**Chosen:** `runs-on` set from the variable `AGENTS_RUNNER_SET` · **Where:** [`.github/workflows/agent.yml:47`](../../../.github/workflows/agent.yml#L47) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Variable | Planned before T1.01 landed, so the label was not known | A GitHub-hosted value would move the agent off the isolated cluster with no check failing |
| Literal `simpleerp-devops-agents` | T1.01 fixes this label | Known only after the plan was written |

**Trade-off:** flexibility for safety, flagged by the reviewer.

**Revisit when:** at once: pin the literal.

## 📝 Assumptions behind the choices

- The T7 gateway does not exist in P1, and the listed provider is used through the variable: supports [D2](#d2).
- Turn limit and budget are required inputs with no default: supports [D4](#d4).
- The action on self-hosted runners is checked by hand, and the SDK fallback is built only if it fails: supports [D5](#d5).
- Variable and secret names match T1.02, and the runner label should be pinned to T1.01's: supports [D6](#d6) and [D7](#d7).
- OpenBao through `vault-action` with OIDC: supports [D2](#d2).
- Bash allow-list, web tools refused: supports [D3](#d3).
- One pending run per group until T1.15: supports [D4](#d4).
