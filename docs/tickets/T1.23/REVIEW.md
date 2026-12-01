## Review: T1.23, round 2 (confirm fixes)

**Verdict:** approve. Both blocking findings from round 1 are fixed, and the fixes add no new blocking defect.

### What changed since round 1
- The `revise` job in `/home/guillaume/Documents/Projects/Others/simple-erp/.github/workflows/revisions.yml` now asks for `contents: read` and `id-token: write`. agent.yml's `run` job needs exactly these, so GitHub no longer refuses the run at startup, and approvals and refusals work again.
- The job no longer passes every repository secret (`secrets: inherit`). It passes only `AGENTS_APP_PRIVATE_KEY`, as the other callers of agent.yml do.
- The revising agent may now run git status, diff, add, commit and push. It may not run merge or any `gh` command. The prompt names the pull request's branch and says to push to that branch only, so a revision can move the head and `report_revision.py` can report it done.

### Acceptance criteria touched by the fixes
- **AC1** (a maintainer's comment starts a revision of the agent's pull request): met. Evidence: `docs/tickets/T1.23/tests-evidences/pytest.txt` (5329 passed, 4 skipped) and the new tests in `/home/guillaume/Documents/Projects/Others/simple-erp/tests/ci/workflows/revisions/test_revisions_workflow.py`, which check permissions, secrets and allowed tools.
- **AC5** (the revision lands on the pull request's own branch): met. Evidence: test_the_revise_job_allows_git_commit_and_push and test_the_revise_prompt_names_the_branch_and_forbids_other_pushes.
- Round 1 assessed the other criteria. This round did not re-check them.

### What to look at first
- `/home/guillaume/Documents/Projects/Others/simple-erp/.github/workflows/revisions.yml`, the `revise` job: the `permissions` block, the `secrets` map and `extra_allowed_tools`. Together they decide what the agent's token can do. agent.yml mints a GitHub App token with `contents: write`, so a push to another branch is stopped only by the prompt and by branch protection. See the second follow-up.

### Assumptions accepted
- None this round.

### Follow-ups
- The branch name is now inside `stable_prompt`, which agent.yml caches as the part that never changes between runs. Move the branch name into `prompt`.
- Narrow `Bash(git push:*)` to a push of HEAD to the pull request's branch, or add a check after the run that only that branch moved. spec-checks.yml has the same gap, so this ticket did not introduce it.
