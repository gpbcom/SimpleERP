# T1.22: Review note (round 2, confirm fixes)

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.22`

## What changed

- The two fix-agent jobs (`test` and `fix`) can now run git status, diff, add, commit and push on the fix branch. Before, the agent could not commit, so the red run always recorded `refused`.
- Job `red` checks out without keeping credentials. It mints the App token only after it runs the agent-written tests, and only when it needs to comment that no fix is proposed.
- Three new workflow tests guard both fixes.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Bug found: a reproducing test is committed and seen failing before the fix commit | tests/ci/fix_test_first/test_red_run.py, test_the_agent_jobs_may_commit_and_push_on_the_fix_branch, tests-evidences/pytest.txt | ✅ Pass |
| 2. Red test, fix applied: the test is green and a workflow step opens the pull request | tests/ci/fix_test_first/test_green_run.py, tests/ci/fix_pull_request/test_fix_pull_request.py, tests-evidences/pytest.txt | ✅ Pass |
| 3. Test passes before the fix: the job stops and no fix is proposed | tests/ci/fix_test_first/test_red_run.py, agent-fix.yml `fix` gated on verdict == red | ✅ Pass |
| 4. Fix pull request waits for review and no agent merges it | tests/ci/fix_pull_request/test_fix_pull_request.py, tests/ci/workflows/agent_fix/test_agent_fix_workflow.py | ✅ Pass |
| 5. The PRODUCT ticket is linked to the USER feature | tests/ci/product_ticket/test_product_ticket.py | ✅ Pass |
| 6. The PRODUCT ticket with `needs-maintainer-approval` stays in Backlog | tests/ci/product_ticket/test_product_ticket.py | ✅ Pass |

pytest: 5654 passed, 4 skipped. ruff, ruff format and mypy are clean (tests-evidences/).

## Look at first

- **Token handling in job `red`**: `.github/workflows/agent-fix.yml` lines 94-140. The checkout keeps no credentials, the tests run, and only then is the App token minted for the comment.
- **The agents' git rights**: `.github/workflows/agent-fix.yml` lines 75 and 153, with `.github/workflows/agent.yml` line 197. Push uses the App token that agent.yml's checkout keeps, the same pattern as revisions.yml.

## Assumptions accepted

- None reported in this round.

## Follow-ups

- Lower job `red`'s GITHUB_TOKEN to `contents: read`, since nothing in the job now uses `issues: write`.
- If the agents' runner set is not ephemeral, move the 'no fix proposed' comment into its own job, so the App token never shares a runner with code the agent wrote.
