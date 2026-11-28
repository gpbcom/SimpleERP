# T1.02: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- Two GitHub App manifests are versioned in `.github/apps/`. The agents' App has Contents, Issues and Pull requests in write, nothing else, and no webhook. The intake App has Issues in write only. Neither file holds a secret.
- `allowed-bots.json` lists only `simpleerp-intake[bot]`. A test makes every future `anthropics/claude-code-action` step use exactly that list, which binds T1.04.
- A composite action mints a per-job installation token. It is scoped to this repository, has the three permissions only, is revoked at job end, and is pinned by SHA.
- A ruleset for `develop` and `master` requires one approving review, with last-push approval and stale reviews dismissed. It blocks deletion and force-push and has **no bypass actor**. `rulesets.py apply|check` puts it on GitHub, and running it again does nothing twice.
- `agents_token_probe.py` proves a live agents' token writes a branch, an issue and a pull request but cannot approve, merge or move `develop`/`master`. It writes nothing unless both branches hold a pull request rule, and it always cleans up.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Agents' token writes a branch, an issue and a pull request | `tests/ci/agents_token_probe/test_agents_token_probe.py::test_a_token_that_writes_but_never_approves_or_merges_passes`, `tests/ci/github_apps/test_app_manifests.py`, `tests/ci/agents_token/test_agents_token_action.py`; `tests-evidences/pytest.txt` | ✅ Pass (against a stand-in `gh`; the live run is the person's step 5) |
| 2. Agents' token is refused when it approves, merges or changes a protected branch | `test_agents_token_probe.py::test_a_refusal_that_succeeds_fails_the_probe_and_names_the_check`, `::test_the_protected_branches_are_moved_once_each`; `tests-evidences/pytest.txt` | ✅ Pass for the agents' own pull requests (see the first follow-up) |
| 3. A pull request to `develop`/`master` without a review cannot merge | `tests/ci/rulesets/test_protected_branches.py`, `test_rulesets_apply.py`, `test_rulesets_check.py`; `tests-evidences/pytest.txt` | ✅ Pass in the file. It only works on GitHub once applied, and GitHub refuses rulesets on a free private repository |
| 4. A bot not in `allowed_bots` starts no workflow, and only the intake App is listed | `tests/ci/github_apps/test_allowed_bots.py`; `tests-evidences/pytest.txt` | ✅ Pass (the workflow step comes with T1.04) |

## Look at first

- **Permissions of the agents' token**: `.github/apps/agents.json`, `.github/actions/agents-token/action.yml`, lines 25-34. There is no workflows, actions or administration permission, so an agent cannot change CI or start a release.
- **The ruleset and its effect on automerge** (decision K08): `.github/rulesets/protected-branches.json`. Once applied, every automerge pull request (tickets, release to master, way back to develop) waits for a person's approval. That conflicts with TKT-26 unless you add a bypass or change the rule. Nothing applies it automatically.
- **Which review counts**: the rule takes any approval from an actor with write access, so the agents' App could approve a pull request it did not author. Read with `docs/technical/delivery/ci-cd-and-stages.md`, lines 42-108.
- **Probe safety**: `.github/scripts/agents_token_probe.py`, lines 79-96 (the token is hidden from messages) and lines 229-246 (no write without the pull request rule, cleanup in `finally`).
- **Ruleset comparison**: `.github/scripts/rulesets.py`, lines 92-117 (`_normal`, `_equal`).

## Assumptions accepted

- The App names, the bot login derived from the slug and the webhook URL (K06): accepted. No specification names an App.
- The action is pinned to create-github-app-token v2.2.2 by SHA, with revocation by default (K02, K07): accepted under DEP-4.
- An empty `bypass_actors` (K08): accepted as written, and left to your decision (see the follow-ups).
- The stand-in `gh` shapes and the stateful world (K04, K05): accepted. Real subprocesses, no mocks.
- The claude-code-action test passes vacuously until T1.04 (K01): accepted. That workflow is out of scope here.
- The probe was not run live (K10) and the links were not checked by script (K11): accepted. ticket-refs passes, and the live run is the documented step 5.

## Follow-ups

- Limit approvals to maintainers (CODEOWNERS plus `require_code_owner_review`, or required reviewers), and fix the page's 'approval from a maintainer' wording and the Mermaid refusal line.
- `rulesets.py` compares whole rule parameters. GitHub's extra `pull_request` parameters (`allowed_merge_methods`...) would make `check` fail and `apply` PUT on every run. Compare by the file's keys, or add `allowed_merge_methods: ["merge"]` to the file.
- Choose how the ruleset fits automerge (TKT-15, TKT-26, TKT-28) and the free plan, and record the choice.
- Consider restricting who may create `release/**`, `hotfix/**` and `v*` tags, since a push to a release branch starts the qa stage.
- On the page, describe `allowed-bots.json` as the list of bots that may start the agents' workflow, not 'open issues'.
