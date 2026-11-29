# T1.18: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.18`

Round 2, confirm fixes: all three blocking findings from round 1 are fixed, and the fix diff adds no new blocking defect.

## What changed

- The SPECS feature script holds two tokens. `GH_TOKEN` is used for the repository calls (issues, sub-issues, comments). `PROJECT_TOKEN` is used only for the two Projects v2 mutations that put cards in Backlog. An empty `PROJECT_TOKEN` is refused before anything is read or created.
- The specification agent no longer commits. It hands `docs/specs/` to the next job as an artifact. The open job then creates `feature/specs-<issue>` from `origin/develop`, commits only `docs/specs/` with an App token that has `contents: write`, pushes, and lets `spec_pull_request.py` open the pull request.
- The paid planning agent starts only for an approving review from an OWNER, MEMBER or COLLABORATOR. Before, an outsider's Approve review on a public repository was enough.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Spec branch pushed, the workflow opens the PR on `docs/specs`, no agent merges | `tests/ci/workflows/specs/test_spec_pull_request_workflow.py` (`test_the_draft_job_hands_off_docs_specs_as_an_artifact`, `test_the_push_step_commits_only_docs_specs_to_the_branch`, `test_only_the_open_job_token_may_write_contents`), `tests/ci/spec_pull_request/`, `tests-evidences/pytest.txt` | ✅ Pass |
| 2. The SPECS feature and its tickets are created as sub-issues, labelled `needs-maintainer-approval` | `tests/ci/specs_feature/test_specs_feature.py`, `tests-evidences/pytest.txt` | ✅ Pass |
| 3. Every created issue stays in Backlog, not Ready | `test_specs_feature.py` (Backlog updates, no `OPT_ready`), `test_graphql_calls_carry_the_project_token_and_repository_calls_the_repository_token`, `test_specs_feature_draft.py::test_an_empty_project_token_is_refused_before_anything_is_created` | ✅ Pass |
| 4. The USER feature links the SPECS feature | `test_specs_feature.py::test_the_user_feature_gets_one_comment_that_names_the_specs_feature` | ✅ Pass |
| 5. Once a maintainer removes the label, the ticket may go to Ready | `tests/ci/specs_feature/test_specs_feature_rerun.py` | ✅ Pass |

## Look at first

- **Token split:** the project token goes only to `graphql`, and the refusal comes first. Files: `/home/guillaume/Documents/Projects/Others/simple-erp/.github/scripts/erp_ci/specs/feature/feature_draft_reader.py` (`graphql`), `/home/guillaume/Documents/Projects/Others/simple-erp/.github/scripts/erp_ci/specs/feature/feature_board.py`, `/home/guillaume/Documents/Projects/Others/simple-erp/.github/scripts/erp_ci/specs/feature/specs_feature_creator.py` (`create`).
- **Write permission:** only the open job's App token can write contents, and the push step reads its values from env and commits only `docs/specs/`. File: `/home/guillaume/Documents/Projects/Others/simple-erp/.github/workflows/spec-pull-request.yml`.
- **Who starts the paid agent:** the `author_association` guard on the draft job. File: `/home/guillaume/Documents/Projects/Others/simple-erp/.github/workflows/specs-feature.yml`.

## Assumptions accepted

- devops.md is linked as the design page and marked Proposed. Accepted: it is the page that covers the agents' workflows.
- Criterion 4 is read as "the USER feature links the SPECS feature". Accepted: this is the roadmap's "Done when" wording.
- Criteria 1 to 5 expand the use cases with the roadmap's wording. Accepted: nothing is invented.
- The workflow names and the issue format are settled from the T1.04 workflows. Accepted: the most conservative choice.

## Follow-ups

- **Push step on a re-run or with no edits:** a re-run is rejected as non-fast-forward when `feature/specs-<issue>` already exists, and a run where the agent changed nothing fails at `git commit` with no clear message.
- **What the artifact carries:** the artifact is the whole `docs/specs/` folder of the dispatched ref, not a patch. A dispatch from a ref other than `develop` would carry that ref's specs, and files the agent deleted are not carried over. Restrict the dispatch to `develop` or hand over a patch.
- **Evidence:** `reused-verdict.txt` says the code checks were reused from tree 4c21d93, but `pytest.txt` shows a fresh run. Make sure the final `checks.py` run is on the tree that holds these fixes.
