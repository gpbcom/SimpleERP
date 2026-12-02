# T1.21: Review note

**Verdict:** ✅ Approved (round 2, confirm fixes) · **Branch:** `feature/tickets`

## What changed

- A cause the root-cause agent reports as `found` is now posted on the issue, with each `path:line` linked at the commit. Before this fix, every found cause was posted as unknown, because the record script and the comment script used different status values.
- A new full-flow test runs `reproduction_record.py` and then `bug_comment.py`, so the two scripts can no longer drift apart unnoticed.
- The reproduce agent is now told which company its masked copy belongs to. `prepare` fills it from the repository variable `MASKED_COPY_COMPANY`, outside the untrusted request fence, and the prompt says every masked-copy tool takes that `company_id` and no other.
- The interim assumption is recorded in ci-cd-and-stages.md and PROGRESS.md: the run and the company are fixed settings bound to the seeded laptop company, not resolved per issue.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A reported bug is reproduced on the masked copy, with steps and evidence | tests/ci/workflows/bugs/test_bug_agents.py `test_the_reproduce_prompt_names_the_company_of_the_run_outside_the_request`, test_bug_workflow.py `test_prepare_fills_the_company_of_the_run_from_a_variable_through_env`, tests-evidences/pytest.txt | ✅ Pass |
| 2. The logs read for the reproduction are masked | T1.20 masked-copy server, test_bug_agents.py, tests-evidences/pytest.txt (unchanged since round 1) | ✅ Pass |
| 3. The job reads only the copy and writes nothing to it | test_bug_workflow.py, test_workflow_security.py, tests-evidences/pytest.txt | ✅ Pass |
| 4. A company holding health data is excluded and handed to a person | test_bug_comment.py, test_reproduction_record.py (unchanged since round 1) | ✅ Pass |
| 5. A bug that does not reproduce is told to the maintainer and the hosting engineer | test_bug_comment.py (unchanged since round 1) | ✅ Pass |
| 6. The cause is found, located in the code and linked to the reproduction | test_bug_comment.py `test_a_cause_found_by_the_record_script_is_linked_at_the_commit` | ✅ Pass |
| 7. The maintainer is told when the cause is unknown | test_bug_comment.py `test_an_unknown_cause_tells_the_maintainer_with_steps_and_evidence` | ✅ Pass |
| 8. Personal data read while reproducing follow the country pack | reproduce.md rules, test_bug_agents.py (unchanged since round 1) | ✅ Pass |

tests-evidences/pytest.txt: 5507 passed, 4 skipped.

## Look at first

- **Company isolation:** the company comes from a repository variable and is filled before the request, so a request containing `{{COMPANY}}` cannot change it. The server (T1.20 `CopyReadService.read`) still refuses any other company. Files: .github/workflows/bug.yml (the `prompts` step), .github/prompts/bugs/reproduce.md lines 12 to 13.
- **Cause status:** the comment script now uses the status value of the schema and of the record script. Files: .github/scripts/erp_ci/bugs/bug_comment/bug_comment.py line 139, .github/prompts/bugs/cause.schema.json.

## Assumptions accepted

- **Fixed run and company bound to the seeded laptop company until hosted companies exist:** accepted. It matches TICKET.md and T1.20, and isolation is enforced by the server, not by the prompt.

## Follow-ups

- PLAN.md line 42 still says T1.20's server resolves the company, while PROGRESS.md says that assumption was corrected. Either the person approves the plan edit, or the PROGRESS row is reworded.
- `prepare` should fail when `MASKED_COPY_COMPANY` or `MASKED_COPY_RUN` is empty. Today an empty value leads to a misleading "did not reproduce" comment.
- The full-flow test imports another test folder's helpers and relies on two `COMMIT` constants having the same value. Consider moving the test to a shared folder.
