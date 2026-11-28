# T1.04: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- A reusable workflow, `agent.yml`, runs the Claude Code action on the isolated runner set. A caller gives a stable prompt, which comes first so that it is cached, and a run prompt. The model, the turn limit and the budget are required inputs and are passed in `claude_args`.
- Run controls of BR-F25-30: one concurrency group per repository with `cancel-in-progress: false`, a literal 30-minute timeout, and the full output off.
- Tools are an exact allow-list: Read, Glob, Grep, Edit and Write, plus Bash for the test, lint and specs-check commands only. WebFetch and WebSearch are refused.
- Model route: the key comes from the vault (OIDC jwt) and the endpoint from `AGENTS_MODEL_BASE_URL`, which is the listed provider now and the T7 gateway later. A first step refuses to start when any route variable is empty.
- How a run stopped (completed, turn limit, budget, error or timeout) is reported by `agent_run_report.py`, from the action's execution file, without ever echoing message text. A separate `report` job gives the verdict even after a timeout. `agent-check.yml` is the manual phase-risk check on one pod.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Given a runner pod of T1.01 and a token of T1.02, when the workflow is called, then the run starts on that pod | `test_each_job_runs_on_the_isolated_runner_set`, `test_the_app_token_step_uses_a_pinned_action_and_the_agents_app_credentials`, tests-evidences/pytest.txt (the configuration only; the live run is the manual `agent-check.yml`) | ✅ Pass |
| 2. Given a run in progress, when a second run is asked, then it waits in the queue and the first is not cancelled | `test_one_run_is_active_per_repository_and_the_others_queue` | ✅ Pass |
| 3. Given a run, when it passes 30 minutes or its turn limit, then it stops and says so | `test_the_run_is_stopped_after_a_fixed_thirty_minutes`, `test_the_model_and_the_limits_come_from_the_inputs`, `test_the_result_subtype_gives_the_stop_reason`, `test_a_run_that_did_not_complete_fails_the_verdict_with_its_reason` | ✅ Pass |
| 4. Given the workflow, when a job calls it, then Bash is limited to the test, lint and specs-check commands, the full output is off and the stable part of the prompt comes first | `test_the_allowed_tools_are_exactly_the_agreed_set`, `test_no_allowed_tool_is_a_bare_bash`, `test_the_full_output_of_the_claude_step_is_not_shown`, `test_the_stable_prompt_comes_first_and_the_prompt_last_so_that_the_stable_part_is_cached` | ✅ Pass |
| 5. Given the gateway exists, when a run calls the model, then it goes through its Messages API; until then to the listed provider with a key from the vault | `test_the_claude_step_reaches_the_model_through_the_configured_base_url`, `test_the_claude_step_takes_its_key_from_the_vault_output`, `test_the_route_check_fails_naming_the_missing_repository_variable`, `test_no_step_holds_a_literal_key_or_provider_host` | ✅ Pass |

Checks: tests-evidences/pytest.txt (2545 passed, 4 skipped, after the coordinator's `allowed_bots` fix), ruff-check.txt, ruff-format.txt, mypy.txt, structure-with-open-tickets.txt.

## Look at first

- **Permissions and identity, read line by line:** `.github/workflows/agent.yml` lines 43-56 (workflow `contents: read`; run job `contents: read` and `id-token: write`) and lines 86-94 (the agents' App token: contents, issues and pull requests in write, scoped to this repository by default). It does not reuse T1.02's `.github/actions/agents-token/` (follow-up).
- **Secrets:** `agent.yml` lines 104-127. The key goes from the vault output to `anthropic_api_key`, no literal host or key appears, and `vault-action` still exports the key to the environment (follow-up).
- **Runner placement:** `runs-on: ${{ vars.AGENTS_RUNNER_SET }}`, while T1.01 fixes the label as `simpleerp-devops-agents`. Make sure the variable holds that value (follow-up).
- **Report integrity:** `.github/scripts/agent_run_report.py` `verdict()`, and the report step that runs after the agent from the workspace it could edit.
- **Coordinator fix:** `allowed_bots: simpleerp-intake[bot]` replaced the plan's 'no bot', as T1.02's test requires.

## Assumptions accepted

- Listed provider until T7, through `AGENTS_MODEL_BASE_URL` and a vault key: accepted (roadmap row, REQ-T07-02, D440). An empty value refuses to start.
- Turn limit and budget are required inputs with no default: accepted (BR-F25-30 gives no value).
- The action on self-hosted runners is checked by hand with `agent-check.yml`, and the Agent SDK fallback is built only if it fails: accepted (D437 phase risk).
- Variable and secret names: accepted. The App names match T1.02. The runner label should be pinned to T1.01's.
- OpenBao through `vault-action` with OIDC: accepted. Whether the runners can reach it is a follow-up.
- Bash allow-list, and WebFetch and WebSearch refused: accepted (D437, D442).
- One pending run per group until T1.15: accepted (AC2 holds).
- `allowed_bots` set to the intake App (coordinator change): accepted (T1.02).
- No README task, and tests in `tests/ci/workflows/agent/`: accepted (TKT-29 leaves out `.github/`; five-file limit).

## Follow-ups

- Mint the agents' token with T1.02's `.github/actions/agents-token/` instead of a second `create-github-app-token` step, so that one place defines the token's scope.
- Pin `runs-on` to T1.01's `simpleerp-devops-agents`, or document the value the variable must hold.
- Run the stop report from a copy taken before the agent can edit it, and make `verdict` fail when the job result is not `success` (BR-F25-11 audit).
- Set `exportEnv: false` on `vault-action`.
- T1.01's egress allows only GitHub and an empty `aiGateway.host`: the vault, the listed provider and the npm and PyPI downloads cannot be reached, so the first `agent-check.yml` run will fail until this is settled (T1.01 area).
- `devops.md` cites D440 for the runners' isolation; that is D442.
- Move the module-level `NAME`, `JOB` and `CLAUDE` of two test files to `ClassVar`s.
