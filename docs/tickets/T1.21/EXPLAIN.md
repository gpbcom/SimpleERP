# T1.21: Bug reproduction and root cause

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A `USER-REPORTED-BUG` label on an issue starts a bug job in the CI.
- A reproduction agent reads only the masked copy of the company, through the read-only MCP server of T1.20, and records numbered steps and evidence.
- When the bug reproduces, a root-cause agent reads only the code and the specifications and gives each cause as a file and a line.
- One comment is posted on the issue for each outcome: reproduced with its cause, cause unknown (the maintainer is told), not reproduced (the maintainer and the hosting engineer are asked for more), or health data excluded (a person takes over).

## ⚙️ How it works

1. **Trigger and prepare:** the workflow runs on the `labeled` event, and `prepare` runs only for the bug label, in [`.github/workflows/bug.yml:14`](../../../.github/workflows/bug.yml#L14).
2. **Prompts filled:** the `prompts` step takes the issue text and the company through `env`, never through the script text. It fills the company placeholder and the request placeholder of the prompts, in [`.github/workflows/bug.yml:25-49`](../../../.github/workflows/bug.yml#L25-L49). The company sits above the untrusted request fence of [`.github/prompts/bugs/reproduce.md:12-13`](../../../.github/prompts/bugs/reproduce.md#L12-L13), and the request comes last, in [`.github/prompts/bugs/reproduce.md:32-39`](../../../.github/prompts/bugs/reproduce.md#L32-L39).
3. **Reproduce:** the job calls the reusable [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) with `Read,Grep,Glob` and the `masked-copy` MCP tools only, the MCP config and the result schema, in [`.github/workflows/bug.yml:51-74`](../../../.github/workflows/bug.yml#L51-L74). The MCP address and credential come from secrets through environment variables, in [`.github/prompts/bugs/masked-copy.mcp.json`](../../../.github/prompts/bugs/masked-copy.mcp.json). The answer follows [`.github/prompts/bugs/reproduction.schema.json`](../../../.github/prompts/bugs/reproduction.schema.json).
4. **Root cause:** `root-cause` runs only when the result holds `"outcome":"reproduced"`. It has no MCP config. It receives the reproduction as fenced data and answers with [`.github/prompts/bugs/cause.schema.json`](../../../.github/prompts/bugs/cause.schema.json), in [`.github/workflows/bug.yml:76-101`](../../../.github/workflows/bug.yml#L76-L101), with the method of [`.github/prompts/bugs/root-cause.md`](../../../.github/prompts/bugs/root-cause.md).
5. **Agent workflow inputs:** `agent.yml` gains `extra_claude_args`, `result_schema` and three optional secrets. It reads the schema, passes it as `--json-schema`, and returns the structured output as the job's result, in [`.github/workflows/agent.yml:52-62`](../../../.github/workflows/agent.yml#L52-L62) and [`.github/workflows/agent.yml:163-176`](../../../.github/workflows/agent.yml#L163-L176).
6. **Report, record:** `report` runs whatever the agents returned. It writes `reproduction.json` and `cause.json`, then runs the record script, in [`.github/workflows/bug.yml:103-136`](../../../.github/workflows/bug.yml#L103-L136). `ReproductionRecord.build` refuses a reproduced bug with no steps or evidence, records an absent cause as `unknown`, and checks that each cause location and cited spec exists in the checkout, in [`.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py:196`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py#L196) and [`:160`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py#L160). `write` writes the E-F25-07 record only when every input is valid, in [`.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py:244`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py#L244). The command file is [`.github/scripts/bugs/reproduction_record.py`](../../../.github/scripts/bugs/reproduction_record.py).
7. **Report, comment:** `BugComment._render` builds the comment of the outcome, in [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py:143`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py#L143). `_located` accepts a cause only with status `found`, the value of the schema, in [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py:139`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py#L139). `post` writes the body to a temporary file and runs `gh issue comment` once, in [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py:184`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py#L184). The command is [`.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py:47`](../../../.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py#L47), run by [`.github/scripts/bugs/bug_comment.py`](../../../.github/scripts/bugs/bug_comment.py).
8. **Keep the record:** the record is uploaded as the `reproduction-record` artifact, in [`.github/workflows/bug.yml:137-143`](../../../.github/workflows/bug.yml#L137-L143).

```mermaid
flowchart LR
  L[Label USER-REPORTED-BUG] --> P[prepare]
  P --> R[reproduce, masked copy]
  R -->|reproduced| C[root-cause, code and specs]
  R --> S[report]
  C --> S
  S --> K[record script] --> M[comment script] --> I[Issue comment]
  K --> A[record artifact]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/prompts/bugs/cause.schema.json`](../../../.github/prompts/bugs/cause.schema.json) | Added | [1-33](../../../.github/prompts/bugs/cause.schema.json#L1) | +33 | −0 |
| [`.github/prompts/bugs/masked-copy.mcp.json`](../../../.github/prompts/bugs/masked-copy.mcp.json) | Added | [1-12](../../../.github/prompts/bugs/masked-copy.mcp.json#L1) | +12 | −0 |
| [`.github/prompts/bugs/reproduce.md`](../../../.github/prompts/bugs/reproduce.md) | Added | [1-39](../../../.github/prompts/bugs/reproduce.md#L1) | +39 | −0 |
| [`.github/prompts/bugs/reproduction.schema.json`](../../../.github/prompts/bugs/reproduction.schema.json) | Added | [1-24](../../../.github/prompts/bugs/reproduction.schema.json#L1) | +24 | −0 |
| [`.github/prompts/bugs/root-cause.md`](../../../.github/prompts/bugs/root-cause.md) | Added | [1-24](../../../.github/prompts/bugs/root-cause.md#L1) | +24 | −0 |
| [`.github/scripts/bugs/bug_comment.py`](../../../.github/scripts/bugs/bug_comment.py) | Added | [1-11](../../../.github/scripts/bugs/bug_comment.py#L1) | +11 | −0 |
| [`.github/scripts/bugs/reproduction_record.py`](../../../.github/scripts/bugs/reproduction_record.py) | Added | [1-11](../../../.github/scripts/bugs/reproduction_record.py#L1) | +11 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/__init__.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py) | Added | [1-215](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py#L1) | +215 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/commands/__init__.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py) | Added | [1-62](../../../.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py#L1) | +62 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/models/__init__.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/__init__.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/__init__.py) | Added | [1-6](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/__init__.py#L1) | +6 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_post_failed.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_post_failed.py) | Added | [1-7](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_post_failed.py#L1) | +7 | −0 |
| [`.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_record_invalid.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_record_invalid.py) | Added | [1-7](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_record_invalid.py#L1) | +7 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/__init__.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/commands/__init__.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/commands/reproduction_record_command.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/commands/reproduction_record_command.py) | Added | [1-70](../../../.github/scripts/erp_ci/bugs/reproduction_record/commands/reproduction_record_command.py#L1) | +70 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/models/__init__.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/__init__.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/__init__.py) | Added | [1-7](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/__init__.py#L1) | +7 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/se_reproduction_record_invalid.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/se_reproduction_record_invalid.py) | Added | [1-7](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/se_reproduction_record_invalid.py#L1) | +7 | −0 |
| [`.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py) | Added | [1-265](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py#L1) | +265 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Modified | [52-61](../../../.github/workflows/agent.yml#L52), [66-74](../../../.github/workflows/agent.yml#L66), [163-175](../../../.github/workflows/agent.yml#L163), [181-183](../../../.github/workflows/agent.yml#L181), [200-201](../../../.github/workflows/agent.yml#L200), [214](../../../.github/workflows/agent.yml#L214), [225-227](../../../.github/workflows/agent.yml#L225) | +41 | −0 |
| [`.github/workflows/bug.yml`](../../../.github/workflows/bug.yml) | Added | [1-143](../../../.github/workflows/bug.yml#L1) | +143 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [131](../../../docs/technical/delivery/ci-cd-and-stages.md#L131) | +1 | −0 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [21](../../../docs/technical/operations/devops.md#L21) | +1 | −1 |
| [`tests/ci/bug_comment/helpers.py`](../../../tests/ci/bug_comment/helpers.py) | Added | [1-90](../../../tests/ci/bug_comment/helpers.py#L1) | +90 | −0 |
| [`tests/ci/bug_comment/test_bug_comment.py`](../../../tests/ci/bug_comment/test_bug_comment.py) | Added | [1-96](../../../tests/ci/bug_comment/test_bug_comment.py#L1) | +96 | −0 |
| [`tests/ci/bug_reproduction/helpers.py`](../../../tests/ci/bug_reproduction/helpers.py) | Added | [1-85](../../../tests/ci/bug_reproduction/helpers.py#L1) | +85 | −0 |
| [`tests/ci/bug_reproduction/test_reproduction_record.py`](../../../tests/ci/bug_reproduction/test_reproduction_record.py) | Added | [1-146](../../../tests/ci/bug_reproduction/test_reproduction_record.py#L1) | +146 | −0 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Modified | [11](../../../tests/ci/workflows/agent/test_agent_workflow.py#L11), [56-57](../../../tests/ci/workflows/agent/test_agent_workflow.py#L56), [67-91](../../../tests/ci/workflows/agent/test_agent_workflow.py#L67) | +28 | −1 |
| [`tests/ci/workflows/bugs/test_bug_agents.py`](../../../tests/ci/workflows/bugs/test_bug_agents.py) | Added | [1-125](../../../tests/ci/workflows/bugs/test_bug_agents.py#L1) | +125 | −0 |
| [`tests/ci/workflows/bugs/test_bug_workflow.py`](../../../tests/ci/workflows/bugs/test_bug_workflow.py) | Added | [1-230](../../../tests/ci/workflows/bugs/test_bug_workflow.py#L1) | +230 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [28](../../../tests/ci/workflows/test_workflow_security.py#L28) | +1 | −0 |
| **34 files** | | | **+1787** | **−2** |
<!-- /changes -->

- [`.github/workflows/bug.yml`](../../../.github/workflows/bug.yml), lines [`1-143`](../../../.github/workflows/bug.yml#L1-L143): the new workflow with its four jobs. Lines [`31-46`](../../../.github/workflows/bug.yml#L31-L46) fill the company from `vars.MASKED_COPY_COMPANY` (review round 1).
- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml), lines [`52-74`](../../../.github/workflows/agent.yml#L52-L74), [`163-176`](../../../.github/workflows/agent.yml#L163-L176) and [`214-229`](../../../.github/workflows/agent.yml#L214-L229): the reusable workflow takes extra arguments, a result schema and the masked-copy secrets, and returns the structured output.
- [`.github/prompts/bugs/reproduce.md`](../../../.github/prompts/bugs/reproduce.md), [`.github/prompts/bugs/root-cause.md`](../../../.github/prompts/bugs/root-cause.md), [`.github/prompts/bugs/reproduction.schema.json`](../../../.github/prompts/bugs/reproduction.schema.json), [`.github/prompts/bugs/cause.schema.json`](../../../.github/prompts/bugs/cause.schema.json), [`.github/prompts/bugs/masked-copy.mcp.json`](../../../.github/prompts/bugs/masked-copy.mcp.json): the prompts with the request last in an untrusted fence, the result schemas and the MCP config.
- [`.github/scripts/erp_ci/bugs/reproduction_record/`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py) and [`.github/scripts/bugs/reproduction_record.py`](../../../.github/scripts/bugs/reproduction_record.py): the record script, its command, its exception [`.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/se_reproduction_record_invalid.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/models/exceptions/se_reproduction_record_invalid.py) and its `__init__` files.
- [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py), [`.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/commands/bug_comment_command.py), [`.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_post_failed.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_post_failed.py), [`.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_record_invalid.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/models/exceptions/se_bug_comment_record_invalid.py), [`.github/scripts/bugs/bug_comment.py`](../../../.github/scripts/bugs/bug_comment.py): the comment script, its command and its two exceptions. Line 139 is the status fix of review round 1.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), line [`131`](../../../docs/technical/delivery/ci-cd-and-stages.md#L131): the `bug.yml` row, with the interim fixed company setting. [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), line [`21`](../../../docs/technical/operations/devops.md#L21): one sentence on the bug job.
- [`tests/ci/workflows/bugs/test_bug_workflow.py`](../../../tests/ci/workflows/bugs/test_bug_workflow.py) and [`tests/ci/workflows/bugs/test_bug_agents.py`](../../../tests/ci/workflows/bugs/test_bug_agents.py): the workflow wiring, permissions, tools, prompts, schemas and MCP config. The last test of each, from [`tests/ci/workflows/bugs/test_bug_workflow.py:224`](../../../tests/ci/workflows/bugs/test_bug_workflow.py#L224) and [`tests/ci/workflows/bugs/test_bug_agents.py:119`](../../../tests/ci/workflows/bugs/test_bug_agents.py#L119), cover the company.
- [`tests/ci/bug_reproduction/test_reproduction_record.py`](../../../tests/ci/bug_reproduction/test_reproduction_record.py) with [`tests/ci/bug_reproduction/helpers.py`](../../../tests/ci/bug_reproduction/helpers.py), and [`tests/ci/bug_comment/test_bug_comment.py`](../../../tests/ci/bug_comment/test_bug_comment.py) with [`tests/ci/bug_comment/helpers.py`](../../../tests/ci/bug_comment/helpers.py): the two scripts, each outcome, and the full-flow test from [`tests/ci/bug_comment/test_bug_comment.py:38`](../../../tests/ci/bug_comment/test_bug_comment.py#L38).
- [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) and [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py): the new `agent.yml` inputs, and `bug.yml` in the expected list at [line 28](../../../tests/ci/workflows/test_workflow_security.py#L28).

## 🧪 How to test it

```bash
uv run pytest tests/ci/workflows/bugs -n 2
uv run pytest tests/ci/bug_reproduction -n 2
uv run pytest tests/ci/bug_comment -n 2
uv run pytest tests/ci/workflows/agent tests/ci/workflows/test_workflow_security.py -n 2
python3 .claude/scripts/tickets/ticket_tree.py docs --ticket T1.21
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 5507 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt): the Python checks.
- [ticket-refs](tests-evidences/ticket-refs.txt), [plan-view](tests-evidences/plan-view.txt), [onto-develop](tests-evidences/onto-develop.txt) and [structure-with-open-tickets](tests-evidences/structure-with-open-tickets.txt): the ticket checks.
- Front-end checks of every app and package, run because the gate runs them all: [lint backoffice](tests-evidences/lint-frontend-backoffice.txt), [typecheck backoffice](tests-evidences/typecheck-frontend-backoffice.txt), [test backoffice](tests-evidences/test-frontend-backoffice.txt), [lint devops](tests-evidences/lint-frontend-devops.txt), [typecheck devops](tests-evidences/typecheck-frontend-devops.txt), [test devops](tests-evidences/test-frontend-devops.txt), [lint mobile](tests-evidences/lint-frontend-mobile.txt), [typecheck mobile](tests-evidences/typecheck-frontend-mobile.txt), [test mobile](tests-evidences/test-frontend-mobile.txt), [pnpm install](tests-evidences/pnpm-install.txt).
- Shared packages: [api-client](tests-evidences/test-frontend-packages-api-client.txt), [config](tests-evidences/test-frontend-packages-config.txt), [i18n](tests-evidences/test-frontend-packages-i18n.txt), [tokens](tests-evidences/test-frontend-packages-tokens.txt), [ui](tests-evidences/test-frontend-packages-ui.txt) (their lint and typecheck files sit beside them).

## 📝 Assumptions accepted

- Interim: until hosted companies exist, the masked-copy run (`MASKED_COPY_RUN`, a secret) and its company (`MASKED_COPY_COMPANY`, a repository variable) are fixed settings bound to the seeded laptop company, not resolved per issue. Accepted. It matches TICKET.md's assumption that tests run on a seeded laptop company, as T1.20 says. T1.20's `CopyReadService` still refuses any `company_id` other than the run's, so company data isolation (BR-F25-04) is enforced by the server, not by the prompt. A company ID is not a secret, so keeping it in a repository variable is fine.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Move the bug.yml sentence after the fallback sentence, or into its own paragraph. |
| [`.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py`](../../../.github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py) | Log the refusal at ERROR in `_refuse`, with the sentence only. |
| [`.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py`](../../../.github/scripts/erp_ci/bugs/bug_comment/bug_comment.py) | Escape `@` and Markdown in steps and explanations, or wrap them in code spans. Use a fence that survives backticks for the evidence. |
| [`.github/workflows/bug.yml`](../../../.github/workflows/bug.yml) | Consider posting a short comment for the maintainer when the reproduce job gives no result. |
| [`docs/tickets/T1.21/PLAN.md`](PLAN.md) and [`docs/tickets/T1.21/PROGRESS.md`](PROGRESS.md) | Either have the person approve correcting PLAN.md line 42 to say that the company is the fixed `MASKED_COPY_COMPANY` setting given in the prompt, or reword the PROGRESS row to say that the plan assumption is superseded by this interim assumption. Owner K10. |
| [`.github/workflows/bug.yml`](../../../.github/workflows/bug.yml) and [`tests/ci/workflows/bugs/test_bug_workflow.py`](../../../tests/ci/workflows/bugs/test_bug_workflow.py) | In the `prompts` step, fail with a clear error when `MASKED_COPY_COMPANY` (and `MASKED_COPY_RUN`) is empty. Add a test in test_bug_workflow.py that the step refuses an empty company. Owner K07. |
| [`tests/ci/bug_comment/test_bug_comment.py`](../../../tests/ci/bug_comment/test_bug_comment.py) | Optionally move the full-flow test to a shared folder (for example `tests/ci/bugs/`), or import `COMMIT` from the same helpers module that writes the record, so that the two constants cannot drift apart. Owner K04. |
