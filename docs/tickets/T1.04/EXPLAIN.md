# T1.04: Agent workflow on the isolated runners

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A reusable workflow runs the Claude Code action on the isolated runner set, with a stable prompt first and a run prompt last.
- A run is limited: one active per repository (others queue, none is cancelled), 30 minutes, a turn limit and a budget, with the full output off.
- The agent may only read, search, edit and write files, and run the test, lint and specs-check commands. The web tools are refused.
- The model key comes from the vault and the endpoint from a repository variable, which is the listed provider now and the T7 gateway later.
- A report says how each run stopped (completed, turn limit, budget, error, timeout), and a manual workflow checks the phase risk on one pod.

## ⚙️ How it works

1. **A caller gives its inputs:** `agent.yml` is `workflow_call` only. It requires the two prompts, the model, `max_turns` and `max_budget_usd`, with no default, and the secret `AGENTS_APP_PRIVATE_KEY`, in [`.github/workflows/agent.yml:4-40`](../../../.github/workflows/agent.yml#L4-L40). Its permissions are `contents: read`, in [`.github/workflows/agent.yml:42-43`](../../../.github/workflows/agent.yml#L42-L43).
2. **The run job is queued and bounded:** it runs on `vars.AGENTS_RUNNER_SET`, in one concurrency group per repository with `cancel-in-progress: false`, with a literal 30-minute timeout and `id-token: write` for the vault, in [`.github/workflows/agent.yml:46-54`](../../../.github/workflows/agent.yml#L46-L54).
3. **The route is checked first:** the first step fails and names each empty variable among `AGENTS_MODEL_BASE_URL`, `VAULT_ADDR`, `AGENTS_VAULT_ROLE` and `AGENTS_MODEL_KEY_PATH`, in [`.github/workflows/agent.yml:60-84`](../../../.github/workflows/agent.yml#L60-L84).
4. **Token, checkout and tools:** the agents' App token (contents, issues, pull requests in write) is minted at [`.github/workflows/agent.yml:85-93`](../../../.github/workflows/agent.yml#L85-L93), then checkout, uv, pnpm and Node 22 are set up at [`.github/workflows/agent.yml:94-104`](../../../.github/workflows/agent.yml#L94-L104).
5. **The key is read from the vault** by OIDC (jwt), in [`.github/workflows/agent.yml:105-113`](../../../.github/workflows/agent.yml#L105-L113).
6. **The agent runs:** the Claude Code action gets the vault key, `ANTHROPIC_BASE_URL` from the variable, `show_full_output: false` and `allowed_bots: simpleerp-intake[bot]`, in [`.github/workflows/agent.yml:114-123`](../../../.github/workflows/agent.yml#L114-L123). The stable prompt comes before the run prompt at [`.github/workflows/agent.yml:124-127`](../../../.github/workflows/agent.yml#L124-L127). `claude_args` pass the model, the turn limit, the budget and the exact tool allow-list at [`.github/workflows/agent.yml:128-133`](../../../.github/workflows/agent.yml#L128-L133).
7. **The run reports:** an `always()` step calls `agent_run_report.py run` with the step outcome and the execution file, in [`.github/workflows/agent.yml:134-145`](../../../.github/workflows/agent.yml#L134-L145). The script reads only `subtype`, `num_turns` and `total_cost_usd` of the last result element ([`.github/scripts/agent_run_report.py:47-66`](../../../.github/scripts/agent_run_report.py#L47-L66), [`.github/scripts/agent_run_report.py:97-123`](../../../.github/scripts/agent_run_report.py#L97-L123)) and maps the subtype through [`.github/scripts/agent_run_report.py:35-40`](../../../.github/scripts/agent_run_report.py#L35-L40). A missing file gives `timeout` when cancelled, otherwise `error` ([`.github/scripts/agent_run_report.py:108-110`](../../../.github/scripts/agent_run_report.py#L108-L110)).
8. **A second job gives the verdict:** `report` needs `run`, runs `if: always()` and so still runs after a timeout, then calls `verdict` ([`.github/workflows/agent.yml:147-165`](../../../.github/workflows/agent.yml#L147-L165)). `verdict` exits 0 on `completed` and prints `::error::` with the reason otherwise ([`.github/scripts/agent_run_report.py:125-151`](../../../.github/scripts/agent_run_report.py#L125-L151)).
9. **The manual check:** `agent-check.yml` is a `workflow_dispatch` with a model choice and the two limits, and calls `agent.yml` with a fixed prompt that changes no file, in [`.github/workflows/agent-check.yml:5-45`](../../../.github/workflows/agent-check.yml#L5-L45).

```mermaid
flowchart LR
    A[agent-check.yml or a caller] --> B[agent.yml run job]
    B --> C[route check]
    C --> D[App token and setup]
    D --> E[vault key]
    E --> F[Claude Code action]
    F --> G[agent_run_report.py run]
    G --> H[report job: verdict]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/agent_run_report.py`](../../../.github/scripts/agent_run_report.py) | Added | [1-180](../../../.github/scripts/agent_run_report.py#L1) | +180 | −0 |
| [`.github/workflows/agent-check.yml`](../../../.github/workflows/agent-check.yml) | Added | [1-45](../../../.github/workflows/agent-check.yml#L1) | +45 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Added | [1-165](../../../.github/workflows/agent.yml#L1) | +165 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [125-132](../../../docs/technical/delivery/ci-cd-and-stages.md#L125), [205](../../../docs/technical/delivery/ci-cd-and-stages.md#L205) | +9 | −1 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [12-24](../../../docs/technical/operations/devops.md#L12), [47](../../../docs/technical/operations/devops.md#L47) | +14 | −1 |
| [`tests/ci/agent_run_report/helpers.py`](../../../tests/ci/agent_run_report/helpers.py) | Added | [1-66](../../../tests/ci/agent_run_report/helpers.py#L1) | +66 | −0 |
| [`tests/ci/agent_run_report/test_agent_run_report.py`](../../../tests/ci/agent_run_report/test_agent_run_report.py) | Added | [1-116](../../../tests/ci/agent_run_report/test_agent_run_report.py#L1) | +116 | −0 |
| [`tests/ci/workflows/agent/test_agent_check_workflow.py`](../../../tests/ci/workflows/agent/test_agent_check_workflow.py) | Added | [1-113](../../../tests/ci/workflows/agent/test_agent_check_workflow.py#L1) | +113 | −0 |
| [`tests/ci/workflows/agent/test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py) | Added | [1-119](../../../tests/ci/workflows/agent/test_agent_claude_step.py#L1) | +119 | −0 |
| [`tests/ci/workflows/agent/test_agent_model_route.py`](../../../tests/ci/workflows/agent/test_agent_model_route.py) | Added | [1-131](../../../tests/ci/workflows/agent/test_agent_model_route.py#L1) | +131 | −0 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Added | [1-97](../../../tests/ci/workflows/agent/test_agent_workflow.py#L1) | +97 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [23-24](../../../tests/ci/workflows/test_workflow_security.py#L23) | +2 | −0 |
| **12 files** | | | **+1057** | **−2** |
<!-- /changes -->

- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml), lines [`1-165`](../../../.github/workflows/agent.yml#L1-L165): the reusable workflow, new. It is the single place that sets the runner, the queue, the timeout, the tools and the model route.
- [`.github/workflows/agent-check.yml`](../../../.github/workflows/agent-check.yml), lines [`1-45`](../../../.github/workflows/agent-check.yml#L1-L45): the manual check of the phase risk (D437), new.
- [`.github/scripts/agent_run_report.py`](../../../.github/scripts/agent_run_report.py), lines [`27-176`](../../../.github/scripts/agent_run_report.py#L27-L176): the stop report and verdict, new, so that a stop is said and never a traceback.
- [`tests/ci/workflows/agent/`](../../../tests/ci/workflows/agent/test_agent_workflow.py): four test files for the call contract ([`test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py)), the Claude step ([`test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py)), the model route ([`test_agent_model_route.py`](../../../tests/ci/workflows/agent/test_agent_model_route.py)) and the check workflow ([`test_agent_check_workflow.py`](../../../tests/ci/workflows/agent/test_agent_check_workflow.py)). They sit in their own folder because `tests/ci/workflows/` holds five files already.
- [`tests/ci/agent_run_report/test_agent_run_report.py`](../../../tests/ci/agent_run_report/test_agent_run_report.py) and [`tests/ci/agent_run_report/helpers.py`](../../../tests/ci/agent_run_report/helpers.py): the report script's tests.
- [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py), lines [`23-24`](../../../tests/ci/workflows/test_workflow_security.py#L23-L24): the two new workflows join the expected list, so the security checks cover them.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`125-132`](../../../docs/technical/delivery/ci-cd-and-stages.md#L125-L132): the two workflows, their variables and the route check.
- [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), lines [`12-24`](../../../docs/technical/operations/devops.md#L12-L24): the agent workflow of today and what is not built yet.

## 🧪 How to test it

```bash
uv run pytest tests/ci/workflows/agent -n 2
uv run pytest tests/ci/agent_run_report -n 2
uv run pytest tests/ci/workflows/test_workflow_security.py -n 2
```

The first checks the workflow configuration, the second the stop report. The third checks the two workflows against the security list. Acceptance criteria 1 and 2 on a real pod are observed by hand with the manual `agent-check.yml` once T1.01 and T1.02 are applied.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 2545 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): clean.
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt): within the folder limit.
- [Ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt): up to date.

## 📝 Assumptions accepted

- The T7 gateway does not exist in P1: model calls go to the hosted edition's listed provider through `AGENTS_MODEL_BASE_URL` with a key from the vault, and the same variable points to the gateway's Messages API later (REQ-T07-02, D440). The route check refuses an empty value.
- The turn limit and the budget are required inputs with no default (BR-F25-30 gives no value).
- Whether the action runs on self-hosted runners is checked by the manual `agent-check.yml`, and the Agent SDK fallback of D437 is not built unless it fails. AC1 and AC2 on a real pod are observed by hand once T1.01 and T1.02 are applied.
- The names `AGENTS_APP_ID`, `AGENTS_APP_PRIVATE_KEY`, `VAULT_ADDR`, `AGENTS_VAULT_ROLE`, `AGENTS_MODEL_KEY_PATH`, `AGENTS_MODEL_BASE_URL` and `AGENTS_RUNNER_SET`. The App names match T1.02. `AGENTS_RUNNER_SET` should be pinned to T1.01's label (follow-up).
- The model key is read from OpenBao through `hashicorp/vault-action` with GitHub OIDC (jwt). Whether the vault is reachable from the runners is a follow-up on T1.01's egress.
- The Bash allow-list: pytest, ruff check, ruff format --check, mypy, `pnpm -r` lint, typecheck and test, the ticket checks and `readmes.py check`. `uv run --package` is left out and no bare Bash is allowed.
- WebFetch and WebSearch are disallowed, under D442.
- One pending run per concurrency group until T1.15's checkpoints. AC2 asks only that a second run waits and the first is not cancelled.
- The coordinator's fix: `allowed_bots` is `simpleerp-intake[bot]`, checked against [`.github/apps/allowed-bots.json`](../../../.github/apps/allowed-bots.json), as T1.02's test requires.
- No README task (TKT-29 leaves out `.github/`, and `tests/` has no README), and the new workflow tests go in `tests/ci/workflows/agent/` because of the five-file limit.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/workflows/agent.yml:85-93`](../../../.github/workflows/agent.yml#L85-L93), [`tests/ci/workflows/agent/test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py), [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | The agents' token is minted by a second `create-github-app-token` step, while T1.02 ships [`.github/actions/agents-token/action.yml`](../../../.github/actions/agents-token/action.yml) for this job. The scope is defined in two places. Call the composite action (it needs a token-less checkout first) and point the test at it. |
| [`.github/workflows/agent.yml:47`](../../../.github/workflows/agent.yml#L47), [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | `runs-on` is `vars.AGENTS_RUNNER_SET` and no page says which value it holds. T1.01 fixes the label as `simpleerp-devops-agents`. A GitHub-hosted label would move the agent off the isolated cluster with no check failing. Write the literal label or document the value, and update the test. |
| [`.github/workflows/agent.yml:134-145`](../../../.github/workflows/agent.yml#L134-L145), [`.github/scripts/agent_run_report.py:125-151`](../../../.github/scripts/agent_run_report.py#L125-L151), [`tests/ci/agent_run_report/test_agent_run_report.py`](../../../tests/ci/agent_run_report/test_agent_run_report.py) | The report step runs the script from the workspace the agent can edit, so it could publish `completed`. And `verdict` returns 0 on `completed` whatever `--result` says. Run the report from a copy taken before the agent step, make `verdict` fail when the job result is not `success`, and test (failure, completed). |
| [`.github/workflows/agent.yml:105-113`](../../../.github/workflows/agent.yml#L105-L113) | `vault-action` exports `ANTHROPIC_API_KEY` to every later step by default. Set `exportEnv: false`, since the key is read only through `steps.vault.outputs`. |
| [`infra/helm/runners/values.yaml`](../../../infra/helm/runners/values.yaml), [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | T1.01's egress allows only GitHub hosts and an empty `aiGateway.host`. The first `agent-check.yml` run will fail at the vault, the provider and the npm and PyPI downloads. Set `aiGateway.host` to the listed provider until T7 and allow the vault and the package mirrors, or preinstall them. This is T1.01's area, so a follow-up ticket. |
| [`docs/technical/operations/devops.md:15`](../../../docs/technical/operations/devops.md#L15) | It cites D440 for the runners' isolation. That is D442. Cite D440 for the listed provider of the model route. |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py), [`tests/ci/workflows/agent/test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py) | `NAME`, `JOB` and `CLAUDE` sit at module level. Move them to `ClassVar` attributes, as `test_agent_model_route.py` does. |
