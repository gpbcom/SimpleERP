# T1.15: Draft pull request and run checkpoints

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Opens, or updates, the one draft pull request of a verified agent branch. Its body carries the verification evidence and, for a front-end ticket, the screenshots.
- Never merges, never marks ready, and removes the `automerge` label if it finds it. `automerge.yml` now skips drafts.
- Keeps one checkpoint per run, as one comment of the ticket's issue written by the agents' GitHub App, saved or marked stage by stage.
- Decides where an interrupted run resumes, and refuses, naming each missing commit, when a recorded commit is no longer on its remote branch.

## ⚙️ How it works

1. **Load the checkpoint:** the reusable workflow checks out the caller's ref, downloads the verification and summary artifact, then loads the run checkpoint, in [`.github/workflows/agent-draft-pull-request.yml:79-87`](../../../.github/workflows/agent-draft-pull-request.yml#L79-L87).
2. **Find the stored comment:** `RunCheckpoint._find` reads `AGENT_APP_LOGIN`, refuses without it, and keeps only the comment of that login whose first line is the run's marker, in [`.github/scripts/run_checkpoint.py:379-410`](../../../.github/scripts/run_checkpoint.py#L379-L410). A comment planted by anyone else is ignored, and two comments for one run are refused.
3. **Validate and render:** `DraftPullRequest.run` reads the verification and summary JSON, checks them against the template, checks the screenshots exist at the verified commit and that the head is the candidate commit, in [`.github/scripts/draft_pull_request.py:513-530`](../../../.github/scripts/draft_pull_request.py#L513-L530). It collects every reason, then prints them all and exits 1, before any GitHub call when a local check failed.
4. **Fill the body:** `_values` builds the placeholders (checks in a fenced block), and `_fill` substitutes them in one pass in the body template [`.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md), in [`.github/scripts/draft_pull_request.py:287-336`](../../../.github/scripts/draft_pull_request.py#L287-L336).
5. **Create or update the draft:** `_find_target` lists the open pull requests of the branch ([`draft_pull_request.py:351`](../../../.github/scripts/draft_pull_request.py#L351)). Without one, `_create` opens a draft ([`draft_pull_request.py:393`](../../../.github/scripts/draft_pull_request.py#L393)). With one, `_update` edits title and body and removes `automerge` ([`draft_pull_request.py:414-438`](../../../.github/scripts/draft_pull_request.py#L414-L438)). It prints only `pull_request=<n>`.
6. **Record the pull request:** the workflow appends that line to `$GITHUB_OUTPUT` ([`agent-draft-pull-request.yml:99-112`](../../../.github/workflows/agent-draft-pull-request.yml#L99-L112)), then marks the checkpoint `pull_request_open` ([`agent-draft-pull-request.yml:114-123`](../../../.github/workflows/agent-draft-pull-request.yml#L114-L123)). `RunCheckpoint.mark` rebuilds the checkpoint from the stored one and runs the same validation and invariants as `save` ([`run_checkpoint.py:485`](../../../.github/scripts/run_checkpoint.py#L485)).
7. **Save after each stage:** the `run-checkpoint` action passes every input through env and runs `mark` ([`.github/actions/run-checkpoint/action.yml:54-72`](../../../.github/actions/run-checkpoint/action.yml#L54-L72)).
8. **Resume a rerun:** the `run-resume` action fetches the remote branches, loads the checkpoint, runs `resume_run.py`, and copies its `key=value` lines to the step outputs, turning `_` into `-` ([`.github/actions/run-resume/action.yml:52-58`](../../../.github/actions/run-resume/action.yml#L52-L58)). `ResumeRun.run` refuses a state that is not `active` or `interrupted`, checks each worker branch and the candidate commit are ancestors of their remote branch, and prints `resume_at`, `pull_request` and `candidate_commit`, in [`.github/scripts/resume_run.py:182-213`](../../../.github/scripts/resume_run.py#L182-L213). Exit codes: 0 resumes, 1 refuses, 3 broken checkpoint.
9. **Never merge a draft:** `automerge.yml` selects only pull requests with `(.isDraft | not)`, in [`.github/workflows/automerge.yml:52-53`](../../../.github/workflows/automerge.yml#L52-L53).

```mermaid
sequenceDiagram
    participant W as agent-draft-pull-request.yml
    participant C as run_checkpoint.py
    participant D as draft_pull_request.py
    participant G as GitHub
    W->>C: load (AGENT_APP_LOGIN)
    C->>G: list issue comments
    W->>D: verification, summary, checkpoint
    D->>G: list, create or edit a draft
    W->>C: mark pull_request_open
    C->>G: edit the checkpoint comment
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md) | Added | [1-41](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md#L1) | +41 | −0 |
| [`.github/actions/run-checkpoint/action.yml`](../../../.github/actions/run-checkpoint/action.yml) | Added | [1-72](../../../.github/actions/run-checkpoint/action.yml#L1) | +72 | −0 |
| [`.github/actions/run-resume/action.yml`](../../../.github/actions/run-resume/action.yml) | Added | [1-58](../../../.github/actions/run-resume/action.yml#L1) | +58 | −0 |
| [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py) | Added | [1-569](../../../.github/scripts/draft_pull_request.py#L1) | +569 | −0 |
| [`.github/scripts/resume_run.py`](../../../.github/scripts/resume_run.py) | Added | [1-232](../../../.github/scripts/resume_run.py#L1) | +232 | −0 |
| [`.github/scripts/run_checkpoint.py`](../../../.github/scripts/run_checkpoint.py) | Added | [1-602](../../../.github/scripts/run_checkpoint.py#L1) | +602 | −0 |
| [`.github/workflows/agent-draft-pull-request.yml`](../../../.github/workflows/agent-draft-pull-request.yml) | Added | [1-123](../../../.github/workflows/agent-draft-pull-request.yml#L1) | +123 | −0 |
| [`.github/workflows/automerge.yml`](../../../.github/workflows/automerge.yml) | Modified | [13](../../../.github/workflows/automerge.yml#L13), [52-53](../../../.github/workflows/automerge.yml#L52), [55](../../../.github/workflows/automerge.yml#L55) | +4 | −3 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [122](../../../docs/technical/delivery/ci-cd-and-stages.md#L122), [127-136](../../../docs/technical/delivery/ci-cd-and-stages.md#L127) | +11 | −1 |
| [`pyproject.toml`](../../../pyproject.toml) | Modified | [75-77](../../../pyproject.toml#L75) | +3 | −0 |
| [`tests/ci/draft_pull_request/drafting.py`](../../../tests/ci/draft_pull_request/drafting.py) | Added | [1-55](../../../tests/ci/draft_pull_request/drafting.py#L1) | +55 | −0 |
| [`tests/ci/draft_pull_request/helpers.py`](../../../tests/ci/draft_pull_request/helpers.py) | Added | [1-242](../../../tests/ci/draft_pull_request/helpers.py#L1) | +242 | −0 |
| [`tests/ci/draft_pull_request/test_draft_pull_request_body.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_body.py) | Added | [1-136](../../../tests/ci/draft_pull_request/test_draft_pull_request_body.py#L1) | +136 | −0 |
| [`tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py) | Added | [1-37](../../../tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py#L1) | +37 | −0 |
| [`tests/ci/draft_pull_request/test_draft_pull_request_open.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_open.py) | Added | [1-79](../../../tests/ci/draft_pull_request/test_draft_pull_request_open.py#L1) | +79 | −0 |
| [`tests/ci/release/helpers.py`](../../../tests/ci/release/helpers.py) | Modified | [84](../../../tests/ci/release/helpers.py#L84), [92-93](../../../tests/ci/release/helpers.py#L92) | +3 | −0 |
| [`tests/ci/release/test_automerge.py`](../../../tests/ci/release/test_automerge.py) | Modified | [125-137](../../../tests/ci/release/test_automerge.py#L125) | +13 | −0 |
| [`tests/ci/resume_run/helpers.py`](../../../tests/ci/resume_run/helpers.py) | Added | [1-128](../../../tests/ci/resume_run/helpers.py#L1) | +128 | −0 |
| [`tests/ci/resume_run/test_resume_run.py`](../../../tests/ci/resume_run/test_resume_run.py) | Added | [1-89](../../../tests/ci/resume_run/test_resume_run.py#L1) | +89 | −0 |
| [`tests/ci/resume_run/test_resume_run_refusals.py`](../../../tests/ci/resume_run/test_resume_run_refusals.py) | Added | [1-81](../../../tests/ci/resume_run/test_resume_run_refusals.py#L1) | +81 | −0 |
| [`tests/ci/run_checkpoint/helpers.py`](../../../tests/ci/run_checkpoint/helpers.py) | Added | [1-191](../../../tests/ci/run_checkpoint/helpers.py#L1) | +191 | −0 |
| [`tests/ci/run_checkpoint/stored.py`](../../../tests/ci/run_checkpoint/stored.py) | Added | [1-79](../../../tests/ci/run_checkpoint/stored.py#L1) | +79 | −0 |
| [`tests/ci/run_checkpoint/test_run_checkpoint_load.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_load.py) | Added | [1-168](../../../tests/ci/run_checkpoint/test_run_checkpoint_load.py#L1) | +168 | −0 |
| [`tests/ci/run_checkpoint/test_run_checkpoint_mark.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_mark.py) | Added | [1-142](../../../tests/ci/run_checkpoint/test_run_checkpoint_mark.py#L1) | +142 | −0 |
| [`tests/ci/run_checkpoint/test_run_checkpoint_save.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_save.py) | Added | [1-238](../../../tests/ci/run_checkpoint/test_run_checkpoint_save.py#L1) | +238 | −0 |
| [`tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py`](../../../tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py) | Added | [1-138](../../../tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py#L1) | +138 | −0 |
| [`tests/ci/workflows/agent_team/test_run_checkpoint_actions.py`](../../../tests/ci/workflows/agent_team/test_run_checkpoint_actions.py) | Added | [1-95](../../../tests/ci/workflows/agent_team/test_run_checkpoint_actions.py#L1) | +95 | −0 |
| [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py) | Modified | [24](../../../tests/ci/workflows/test_workflow_security.py#L24) | +1 | −0 |
| **28 files** | | | **+3630** | **−4** |
<!-- /changes -->

- [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py): the draft pull request script, standard library only (new).
- [`.github/scripts/run_checkpoint.py`](../../../.github/scripts/run_checkpoint.py): `save`, `mark` and `load` of the checkpoint comment; author filter at lines [`379-410`](../../../.github/scripts/run_checkpoint.py#L379-L410) (new).
- [`.github/scripts/resume_run.py`](../../../.github/scripts/resume_run.py): the resume decision, read-only git (new).
- [`.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md): the body template, one required placeholder per section (new).
- [`.github/workflows/agent-draft-pull-request.yml`](../../../.github/workflows/agent-draft-pull-request.yml): the reusable workflow, with the required `app-login` input (new).
- [`.github/actions/run-checkpoint/action.yml`](../../../.github/actions/run-checkpoint/action.yml) and [`.github/actions/run-resume/action.yml`](../../../.github/actions/run-resume/action.yml): the two composite actions (new).
- [`.github/workflows/automerge.yml`](../../../.github/workflows/automerge.yml), lines [`52-53`](../../../.github/workflows/automerge.yml#L52-L53): adds `isDraft` to the fields and skips drafts.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`127-131`](../../../docs/technical/delivery/ci-cd-and-stages.md#L127-L131): the new workflow row and the run checkpoint paragraph.
- [`pyproject.toml`](../../../pyproject.toml), lines [`75-77`](../../../pyproject.toml#L75-L77): the three scripts listed in the TKT-33 backlog.
- [`tests/ci/draft_pull_request/`](../../../tests/ci/draft_pull_request/helpers.py) ([`helpers.py`](../../../tests/ci/draft_pull_request/helpers.py), [`drafting.py`](../../../tests/ci/draft_pull_request/drafting.py), [`test_draft_pull_request_body.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_body.py), [`test_draft_pull_request_never_merges.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_never_merges.py), [`test_draft_pull_request_open.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_open.py)): the script run as a subprocess in a real temporary git repository with a stand-in `gh`.
- [`tests/ci/run_checkpoint/`](../../../tests/ci/run_checkpoint/helpers.py) ([`helpers.py`](../../../tests/ci/run_checkpoint/helpers.py), [`stored.py`](../../../tests/ci/run_checkpoint/stored.py), [`test_run_checkpoint_load.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_load.py), [`test_run_checkpoint_mark.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_mark.py), [`test_run_checkpoint_save.py`](../../../tests/ci/run_checkpoint/test_run_checkpoint_save.py)): a stand-in `gh` over a `world.json` that runs the real `jq`, and a proof that no git write happens.
- [`tests/ci/resume_run/`](../../../tests/ci/resume_run/helpers.py) ([`helpers.py`](../../../tests/ci/resume_run/helpers.py), [`test_resume_run.py`](../../../tests/ci/resume_run/test_resume_run.py), [`test_resume_run_refusals.py`](../../../tests/ci/resume_run/test_resume_run_refusals.py)): real bare remote and clone.
- [`tests/ci/workflows/agent_team/`](../../../tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py) ([workflow test](../../../tests/ci/workflows/agent_team/test_agent_draft_pull_request_workflow.py), [actions test](../../../tests/ci/workflows/agent_team/test_run_checkpoint_actions.py)): static YAML tests of step order and of `app-login`.
- [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py), line [`24`](../../../tests/ci/workflows/test_workflow_security.py#L24): the new workflow joins the security list.
- [`tests/ci/release/helpers.py`](../../../tests/ci/release/helpers.py) and [`tests/ci/release/test_automerge.py`](../../../tests/ci/release/test_automerge.py): a draft scenario (`isDraft` set only when asked) and a test that a draft is never merged.

## 🧪 How to test it

```bash
uv run pytest tests/ci/draft_pull_request -n 2
uv run pytest tests/ci/run_checkpoint -n 2
uv run pytest tests/ci/resume_run -n 2
uv run pytest tests/ci/workflows -n 2
uv run pytest tests/ci/release/test_automerge.py -n 2
```

The first three run each script as a subprocess against a stand-in `gh` and real git, and need `jq`. The last two check the workflows and that a draft is skipped.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 3740 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt).
- [Ticket references](tests-evidences/ticket-refs.txt), [plan view](tests-evidences/plan-view.txt) and [structure with open tickets](tests-evidences/structure-with-open-tickets.txt).
- Package suites: [backend models](tests-evidences/pytest-backend-models.txt), [devops](tests-evidences/pytest-backend-services-devops.txt), [platform](tests-evidences/pytest-backend-services-platform.txt), [config](tests-evidences/pytest-backend-shared-config.txt), [context](tests-evidences/pytest-backend-shared-context.txt), [country rules](tests-evidences/pytest-backend-shared-country-rules.txt), [lifecycle](tests-evidences/pytest-backend-shared-lifecycle.txt), [logging](tests-evidences/pytest-backend-shared-logging.txt), [metering](tests-evidences/pytest-backend-shared-metering.txt), [outbox](tests-evidences/pytest-backend-shared-outbox.txt), [testing](tests-evidences/pytest-backend-shared-testing.txt).

## 📝 Assumptions accepted

- The agents' App login is passed in as an explicit `app-login` input (`<app-slug>[bot]`) rather than worked out inside the script. This is the most conservative choice (TKT-8): the script never guesses who is allowed to write checkpoints (UC-F25-37).

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/actions/run-checkpoint/action.yml`](../../../.github/actions/run-checkpoint/action.yml), [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | No workflow calls `run-checkpoint`, `run-resume` or `agent-draft-pull-request.yml` yet. The action only runs `mark`, which exits 4 when the run has no checkpoint, so nothing ever runs the first `save`. The page says the action "saves the stage the run has reached after each stage". Either add a save path for the first stage when the team's run workflow is wired, or say on the page that the first save and the wiring come with the run orchestration ticket. |
| [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py), [`tests/ci/draft_pull_request/test_draft_pull_request_open.py`](../../../tests/ci/draft_pull_request/test_draft_pull_request_open.py) | The update path fetches `isDraft` but never uses it, so an open pull request that is not a draft (opened by a person, or marked ready before UC-F25-13 asked for changes) is updated and stays non-draft. Refuse it, or report it, with a test. |
| [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py) | `_update` edits the title and body first, then removes `automerge`. If the label removal fails, the script refuses, but the pull request has already changed. Remove the label first, or report the partial change as such. |
| [`.github/actions/run-resume/action.yml`](../../../.github/actions/run-resume/action.yml) | `git fetch "$REMOTE" ...` needs credentials, and the workflows check out with `persist-credentials: false`. Pass the token for the fetch, or write down that the caller must provide credentials, before the action is wired. |
| [`.github/workflows/agent-draft-pull-request.yml`](../../../.github/workflows/agent-draft-pull-request.yml) | The step "Check out the branch" checks out the caller's ref, not `inputs.branch`. That is the safer choice, because the scripts come from the trusted ref, and `fetch-depth: 0` brings the verified commit. Rename the step and say why in a comment. |
| [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py), [`.github/scripts/resume_run.py`](../../../.github/scripts/resume_run.py), [`.github/scripts/run_checkpoint.py`](../../../.github/scripts/run_checkpoint.py), [`pyproject.toml`](../../../pyproject.toml) | The three new scripts went into the TKT-33 backlog with empty ignores instead of being thin command files over `erp_ci`. Convert them in a harness change. |
| [`.github/scripts/draft_pull_request.py`](../../../.github/scripts/draft_pull_request.py), [`.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md`](../../../.claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md) | The GitHub CI section is a fixed sentence (assumption accepted). Filling it in when CI ends, and telling the maintainer about a CI failure, is still to do. |
| [`.github/workflows/agent-draft-pull-request.yml`](../../../.github/workflows/agent-draft-pull-request.yml), [`.github/actions/run-checkpoint/action.yml`](../../../.github/actions/run-checkpoint/action.yml), [`.github/actions/run-resume/action.yml`](../../../.github/actions/run-resume/action.yml) | No workflow calls the two actions or the reusable workflow yet, so nothing supplies `app-login` today. When the caller (agent.yml) is wired, pass the `app-slug` output of `actions/create-github-app-token` as `<slug>[bot]`, and add a workflow test that the caller passes it. Without it the new required input fails the call. |
| [`.github/workflows/agent-draft-pull-request.yml`](../../../.github/workflows/agent-draft-pull-request.yml) | The `draft` step (`draft_pull_request.py`) now receives `AGENT_APP_LOGIN` but never reads it. Remove it from that step's env, or leave a reason. The test already counts only the two `run_checkpoint.py` steps. |
| [`.github/scripts/run_checkpoint.py`](../../../.github/scripts/run_checkpoint.py) | The two-sentence refusal `Missing AGENT_APP_LOGIN. Must be ...` sits on one source line. Split it one sentence per line, as AGENT.md says. The file's other messages have the same shape, so this is polish and does not break any check. |
