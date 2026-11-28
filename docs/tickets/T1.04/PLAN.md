# Plan: T1.04 Agent workflow on the isolated runners

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [📌 REQ-T07-02](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md)
- [📜 D440](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md)
- [📜 D442 DevOps runners in a separate isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#workflows)
<!-- /ticket:specs -->

## Summary

T1.04 adds two workflows, one script and their tests. `.github/workflows/agent.yml` is the reusable workflow that runs the Claude Code GitHub Action on the isolated runners. `.github/workflows/agent-check.yml` is a manual workflow that checks, on one runner pod, that the action runs there. `.github/scripts/agent_run_report.py` reports how a run stopped (completed, turn limit, budget, error, 30-minute timeout).

The graph has four waves. Wave 1 has six test-writer tasks: the call contract, runner, concurrency, timeout and report wiring; the Claude step (prompt order, full output off, claude_args allowlist, App token); the model route (vault key, gateway or listed provider); the check workflow; the expected list of the workflow security test; and the report script. New workflow tests go in `tests/ci/workflows/agent/` because `tests/ci/workflows/` already holds five Python files. Wave 2 implements `agent.yml` and the script. Wave 3 implements `agent-check.yml`. Wave 4 has two doc-writer tasks for `docs/technical/delivery/ci-cd-and-stages.md` and `docs/technical/operations/devops.md`.

There is no README task: TKT-29 leaves out `.github/`, and `tests/` has no README.

## Assumptions

- The T7 AI gateway does not exist in P1, so model calls go to the hosted edition's listed provider with a key from the vault, as the roadmap row says.
- The turn limit and budget per run are maintainer-configurable (BR-F25-30) and no value is specified, so none is invented.
- Whether the Claude Code GitHub Action (beta) runs on self-hosted runners is unstated; the ticket checks it first, with the Claude Agent SDK as the fallback kept by D437.
- The ticket touches no budget of `docs/specs/05-non-functional/` and no screen (no front end).
- The roadmap names no per-epic anchor, so the epic link points to the `#epics` section of the phase page.
- I could not run `check_ticket.py` or `spec_ids.py` (no shell tool), so link texts and paths are taken from the page titles and roadmap links and are unverified by the script.
- The names of the repository variables and the secret are not in the specifications and are chosen here: `AGENTS_RUNNER_SET` (the runner scale set of T1.01), `AGENTS_APP_ID` and `AGENTS_APP_PRIVATE_KEY` (the agents' App of T1.02), `VAULT_ADDR`, `AGENTS_VAULT_ROLE`, `AGENTS_MODEL_KEY_PATH` and `AGENTS_MODEL_BASE_URL`. They are to be aligned with T1.01 and T1.02 when those land.
- "A key from the vault" is read from OpenBao (`docs/technical/security/security.md`) through `hashicorp/vault-action`, which OpenBao's Vault-compatible API serves, with GitHub OIDC (jwt) authentication. The vault is assumed reachable from the isolated runners, which D442 limits to GitHub and the AI gateway, so it sits in the runners' cluster or is allowed by T1.01.
- D440 names no provider yet: the providers are "named at launch". So the model endpoint is the variable `AGENTS_MODEL_BASE_URL`, with no default. The run refuses to start without it, so nothing leaves outside the listed providers. Once T7 exists, the same variable points to the gateway's Messages API (REQ-T07-02).
- The exact Bash allowlist ("only the test, lint and specs-check commands") is not settled by the specifications. The plan takes `uv run pytest`, `ruff check`, `ruff format --check`, `mypy`, `pnpm -r run lint`, `typecheck` and `test`, the ticket checks (`check_ticket.py`, `check_plan.py`, `spec_ids.py`) and `readmes.py check`. `uv run --package <service> pytest` is left out because its prefix would allow any command. T1.05's CI mode may refine the list.
- WebFetch and WebSearch are disallowed, since D442 allows no outbound access except GitHub and the AI gateway. Read, Glob, Grep, Edit and Write stay allowed, so that the agent can study and change files.
- GitHub's concurrency groups keep at most one pending run per group: a third request replaces the second pending run. A second run waits and the first is not cancelled (AC2, BR-F25-30), but a deeper queue needs the run checkpoints of T1.15. This is recorded as a follow-up.
- The ticket's own assumption says the turn limit and the budget per run are both inputs with no default. So the plan adds a required `max_budget_usd` input passed as Claude Code's `--max-budget-usd`. The implementer confirms the flag exists in the pinned action and reports it if it does not.
- `allowed_bots` is left at its default, which allows no bot. Listing the intake App belongs to T1.02 ("the only bot in allowed_bots") and to later workflows.
- The stop report runs in a second job (`needs: run`, `if: always()`), so that a run killed by its 30-minute job timeout still reports that it stopped. The run job's own `always()` step adds the turns and cost when it gets to run.
- Acceptance criteria 1 and 2 on a real pod are observed by running `agent-check.yml` by hand once T1.01 and T1.02 are applied. CI's tests check the configuration only. The Claude Agent SDK fallback that D437 kept is not built unless that check fails.
- Pinned action SHAs (`anthropics/claude-code-action`, `actions/create-github-app-token`, `hashicorp/vault-action`) are resolved from GitHub by the implementer, never invented. The actions already pinned in the repository reuse their SHAs.
- `tests/ci/workflows/` already holds five Python files (AGENT.md folder limit), so the new workflow tests go in `tests/ci/workflows/agent/`.
- No README task is planned: TKT-29 leaves out `.github/`, and `tests/` and `tests/ci/` have no `README.md`.
- T1.03 also adds a workflow to `.github/` and to the EXPECTED list of `tests/ci/workflows/test_workflow_security.py`. The area and file locks of TKT-16 serialise the two tickets on that file.
- The relayed user request (`/issue-plan P1`) was addressed to the coordinator. This plan acts only on its own brief, ticket T1.04, and changes nothing for that message (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06) | 6 of 6 |
| 2 | [K07](#k07), [K08](#k08) | 2 of 2 |
| 3 | [K09](#k09) | 1 of 1 |
| 4 | [K10](#k10), [K11](#k11) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: agent.yml call contract, runner, concurrency, timeout and report wiring | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K02](#k02) Tests: the Claude Code action step of agent.yml | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K03](#k03) Tests: the model route of agent.yml (gateway or listed provider, key from the vault) | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K04](#k04) Tests: agent-check.yml, the first run on one runner pod | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K05](#k05) Tests: the security checks cover the two new workflows | 🧪 test-writer | none | [K07](#k07), [K09](#k09) |
| 1 | [K06](#k06) Tests: agent_run_report.py says how a run stopped | 🧪 test-writer | none | [K08](#k08) |
| 2 | [K07](#k07) Build the reusable agent workflow .github/workflows/agent.yml | 🐍 implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K05](#k05) | [K09](#k09), [K10](#k10), [K11](#k11) |
| 2 | [K08](#k08) Build .github/scripts/agent_run_report.py | 🐍 implementer | [K06](#k06) | [K10](#k10), [K11](#k11) |
| 3 | [K09](#k09) Build .github/workflows/agent-check.yml, the first run on one runner pod | 🐍 implementer | [K04](#k04), [K05](#k05), [K07](#k07) | [K10](#k10), [K11](#k11) |
| 4 | [K10](#k10) Docs: the agent workflows in CI/CD and stages | 📝 doc-writer | [K07](#k07), [K08](#k08), [K09](#k09) | none |
| 4 | [K11](#k11) Docs: DevOps page, the agent workflow of today | 📝 doc-writer | [K07](#k07), [K08](#k08), [K09](#k09) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: agent.yml call contract, runner, concurrency, timeout and report wiring"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the Claude Code action step of agent.yml"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the model route of agent.yml (gateway or listed provider, key from the vault)"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: agent-check.yml, the first run on one runner pod"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: the security checks cover the two new workflows"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: agent_run_report.py says how a run stopped"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K07["K07 · 🐍 implementer<br/>Build the reusable agent workflow .github/workflows/agent.yml"]:::implementer
    K08["K08 · 🐍 implementer<br/>Build .github/scripts/agent_run_report.py"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Build .github/workflows/agent-check.yml, the first run on one runner pod"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K10["K10 · 📝 doc-writer<br/>Docs: the agent workflows in CI/CD and stages"]:::doc_writer
    K11["K11 · 📝 doc-writer<br/>Docs: DevOps page, the agent workflow of today"]:::doc_writer
  end
  K01 --> K07
  K02 --> K07
  K03 --> K07
  K05 --> K07
  K06 --> K08
  K04 --> K09
  K05 --> K09
  K07 --> K09
  K07 --> K10
  K08 --> K10
  K09 --> K10
  K07 --> K11
  K08 --> K11
  K09 --> K11
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: agent.yml call contract, runner, concurrency, timeout and report wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent/test_agent_workflow.py`

**Done when:** `uv run ruff check tests/ci/workflows/agent/test_agent_workflow.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_workflow.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_workflow.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.

**Brief:**

Write the pytest tests (one class TestAgentWorkflow, AGENT.md 'Tests') for the reusable workflow .github/workflows/agent.yml. The file does not exist yet, so the tests must fail only because it is missing. Parse it with the helpers of tests/ci/workflows/helpers.py (workflow, triggers, jobs, steps, runs), as tests/ci/workflows/test_stage_workflow.py does. Put the file in the new folder tests/ci/workflows/agent/, because tests/ci/workflows/ already holds five Python files (AGENT.md 'File shape'). Add no __init__.py and no helpers file. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), the build study's 'Agent' row and 'Run controls' (docs/specs/02-functional/f25-devops-agents/build-study.md), and docs/technical/operations/devops.md. The contract to test, shared with K07: (1) the only trigger is workflow_call. Its inputs stable_prompt and prompt are required strings. Its inputs model (string), max_turns (number) and max_budget_usd (number) are required and have no default key. It requires the secret AGENTS_APP_PRIVATE_KEY. Its outputs stop_reason, turns and cost_usd map to jobs.run.outputs. (2) The workflow-level permissions are exactly {contents: read}. (3) There are two jobs, run and report. Both have runs-on equal to the string '${{ vars.AGENTS_RUNNER_SET }}', the runner scale set of T1.01, and never a GitHub-hosted label. (4) The run job's concurrency has a group containing 'github.repository' and none of 'github.ref', 'github.run_id', 'github.sha' or 'inputs.', and cancel-in-progress is False. That gives one active run per repository, queued and never cancelled in progress (AC2). (5) The run job's timeout-minutes is the integer 30, written as a literal, never taken from an input (AC3, fixed by BR-F25-30). (6) The run job's permissions are exactly {contents: read, id-token: write}. (7) The run job's last step has if: always(), and its run calls '.github/scripts/agent_run_report.py run'. The report job has needs: run and if: always(), and its run calls '.github/scripts/agent_run_report.py verdict'. Values reach these scripts through env: only: assert that no run of either job contains '${{'. Do not assert that the script file exists, since K08 writes it. Name tests as sentences. Use pytest.mark.parametrize for cases of one behaviour. Use no '|' unions and no unittest.mock.

### <a id="k02"></a>K02: Tests: the Claude Code action step of agent.yml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent/test_agent_claude_step.py`

**Done when:** `uv run ruff check tests/ci/workflows/agent/test_agent_claude_step.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_claude_step.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_claude_step.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.

**Brief:**

Write the pytest tests (one class TestAgentClaudeStep) for the steps of the run job of .github/workflows/agent.yml. The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py, including step_using and with_of. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), the build study's 'Agent', 'Repository access', 'Models and costs' and 'Customers' details stay out of GitHub' parts (docs/specs/02-functional/f25-devops-agents/build-study.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md). The contract to test, shared with K07: (1) A step uses actions/create-github-app-token@&lt;sha> with app-id '${{ vars.AGENTS_APP_ID }}' and private-key '${{ secrets.AGENTS_APP_PRIVATE_KEY }}'. Its with: grants permission-contents, permission-issues and permission-pull-requests set to write, and no other permission- key. This is the per-job token of T1.02. (2) A step uses actions/checkout@&lt;sha> before the Claude step. (3) Steps use astral-sh/setup-uv@&lt;sha>, pnpm/action-setup@&lt;sha> and actions/setup-node@&lt;sha> with node-version '22' before the Claude step, so that the allowed test and lint commands can run. (4) Exactly one step, with id claude, uses anthropics/claude-code-action@&lt;sha>. Its github_token is '${{ steps.app-token.outputs.token }}' (the App token step has id app-token). show_full_output is false (accept the bool False or the string 'false'). Its prompt starts with '${{ inputs.stable_prompt }}', and '${{ inputs.prompt }}' appears after it and last, so that the stable part is cached (AC4). It sets no allowed_bots input, so no bot is allowed by default. (5) claude_args holds '--model ${{ inputs.model }}', '--max-turns ${{ inputs.max_turns }}' and '--max-budget-usd ${{ inputs.max_budget_usd }}'. It holds --allowedTools followed by one double-quoted, comma-separated list. Parse it with a regex and assert it equals exactly this set: Read, Glob, Grep, Edit, Write, Bash(uv run pytest:*), Bash(uv run ruff check:*), Bash(uv run ruff format --check:*), Bash(uv run mypy:*), Bash(pnpm -r run lint), Bash(pnpm -r run typecheck), Bash(pnpm -r run test), Bash(python3 .claude/skills/ticket/scripts/check_ticket.py:*), Bash(python3 .claude/skills/ticket/scripts/check_plan.py:*), Bash(python3 .claude/skills/ticket/scripts/spec_ids.py:*), Bash(python3 .claude/scripts/docs/readmes.py check:*). It holds --disallowedTools with the quoted list 'WebFetch,WebSearch', since D442 allows no outbound access but GitHub and the AI gateway. Assert in a separate test that no allowed entry is a bare 'Bash' or 'Bash(*)'. Name tests as sentences and use parametrize where cases share a behaviour.

### <a id="k03"></a>K03: Tests: the model route of agent.yml (gateway or listed provider, key from the vault)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent/test_agent_model_route.py`

**Done when:** `uv run ruff check tests/ci/workflows/agent/test_agent_model_route.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_model_route.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_model_route.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.

**Brief:**

Write the pytest tests (one class TestAgentModelRoute) for how the run job of .github/workflows/agent.yml reaches the model. The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), the build study's 'Models' row (docs/specs/02-functional/f25-devops-agents/build-study.md), and docs/technical/security/security.md, where the vault is OpenBao. The contract to test, shared with K07: (1) The first step of the run job is named 'Check the model route'. Its env maps BASE_URL to '${{ vars.AGENTS_MODEL_BASE_URL }}', VAULT_ADDR to '${{ vars.VAULT_ADDR }}', VAULT_ROLE to '${{ vars.AGENTS_VAULT_ROLE }}' and KEY_PATH to '${{ vars.AGENTS_MODEL_KEY_PATH }}'. Run its run script under bash -e -c with a chosen env, as tests/ci/workflows/test_gitflow_workflows.py does, and assert three things. With every variable set, it exits 0. With any one of them empty or unset (parametrize the four), it exits non-zero, prints a '::error::' line naming the missing repository variable, and starts no model call: nothing leaves outside the listed providers (D440). Its output never contains the value of KEY_PATH. (2) A step with id vault uses hashicorp/vault-action@&lt;sha> with method jwt, url '${{ vars.VAULT_ADDR }}' and role '${{ vars.AGENTS_VAULT_ROLE }}'. Its secrets value starts with '${{ vars.AGENTS_MODEL_KEY_PATH }}' and exports ANTHROPIC_API_KEY. It comes before the Claude step. (3) The Claude step (id claude) has anthropic_api_key '${{ steps.vault.outputs.ANTHROPIC_API_KEY }}'. Its env sets ANTHROPIC_BASE_URL to '${{ vars.AGENTS_MODEL_BASE_URL }}', the gateway's Messages API once T7 exists and the hosted edition's listed provider until then. (4) No step of the run job holds a literal API key or a literal provider host ('api.anthropic.com' or any 'https://' literal in env or with: values of the Claude and vault steps). Name tests as sentences.

### <a id="k04"></a>K04: Tests: agent-check.yml, the first run on one runner pod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/agent/test_agent_check_workflow.py`

**Done when:** `uv run ruff check tests/ci/workflows/agent/test_agent_check_workflow.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_check_workflow.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_check_workflow.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent-check.yml (or agent.yml) is missing.

**Brief:**

Write the pytest tests (one class TestAgentCheckWorkflow) for the new workflow .github/workflows/agent-check.yml. It is a manual check that the Claude Code GitHub Action runs on a self-hosted runner pod of T1.01 with a token of T1.02 (TICKET.md 'What it delivers', last bullet, and the phase risk in docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md). The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), and the build study's 'Models and costs' table (docs/specs/02-functional/f25-devops-agents/build-study.md). The contract to test, shared with K09: (1) The only trigger is workflow_dispatch. Its input model is a required choice whose options are exactly claude-opus-5-5, claude-sonnet-5-5 and claude-haiku-5-5, the models of the build study. Its inputs max_turns and max_budget_usd are required numbers with no default key. (2) The workflow-level permissions are {contents: read}. (3) There is exactly one job, check. It has uses './.github/workflows/agent.yml' and permissions {contents: read, id-token: write}. Its with: gives every input that agent.yml declares as required: read agent.yml's workflow_call inputs and compare the keys. It passes model, max_turns and max_budget_usd from '${{ inputs.&lt;name> }}', and a non-empty stable_prompt and prompt. Its secrets map AGENTS_APP_PRIVATE_KEY to '${{ secrets.AGENTS_APP_PRIVATE_KEY }}' explicitly, never 'inherit'. (4) The prompt asks for one allowed command only and for no file change: it contains 'uv run pytest' and no other shell command. Name tests as sentences.

### <a id="k05"></a>K05: Tests: the security checks cover the two new workflows

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/ci/workflows/test_workflow_security.py`

**Done when:** `uv run ruff check tests/ci/workflows/test_workflow_security.py` passes. `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on test_the_pipeline_has_exactly_the_expected_workflows, because the two workflows do not exist yet.

**Brief:**

In tests/ci/workflows/test_workflow_security.py, add 'agent-check.yml' and 'agent.yml' to TestWorkflowSecurity.EXPECTED, keeping the list in the order of sorted() on the file names. 'agent-check.yml' sorts before 'agent.yml', and both sort before 'automerge.yml'. Change nothing else: the parametrised checks (actions pinned to a 40-character SHA with a '# v&lt;version>' comment, read-only workflow permissions, write permissions per job only, no '${{ inputs.' or '${{ github.event' interpolated in a run) then cover the two new workflows by themselves. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), and the workflows table of docs/technical/delivery/ci-cd-and-stages.md, which the reusable workflow joins. Another open ticket of .github (T1.03) may edit the same list: the file lock of TKT-16 serialises them, so do not touch any name but these two.

### <a id="k06"></a>K06: Tests: agent_run_report.py says how a run stopped

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/ci/agent_run_report/test_agent_run_report.py`
- `tests/ci/agent_run_report/helpers.py`

**Done when:** `uv run ruff check tests/ci/agent_run_report` and `uv run ruff format --check tests/ci/agent_run_report` pass. `uv run pytest tests/ci/agent_run_report --collect-only -q` collects the tests. Running them fails only because .github/scripts/agent_run_report.py is missing.

**Brief:**

Write the pytest tests (one class TestAgentRunReport, shared functions in helpers.py, imported as tests.ci.agent_run_report.helpers) for the new CI script .github/scripts/agent_run_report.py. The script does not exist yet. Run it as a child process with sys.executable, as tests/ci/close_done/ does. Point GITHUB_OUTPUT and GITHUB_STEP_SUMMARY at files under tmp_path, and set RUNNER_NAME and RUNNER_ENVIRONMENT. Specifications applied: BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md): a 30-minute timeout, a turn limit and a budget limit per run. BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md): the turns and cost of each run are kept. The build study (docs/specs/02-functional/f25-devops-agents/build-study.md): the full output stays off and customers' details stay out of GitHub. D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). The interface, shared with K08, has two sub-commands. (A) 'run --outcome &lt;success|failure|cancelled|skipped> --execution-file &lt;path, may be empty or missing> --max-turns &lt;n>'. The execution file is the JSON array of messages the Claude Code action writes. The script reads the last element whose type is 'result' (fields subtype, num_turns, total_cost_usd) and appends to GITHUB_OUTPUT the lines stop_reason=&lt;completed|turn_limit|budget|error|timeout>, turns=&lt;n> and cost_usd=&lt;x>. The mapping: subtype success gives completed. error_max_turns gives turn_limit. error_max_budget_usd gives budget. Any other subtype gives error. Outcome cancelled with no result gives timeout. Outcome failure with no result gives error. It appends one short line to GITHUB_STEP_SUMMARY with the stop reason, turns, cost and the runner's name and environment (self-hosted or github-hosted, for AC1). It exits 0. (B) 'verdict --result &lt;needs.run.result> --stop-reason &lt;value, may be empty> --max-turns &lt;n>'. With completed, it writes a summary line and exits 0. With turn_limit, it prints a '::error::' line saying the run stopped at its turn limit of n turns, and exits 1. With budget, it says the run stopped on its budget and exits 1. With an empty stop reason, or timeout, and a result of cancelled or failure, it says the run stopped before it finished: it passed its 30-minute timeout or was cancelled. It exits 1. With error, it says the run failed and exits 1. Every message goes to stdout and to the summary. Test each case with parametrize. Add one test proving that the text of the messages in the execution file (put a recognisable sentence in an assistant message) never appears in stdout, GITHUB_OUTPUT or the summary. Add one test proving that a malformed execution file gives stop_reason=error rather than a crash. Use no unittest.mock and no '|' unions. Tests need no docstrings.

### <a id="k07"></a>K07: Build the reusable agent workflow .github/workflows/agent.yml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K05](#k05) | [K09](#k09), [K10](#k10), [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/workflows/agent.yml`

**Done when:** `uv run pytest tests/ci/workflows/agent/test_agent_workflow.py tests/ci/workflows/agent/test_agent_claude_step.py tests/ci/workflows/agent/test_agent_model_route.py -n 2` passes. `uv run pytest tests/ci/workflows/test_workflow_security.py -k "agent.yml" -n 2` passes.

**Brief:**

Write .github/workflows/agent.yml, the reusable workflow that runs the Claude Code GitHub Action (anthropics/claude-code-action) on the isolated runners. Make the tests of tests/ci/workflows/agent/test_agent_workflow.py, test_agent_claude_step.py and test_agent_model_route.py pass; they hold the exact contract. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), docs/technical/delivery/ci-cd-and-stages.md and docs/technical/operations/devops.md. Shape: (1) on: workflow_call with the required inputs stable_prompt, prompt, model, max_turns and max_budget_usd. Give no default for the limits: the maintainers set them (BR-F25-30). Require the secret AGENTS_APP_PRIVATE_KEY. Declare the outputs stop_reason, turns and cost_usd. (2) Workflow permissions {contents: read}. (3) Job run: runs-on '${{ vars.AGENTS_RUNNER_SET }}'. concurrency with group 'agents-${{ github.repository }}' and cancel-in-progress: false. timeout-minutes: 30. permissions {contents: read, id-token: write}. Its steps, in order: (a) 'Check the model route', a bash check that fails with a '::error::' naming each empty variable among AGENTS_MODEL_BASE_URL, VAULT_ADDR, AGENTS_VAULT_ROLE and AGENTS_MODEL_KEY_PATH, given through env: only, and prints no value. (b) actions/create-github-app-token (id app-token) with vars.AGENTS_APP_ID, the secret, and contents, issues and pull-requests write only. (c) actions/checkout with the App token. (d) astral-sh/setup-uv, pnpm/action-setup and actions/setup-node with node-version 22, reusing the SHAs already pinned in .github/workflows/python.yml, typescript.yml and stage.yml. (e) hashicorp/vault-action (id vault), method jwt, OpenBao speaking Vault's API, reading ANTHROPIC_API_KEY from vars.AGENTS_MODEL_KEY_PATH. (f) The Claude step (id claude): github_token from the App token, anthropic_api_key from steps.vault.outputs.ANTHROPIC_API_KEY, env ANTHROPIC_BASE_URL '${{ vars.AGENTS_MODEL_BASE_URL }}', show_full_output false. The prompt is a block scalar with '${{ inputs.stable_prompt }}' first, a blank line, then '${{ inputs.prompt }}' last. claude_args holds --model, --max-turns, --max-budget-usd, the exact --allowedTools list of test_agent_claude_step.py and --disallowedTools "WebFetch,WebSearch". No allowed_bots. (g) 'Report the run' (id report), if: always(): it runs 'python3 .github/scripts/agent_run_report.py run' (through uv run --no-project python if python3 is not on the runner), getting the claude step's outcome, its execution_file output and max_turns through env: only. The job's outputs come from steps.report.outputs. (4) Job report: needs: run, if: always(), the same runs-on. It checks out .github/scripts, sets up uv, and runs 'agent_run_report.py verdict' with needs.run.result, needs.run.outputs.stop_reason and max_turns through env:. It stops red and says why when the run passed its 30 minutes, its turns or its budget (AC3). Rules: pin every action to its full 40-character commit SHA with a '# v&lt;version>' comment (tests/ci/workflows/test_workflow_security.py). Resolve the SHAs of anthropics/claude-code-action, actions/create-github-app-token and hashicorp/vault-action from GitHub (for example 'gh api repos/&lt;owner>/&lt;repo>/git/ref/tags/&lt;tag>'), never by guessing. If you cannot reach GitHub, report the task blocked. Check in the action's documentation at the pinned version that show_full_output, claude_args, execution_file and the Claude Code flag --max-budget-usd exist, and report any that does not as an assumption. Never write '${{ inputs.', '${{ github.event', '${{ steps.' or '${{ needs.' inside a run: script. Report, with its alternatives, each choice where one existed (the report in its own job, the vault action, the variable names).

### <a id="k08"></a>K08: Build .github/scripts/agent_run_report.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K10](#k10), [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/scripts/agent_run_report.py`

**Done when:** `uv run pytest tests/ci/agent_run_report -n 2` passes. `uv run ruff check .github/scripts/agent_run_report.py` and `uv run ruff format --check .github/scripts/agent_run_report.py` pass.

**Brief:**

Write the CI script .github/scripts/agent_run_report.py, with the two sub-commands 'run' and 'verdict' that tests/ci/agent_run_report/test_agent_run_report.py describes (stop reasons completed, turn_limit, budget, error and timeout; outputs stop_reason, turns and cost_usd in GITHUB_OUTPUT; one summary line in GITHUB_STEP_SUMMARY with the runner's name and environment; '::error::' and exit 1 when the run stopped on its timeout, turns, budget or an error). Make those tests pass. Specifications applied: BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), and the build study's 'Models and costs' (docs/specs/02-functional/f25-devops-agents/build-study.md): the action's full output stays off, so the script reads only the result element's subtype, num_turns and total_cost_usd, and never prints, logs or writes the text of any message. A malformed or missing execution file gives stop_reason=error or timeout, never a traceback. Follow the shape of the existing CI scripts such as .github/scripts/close_done.py: CI scripts keep their command line (argparse is allowed under .github/, AGENT.md 'Layout'). Use one class per file, a module docstring with the usage, Google-style docstrings, typing from 'typing' with no '|' union anywhere (AGENT.md 'Typing'), files opened with encoding='utf-8', and messages as full British English sentences ending with a full stop. Use only the standard library, so that it runs on the runner's Python 3.13 without a project install. Report, with its alternatives, each choice where one existed.

### <a id="k09"></a>K09: Build .github/workflows/agent-check.yml, the first run on one runner pod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K05](#k05), [K07](#k07) | [K10](#k10), [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/workflows/agent-check.yml`

**Done when:** `uv run pytest tests/ci/workflows -n 2` passes in full, including tests/ci/workflows/agent/ and test_workflow_security.py.

**Brief:**

Write .github/workflows/agent-check.yml, the manual workflow (workflow_dispatch) that calls ./.github/workflows/agent.yml once. It checks, on one runner pod of T1.01 with the App token of T1.02, that the Claude Code GitHub Action runs on a self-hosted runner. This is the first check the phase risk asks for (docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md, 'Risks'). If it fails, the Claude Agent SDK in workflow steps is the option D437 kept; it is not built here. Make tests/ci/workflows/agent/test_agent_check_workflow.py pass. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md). Shape: workflow_dispatch inputs model (a required choice of claude-opus-5-5, claude-sonnet-5-5 and claude-haiku-5-5), max_turns and max_budget_usd (required numbers, no default). Workflow permissions {contents: read}. One job, check, with uses: ./.github/workflows/agent.yml, permissions {contents: read, id-token: write}, the inputs passed through, and the secret AGENTS_APP_PRIVATE_KEY passed explicitly (never secrets: inherit). The stable_prompt is a short fixed text saying that the run follows CLAUDE.md and AGENT.md. The prompt asks the agent to run 'uv run pytest tests/ci/workflows -n 2', to change no file, and to answer in one sentence. The summary of agent_run_report.py then shows the runner's name and environment, which is what acceptance criterion 1 observes. Keep the workflow to that: no schedule, no push or pull_request trigger.

### <a id="k10"></a>K10: Docs: the agent workflows in CI/CD and stages

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K07](#k07), [K08](#k08), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`

**Done when:** The 'Workflows' table of docs/technical/delivery/ci-cd-and-stages.md has rows for agent.yml and agent-check.yml that match the workflow files, and every link of the page resolves. `grep -n 'agent.yml' docs/technical/delivery/ci-cd-and-stages.md` finds them.

**Brief:**

In docs/technical/delivery/ci-cd-and-stages.md, section 'Workflows', add two rows to the table, in its style. agent.yml: 'Called by the DevOps agents' workflows', runs the Claude Code GitHub Action on the isolated runners, with a prompt whose stable part comes first, claude_args with the model, the allowed tools (only the test, lint and specs-check commands in Bash), the turn and budget limits, one concurrency group per repository (queued, never cancelled in progress), a 30-minute timeout, the full output off, the App token per job, the model key from the vault and the model route from AGENTS_MODEL_BASE_URL (the AI gateway once T7 exists, the hosted edition's listed provider until then), and a report job that says how the run stopped. agent-check.yml: by hand, one run on a runner pod, to check that the action runs on a self-hosted runner. Add one short paragraph under the table listing the repository variables and the secret the agent workflow reads (AGENTS_RUNNER_SET, AGENTS_APP_ID, AGENTS_APP_PRIVATE_KEY, VAULT_ADDR, AGENTS_VAULT_ROLE, AGENTS_MODEL_KEY_PATH, AGENTS_MODEL_BASE_URL), as they appear in .github/workflows/agent.yml, and say that a run with any of the variables empty refuses to start. Read .github/workflows/agent.yml, .github/workflows/agent-check.yml and .github/scripts/agent_run_report.py, and describe only what they do (TKT-8). Update the 'Last reviewed' line to 2026-11-28 (T1.04). Link the specifications: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), with paths relative to the page. Plain British English, no em dashes. Change no other section.

### <a id="k11"></a>K11: Docs: DevOps page, the agent workflow of today

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K07](#k07), [K08](#k08), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/operations/devops.md`

**Done when:** The 'Today' section of docs/technical/operations/devops.md names agent.yml and agent-check.yml and what comes later with T1.05, T1.12 and T1.15. Every link of the page resolves.

**Brief:**

In docs/technical/operations/devops.md, section 'Today', add a short paragraph. The DevOps agents' workflow now exists as .github/workflows/agent.yml: the Claude Code GitHub Action on the isolated runners (D437, D442), one active run per repository and a 30-minute timeout with a turn and budget limit (BR-F25-30), and the turns and cost of each run reported by .github/scripts/agent_run_report.py (BR-F25-11). .github/workflows/agent-check.yml checks once, on one runner pod, that the action runs on a self-hosted runner, and the Claude Agent SDK in workflow steps stays the fallback D437 kept. Say what is not built yet: the agent run record sent to the closed service comes with T1.12, the agent roles and the harness's CI mode with T1.05, and run checkpoints and resume with T1.15. Do not restate the CI/CD page: link it (../delivery/ci-cd-and-stages.md#workflows). Link D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), with paths relative to the page. Read the three files first and state only what they do (TKT-8). Update 'Last reviewed' to 2026-11-28 (T1.04). Plain British English, no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: agent.yml call contract, runner, concurrency, timeout and report wiring",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent/test_agent_workflow.py"
    ],
    "brief": "Write the pytest tests (one class TestAgentWorkflow, AGENT.md 'Tests') for the reusable workflow .github/workflows/agent.yml. The file does not exist yet, so the tests must fail only because it is missing. Parse it with the helpers of tests/ci/workflows/helpers.py (workflow, triggers, jobs, steps, runs), as tests/ci/workflows/test_stage_workflow.py does. Put the file in the new folder tests/ci/workflows/agent/, because tests/ci/workflows/ already holds five Python files (AGENT.md 'File shape'). Add no __init__.py and no helpers file. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), the build study's 'Agent' row and 'Run controls' (docs/specs/02-functional/f25-devops-agents/build-study.md), and docs/technical/operations/devops.md. The contract to test, shared with K07: (1) the only trigger is workflow_call. Its inputs stable_prompt and prompt are required strings. Its inputs model (string), max_turns (number) and max_budget_usd (number) are required and have no default key. It requires the secret AGENTS_APP_PRIVATE_KEY. Its outputs stop_reason, turns and cost_usd map to jobs.run.outputs. (2) The workflow-level permissions are exactly {contents: read}. (3) There are two jobs, run and report. Both have runs-on equal to the string '${{ vars.AGENTS_RUNNER_SET }}', the runner scale set of T1.01, and never a GitHub-hosted label. (4) The run job's concurrency has a group containing 'github.repository' and none of 'github.ref', 'github.run_id', 'github.sha' or 'inputs.', and cancel-in-progress is False. That gives one active run per repository, queued and never cancelled in progress (AC2). (5) The run job's timeout-minutes is the integer 30, written as a literal, never taken from an input (AC3, fixed by BR-F25-30). (6) The run job's permissions are exactly {contents: read, id-token: write}. (7) The run job's last step has if: always(), and its run calls '.github/scripts/agent_run_report.py run'. The report job has needs: run and if: always(), and its run calls '.github/scripts/agent_run_report.py verdict'. Values reach these scripts through env: only: assert that no run of either job contains '${{'. Do not assert that the script file exists, since K08 writes it. Name tests as sentences. Use pytest.mark.parametrize for cases of one behaviour. Use no '|' unions and no unittest.mock.",
    "done_when": "`uv run ruff check tests/ci/workflows/agent/test_agent_workflow.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_workflow.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_workflow.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the Claude Code action step of agent.yml",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent/test_agent_claude_step.py"
    ],
    "brief": "Write the pytest tests (one class TestAgentClaudeStep) for the steps of the run job of .github/workflows/agent.yml. The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py, including step_using and with_of. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), the build study's 'Agent', 'Repository access', 'Models and costs' and 'Customers' details stay out of GitHub' parts (docs/specs/02-functional/f25-devops-agents/build-study.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md). The contract to test, shared with K07: (1) A step uses actions/create-github-app-token@<sha> with app-id '${{ vars.AGENTS_APP_ID }}' and private-key '${{ secrets.AGENTS_APP_PRIVATE_KEY }}'. Its with: grants permission-contents, permission-issues and permission-pull-requests set to write, and no other permission- key. This is the per-job token of T1.02. (2) A step uses actions/checkout@<sha> before the Claude step. (3) Steps use astral-sh/setup-uv@<sha>, pnpm/action-setup@<sha> and actions/setup-node@<sha> with node-version '22' before the Claude step, so that the allowed test and lint commands can run. (4) Exactly one step, with id claude, uses anthropics/claude-code-action@<sha>. Its github_token is '${{ steps.app-token.outputs.token }}' (the App token step has id app-token). show_full_output is false (accept the bool False or the string 'false'). Its prompt starts with '${{ inputs.stable_prompt }}', and '${{ inputs.prompt }}' appears after it and last, so that the stable part is cached (AC4). It sets no allowed_bots input, so no bot is allowed by default. (5) claude_args holds '--model ${{ inputs.model }}', '--max-turns ${{ inputs.max_turns }}' and '--max-budget-usd ${{ inputs.max_budget_usd }}'. It holds --allowedTools followed by one double-quoted, comma-separated list. Parse it with a regex and assert it equals exactly this set: Read, Glob, Grep, Edit, Write, Bash(uv run pytest:*), Bash(uv run ruff check:*), Bash(uv run ruff format --check:*), Bash(uv run mypy:*), Bash(pnpm -r run lint), Bash(pnpm -r run typecheck), Bash(pnpm -r run test), Bash(python3 .claude/skills/ticket/scripts/check_ticket.py:*), Bash(python3 .claude/skills/ticket/scripts/check_plan.py:*), Bash(python3 .claude/skills/ticket/scripts/spec_ids.py:*), Bash(python3 .claude/scripts/docs/readmes.py check:*). It holds --disallowedTools with the quoted list 'WebFetch,WebSearch', since D442 allows no outbound access but GitHub and the AI gateway. Assert in a separate test that no allowed entry is a bare 'Bash' or 'Bash(*)'. Name tests as sentences and use parametrize where cases share a behaviour.",
    "done_when": "`uv run ruff check tests/ci/workflows/agent/test_agent_claude_step.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_claude_step.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_claude_step.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the model route of agent.yml (gateway or listed provider, key from the vault)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent/test_agent_model_route.py"
    ],
    "brief": "Write the pytest tests (one class TestAgentModelRoute) for how the run job of .github/workflows/agent.yml reaches the model. The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), the build study's 'Models' row (docs/specs/02-functional/f25-devops-agents/build-study.md), and docs/technical/security/security.md, where the vault is OpenBao. The contract to test, shared with K07: (1) The first step of the run job is named 'Check the model route'. Its env maps BASE_URL to '${{ vars.AGENTS_MODEL_BASE_URL }}', VAULT_ADDR to '${{ vars.VAULT_ADDR }}', VAULT_ROLE to '${{ vars.AGENTS_VAULT_ROLE }}' and KEY_PATH to '${{ vars.AGENTS_MODEL_KEY_PATH }}'. Run its run script under bash -e -c with a chosen env, as tests/ci/workflows/test_gitflow_workflows.py does, and assert three things. With every variable set, it exits 0. With any one of them empty or unset (parametrize the four), it exits non-zero, prints a '::error::' line naming the missing repository variable, and starts no model call: nothing leaves outside the listed providers (D440). Its output never contains the value of KEY_PATH. (2) A step with id vault uses hashicorp/vault-action@<sha> with method jwt, url '${{ vars.VAULT_ADDR }}' and role '${{ vars.AGENTS_VAULT_ROLE }}'. Its secrets value starts with '${{ vars.AGENTS_MODEL_KEY_PATH }}' and exports ANTHROPIC_API_KEY. It comes before the Claude step. (3) The Claude step (id claude) has anthropic_api_key '${{ steps.vault.outputs.ANTHROPIC_API_KEY }}'. Its env sets ANTHROPIC_BASE_URL to '${{ vars.AGENTS_MODEL_BASE_URL }}', the gateway's Messages API once T7 exists and the hosted edition's listed provider until then. (4) No step of the run job holds a literal API key or a literal provider host ('api.anthropic.com' or any 'https://' literal in env or with: values of the Claude and vault steps). Name tests as sentences.",
    "done_when": "`uv run ruff check tests/ci/workflows/agent/test_agent_model_route.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_model_route.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_model_route.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent.yml is missing.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: agent-check.yml, the first run on one runner pod",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/agent/test_agent_check_workflow.py"
    ],
    "brief": "Write the pytest tests (one class TestAgentCheckWorkflow) for the new workflow .github/workflows/agent-check.yml. It is a manual check that the Claude Code GitHub Action runs on a self-hosted runner pod of T1.01 with a token of T1.02 (TICKET.md 'What it delivers', last bullet, and the phase risk in docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md). The file does not exist yet. Use the helpers of tests/ci/workflows/helpers.py. Put the file in tests/ci/workflows/agent/ with no __init__.py. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), and the build study's 'Models and costs' table (docs/specs/02-functional/f25-devops-agents/build-study.md). The contract to test, shared with K09: (1) The only trigger is workflow_dispatch. Its input model is a required choice whose options are exactly claude-opus-5-5, claude-sonnet-5-5 and claude-haiku-5-5, the models of the build study. Its inputs max_turns and max_budget_usd are required numbers with no default key. (2) The workflow-level permissions are {contents: read}. (3) There is exactly one job, check. It has uses './.github/workflows/agent.yml' and permissions {contents: read, id-token: write}. Its with: gives every input that agent.yml declares as required: read agent.yml's workflow_call inputs and compare the keys. It passes model, max_turns and max_budget_usd from '${{ inputs.<name> }}', and a non-empty stable_prompt and prompt. Its secrets map AGENTS_APP_PRIVATE_KEY to '${{ secrets.AGENTS_APP_PRIVATE_KEY }}' explicitly, never 'inherit'. (4) The prompt asks for one allowed command only and for no file change: it contains 'uv run pytest' and no other shell command. Name tests as sentences.",
    "done_when": "`uv run ruff check tests/ci/workflows/agent/test_agent_check_workflow.py` and `uv run ruff format --check tests/ci/workflows/agent/test_agent_check_workflow.py` pass. `uv run pytest tests/ci/workflows/agent/test_agent_check_workflow.py --collect-only -q` collects the tests. Running them fails only because .github/workflows/agent-check.yml (or agent.yml) is missing.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: the security checks cover the two new workflows",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/workflows/test_workflow_security.py"
    ],
    "brief": "In tests/ci/workflows/test_workflow_security.py, add 'agent-check.yml' and 'agent.yml' to TestWorkflowSecurity.EXPECTED, keeping the list in the order of sorted() on the file names. 'agent-check.yml' sorts before 'agent.yml', and both sort before 'automerge.yml'. Change nothing else: the parametrised checks (actions pinned to a 40-character SHA with a '# v<version>' comment, read-only workflow permissions, write permissions per job only, no '${{ inputs.' or '${{ github.event' interpolated in a run) then cover the two new workflows by themselves. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), and the workflows table of docs/technical/delivery/ci-cd-and-stages.md, which the reusable workflow joins. Another open ticket of .github (T1.03) may edit the same list: the file lock of TKT-16 serialises them, so do not touch any name but these two.",
    "done_when": "`uv run ruff check tests/ci/workflows/test_workflow_security.py` passes. `uv run pytest tests/ci/workflows/test_workflow_security.py -n 2` fails only on test_the_pipeline_has_exactly_the_expected_workflows, because the two workflows do not exist yet.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: agent_run_report.py says how a run stopped",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/agent_run_report/test_agent_run_report.py",
      "tests/ci/agent_run_report/helpers.py"
    ],
    "brief": "Write the pytest tests (one class TestAgentRunReport, shared functions in helpers.py, imported as tests.ci.agent_run_report.helpers) for the new CI script .github/scripts/agent_run_report.py. The script does not exist yet. Run it as a child process with sys.executable, as tests/ci/close_done/ does. Point GITHUB_OUTPUT and GITHUB_STEP_SUMMARY at files under tmp_path, and set RUNNER_NAME and RUNNER_ENVIRONMENT. Specifications applied: BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md): a 30-minute timeout, a turn limit and a budget limit per run. BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md): the turns and cost of each run are kept. The build study (docs/specs/02-functional/f25-devops-agents/build-study.md): the full output stays off and customers' details stay out of GitHub. D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md). The interface, shared with K08, has two sub-commands. (A) 'run --outcome <success|failure|cancelled|skipped> --execution-file <path, may be empty or missing> --max-turns <n>'. The execution file is the JSON array of messages the Claude Code action writes. The script reads the last element whose type is 'result' (fields subtype, num_turns, total_cost_usd) and appends to GITHUB_OUTPUT the lines stop_reason=<completed|turn_limit|budget|error|timeout>, turns=<n> and cost_usd=<x>. The mapping: subtype success gives completed. error_max_turns gives turn_limit. error_max_budget_usd gives budget. Any other subtype gives error. Outcome cancelled with no result gives timeout. Outcome failure with no result gives error. It appends one short line to GITHUB_STEP_SUMMARY with the stop reason, turns, cost and the runner's name and environment (self-hosted or github-hosted, for AC1). It exits 0. (B) 'verdict --result <needs.run.result> --stop-reason <value, may be empty> --max-turns <n>'. With completed, it writes a summary line and exits 0. With turn_limit, it prints a '::error::' line saying the run stopped at its turn limit of n turns, and exits 1. With budget, it says the run stopped on its budget and exits 1. With an empty stop reason, or timeout, and a result of cancelled or failure, it says the run stopped before it finished: it passed its 30-minute timeout or was cancelled. It exits 1. With error, it says the run failed and exits 1. Every message goes to stdout and to the summary. Test each case with parametrize. Add one test proving that the text of the messages in the execution file (put a recognisable sentence in an assistant message) never appears in stdout, GITHUB_OUTPUT or the summary. Add one test proving that a malformed execution file gives stop_reason=error rather than a crash. Use no unittest.mock and no '|' unions. Tests need no docstrings.",
    "done_when": "`uv run ruff check tests/ci/agent_run_report` and `uv run ruff format --check tests/ci/agent_run_report` pass. `uv run pytest tests/ci/agent_run_report --collect-only -q` collects the tests. Running them fails only because .github/scripts/agent_run_report.py is missing.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Build the reusable agent workflow .github/workflows/agent.yml",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K05"
    ],
    "files": [
      ".github/workflows/agent.yml"
    ],
    "brief": "Write .github/workflows/agent.yml, the reusable workflow that runs the Claude Code GitHub Action (anthropics/claude-code-action) on the isolated runners. Make the tests of tests/ci/workflows/agent/test_agent_workflow.py, test_agent_claude_step.py and test_agent_model_route.py pass; they hold the exact contract. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), the build study (docs/specs/02-functional/f25-devops-agents/build-study.md), docs/technical/delivery/ci-cd-and-stages.md and docs/technical/operations/devops.md. Shape: (1) on: workflow_call with the required inputs stable_prompt, prompt, model, max_turns and max_budget_usd. Give no default for the limits: the maintainers set them (BR-F25-30). Require the secret AGENTS_APP_PRIVATE_KEY. Declare the outputs stop_reason, turns and cost_usd. (2) Workflow permissions {contents: read}. (3) Job run: runs-on '${{ vars.AGENTS_RUNNER_SET }}'. concurrency with group 'agents-${{ github.repository }}' and cancel-in-progress: false. timeout-minutes: 30. permissions {contents: read, id-token: write}. Its steps, in order: (a) 'Check the model route', a bash check that fails with a '::error::' naming each empty variable among AGENTS_MODEL_BASE_URL, VAULT_ADDR, AGENTS_VAULT_ROLE and AGENTS_MODEL_KEY_PATH, given through env: only, and prints no value. (b) actions/create-github-app-token (id app-token) with vars.AGENTS_APP_ID, the secret, and contents, issues and pull-requests write only. (c) actions/checkout with the App token. (d) astral-sh/setup-uv, pnpm/action-setup and actions/setup-node with node-version 22, reusing the SHAs already pinned in .github/workflows/python.yml, typescript.yml and stage.yml. (e) hashicorp/vault-action (id vault), method jwt, OpenBao speaking Vault's API, reading ANTHROPIC_API_KEY from vars.AGENTS_MODEL_KEY_PATH. (f) The Claude step (id claude): github_token from the App token, anthropic_api_key from steps.vault.outputs.ANTHROPIC_API_KEY, env ANTHROPIC_BASE_URL '${{ vars.AGENTS_MODEL_BASE_URL }}', show_full_output false. The prompt is a block scalar with '${{ inputs.stable_prompt }}' first, a blank line, then '${{ inputs.prompt }}' last. claude_args holds --model, --max-turns, --max-budget-usd, the exact --allowedTools list of test_agent_claude_step.py and --disallowedTools \"WebFetch,WebSearch\". No allowed_bots. (g) 'Report the run' (id report), if: always(): it runs 'python3 .github/scripts/agent_run_report.py run' (through uv run --no-project python if python3 is not on the runner), getting the claude step's outcome, its execution_file output and max_turns through env: only. The job's outputs come from steps.report.outputs. (4) Job report: needs: run, if: always(), the same runs-on. It checks out .github/scripts, sets up uv, and runs 'agent_run_report.py verdict' with needs.run.result, needs.run.outputs.stop_reason and max_turns through env:. It stops red and says why when the run passed its 30 minutes, its turns or its budget (AC3). Rules: pin every action to its full 40-character commit SHA with a '# v<version>' comment (tests/ci/workflows/test_workflow_security.py). Resolve the SHAs of anthropics/claude-code-action, actions/create-github-app-token and hashicorp/vault-action from GitHub (for example 'gh api repos/<owner>/<repo>/git/ref/tags/<tag>'), never by guessing. If you cannot reach GitHub, report the task blocked. Check in the action's documentation at the pinned version that show_full_output, claude_args, execution_file and the Claude Code flag --max-budget-usd exist, and report any that does not as an assumption. Never write '${{ inputs.', '${{ github.event', '${{ steps.' or '${{ needs.' inside a run: script. Report, with its alternatives, each choice where one existed (the report in its own job, the vault action, the variable names).",
    "done_when": "`uv run pytest tests/ci/workflows/agent/test_agent_workflow.py tests/ci/workflows/agent/test_agent_claude_step.py tests/ci/workflows/agent/test_agent_model_route.py -n 2` passes. `uv run pytest tests/ci/workflows/test_workflow_security.py -k \"agent.yml\" -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "Build .github/scripts/agent_run_report.py",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      ".github/scripts/agent_run_report.py"
    ],
    "brief": "Write the CI script .github/scripts/agent_run_report.py, with the two sub-commands 'run' and 'verdict' that tests/ci/agent_run_report/test_agent_run_report.py describes (stop reasons completed, turn_limit, budget, error and timeout; outputs stop_reason, turns and cost_usd in GITHUB_OUTPUT; one summary line in GITHUB_STEP_SUMMARY with the runner's name and environment; '::error::' and exit 1 when the run stopped on its timeout, turns, budget or an error). Make those tests pass. Specifications applied: BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), and the build study's 'Models and costs' (docs/specs/02-functional/f25-devops-agents/build-study.md): the action's full output stays off, so the script reads only the result element's subtype, num_turns and total_cost_usd, and never prints, logs or writes the text of any message. A malformed or missing execution file gives stop_reason=error or timeout, never a traceback. Follow the shape of the existing CI scripts such as .github/scripts/close_done.py: CI scripts keep their command line (argparse is allowed under .github/, AGENT.md 'Layout'). Use one class per file, a module docstring with the usage, Google-style docstrings, typing from 'typing' with no '|' union anywhere (AGENT.md 'Typing'), files opened with encoding='utf-8', and messages as full British English sentences ending with a full stop. Use only the standard library, so that it runs on the runner's Python 3.13 without a project install. Report, with its alternatives, each choice where one existed.",
    "done_when": "`uv run pytest tests/ci/agent_run_report -n 2` passes. `uv run ruff check .github/scripts/agent_run_report.py` and `uv run ruff format --check .github/scripts/agent_run_report.py` pass.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Build .github/workflows/agent-check.yml, the first run on one runner pod",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K05",
      "K07"
    ],
    "files": [
      ".github/workflows/agent-check.yml"
    ],
    "brief": "Write .github/workflows/agent-check.yml, the manual workflow (workflow_dispatch) that calls ./.github/workflows/agent.yml once. It checks, on one runner pod of T1.01 with the App token of T1.02, that the Claude Code GitHub Action runs on a self-hosted runner. This is the first check the phase risk asks for (docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md, 'Risks'). If it fails, the Claude Agent SDK in workflow steps is the option D437 kept; it is not built here. Make tests/ci/workflows/agent/test_agent_check_workflow.py pass. Specifications applied: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), and the build study (docs/specs/02-functional/f25-devops-agents/build-study.md). Shape: workflow_dispatch inputs model (a required choice of claude-opus-5-5, claude-sonnet-5-5 and claude-haiku-5-5), max_turns and max_budget_usd (required numbers, no default). Workflow permissions {contents: read}. One job, check, with uses: ./.github/workflows/agent.yml, permissions {contents: read, id-token: write}, the inputs passed through, and the secret AGENTS_APP_PRIVATE_KEY passed explicitly (never secrets: inherit). The stable_prompt is a short fixed text saying that the run follows CLAUDE.md and AGENT.md. The prompt asks the agent to run 'uv run pytest tests/ci/workflows -n 2', to change no file, and to answer in one sentence. The summary of agent_run_report.py then shows the runner's name and environment, which is what acceptance criterion 1 observes. Keep the workflow to that: no schedule, no push or pull_request trigger.",
    "done_when": "`uv run pytest tests/ci/workflows -n 2` passes in full, including tests/ci/workflows/agent/ and test_workflow_security.py.",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "Docs: the agent workflows in CI/CD and stages",
    "agent": "doc-writer",
    "depends_on": [
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md"
    ],
    "brief": "In docs/technical/delivery/ci-cd-and-stages.md, section 'Workflows', add two rows to the table, in its style. agent.yml: 'Called by the DevOps agents' workflows', runs the Claude Code GitHub Action on the isolated runners, with a prompt whose stable part comes first, claude_args with the model, the allowed tools (only the test, lint and specs-check commands in Bash), the turn and budget limits, one concurrency group per repository (queued, never cancelled in progress), a 30-minute timeout, the full output off, the App token per job, the model key from the vault and the model route from AGENTS_MODEL_BASE_URL (the AI gateway once T7 exists, the hosted edition's listed provider until then), and a report job that says how the run stopped. agent-check.yml: by hand, one run on a runner pod, to check that the action runs on a self-hosted runner. Add one short paragraph under the table listing the repository variables and the secret the agent workflow reads (AGENTS_RUNNER_SET, AGENTS_APP_ID, AGENTS_APP_PRIVATE_KEY, VAULT_ADDR, AGENTS_VAULT_ROLE, AGENTS_MODEL_KEY_PATH, AGENTS_MODEL_BASE_URL), as they appear in .github/workflows/agent.yml, and say that a run with any of the variables empty refuses to start. Read .github/workflows/agent.yml, .github/workflows/agent-check.yml and .github/scripts/agent_run_report.py, and describe only what they do (TKT-8). Update the 'Last reviewed' line to 2026-11-28 (T1.04). Link the specifications: D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and REQ-T07-02 (docs/specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md), with paths relative to the page. Plain British English, no em dashes. Change no other section.",
    "done_when": "The 'Workflows' table of docs/technical/delivery/ci-cd-and-stages.md has rows for agent.yml and agent-check.yml that match the workflow files, and every link of the page resolves. `grep -n 'agent.yml' docs/technical/delivery/ci-cd-and-stages.md` finds them.",
    "wave": 4
  },
  {
    "id": "K11",
    "title": "Docs: DevOps page, the agent workflow of today",
    "agent": "doc-writer",
    "depends_on": [
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      "docs/technical/operations/devops.md"
    ],
    "brief": "In docs/technical/operations/devops.md, section 'Today', add a short paragraph. The DevOps agents' workflow now exists as .github/workflows/agent.yml: the Claude Code GitHub Action on the isolated runners (D437, D442), one active run per repository and a 30-minute timeout with a turn and budget limit (BR-F25-30), and the turns and cost of each run reported by .github/scripts/agent_run_report.py (BR-F25-11). .github/workflows/agent-check.yml checks once, on one runner pod, that the action runs on a self-hosted runner, and the Claude Agent SDK in workflow steps stays the fallback D437 kept. Say what is not built yet: the agent run record sent to the closed service comes with T1.12, the agent roles and the harness's CI mode with T1.05, and run checkpoints and resume with T1.15. Do not restate the CI/CD page: link it (../delivery/ci-cd-and-stages.md#workflows). Link D437 (docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md), D442 (docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), D440 (docs/specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md), BR-F25-30 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) and BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), with paths relative to the page. Read the three files first and state only what they do (TKT-8). Update 'Last reviewed' to 2026-11-28 (T1.04). Plain British English, no em dashes.",
    "done_when": "The 'Today' section of docs/technical/operations/devops.md names agent.yml and agent-check.yml and what comes later with T1.05, T1.12 and T1.15. Every link of the page resolves.",
    "wave": 4
  }
]
```

</details>
