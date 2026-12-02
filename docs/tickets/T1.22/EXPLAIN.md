# T1.22: Fix pull request, tests first

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A reusable workflow, `agent-fix.yml`, turns a bug cause into a fix pull request: an agent commits a test, the test is seen failing, an agent commits the fix, the same test is seen passing, and a step opens a draft pull request.
- A bug whose test passes (or whose test commit is refused) stops the job: no fix is proposed and the USER ticket is told.
- The pull request is a draft without the `automerge` label, so no agent merges it.
- A PRODUCT ticket is created with `needs-maintainer-approval`, linked to the USER feature, so it stays in Backlog.

## ⚙️ How it works

1. **Branch:** job `branch` mints an App token and runs `fix_pull_request.py branch`, which creates `bugfix/GH-<n>-<slug>` from `develop` through the git refs API, or reuses it, in [`.github/workflows/agent-fix.yml:36-63`](../../../.github/workflows/agent-fix.yml#L36-L63) and [`FixPullRequest.branch`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L194).
2. **Test agent:** job `test` calls the reusable `agent.yml` on that branch. The prompt allows only test files under a `tests/` folder, and the agent may use git status, diff, add, commit and push, in [`.github/workflows/agent-fix.yml:65-93`](../../../.github/workflows/agent-fix.yml#L65-L93).
3. **Red run:** job `red` checks out the branch without credentials and runs `fix_test_first.py red`, in [`.github/workflows/agent-fix.yml:94-118`](../../../.github/workflows/agent-fix.yml#L94-L118). [`FixTestFirst.red`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L175) refuses a head that is not the checkout, an empty change, any file that is not a Python file of a tests folder ([line 201](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L201)) and a commit with no test file. It then runs the runner on the test files only ([`_run`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L102)): exit 1 is `red`, exit 0 is `not-reproduced`, anything else is `refused` ([lines 208-217](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L208-L217)).
4. **Record:** [`FixReporter.write`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py#L61) writes the JSON record and [`FixReporter.append`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py#L74) the `GITHUB_OUTPUT` verdict. The command prints the verdict and returns 2 on a usage or git error, in [`fix_test_first_command.py:97-115`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py#L97-L115). Git reads are in [`FixGit`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_git.py#L13).
5. **No fix proposed:** only after the tests ran, `red` mints the App token and comments on the issue when the verdict is not `red`, then the record is uploaded as `red-run`, in [`.github/workflows/agent-fix.yml:117-140`](../../../.github/workflows/agent-fix.yml#L117-L140).
6. **Fix agent:** job `fix` runs only when `needs.red.outputs.verdict == 'red'`, with the same git rights, and may not change the red files, in [`.github/workflows/agent-fix.yml:142-170`](../../../.github/workflows/agent-fix.yml#L142-L170).
7. **Green run:** job `green` downloads `red-run` and runs `fix_test_first.py green`, in [`.github/workflows/agent-fix.yml:172-203`](../../../.github/workflows/agent-fix.yml#L172-L203). [`FixTestFirst.green`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L219) refuses a red record that is not red, a head that does not descend from the red commit, and a fix that touches a file of the red commit ([lines 253-257](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L253-L257)). It reruns the same tests: exit 0 is `green`, otherwise `still-red`.
8. **Pull request:** job `pull-request`, on a `green` verdict only, runs `fix_pull_request.py open`, in [`.github/workflows/agent-fix.yml:204-243`](../../../.github/workflows/agent-fix.yml#L204-L243). [`FixPullRequest.open`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L221) first checks both records ([`_check`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L123)), then updates the open pull request of the branch or creates a draft one with `--body-file`.
9. **PRODUCT ticket:** job `product-ticket` runs `product_ticket.py`, in [`.github/workflows/agent-fix.yml:245-273`](../../../.github/workflows/agent-fix.yml#L245-L273). [`ProductTicket.create`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L208) reads the USER ticket's parent feature, returns `None` when there is none (the command then exits 2), reuses a ticket found by its branch marker, creates it with the `PRODUCT` and approval labels ([`_create`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L166)), and comments once on the feature.
10. **Entry points:** three thin files call the command classes, for example [`.github/scripts/agent_fix/fix_test_first.py`](../../../.github/scripts/agent_fix/fix_test_first.py).

```mermaid
flowchart LR
  B[branch] --> T[test agent] --> R[red run]
  R -- red --> F[fix agent] --> G[green run]
  R -- other verdict --> C[comment, stop]
  G -- green --> P[draft pull request] --> K[PRODUCT ticket]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/scripts/agent_fix/fix_pull_request.py`](../../../.github/scripts/agent_fix/fix_pull_request.py) | Added | [1-11](../../../.github/scripts/agent_fix/fix_pull_request.py#L1) | +11 | −0 |
| [`.github/scripts/agent_fix/fix_test_first.py`](../../../.github/scripts/agent_fix/fix_test_first.py) | Added | [1-11](../../../.github/scripts/agent_fix/fix_test_first.py#L1) | +11 | −0 |
| [`.github/scripts/agent_fix/product_ticket.py`](../../../.github/scripts/agent_fix/product_ticket.py) | Added | [1-11](../../../.github/scripts/agent_fix/product_ticket.py#L1) | +11 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py) | Added | [1-101](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/commands/fix_pull_request_command.py#L1) | +101 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py) | Added | [1-253](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py#L1) | +253 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/models/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/__init__.py) | Added | [1-5](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/__init__.py#L1) | +5 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/se_fix_records_refused.py`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/se_fix_records_refused.py) | Added | [1-5](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/models/exceptions/se_fix_records_refused.py#L1) | +5 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/commands/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py) | Added | [1-116](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/commands/fix_test_first_command.py#L1) | +116 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/fix_git.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_git.py) | Added | [1-112](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_git.py#L1) | +112 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py) | Added | [1-105](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_reporter.py#L1) | +105 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py) | Added | [1-264](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py#L1) | +264 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/__init__.py) | Added | [1-9](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/__init__.py#L1) | +9 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_error.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_error.py) | Added | [1-8](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_error.py#L1) | +8 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_git_failed.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_git_failed.py) | Added | [1-8](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_git_failed.py#L1) | +8 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_record_unreadable.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_record_unreadable.py) | Added | [1-8](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/exceptions/se_fix_test_first_record_unreadable.py#L1) | +8 | −0 |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/models/fix_record.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/fix_record.py) | Added | [1-114](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/models/fix_record.py#L1) | +114 | −0 |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/commands/__init__.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/commands/__init__.py) | Added | ➖ | +0 | −0 |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/commands/product_ticket_command.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/commands/product_ticket_command.py) | Added | [1-76](../../../.github/scripts/erp_ci/agent_fix/product_ticket/commands/product_ticket_command.py#L1) | +76 | −0 |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py) | Added | [1-234](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L1) | +234 | −0 |
| [`.github/workflows/agent-fix.yml`](../../../.github/workflows/agent-fix.yml) | Added | [1-273](../../../.github/workflows/agent-fix.yml#L1) | +273 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [132](../../../docs/technical/delivery/ci-cd-and-stages.md#L132) | +1 | −0 |
| [`tests/ci/fix_pull_request/helpers.py`](../../../tests/ci/fix_pull_request/helpers.py) | Added | [1-187](../../../tests/ci/fix_pull_request/helpers.py#L1) | +187 | −0 |
| [`tests/ci/fix_pull_request/test_fix_branch.py`](../../../tests/ci/fix_pull_request/test_fix_branch.py) | Added | [1-57](../../../tests/ci/fix_pull_request/test_fix_branch.py#L1) | +57 | −0 |
| [`tests/ci/fix_pull_request/test_fix_pull_request.py`](../../../tests/ci/fix_pull_request/test_fix_pull_request.py) | Added | [1-108](../../../tests/ci/fix_pull_request/test_fix_pull_request.py#L1) | +108 | −0 |
| [`tests/ci/fix_test_first/helpers.py`](../../../tests/ci/fix_test_first/helpers.py) | Added | [1-113](../../../tests/ci/fix_test_first/helpers.py#L1) | +113 | −0 |
| [`tests/ci/fix_test_first/test_green_run.py`](../../../tests/ci/fix_test_first/test_green_run.py) | Added | [1-125](../../../tests/ci/fix_test_first/test_green_run.py#L1) | +125 | −0 |
| [`tests/ci/fix_test_first/test_red_run.py`](../../../tests/ci/fix_test_first/test_red_run.py) | Added | [1-122](../../../tests/ci/fix_test_first/test_red_run.py#L1) | +122 | −0 |
| [`tests/ci/product_ticket/helpers.py`](../../../tests/ci/product_ticket/helpers.py) | Added | [1-104](../../../tests/ci/product_ticket/helpers.py#L1) | +104 | −0 |
| [`tests/ci/product_ticket/test_product_ticket.py`](../../../tests/ci/product_ticket/test_product_ticket.py) | Added | [1-109](../../../tests/ci/product_ticket/test_product_ticket.py#L1) | +109 | −0 |
| [`tests/ci/workflows/agent_fix/test_agent_fix_workflow.py`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py) | Added | [1-195](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py#L1) | +195 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [25](../../../tests/ci/workflows/test_workflow_security.py#L25) | +1 | −0 |
| **38 files** | | | **+2846** | **−0** |
<!-- /changes -->

- [`.github/workflows/agent-fix.yml`](../../../.github/workflows/agent-fix.yml), lines [`1-273`](../../../.github/workflows/agent-fix.yml#L1-L273): the whole workflow, one job per step so each write scope has one holder. After the review, `red` creates its token after the test run ([`117-125`](../../../.github/workflows/agent-fix.yml#L117-L125)) and both agent jobs pass `extra_allowed_tools` ([`75`](../../../.github/workflows/agent-fix.yml#L75), [`153`](../../../.github/workflows/agent-fix.yml#L153)).
- [`.github/scripts/agent_fix/`](../../../.github/scripts/agent_fix/fix_test_first.py): three command files, each only the `__main__` block of a command class.
- [`.github/scripts/erp_ci/agent_fix/fix_test_first/`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py): the red and green verdicts, git reads, the record and its exceptions.
- [`.github/scripts/erp_ci/agent_fix/fix_pull_request/`](../../../.github/scripts/erp_ci/agent_fix/fix_pull_request/fix_pull_request.py): branch creation, the record check and the draft pull request.
- [`.github/scripts/erp_ci/agent_fix/product_ticket/`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py): the PRODUCT ticket and its single comment.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), line [`132`](../../../docs/technical/delivery/ci-cd-and-stages.md#L132): the `agent-fix.yml` row of the Workflows table.
- [`tests/ci/fix_test_first/`](../../../tests/ci/fix_test_first/helpers.py), [`tests/ci/fix_pull_request/`](../../../tests/ci/fix_pull_request/helpers.py), [`tests/ci/product_ticket/`](../../../tests/ci/product_ticket/helpers.py): tests that run each script as a child process against a stand-in `gh` or real temporary git repositories.
- [`tests/ci/workflows/agent_fix/test_agent_fix_workflow.py`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py) and [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py): the workflow's order, scopes, credentials and forbidden commands.

## 🧪 How to test it

```bash
uv run pytest tests/ci/fix_test_first -n 2
uv run pytest tests/ci/fix_pull_request -n 2
uv run pytest tests/ci/product_ticket -n 2
uv run pytest tests/ci/workflows -n 2
uv run ruff check .github tests/ci
uv run mypy .github/scripts
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 5654 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt): clean.
- [Ticket references](tests-evidences/ticket-refs.txt), [plan view](tests-evidences/plan-view.txt), [onto develop](tests-evidences/onto-develop.txt), [structure with open tickets](tests-evidences/structure-with-open-tickets.txt): the ticket's structure checks.
- [pnpm install](tests-evidences/pnpm-install.txt) and the front-end lint, type check and test files of [backoffice](tests-evidences/test-frontend-backoffice.txt), [devops](tests-evidences/test-frontend-devops.txt) and [mobile](tests-evidences/test-frontend-mobile.txt), the packages [api-client](tests-evidences/test-frontend-packages-api-client.txt), [config](tests-evidences/test-frontend-packages-config.txt), [i18n](tests-evidences/test-frontend-packages-i18n.txt), [tokens](tests-evidences/test-frontend-packages-tokens.txt) and [ui](tests-evidences/test-frontend-packages-ui.txt): run unchanged, as no front end changed.

## 📝 Assumptions accepted

None.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), [`.github/workflows/bug.yml`](../../../.github/workflows/bug.yml) | The new row says the workflow is called by the bug job, but `bug.yml` has no call to `agent-fix.yml`. Add the call in a ticket that owns `bug.yml`, or say the workflow is started by hand or called by a workflow. |
| [`.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py`](../../../.github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py), [`tests/ci/fix_test_first/test_green_run.py`](../../../tests/ci/fix_test_first/test_green_run.py) | The green check refuses only changes to files of the red commit. A fix that adds a `conftest.py` or plugin in a tests folder can skip or xfail the red tests and still record `green`. Refuse any fix change to a Python file of a tests folder, or check from a junit report that the tests passed and were not skipped. |
| [`.github/workflows/agent-fix.yml`](../../../.github/workflows/agent-fix.yml) | A `still-red` or `refused` green verdict, or a failed fix agent, ends the run silently. Comment on the USER ticket, as `red` does. |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py), [`tests/ci/product_ticket/test_product_ticket.py`](../../../tests/ci/product_ticket/test_product_ticket.py) | `gh issue create --label PRODUCT` fails if the label does not exist, and nothing creates it. Ensure both labels exist first, as `feature_issue_writer.ensure_labels` does for SPECS. |
| [`.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py`](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py) | `assert isinstance(...)` ([line 223](../../../.github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py#L223)) disappears under `python -O`. Raise an SE exception with a message. |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | List the settings the row needs: `FIX_MAX_TURNS`, `FIX_MAX_BUDGET_USD`, `AGENTS_APP_ID` and `AGENTS_RUNNER_SET`, as the triage row does. |
| `.github/scripts/erp_ci/agent_fix/__init__.py` (not created) | `erp_ci/agent_fix/` has no `__init__.py`, unlike the other `erp_ci` sub-packages. Add an empty one so it is not a namespace package. |
| [`.github/workflows/agent-fix.yml`](../../../.github/workflows/agent-fix.yml), [`tests/ci/workflows/agent_fix/test_agent_fix_workflow.py`](../../../tests/ci/workflows/agent_fix/test_agent_fix_workflow.py) | Job `red` ([lines 97-99](../../../.github/workflows/agent-fix.yml#L97-L99)) still asks for `issues: write` on the job token, which nothing uses now. Lower it to `contents: read` and test that `red` asks for no write permission. |
| [`.github/workflows/agent-fix.yml`](../../../.github/workflows/agent-fix.yml) | The App token is minted after the red run but on the same runner. If the runner set is not ephemeral, a background process of the agent's tests could outlive the run. Move the comment into its own small job after `red`. |
