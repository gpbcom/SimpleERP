# T1.16: Triage workflow and duplicates

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A USER request that is labelled is compared with the open USER tickets by a low-effort model (Haiku 5.5, no tools).
- A request that clearly repeats an open ticket is linked to it as a new voice and closed as not planned. A new request stays filed. An unsure one goes to the maintainer.
- A severity and a priority are proposed in a comment, and posted to the DevOps service for the triage record. The maintainer sets them.
- The request text is fenced as data, and the workflow, not the model, decides and writes.

## ⚙️ How it works

1. **Trigger:** [`.github/workflows/triage.yml:4-6`](../../../.github/workflows/triage.yml#L4-L6) starts on the `labeled` event. The `prepare` job at [`triage.yml:16-20`](../../../.github/workflows/triage.yml#L16-L20) only runs for the two USER labels on an open issue.
2. **Prompt and candidates:** [`.github/scripts/erp_ci/triage/triage_prompt.py:137`](../../../.github/scripts/erp_ci/triage/triage_prompt.py#L137) lists the open issues of both labels ([`:114`](../../../.github/scripts/erp_ci/triage/triage_prompt.py#L114)), neutralises any fence delimiter in customer text ([`:64`](../../../.github/scripts/erp_ci/triage/triage_prompt.py#L64)) and wraps candidates and request in blocks with a random nonce ([`:75`](../../../.github/scripts/erp_ci/triage/triage_prompt.py#L75)), after the versioned template [`.github/prompts/triage.md`](../../../.github/prompts/triage.md). It also writes the candidate numbers. The command file is [`.github/scripts/triage/prompt.py`](../../../.github/scripts/triage/prompt.py).
3. **The agent:** the `agent` job at [`triage.yml:50-66`](../../../.github/workflows/triage.yml#L50-L66) calls the reusable [`agent.yml`](../../../.github/workflows/agent.yml) with `claude-haiku-5-5`, 3 turns, a 0.5 USD budget and an empty tool list, so the model can only answer. `agent.yml` gained the `allowed_tools` input, passed as `--tools`, and a `result` output read from the execution file.
4. **The verdict:** [`.github/scripts/erp_ci/triage/triage_verdict.py:125`](../../../.github/scripts/erp_ci/triage/triage_verdict.py#L125) parses the answer (one optional json fence, [`:54`](../../../.github/scripts/erp_ci/triage/triage_verdict.py#L54)), checks exactly five keys and their values ([`:75`](../../../.github/scripts/erp_ci/triage/triage_verdict.py#L75)), then applies the policy outside the prompt: a duplicate needs a similarity at or above the threshold, a new request needs one below it, everything else (an invalid answer included) is `unsure`. The command [`triage_verdict_command.py:45`](../../../.github/scripts/erp_ci/triage/commands/triage_verdict_command.py#L45) refuses a threshold outside (0, 1] and writes the decision file; [`.github/scripts/triage/verdict.py`](../../../.github/scripts/triage/verdict.py) is its command file.
5. **The links:** [`.github/scripts/erp_ci/triage/triage_links.py:174`](../../../.github/scripts/erp_ci/triage/triage_links.py#L174) validates the whole decision before any `gh` call ([`:59`](../../../.github/scripts/erp_ci/triage/triage_links.py#L59)), accepting the four severities and any positive integer priority. A duplicate gets a comment, the original gets a "new voice" comment and the request is closed ([`:145`](../../../.github/scripts/erp_ci/triage/triage_links.py#L145)). An unsure one gets a note ([`:164`](../../../.github/scripts/erp_ci/triage/triage_links.py#L164)). A proposal gets its comment. Each comment starts with a hidden marker ([`:104`](../../../.github/scripts/erp_ci/triage/triage_links.py#L104)), so a run again writes nothing twice. No label is touched and no model text reaches GitHub.
6. **The proposal:** [`.github/scripts/erp_ci/triage/triage_proposal.py:83`](../../../.github/scripts/erp_ci/triage/triage_proposal.py#L83) posts severity and priority with a bearer token to `DEVOPS_TRIAGE_URL`, retrying on failure ([`:54`](../../../.github/scripts/erp_ci/triage/triage_proposal.py#L54)); it returns 2 when a variable is missing. The three steps of `apply` are at [`triage.yml:68-99`](../../../.github/workflows/triage.yml#L68-L99).

```mermaid
flowchart LR
    L[label event] --> P[prepare: prompt.py]
    P --> A[agent: Haiku, no tools]
    A --> V[verdict.py]
    V --> K[links.py: comments and close]
    V --> X[proposal.py: DevOps service]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/prompts/triage.md`](../../../.github/prompts/triage.md) | Added | [1-24](../../../.github/prompts/triage.md#L1) | +24 | −0 |
| [`.github/scripts/erp_ci/triage/__init__.py`](../../../.github/scripts/erp_ci/triage/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/triage/commands/__init__.py`](../../../.github/scripts/erp_ci/triage/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/triage/commands/triage_links_command.py`](../../../.github/scripts/erp_ci/triage/commands/triage_links_command.py) | Added | [1-67](../../../.github/scripts/erp_ci/triage/commands/triage_links_command.py#L1) | +67 | −0 |
| [`.github/scripts/erp_ci/triage/commands/triage_prompt_command.py`](../../../.github/scripts/erp_ci/triage/commands/triage_prompt_command.py) | Added | [1-60](../../../.github/scripts/erp_ci/triage/commands/triage_prompt_command.py#L1) | +60 | −0 |
| [`.github/scripts/erp_ci/triage/commands/triage_proposal_command.py`](../../../.github/scripts/erp_ci/triage/commands/triage_proposal_command.py) | Added | [1-60](../../../.github/scripts/erp_ci/triage/commands/triage_proposal_command.py#L1) | +60 | −0 |
| [`.github/scripts/erp_ci/triage/commands/triage_verdict_command.py`](../../../.github/scripts/erp_ci/triage/commands/triage_verdict_command.py) | Added | [1-75](../../../.github/scripts/erp_ci/triage/commands/triage_verdict_command.py#L1) | +75 | −0 |
| [`.github/scripts/erp_ci/triage/triage_links.py`](../../../.github/scripts/erp_ci/triage/triage_links.py) | Added | [1-197](../../../.github/scripts/erp_ci/triage/triage_links.py#L1) | +197 | −0 |
| [`.github/scripts/erp_ci/triage/triage_prompt.py`](../../../.github/scripts/erp_ci/triage/triage_prompt.py) | Added | [1-157](../../../.github/scripts/erp_ci/triage/triage_prompt.py#L1) | +157 | −0 |
| [`.github/scripts/erp_ci/triage/triage_proposal.py`](../../../.github/scripts/erp_ci/triage/triage_proposal.py) | Added | [1-124](../../../.github/scripts/erp_ci/triage/triage_proposal.py#L1) | +124 | −0 |
| [`.github/scripts/erp_ci/triage/triage_verdict.py`](../../../.github/scripts/erp_ci/triage/triage_verdict.py) | Added | [1-146](../../../.github/scripts/erp_ci/triage/triage_verdict.py#L1) | +146 | −0 |
| [`.github/scripts/triage/links.py`](../../../.github/scripts/triage/links.py) | Added | [1-11](../../../.github/scripts/triage/links.py#L1) | +11 | −0 |
| [`.github/scripts/triage/prompt.py`](../../../.github/scripts/triage/prompt.py) | Added | [1-11](../../../.github/scripts/triage/prompt.py#L1) | +11 | −0 |
| [`.github/scripts/triage/proposal.py`](../../../.github/scripts/triage/proposal.py) | Added | [1-11](../../../.github/scripts/triage/proposal.py#L1) | +11 | −0 |
| [`.github/scripts/triage/verdict.py`](../../../.github/scripts/triage/verdict.py) | Added | [1-11](../../../.github/scripts/triage/verdict.py#L1) | +11 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Modified | [42-46](../../../.github/workflows/agent.yml#L42), [61-63](../../../.github/workflows/agent.yml#L61), [82](../../../.github/workflows/agent.yml#L82), [158](../../../.github/workflows/agent.yml#L158), [166-184](../../../.github/workflows/agent.yml#L166) | +29 | −0 |
| [`.github/workflows/triage.yml`](../../../.github/workflows/triage.yml) | Added | [1-99](../../../.github/workflows/triage.yml#L1) | +99 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [129](../../../docs/technical/delivery/ci-cd-and-stages.md#L129) | +1 | −0 |
| [`tests/ci/triage/links/helpers.py`](../../../tests/ci/triage/links/helpers.py) | Added | [1-103](../../../tests/ci/triage/links/helpers.py#L1) | +103 | −0 |
| [`tests/ci/triage/links/linking.py`](../../../tests/ci/triage/links/linking.py) | Added | [1-30](../../../tests/ci/triage/links/linking.py#L1) | +30 | −0 |
| [`tests/ci/triage/links/test_triage_links.py`](../../../tests/ci/triage/links/test_triage_links.py) | Added | [1-172](../../../tests/ci/triage/links/test_triage_links.py#L1) | +172 | −0 |
| [`tests/ci/triage/prompt/helpers.py`](../../../tests/ci/triage/prompt/helpers.py) | Added | [1-105](../../../tests/ci/triage/prompt/helpers.py#L1) | +105 | −0 |
| [`tests/ci/triage/prompt/test_triage_prompt.py`](../../../tests/ci/triage/prompt/test_triage_prompt.py) | Added | [1-152](../../../tests/ci/triage/prompt/test_triage_prompt.py#L1) | +152 | −0 |
| [`tests/ci/triage/proposal/helpers.py`](../../../tests/ci/triage/proposal/helpers.py) | Added | [1-39](../../../tests/ci/triage/proposal/helpers.py#L1) | +39 | −0 |
| [`tests/ci/triage/proposal/stand_in_triage_handler.py`](../../../tests/ci/triage/proposal/stand_in_triage_handler.py) | Added | [1-35](../../../tests/ci/triage/proposal/stand_in_triage_handler.py#L1) | +35 | −0 |
| [`tests/ci/triage/proposal/stand_in_triage_service.py`](../../../tests/ci/triage/proposal/stand_in_triage_service.py) | Added | [1-39](../../../tests/ci/triage/proposal/stand_in_triage_service.py#L1) | +39 | −0 |
| [`tests/ci/triage/proposal/test_triage_proposal.py`](../../../tests/ci/triage/proposal/test_triage_proposal.py) | Added | [1-91](../../../tests/ci/triage/proposal/test_triage_proposal.py#L1) | +91 | −0 |
| [`tests/ci/triage/verdict/helpers.py`](../../../tests/ci/triage/verdict/helpers.py) | Added | [1-77](../../../tests/ci/triage/verdict/helpers.py#L1) | +77 | −0 |
| [`tests/ci/triage/verdict/test_triage_verdict.py`](../../../tests/ci/triage/verdict/test_triage_verdict.py) | Added | [1-140](../../../tests/ci/triage/verdict/test_triage_verdict.py#L1) | +140 | −0 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Modified | [54](../../../tests/ci/workflows/agent/test_agent_workflow.py#L54), [77](../../../tests/ci/workflows/agent/test_agent_workflow.py#L77) | +2 | −1 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [40](../../../tests/ci/workflows/test_workflow_security.py#L40) | +1 | −0 |
| [`tests/ci/workflows/triage/test_triage_workflow.py`](../../../tests/ci/workflows/triage/test_triage_workflow.py) | Added | [1-199](../../../tests/ci/workflows/triage/test_triage_workflow.py#L1) | +199 | −0 |
| **32 files** | | | **+2268** | **−1** |
<!-- /changes -->

- [`.github/workflows/triage.yml`](../../../.github/workflows/triage.yml), whole file: the new workflow, three jobs (`prepare`, `agent`, `apply`). The model only answers and `apply` holds the only write rights (`issues: write`).
- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml): the `allowed_tools` input, the `--tools` argument and the `result` output, so a caller can run a tool-less agent and read its answer.
- [`.github/prompts/triage.md`](../../../.github/prompts/triage.md): the versioned prompt, with the policy of what is data (D417).
- [`.github/scripts/erp_ci/triage/`](../../../.github/scripts/erp_ci/triage/) and [`.github/scripts/triage/`](../../../.github/scripts/triage/): the four classes (`TriagePrompt`, `TriageVerdict`, `TriageLinks`, `TriageProposal`), their four command classes under `commands/`, and four thin command files that keep the paths the workflow calls (TKT-33).
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), line [`129`](../../../docs/technical/delivery/ci-cd-and-stages.md#L129): the triage workflow is added to the pipeline page.
- [`tests/ci/triage/`](../../../tests/ci/triage/): tests of the four steps, with a stand-in DevOps service for the proposal ([`stand_in_triage_service.py`](../../../tests/ci/triage/proposal/stand_in_triage_service.py)), and an end-to-end test from `verdict.py` to `links.py` at [`test_triage_links.py:75`](../../../tests/ci/triage/links/test_triage_links.py#L75).
- [`tests/ci/workflows/triage/test_triage_workflow.py`](../../../tests/ci/workflows/triage/test_triage_workflow.py), [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py), [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py): the workflow's shape and the security rules it must meet.

## 🧪 How to test it

```bash
uv run pytest tests/ci/triage -n 2
uv run pytest tests/ci/workflows/triage tests/ci/workflows/agent tests/ci/workflows/test_workflow_security.py -n 2
python3 .claude/scripts/tickets/ticket_tree.py docs --ticket T1.16
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 4833 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean, 28 files formatted.
- [mypy](tests-evidences/mypy.txt): clean.
- [Merged onto develop](tests-evidences/onto-develop.txt): the code checks ran on the ticket's changes merged onto `origin/develop`.
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt), [plan view](tests-evidences/plan-view.txt), [ticket refs](tests-evidences/ticket-refs.txt): no finding.

## 📝 Assumptions accepted

- The priority goes into the proposal comment as its decimal string (`str(priority)`), for example "priority 6". E-F25-11 defines priority as a number that ranks a request among the others, and sets no upper bound.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/scripts/erp_ci/triage/triage_verdict.py`](../../../.github/scripts/erp_ci/triage/triage_verdict.py) | Annotate `KEYS`, `VERDICTS`, `SEVERITIES` and `FENCE` as `ClassVar` (`ClassVar[FrozenSet[str]]`, `ClassVar[Pattern[str]]`) and name their real types in the docstring, as the sibling classes do. |
| [`.github/scripts/erp_ci/triage/triage_prompt.py`](../../../.github/scripts/erp_ci/triage/triage_prompt.py), [`.github/scripts/erp_ci/triage/triage_proposal.py`](../../../.github/scripts/erp_ci/triage/triage_proposal.py) | `TriagePrompt` never logs: add DEBUG and INFO logs for the candidates listed and the prompt written, and an ERROR before each `SystemExit`. `TriageProposal` returns 2 on a missing variable without logging: log an ERROR that names the variable, never the token. |
| [`.github/workflows/triage.yml`](../../../.github/workflows/triage.yml), [`.github/scripts/erp_ci/triage/triage_prompt.py`](../../../.github/scripts/erp_ci/triage/triage_prompt.py) | The prompt, with up to 2 x 200 candidate bodies, goes through a job output and the reusable workflow's input. A large backlog will exceed that limit, and the prompt will also be very large for a 0.5 USD Haiku budget. Consider truncating the candidate bodies, or passing a pre-filtered shortlist. Candidates beyond 200 per label are also never compared. |
| [`.github/workflows/triage.yml`](../../../.github/workflows/triage.yml) | When the agent job fails (budget, turns, model route), `apply` is skipped and the maintainer gets no note. Consider `if: always() && needs.prepare.result == 'success'` on `apply`, so that an empty answer still produces the `unsure` note. |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | The input `allowed_tools` maps to `--tools`, which sets the available built-in tool set, not to `--allowedTools`. A name such as `tools` or `available_tools` would avoid confusion with `extra_allowed_tools`. |
| [`.github/scripts/erp_ci/triage/triage_links.py`](../../../.github/scripts/erp_ci/triage/triage_links.py) | The marker line comes before "Duplicate of #N", so GitHub may not recognise the comment as its duplicate marker. Consider `gh issue close --reason duplicate` or `--duplicate-of` where the gh version supports it. |
| [`.github/scripts/erp_ci/triage/triage_proposal.py`](../../../.github/scripts/erp_ci/triage/triage_proposal.py), [`backend/devops`](../../../backend/devops) | No service serves the POST that `DEVOPS_TRIAGE_URL` points to yet: `backend/devops` exposes no triage write endpoint. Until a ticket adds one, every run with a proposal fails at the last step. Record this so a later ticket adds the endpoint on the T1.11 record. |
| [`.github/scripts/erp_ci/triage/triage_links.py:56`](../../../.github/scripts/erp_ci/triage/triage_links.py#L56) | The docstring of `_is_number` says the method checks an issue number. [`_validate`](../../../.github/scripts/erp_ci/triage/triage_links.py#L99) now also uses it for the triage priority. Change the summary to say it checks a positive integer that is not a bool, such as an issue number or a priority. |
