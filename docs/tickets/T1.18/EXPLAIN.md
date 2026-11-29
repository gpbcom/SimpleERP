# T1.18: Spec pull request and SPECS feature

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- The agents draft the specification changes of a USER feature as a pull request on `docs/specs/` only, opened by a workflow step, never merged by an agent.
- Once a maintainer approves that pull request, the agents draft a SPECS feature and its tickets, and a script creates them labelled `SPECS` and `needs-maintainer-approval`, as sub-issues, with every card in Backlog.
- The USER feature gets a comment that links the SPECS feature.
- A re-run creates nothing twice, and never puts back a label or a card position that a maintainer changed.

## ⚙️ How it works

1. **Draft job of the spec pull request:** [`spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml) starts by hand or by another workflow with the USER feature number. Its `draft` job calls the reusable agent workflow, which edits `docs/specs/` and hands the folder over as the `spec-changes` artifact ([`spec-pull-request.yml:23-47`](../../../.github/workflows/spec-pull-request.yml#L23-L47)). The agent has no write right on the repository.
2. **Push of the branch:** the `open` job creates an App token with `contents: write`, downloads the artifact, creates `feature/specs-<issue>` from `origin/develop`, commits only `docs/specs/` and pushes over an authenticated URL built from env values ([`spec-pull-request.yml:49-86`](../../../.github/workflows/spec-pull-request.yml#L49-L86)).
3. **Opening the pull request:** the next step runs [`.github/scripts/specs/spec_pull_request.py`](../../../.github/scripts/specs/spec_pull_request.py), a thin file that runs `SpecPullRequestCommand` ([`spec_pull_request_command.py:43`](../../../.github/scripts/erp_ci/specs/pull_request/commands/spec_pull_request_command.py#L43)).
4. **Refusals before any call:** `SpecPullRequest.open` refuses a wrongly named branch, an empty diff against `develop` and any file outside `docs/specs/` ([`spec_pull_request.py:113`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py#L113), diff read at [`:109`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py#L109)). It then reuses an open pull request of the branch or creates one to `develop`, with no label and no merge ([`spec_pull_request.py:190`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py#L190)). It prints `pull_request=<n>` and appends it to `$GITHUB_OUTPUT` ([`spec_pull_request.py:207`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py#L207)).
5. **Trigger of the SPECS feature:** [`specs-feature.yml`](../../../.github/workflows/specs-feature.yml) runs on `pull_request_review` only. The `draft` job needs an approving review, a `feature/specs-` branch of this repository and a reviewer who is OWNER, MEMBER or COLLABORATOR, so an outsider cannot start the paid agent ([`specs-feature.yml:13-18`](../../../.github/workflows/specs-feature.yml#L13-L18)). The agent posts one comment with the draft marker and one JSON block ([`specs-feature.yml:28-37`](../../../.github/workflows/specs-feature.yml#L28-L37)). `agent.yml` gained an `extra_allowed_tools` input so only this caller gets the comment tool ([`agent.yml`](../../../.github/workflows/agent.yml)).
6. **Creation job:** the `create` job passes the repository token, the project token, the repository, the pull request and the agents' login through env, and runs [`specs_feature.py`](../../../.github/scripts/specs/specs_feature.py) ([`specs-feature.yml:41-61`](../../../.github/workflows/specs-feature.yml#L41-L61)). Only the command reads `PROJECT_TOKEN` from the environment ([`specs_feature_command.py:65`](../../../.github/scripts/erp_ci/specs/feature/commands/specs_feature_command.py#L65)).
7. **Refuse first:** `SpecsFeatureCreator.create` refuses an empty project token as its first statement ([`specs_feature_creator.py:58`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L58)), then checks the pull request is `feature/specs-<n>` of this repository whose body holds the user-feature marker ([`feature_draft_reader.py:204`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L204)), that the latest review of an admin or maintainer approves it ([`feature_draft_reader.py:228`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L228)), and reads the latest valid draft of the agents' login ([`feature_draft_reader.py:252`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L252)).
8. **Only what is missing:** earlier issues are found by their markers among the `SPECS` issues ([`feature_draft_reader.py:293`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L293)). Missing ones are created with both labels and the ticket format ([`feature_issue_writer.py:102`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L102), bodies at [`:50`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L50) and [`:67`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L67)), the tickets are linked as sub-issues ([`feature_issue_writer.py:118`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L118)) ([`specs_feature_creator.py:61-87`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L61-L87)).
9. **Backlog and link:** each issue created by this run goes to Backlog through two GraphQL mutations that carry the project token ([`feature_board.py:83`](../../../.github/scripts/erp_ci/specs/feature/feature_board.py#L83), [`feature_draft_reader.py:176`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L176)). Then one comment on the USER feature names the SPECS feature, unless its marker is already there ([`feature_issue_writer.py:133`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L133)). Nothing sets Ready, removes a label or merges.

```mermaid
flowchart LR
  A[spec-pull-request.yml draft] -->|artifact docs/specs| B[open: push branch]
  B --> C[spec_pull_request.py opens PR]
  C -->|maintainer approves| D[specs-feature.yml draft]
  D -->|marked JSON comment| E[specs_feature.py]
  E --> F[SPECS feature, tickets, Backlog, link]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/erp_ci/specs/__init__.py`](../../../.github/scripts/erp_ci/specs/__init__.py) | Added | [1](../../../.github/scripts/erp_ci/specs/__init__.py#L1) | +1 | −0 |
| [`.github/scripts/erp_ci/specs/feature/__init__.py`](../../../.github/scripts/erp_ci/specs/feature/__init__.py) | Added | [1](../../../.github/scripts/erp_ci/specs/feature/__init__.py#L1) | +1 | −0 |
| [`.github/scripts/erp_ci/specs/feature/commands/__init__.py`](../../../.github/scripts/erp_ci/specs/feature/commands/__init__.py) | Added | [1](../../../.github/scripts/erp_ci/specs/feature/commands/__init__.py#L1) | +1 | −0 |
| [`.github/scripts/erp_ci/specs/feature/commands/specs_feature_command.py`](../../../.github/scripts/erp_ci/specs/feature/commands/specs_feature_command.py) | Added | [1-69](../../../.github/scripts/erp_ci/specs/feature/commands/specs_feature_command.py#L1) | +69 | −0 |
| [`.github/scripts/erp_ci/specs/feature/feature_board.py`](../../../.github/scripts/erp_ci/specs/feature/feature_board.py) | Added | [1-99](../../../.github/scripts/erp_ci/specs/feature/feature_board.py#L1) | +99 | −0 |
| [`.github/scripts/erp_ci/specs/feature/feature_draft_reader.py`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py) | Added | [1-308](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L1) | +308 | −0 |
| [`.github/scripts/erp_ci/specs/feature/feature_issue_writer.py`](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py) | Added | [1-151](../../../.github/scripts/erp_ci/specs/feature/feature_issue_writer.py#L1) | +151 | −0 |
| [`.github/scripts/erp_ci/specs/feature/specs_feature_creator.py`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py) | Added | [1-88](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L1) | +88 | −0 |
| [`.github/scripts/erp_ci/specs/pull_request/__init__.py`](../../../.github/scripts/erp_ci/specs/pull_request/__init__.py) | Added | [1](../../../.github/scripts/erp_ci/specs/pull_request/__init__.py#L1) | +1 | −0 |
| [`.github/scripts/erp_ci/specs/pull_request/commands/__init__.py`](../../../.github/scripts/erp_ci/specs/pull_request/commands/__init__.py) | Added | [1](../../../.github/scripts/erp_ci/specs/pull_request/commands/__init__.py#L1) | +1 | −0 |
| [`.github/scripts/erp_ci/specs/pull_request/commands/spec_pull_request_command.py`](../../../.github/scripts/erp_ci/specs/pull_request/commands/spec_pull_request_command.py) | Added | [1-61](../../../.github/scripts/erp_ci/specs/pull_request/commands/spec_pull_request_command.py#L1) | +61 | −0 |
| [`.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py) | Added | [1-219](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py#L1) | +219 | −0 |
| [`.github/scripts/specs/spec_pull_request.py`](../../../.github/scripts/specs/spec_pull_request.py) | Added | [1-11](../../../.github/scripts/specs/spec_pull_request.py#L1) | +11 | −0 |
| [`.github/scripts/specs/specs_feature.py`](../../../.github/scripts/specs/specs_feature.py) | Added | [1-11](../../../.github/scripts/specs/specs_feature.py#L1) | +11 | −0 |
| [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml) | Modified | [37-41](../../../.github/workflows/agent.yml#L37), [147](../../../.github/workflows/agent.yml#L147) | +6 | −1 |
| [`.github/workflows/spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml) | Added | [1-94](../../../.github/workflows/spec-pull-request.yml#L1) | +94 | −0 |
| [`.github/workflows/specs-feature.yml`](../../../.github/workflows/specs-feature.yml) | Added | [1-61](../../../.github/workflows/specs-feature.yml#L1) | +61 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [129-130](../../../docs/technical/delivery/ci-cd-and-stages.md#L129) | +2 | −0 |
| [`tests/ci/spec_pull_request/conftest.py`](../../../tests/ci/spec_pull_request/conftest.py) | Added | [1-15](../../../tests/ci/spec_pull_request/conftest.py#L1) | +15 | −0 |
| [`tests/ci/spec_pull_request/helpers.py`](../../../tests/ci/spec_pull_request/helpers.py) | Added | [1-119](../../../tests/ci/spec_pull_request/helpers.py#L1) | +119 | −0 |
| [`tests/ci/spec_pull_request/test_spec_pull_request.py`](../../../tests/ci/spec_pull_request/test_spec_pull_request.py) | Added | [1-76](../../../tests/ci/spec_pull_request/test_spec_pull_request.py#L1) | +76 | −0 |
| [`tests/ci/specs_feature/conftest.py`](../../../tests/ci/specs_feature/conftest.py) | Added | [1-12](../../../tests/ci/specs_feature/conftest.py#L1) | +12 | −0 |
| [`tests/ci/specs_feature/helpers.py`](../../../tests/ci/specs_feature/helpers.py) | Added | [1-356](../../../tests/ci/specs_feature/helpers.py#L1) | +356 | −0 |
| [`tests/ci/specs_feature/test_specs_feature.py`](../../../tests/ci/specs_feature/test_specs_feature.py) | Added | [1-164](../../../tests/ci/specs_feature/test_specs_feature.py#L1) | +164 | −0 |
| [`tests/ci/specs_feature/test_specs_feature_draft.py`](../../../tests/ci/specs_feature/test_specs_feature_draft.py) | Added | [1-80](../../../tests/ci/specs_feature/test_specs_feature_draft.py#L1) | +80 | −0 |
| [`tests/ci/specs_feature/test_specs_feature_rerun.py`](../../../tests/ci/specs_feature/test_specs_feature_rerun.py) | Added | [1-96](../../../tests/ci/specs_feature/test_specs_feature_rerun.py#L1) | +96 | −0 |
| [`tests/ci/workflows/agent/test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py) | Modified | [12](../../../tests/ci/workflows/agent/test_agent_claude_step.py#L12), [20](../../../tests/ci/workflows/agent/test_agent_claude_step.py#L20), [49](../../../tests/ci/workflows/agent/test_agent_claude_step.py#L49), [116-131](../../../tests/ci/workflows/agent/test_agent_claude_step.py#L116) | +19 | −2 |
| [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) | Modified | [53](../../../tests/ci/workflows/agent/test_agent_workflow.py#L53) | +1 | −0 |
| [`tests/ci/workflows/specs/test_spec_pull_request_workflow.py`](../../../tests/ci/workflows/specs/test_spec_pull_request_workflow.py) | Added | [1-115](../../../tests/ci/workflows/specs/test_spec_pull_request_workflow.py#L1) | +115 | −0 |
| [`tests/ci/workflows/specs/test_specs_feature_workflow.py`](../../../tests/ci/workflows/specs/test_specs_feature_workflow.py) | Added | [1-161](../../../tests/ci/workflows/specs/test_specs_feature_workflow.py#L1) | +161 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [35-36](../../../tests/ci/workflows/test_workflow_security.py#L35) | +2 | −0 |
| **31 files** | | | **+2401** | **−3** |
<!-- /changes -->

- [`.github/workflows/spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml), lines [`1-94`](../../../.github/workflows/spec-pull-request.yml#L1-L94): new. The draft job, the App token with `contents: write` limited to the open job, the push and the call of the script.
- [`.github/workflows/specs-feature.yml`](../../../.github/workflows/specs-feature.yml), lines [`1-61`](../../../.github/workflows/specs-feature.yml#L1-L61): new. The review trigger with its guards, the draft job and the create job with its two tokens.
- [`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml): the new `extra_allowed_tools` input and its use in `--allowedTools`, so the comment tool is given to one caller only.
- [`.github/scripts/specs/spec_pull_request.py`](../../../.github/scripts/specs/spec_pull_request.py) and [`.github/scripts/specs/specs_feature.py`](../../../.github/scripts/specs/specs_feature.py): thin command files that keep their paths (TKT-33).
- [`.github/scripts/erp_ci/specs/pull_request/`](../../../.github/scripts/erp_ci/specs/pull_request/spec_pull_request.py): the `SpecPullRequest` class and its command.
- [`.github/scripts/erp_ci/specs/feature/`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py): the creator, the draft reader, the issue writer, the board and the command, one class per file.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`129-130`](../../../docs/technical/delivery/ci-cd-and-stages.md#L129-L130): two rows in the workflows table.
- [`tests/ci/spec_pull_request/`](../../../tests/ci/spec_pull_request/test_spec_pull_request.py), [`tests/ci/specs_feature/`](../../../tests/ci/specs_feature/test_specs_feature.py) and [`tests/ci/workflows/specs/`](../../../tests/ci/workflows/specs/test_spec_pull_request_workflow.py): tests of both scripts and both workflows, written first, with a stand-in `gh` on PATH.
- [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py), [`tests/ci/workflows/agent/test_agent_workflow.py`](../../../tests/ci/workflows/agent/test_agent_workflow.py) and [`tests/ci/workflows/agent/test_agent_claude_step.py`](../../../tests/ci/workflows/agent/test_agent_claude_step.py): both new workflows join the security list, and the new `agent.yml` input is covered.

## 🧪 How to test it

```bash
uv run pytest tests/ci/spec_pull_request tests/ci/specs_feature -n 2
uv run pytest tests/ci/workflows -n 2
uv run pytest tests/conventions -n 2
python3 .claude/scripts/tickets/ticket_tree.py docs --ticket T1.18
```

The first runs the two scripts against a stand-in `gh` and a real git repository. The second checks both workflows. The third checks the conventions of the new harness code.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 4145 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): clean.
- [Ticket references](tests-evidences/ticket-refs.txt), [plan view](tests-evidences/plan-view.txt), [structure with open tickets](tests-evidences/structure-with-open-tickets.txt) and [onto develop](tests-evidences/onto-develop.txt): the harness checks of the ticket.
- [Reused verdict](tests-evidences/reused-verdict.txt): says the code checks were reused from an earlier tree (see the last follow-up).

## 📝 Assumptions accepted

- No design page is named for the ticket, so [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) is linked and marked Proposed. Accepted: it is the page that covers the agents' workflows.
- Criterion 4 is read as "the USER feature links the SPECS feature". Accepted: this is the roadmap's "Done when" wording, and the specifications give no other measure.
- Criteria 1 to 5 expand the terse acceptance criteria of the use cases with the roadmap's wording. Accepted: nothing is added beyond the roadmap.
- The workflow file names and how the agents get the issue format are left open. Accepted: the plan settles them from the existing T1.04 workflows, the most conservative choice.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/workflows/specs-feature.yml`](../../../.github/workflows/specs-feature.yml), [`tests/ci/workflows/specs/test_specs_feature_workflow.py`](../../../tests/ci/workflows/specs/test_specs_feature_workflow.py) | `mcp__github__add_issue_comment` needs the action's GitHub MCP server, which runs in Docker and may be missing on the runner pods. The agent could instead write `specs-feature-draft.json` as an artifact (artifact_name/artifact_paths), and the create job would read it and post or create from it. That removes the agent's comment write and the `--author` check |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Name the new repository variable `AGENTS_APP_LOGIN` and the secret `PROJECT_TOKEN` that specs-feature.yml needs. An empty AGENTS_APP_LOGIN currently produces a confusing "no draft comment" refusal |
| [`.github/workflows/spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml) | `workflow_call` declares no `secrets:`, so a caller must use `secrets: inherit` to pass AGENTS_APP_PRIVATE_KEY. Declare it under `on.workflow_call.secrets`, as agent.yml does |
| [`.github/scripts/erp_ci/specs/feature/feature_draft_reader.py`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py) | `existing()` finds earlier issues only through the `SPECS` label. If someone removes that label, a re-run creates the feature and its tickets again. Consider searching by marker without the label filter, or documenting the dependency |
| [`.github/workflows/spec-pull-request.yml`](../../../.github/workflows/spec-pull-request.yml), [`tests/ci/workflows/specs/test_spec_pull_request_workflow.py`](../../../tests/ci/workflows/specs/test_spec_pull_request_workflow.py) | The push step has two gaps. (1) On a re-run, `git checkout -B "$BRANCH" origin/develop` followed by a plain push is rejected as non-fast-forward when `feature/specs-<issue>` already exists, so it needs `--force-with-lease`, or should continue from the remote branch. (2) When the agent changed nothing, `git commit` fails with no clear message, so it should stop with one. Also, the artifact carries the whole `docs/specs/` folder of the dispatched ref, not a patch. A dispatch from a ref other than `develop` would commit that ref's specs on top of `origin/develop`, and files the agent deleted are not carried over. Restrict the dispatch to `develop`, or hand over a `git diff` patch instead |
| [`reused-verdict.txt`](tests-evidences/reused-verdict.txt), [`pytest.txt`](tests-evidences/pytest.txt) | `reused-verdict.txt` says the code checks were not run again and that the verdict of tree 4c21d93 was reused. `pytest.txt`, however, shows a fresh run of 4145 passed. Make sure the final `checks.py` run is on the tree that holds these fixes (after f180a44), so that the evidence matches the code that is committed |
