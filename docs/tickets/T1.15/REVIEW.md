## Review T1.15, round 3 (confirm fixes)

**Verdict:** approve. No blocking finding is left.

### What changed in this round
- The checkpoint script no longer guesses the author of checkpoint comments. It reads it from `AGENT_APP_LOGIN` and refuses (exit 1, nothing written) when that is not set.
- Both composite actions (`run-checkpoint`, `run-resume`) and the reusable `agent-draft-pull-request` workflow take a required `app-login` input and pass it through env.
- The test stand-in for `gh` now writes comments as `simple-erp-agents[bot]`, so the load, save and mark tests prove that real App comments are found and updated in place (one checkpoint per run, BR-F25-30).

### Previous blocking finding
- Login filter ignored real App comments: **resolved**. See `/home/guillaume/Documents/Projects/Others/simple-erp/.github/scripts/run_checkpoint.py` (`_find`, lines 379-410, and the refusal in `main`). Tests:
  - `test_a_checkpoint_written_by_the_app_is_found_whatever_its_login`
  - `test_a_checkpoint_of_the_default_actions_bot_is_ignored_for_another_app_login`
  - `test_a_missing_app_login_is_refused_not_guessed`
  - `test_a_save_without_the_app_login_is_refused_before_any_write`
  - `test_every_checkpoint_step_passes_the_app_login`
  - `test_each_action_takes_the_app_login_and_passes_it_through_env`
- Evidence: `docs/tickets/T1.15/tests-evidences/pytest.txt` shows 3740 passed, 4 skipped.

### What to look at first
- The author check in `_find`. Only comments by the App login with the run's marker on their first line count. Comments planted by anyone else are ignored, and a missing login stops the run instead of starting a new checkpoint.
- No workflow calls these actions yet. Whoever wires agent.yml must pass `<app-slug>[bot]` from `create-github-app-token`.

### Assumptions accepted
- The App login is an explicit input rather than worked out inside the script, so the script never guesses who may write checkpoints (UC-F25-37, TKT-8).

### Follow-ups
- When the caller is wired, pass `app-login` from the `app-slug` output and test it.
- Remove the unused `AGENT_APP_LOGIN` from the `draft` step's env.
- Split the two-sentence refusal message one sentence per line.
