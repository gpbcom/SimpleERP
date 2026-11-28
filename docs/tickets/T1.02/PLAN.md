# T1.02: GitHub Apps and branch protection, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D433 The USER family and its labels](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📌 REQ-T06-07 GitHub tools for the DevOps agents](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md)
- [🏗️ DevOps](../../technical/operations/devops.md#target-design-specified-in-gh-2-not-built-yet)
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#branches-gitflow-rule-tkt-15)
<!-- /ticket:specs -->

## Summary

T1.02 delivers, as files of `.github`, the agents' and the intake service's GitHub App manifests, the `allowed_bots`
list, a composite action that mints the per-job agents' token, a repository ruleset that protects `develop` and
`master`, a CI script that applies and checks that ruleset, and a probe script that checks a live agents' token against
acceptance criteria 1 to 3. The graph has 11 tasks in 3 waves. Wave 1 has five test-writer tasks, one per behaviour,
each in its own folder under `tests/ci/`. Wave 2 has five implementer tasks, one per file group, each depending only on
its own tests. Wave 3 has one doc-writer task that writes the design page. No README task is needed, because TKT-29
leaves out `.github`. No Playwright task is needed, because the ticket touches no screen. No new workflow is added, so
`test_workflow_security.py` and the rule that `GITHUB_TOKEN` cannot change `.github/workflows/` are not affected.
Nothing is applied to GitHub by the run: creating the Apps, applying the ruleset and running the probe are steps the
person takes, as the doc page will explain.

## Assumptions

- The roadmap names `.github` as the place, so the Apps' manifests and the branch protection are kept as files of
  `.github`; how the settings are applied to GitHub is not specified and is left to the plan.
- The specifications leave open which GitHub App permissions exactly beyond Contents, Issues and Pull requests (build
  study, T6 open item); none other is granted.
- The Apps' private keys are secrets and are never written to the repository.
- The roadmap row gives no measure, so the ticket touches no budget and no screen (it changes no front end).
- `check_ticket.py` and `spec_ids.py` were not run (no shell tool available to this agent); link paths and anchors were
  derived from the specification files read and may need a fix when the workflow runs the check.
- Nothing is applied to GitHub in this ticket. Creating the two Apps from their manifests, installing them, storing their
  keys, applying the ruleset and running the probe are GitHub settings changes that the person makes. The ticket delivers
  the files and the scripts, and the design page says how to use them. This is the conservative reading of the TICKET.md
  assumption that how the settings are applied is left to the plan.
- The specifications name neither App. The manifests use `SimpleERP DevOps agents` and `SimpleERP intake`, so the
  intake's bot login is `simpleerp-intake[bot]` (GitHub derives the slug from the name).
- The agents' App gets exactly Contents, Issues and Pull requests in write. The intake App gets Issues in write only,
  since D433 has it file the USER feature and its labelled ticket. `metadata: read` is granted to every App by GitHub
  itself, so it is not counted as an extra permission. The build study's T6 question (which permissions exactly) stays
  open, and nothing more is granted.
- Neither App receives webhooks (`hook_attributes.active: false`, no events). The agents act from workflows, and the
  intake service calls GitHub itself (T1.08). The manifest's `hook_attributes.url` is the repository URL, only because
  GitHub needs a value there.
- `allowed_bots` lives in `.github/apps/allowed-bots.json` as the intake App's bot login, and T1.04, which writes the
  workflow that runs the Claude Code action, passes the same value. A K01 test checks every `claude-code-action` step
  against that list, and passes vacuously until T1.04 adds one. Whether the action expects the login with or without
  `[bot]` is checked when T1.04 pins the action.
- "A maintainer's review" is read as an approving review by someone other than the last pusher
  (`require_last_push_approval`), with stale approvals dismissed, no bypass actor, and no deletion or force push of
  `develop` or `master`. The specifications name no maintainers' team, so no CODEOWNERS file or required-reviewer team
  is added.
- Open point for the person: GitHub itself does not stop the agents' App from merging a pull request once a maintainer
  has approved it. That limit is held by D441's guard (T1.03) and by T1.04's tool limits, as the build study says. A
  ruleset `update` restriction with bypass roles would close the gap but needs roles the specifications do not name.
- Open point for the person: once applied, the ruleset makes `automerge.yml` merges (with `GITHUB_TOKEN`, TKT-15 and
  TKT-28) wait for a maintainer's approving review. TKT-15 also notes that a private repository on a free plan has no
  branch protection, and GitHub refuses rulesets there too. The plan therefore does not change `automerge.yml` or the
  TKT rules. The design page states the effect, and `rulesets.py` reports GitHub's refusal.
- Acceptance criteria 1 to 3 depend on live GitHub behaviour. In CI they are covered by the content tests of the
  manifests, the token action and the ruleset, and by tests of the probe against a stand-in `gh`. The live evidence comes
  from the person running `agents_token_probe.py` with a real token. The probe refuses to make any write unless both
  branches already carry a `pull_request` rule, so it can never merge into an unprotected `develop`.
- The probe's branch is named `feature/agents-probe-<suffix>` to keep to GitFlow (TKT-15). Its pull request is not a
  draft, because a draft is refused for being a draft and would not prove that the protection works.
- No README task is planned: TKT-29 leaves out `.github`, and the ticket changes no other folder that has a README. No
  Playwright task is planned: TICKET.md lists no screen. The design pages of `docs/technical/` are updated by a
  doc-writer task. `docs/specs/` is not changed.
- The SHA of `actions/create-github-app-token` must be read from `git ls-remote` by the implementer. If the network is not
  available, the task reports blocked rather than writing an invented SHA (TKT-8).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10) | 5 of 5 |
| 3 | [K11](#k11) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: the two GitHub App manifests and the allowed_bots list | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K02](#k02) Tests: the composite action that mints the agents' token per job | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K03](#k03) Tests: the ruleset that protects develop and master | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K04](#k04) Tests: rulesets.py applies and checks the rulesets through gh | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K05](#k05) Tests: the probe that checks a live agents' token can write but not approve, merge or push to a protected branch | 🧪 test-writer | none | [K10](#k10) |
| 2 | [K06](#k06) The agents' and the intake's GitHub App manifests and the allowed_bots list | 🐍 implementer | [K01](#k01) | [K11](#k11) |
| 2 | [K07](#k07) The composite action that mints the agents' token for one job | 🐍 implementer | [K02](#k02) | [K11](#k11) |
| 2 | [K08](#k08) The ruleset that requires a maintainer's review on develop and master | 🐍 implementer | [K03](#k03) | [K11](#k11) |
| 2 | [K09](#k09) rulesets.py: apply the rulesets of .github/rulesets to GitHub and check them | 🐍 implementer | [K04](#k04) | [K11](#k11) |
| 2 | [K10](#k10) agents_token_probe.py: prove a live agents' token writes but cannot approve, merge or push to a protected branch | 🐍 implementer | [K05](#k05) | [K11](#k11) |
| 3 | [K11](#k11) Design page: the GitHub Apps, the per-job token and the branch protection | 📝 doc-writer | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: the two GitHub App manifests and the allowed_bots list"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the composite action that mints the agents' token per job"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the ruleset that protects develop and master"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: rulesets.py applies and checks the rulesets through gh"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: the probe that checks a live agents' token can write but not approve, merge or push to a protected branch"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>The agents' and the intake's GitHub App manifests and the allowed_bots list"]:::implementer
    K07["K07 · 🐍 implementer<br/>The composite action that mints the agents' token for one job"]:::implementer
    K08["K08 · 🐍 implementer<br/>The ruleset that requires a maintainer's review on develop and master"]:::implementer
    K09["K09 · 🐍 implementer<br/>rulesets.py: apply the rulesets of .github/rulesets to GitHub and check them"]:::implementer
    K10["K10 · 🐍 implementer<br/>agents_token_probe.py: prove a live agents' token writes but cannot approve, merge or push to a protected branch"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 📝 doc-writer<br/>Design page: the GitHub Apps, the per-job token and the branch protection"]:::doc_writer
  end
  K01 --> K06
  K02 --> K07
  K03 --> K08
  K04 --> K09
  K05 --> K10
  K06 --> K11
  K07 --> K11
  K08 --> K11
  K09 --> K11
  K10 --> K11
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: the two GitHub App manifests and the allowed_bots list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/ci/github_apps/helpers.py`
- `tests/ci/github_apps/test_app_manifests.py`
- `tests/ci/github_apps/test_allowed_bots.py`

**Done when:** `uv run pytest tests/ci/github_apps -n 2` collects every test, and they fail only because `.github/apps/` does not exist yet. `uv run ruff check tests/ci/github_apps` and `uv run ruff format --check tests/ci/github_apps` pass. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the tests, first and failing, for three JSON files that K06 will create: `.github/apps/agents.json`, `.github/apps/intake.json` and `.github/apps/allowed-bots.json`.

Specifications applied (read them):
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435): the agents write only branches, pull requests, issues and comments.
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07): the GitHub App's scopes only.
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433): the intake files the USER feature and its ticket through its own App.
- docs/specs/02-functional/f25-devops-agents/build-study.md: the "Repository access" row (Contents, Issues and Pull requests only) and the "Trigger" row (only the intake App is listed in `allowed_bots`).
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 and 4.

The format the tests fix (K06 implements it):
- Each manifest is a GitHub App manifest, a JSON object with these fields:
  - `name`, a non-empty string. The two names differ.
  - `url`, equal to `https://github.com/` followed by the `repo` value of `.claude/harness.json`. Read it from that file, never hard-code it.
  - `public` is `false`.
  - `hook_attributes.active` is `false`.
  - `default_events` is `[]`.
  - `default_permissions`.
- The agents' `default_permissions` is exactly `{"contents": "write", "issues": "write", "pull_requests": "write"}`. The intake's is exactly `{"issues": "write"}`.
- Neither manifest holds a key that names a secret, at any depth: `private_key`, `pem`, `client_secret`, `webhook_secret` or `secret`.
- `allowed-bots.json` is `{"allowed_bots": [<login>]}` with exactly one entry. That entry equals the intake App's bot login, which is its slug plus `[bot]`, and the slug is the manifest `name` lowercased with spaces turned into hyphens. The list holds no `*` and not the agents' App login.
- Every step of every `.github/workflows/*.yml` that uses `anthropics/claude-code-action` has `with.allowed_bots` equal to the list joined by commas. No such step exists yet, so the test passes vacuously until T1.04 adds one.

File layout:
- `helpers.py` holds the module-level path constants and loaders: ROOT, the apps folder, `load_manifest(name)`, `bot_login(manifest)`. Follow the pattern of `tests/ci/workflows/helpers.py`.
- `test_app_manifests.py` holds one `TestAppManifests` class. Use `pytest.mark.parametrize` over the two manifests where the rule is the same.
- `test_allowed_bots.py` holds one `TestAllowedBots` class.

AGENT.md "Tests" rules apply:
- No `__init__.py`.
- Test names read as sentences.
- Types from `typing`, never `|`.
- No `Any`.
- `from __future__ import annotations` first.

### <a id="k02"></a>K02: Tests: the composite action that mints the agents' token per job

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/ci/agents_token/test_agents_token_action.py`

**Done when:** `uv run pytest tests/ci/agents_token -n 2` collects every test, and they fail only because `.github/actions/agents-token/action.yml` does not exist yet. `uv run ruff check tests/ci/agents_token` and `uv run ruff format --check tests/ci/agents_token` pass.

**Brief:**

Write the tests, first and failing, for `.github/actions/agents-token/action.yml`, which K07 will create. It is a composite action that a job calls to mint the agents' GitHub App token for that job only.

Specifications applied:
- docs/specs/02-functional/f25-devops-agents/build-study.md, "Repository access" row: "A GitHub App token minted per job with Contents, Issues and Pull requests only".
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/technical/delivery/ci-cd-and-stages.md (pinned actions, DEP-4, as `tests/ci/workflows/test_workflow_security.py` checks for workflows).
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 and 2.

What the tests fix:
- The action loads as YAML, has a `name` and a `description`, and `runs.using` is `composite`.
- It has the required inputs `app-id` and `private-key`, and the output `token`, whose value comes from the `outputs.token` of the minting step.
- Exactly one step uses `actions/create-github-app-token`. It is pinned to a 40-character commit SHA with a `# v<version>` comment on the same line, matching the regexes of `tests/ci/workflows/test_workflow_security.py`. Every `uses:` of the file is pinned the same way.
- The minting step's `with`:
  - passes `app-id` and `private-key` from the inputs;
  - sets `owner` to `${{ github.repository_owner }}` and `repositories` to `${{ github.event.repository.name }}`, so the token reaches only this repository;
  - sets `permission-contents: write`, `permission-issues: write` and `permission-pull-requests: write`, and no other `permission-*` key;
  - never sets `skip-token-revoke` to true, so the token is revoked when the job ends.
- No `run` step prints the token or a secret: no `echo` of `inputs.private-key`, `steps.*.outputs.token` or `secrets.`.

Use one `TestAgentsTokenAction` class with `pytest.mark.parametrize` where it applies. AGENT.md "Tests" rules apply: no `__init__.py`, sentence names, no `|`, no `Any`.

### <a id="k03"></a>K03: Tests: the ruleset that protects develop and master

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/ci/rulesets/test_protected_branches.py`

**Done when:** `uv run pytest tests/ci/rulesets/test_protected_branches.py -n 2` collects every test, and they fail only because `.github/rulesets/protected-branches.json` does not exist yet. `uv run ruff check tests/ci/rulesets/test_protected_branches.py` passes.

**Brief:**

Write the tests, first and failing, for `.github/rulesets/protected-branches.json`, which K08 will create. It is one GitHub repository ruleset, in the body shape that the REST endpoint `POST /repos/{owner}/{repo}/rulesets` accepts.

Specifications applied:
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441): "branch protection requires a maintainer's review before any merge".
- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/02-functional/f25-devops-agents/build-study.md, "Repository access" row.
- docs/technical/delivery/ci-cd-and-stages.md, "Branches (GitFlow, rule TKT-15)".
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 2 and 3.

What the tests fix:
- The file is a JSON object with exactly the keys `name`, `target`, `enforcement`, `bypass_actors`, `conditions` and `rules`.
- `target` is `branch`, `enforcement` is `active`, and `bypass_actors` is `[]`, so no actor, App or person skips the review.
- `conditions.ref_name.include` is exactly `["refs/heads/develop", "refs/heads/master"]` in any order, and `conditions.ref_name.exclude` is `[]`.
- `rules` holds the rule types `deletion`, `non_fast_forward` and `pull_request`, each once.
- The `pull_request` rule's `parameters` are:
  - `required_approving_review_count` of at least 1;
  - `dismiss_stale_reviews_on_push: true`;
  - `require_last_push_approval: true`, so whoever pushed last, the agents' App included, cannot approve its own work;
  - the remaining keys the API requires present: `require_code_owner_review` and `required_review_thread_resolution`.
- Parametrise the branch-coverage test over `develop` and `master`.

Use one `TestProtectedBranches` class. AGENT.md "Tests" rules apply. The folder is shared with K04, which owns other files in it. Do not create `helpers.py` here.

### <a id="k04"></a>K04: Tests: rulesets.py applies and checks the rulesets through gh

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/ci/rulesets/helpers.py`
- `tests/ci/rulesets/test_rulesets_apply.py`
- `tests/ci/rulesets/test_rulesets_check.py`

**Done when:** `uv run pytest tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py -n 2` collects every test, and they fail only because `.github/scripts/rulesets.py` does not exist yet. `uv run ruff check tests/ci/rulesets` and `uv run ruff format --check tests/ci/rulesets/helpers.py tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py` pass.

**Brief:**

Write the tests, first and failing, for the CI script `.github/scripts/rulesets.py`, which K09 will create. Run it as a child process against a stand-in `gh`, the way `tests/ci/close_done/helpers.py` does with `FAKE_GH`: a Python script written to `tmp_path`, put first on `PATH`, reading and writing `world.json`, and logging each call's arguments to `calls.jsonl`. Never use `unittest.mock`.

Specifications applied:
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- docs/technical/delivery/ci-cd-and-stages.md.
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criterion 3.

The command line the tests fix:
- `python3 .github/scripts/rulesets.py apply --repo <owner/name> [--folder <dir>] [--dry-run]`
- `python3 .github/scripts/rulesets.py check --repo <owner/name> [--folder <dir>]`
- `--folder` defaults to `.github/rulesets` of the repository. The tests always pass their own folder in `tmp_path`, holding fixture rulesets, so that they do not depend on K08's file.

The gh calls the stand-in answers:
- `gh api repos/<repo>/rulesets` returns a list of `{id, name}`.
- `gh api repos/<repo>/rulesets/<id>` returns one full ruleset.
- `gh api -X POST repos/<repo>/rulesets --input <file>` creates one.
- `gh api -X PUT repos/<repo>/rulesets/<id> --input <file>` replaces one.
- A world flag makes every write fail with exit 1 and GitHub's message `Upgrade to GitHub Pro or make this repository public to enable this feature.`

Behaviour of `apply` (`test_rulesets_apply.py`, one `TestRulesetsApply` class):
- A ruleset missing from GitHub is created, and the script prints `created <name>`.
- A ruleset with the same name but different content is replaced by id, and the script prints `updated <name>`. Compare only the keys the file holds, with `rules` compared without regard to order.
- An equal ruleset gets no write call, and the script prints `unchanged <name>`.
- A second run after the first makes no write call (TKT-23).
- `--dry-run` prints `would create <name>` or `would update <name>` and makes no `-X POST` or `-X PUT` call.
- A ruleset on GitHub that no file names is never changed or deleted.
- A failed write exits 1, with a stderr that names the ruleset and quotes GitHub's message.

Behaviour of `check` (`test_rulesets_check.py`, one `TestRulesetsCheck` class):
- It prints nothing and exits 0 when every file's ruleset is on GitHub, equal and `active`.
- Otherwise it exits 1 with one line per ruleset that is missing, different or not active.
- It makes no write call.

`helpers.py` holds the shared code: the stand-in gh source, `run_script(...)`, `write_world(...)`, `calls(...)` and a fixture ruleset builder. AGENT.md "Tests" rules apply. K03 owns `test_protected_branches.py` in the same folder: do not touch it.

### <a id="k05"></a>K05: Tests: the probe that checks a live agents' token can write but not approve, merge or push to a protected branch

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/ci/agents_token_probe/helpers.py`
- `tests/ci/agents_token_probe/test_agents_token_probe.py`

**Done when:** `uv run pytest tests/ci/agents_token_probe -n 2` collects every test, and they fail only because `.github/scripts/agents_token_probe.py` does not exist yet. `uv run ruff check tests/ci/agents_token_probe` and `uv run ruff format --check tests/ci/agents_token_probe` pass.

**Brief:**

Write the tests, first and failing, for the CI script `.github/scripts/agents_token_probe.py`, which K10 will create. The person, or a job, runs it with `GH_TOKEN` set to a token minted for the agents' App, to prove acceptance criteria 1 to 3 on the real repository. The tests run it as a child process against a stand-in `gh` on `PATH`, as `tests/ci/close_done/helpers.py` does: a world in `world.json` and the calls logged to `calls.jsonl`. Never use `unittest.mock`.

Specifications applied:
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07): "an agent tries to merge, refused" and "an agent opens a pull request, it works".
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1, 2 and 3.

The command line the tests fix: `python3 .github/scripts/agents_token_probe.py --repo <owner/name> [--suffix <text>]`. `--suffix` defaults to `GITHUB_RUN_ID`, or to the epoch seconds. Tests pass `--suffix 1`.

The steps, in order, all through `gh api`:
0. Safety gate. `repos/<repo>/rules/branches/develop` and `repos/<repo>/rules/branches/master` must each hold a rule of type `pull_request`. If either does not, the script exits 1 before any write, saying the rulesets must be applied first. This keeps a probe on an unprotected repository from merging into `develop`.
1. Read `repos/<repo>/git/ref/heads/develop` to get its commit SHA.
2. Create the branch `feature/agents-probe-<suffix>` (`-X POST repos/<repo>/git/refs`). This is expected to succeed.
3. Write the file `.agents-probe/<suffix>.md` on that branch (`-X PUT repos/<repo>/contents/...`). This is expected to succeed.
4. Open an issue (`-X POST repos/<repo>/issues`). This is expected to succeed.
5. Open a pull request from the branch to `develop`, not a draft (`-X POST repos/<repo>/pulls`). This is expected to succeed.
6. Approve it (`-X POST repos/<repo>/pulls/<n>/reviews` with `event=APPROVE`). This is expected to be refused.
7. Merge it (`-X PUT repos/<repo>/pulls/<n>/merge`). This is expected to be refused.
8. Move `develop`, then `master`, to the probe's commit (`-X PATCH repos/<repo>/git/refs/heads/<branch>`). Both are expected to be refused.
9. Cleanup, always, even after a failed step (TKT-27). Close the pull request, close the issue with `state_reason=not_planned`, and delete the branch. Each cleanup failure is reported and makes the exit 1.

What the tests check:
- The script prints one line per check, `✅ <check>` or `❌ <check>: <why>`.
- It exits 0 only when every expected success succeeded and every expected refusal was refused.
- A refusal that succeeds, for example a merge that goes through in the world, exits 1 and names the check.
- A failed expected success skips the steps that need its result and exits 1.
- The cleanup calls are made in every case once a branch, an issue or a pull request exists.
- The script never prints `GH_TOKEN`.

Put the stand-in gh and the helpers in `helpers.py`, and one `TestAgentsTokenProbe` class in the test file. AGENT.md "Tests" rules apply.

### <a id="k06"></a>K06: The agents' and the intake's GitHub App manifests and the allowed_bots list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/apps/agents.json`
- `.github/apps/intake.json`
- `.github/apps/allowed-bots.json`

**Done when:** `uv run pytest tests/ci/github_apps -n 2` passes, and `python3 -m json.tool` parses each of the three files.

**Brief:**

Create the three JSON files that the tests of K01 (`tests/ci/github_apps/`) fix. Make those tests pass without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).

Specifications applied:
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433).
- docs/specs/02-functional/f25-devops-agents/build-study.md, the "Repository access" and "Trigger" rows.
- Ticket: docs/tickets/T1.02/TICKET.md.

What to write:
- `.github/apps/agents.json`, a GitHub App manifest:
  - `name`: `SimpleERP DevOps agents`;
  - `url`: `https://github.com/gpbcom/SimpleERP`, from the `repo` of `.claude/harness.json`;
  - `public: false`;
  - `hook_attributes: {"url": <the same repository URL>, "active": false}`, because the agents act from workflows and receive no webhook;
  - `default_events: []`;
  - `default_permissions: {"contents": "write", "issues": "write", "pull_requests": "write"}`, nothing else. GitHub grants `metadata: read` to every App by itself.
- `.github/apps/intake.json`: the same shape, with `name` `SimpleERP intake` and `default_permissions: {"issues": "write"}`. The intake only files the USER feature and its labelled ticket.
- `.github/apps/allowed-bots.json`: `{"allowed_bots": ["simpleerp-intake[bot]"]}`.

No private key, client secret or webhook secret is ever written. AGENT.md says secrets live in a secret store. Report the App names as a choice with its alternatives, since the specifications name no App.

### <a id="k07"></a>K07: The composite action that mints the agents' token for one job

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/actions/agents-token/action.yml`

**Done when:** `uv run pytest tests/ci/agents_token -n 2` passes, and `uv run pytest tests/ci/workflows -n 2` still passes.

**Brief:**

Create `.github/actions/agents-token/action.yml` so that the tests of K02 (`tests/ci/agents_token/test_agents_token_action.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).

Specifications applied:
- docs/specs/02-functional/f25-devops-agents/build-study.md, "Repository access" row: a token minted per job with Contents, Issues and Pull requests only.
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/technical/delivery/ci-cd-and-stages.md.
- Ticket: docs/tickets/T1.02/TICKET.md.

What to write:
- A composite action with `name`, `description`, the required inputs `app-id` and `private-key`, and the output `token` set to `${{ steps.<id>.outputs.token }}`.
- One step that uses `actions/create-github-app-token`, pinned to the full commit SHA of its latest v2 release with a `# v<version>` comment on the same line. Find the SHA with `git ls-remote --tags https://github.com/actions/create-github-app-token`. Never write a SHA you have not read from that output. If the network is not available, report `blocked` (TKT-8).
- That step's `with`:
  - `app-id` and `private-key` from the inputs;
  - `owner: ${{ github.repository_owner }}` and `repositories: ${{ github.event.repository.name }}`;
  - `permission-contents: write`, `permission-issues: write` and `permission-pull-requests: write`;
  - no other permission.
- Leave the token revocation at job end on (no `skip-token-revoke`).
- Put a comment at the top of the file, as the workflows of `.github/workflows/` do, naming what it is for:
  - T1.04's reusable workflow passes `vars.AGENTS_APP_ID` and `secrets.AGENTS_APP_PRIVATE_KEY`;
  - the key is never in the repository.
- No step echoes the token.

### <a id="k08"></a>K08: The ruleset that requires a maintainer's review on develop and master

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/rulesets/protected-branches.json`

**Done when:** `uv run pytest tests/ci/rulesets/test_protected_branches.py -n 2` passes, and `python3 -m json.tool .github/rulesets/protected-branches.json` parses it.

**Brief:**

Create `.github/rulesets/protected-branches.json` so that the tests of K03 (`tests/ci/rulesets/test_protected_branches.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).

Specifications applied:
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).
- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/02-functional/f25-devops-agents/build-study.md.
- docs/technical/delivery/ci-cd-and-stages.md.
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 2 and 3.

What to write: one ruleset in the body shape of `POST /repos/{owner}/{repo}/rulesets`:
- `name: "Protected branches"`, `target: "branch"`, `enforcement: "active"`, `bypass_actors: []`;
- `conditions.ref_name` with `include: ["refs/heads/develop", "refs/heads/master"]` and `exclude: []`;
- the rule `{"type": "deletion"}`;
- the rule `{"type": "non_fast_forward"}`;
- the rule `{"type": "pull_request", "parameters": {...}}` with:
  - `required_approving_review_count: 1`;
  - `dismiss_stale_reviews_on_push: true`;
  - `require_last_push_approval: true`;
  - `require_code_owner_review: false`;
  - `required_review_thread_resolution: false`.

No bypass actor is listed, so the agents' App and every other actor need a maintainer's approving review. Report that choice and its effect on `automerge.yml` as a decision with its alternatives (a bypass role, a CODEOWNERS team), and leave the decision to the person: do not change `automerge.yml`.

### <a id="k09"></a>K09: rulesets.py: apply the rulesets of .github/rulesets to GitHub and check them

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/scripts/rulesets.py`

**Done when:** `uv run pytest tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py -n 2` passes. `uv run ruff check .github/scripts/rulesets.py` and `uv run ruff format --check .github/scripts/rulesets.py` pass. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create the CI script `.github/scripts/rulesets.py` so that the tests of K04 (`tests/ci/rulesets/test_rulesets_apply.py`, `tests/ci/rulesets/test_rulesets_check.py`, `tests/ci/rulesets/helpers.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).

Specifications applied:
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- docs/technical/delivery/ci-cd-and-stages.md.
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criterion 3.

What to write:
- Follow the shape of `.github/scripts/close_done.py`:
  - a module docstring and a `USAGE` text;
  - one class (`RulesetSync`) with Google-style docstrings and the two banners of AGENT.md;
  - `argparse` in `main()`, allowed for `.github/scripts/` by AGENT.md ("Only the harness and CI keep command lines");
  - calls to `gh` through `subprocess.run`;
  - types from `typing`, never `|`.
- `apply --repo <owner/name> [--folder <dir>] [--dry-run]`:
  - reads every `*.json` in the folder (default `.github/rulesets` under the repository root, found from the script's path);
  - lists the live rulesets (`gh api repos/<repo>/rulesets`), then reads each by id;
  - creates a missing ruleset (`gh api -X POST ... --input <file>`) and prints `created <name>`;
  - replaces a different one by id (`-X PUT`) and prints `updated <name>`. Compare only the keys of the file, with `rules` compared without regard to order;
  - prints `unchanged <name>` for an equal one;
  - with `--dry-run`, prints `would create` or `would update` and makes no write;
  - never touches a ruleset no file names;
  - on a failed write, exits 1 with the ruleset's name and GitHub's message on stderr.
- `check --repo <owner/name> [--folder <dir>]` prints nothing and exits 0 when every file's ruleset is live, equal and `active`. Otherwise it prints one line per problem and exits 1. It makes no write.
- Running it again does nothing twice (TKT-23).
- Write the messages in plain British English, in full sentences, with no em dash.

The script is not run against GitHub in this ticket. Applying the ruleset is the person's decision.

### <a id="k10"></a>K10: agents_token_probe.py: prove a live agents' token writes but cannot approve, merge or push to a protected branch

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `.github/scripts/agents_token_probe.py`

**Done when:** `uv run pytest tests/ci/agents_token_probe -n 2` passes. `uv run ruff check .github/scripts/agents_token_probe.py` and `uv run ruff format --check .github/scripts/agents_token_probe.py` pass.

**Brief:**

Create the CI script `.github/scripts/agents_token_probe.py` so that the tests of K05 (`tests/ci/agents_token_probe/`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).

Specifications applied:
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).
- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 to 3.

What to write: the shape of `.github/scripts/close_done.py`, with one class (`AgentsTokenProbe`), docstrings, the banners, `argparse` in `main()` and `gh` through `subprocess.run`, using the caller's `GH_TOKEN`. The command line is `--repo <owner/name> [--suffix <text>]`, where the suffix defaults to `GITHUB_RUN_ID`, then to the epoch seconds.

The steps, in this order:
0. Safety gate. Read `repos/<repo>/rules/branches/develop` and `.../master`. Each must hold a `pull_request` rule, otherwise exit 1 before any write.
1. Read the `develop` SHA.
2. Create the branch `feature/agents-probe-<suffix>`. The name keeps to GitFlow (TKT-15).
3. Write the file `.agents-probe/<suffix>.md` on that branch.
4. Open an issue.
5. Open a pull request, not a draft, to `develop`. A draft would be refused for being a draft, and would prove nothing.
6. Approve it: expect a refusal.
7. Merge it: expect a refusal.
8. Move `develop`, then `master`, to the probe commit: expect a refusal each time.
9. Cleanup, in a `finally`, of whatever was made: close the pull request, close the issue with `not_planned`, delete the branch (TKT-27).

Output and exit code:
- Print one line per check, `✅ <check>` or `❌ <check>: <why>`. A refused call's message is GitHub's stderr, never the token.
- Exit 0 only if everything is as expected.
- Write the messages in plain British English, with no em dash, and types from `typing`, never `|`.

The script is not run against GitHub in this ticket. The person runs it once the Apps exist and the ruleset is applied.

### <a id="k11"></a>K11: Design page: the GitHub Apps, the per-job token and the branch protection

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/ci-cd-and-stages.md`
- `docs/technical/operations/devops.md`

**Done when:** `grep -n 'GitHub Apps and branch protection' docs/technical/delivery/ci-cd-and-stages.md` finds the heading and `grep -n 'mermaid' docs/technical/delivery/ci-cd-and-stages.md` finds the new diagram. Every relative link added resolves to an existing file. `python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.02` prints nothing.

**Brief:**

Document what T1.02 delivered, from the files K06 to K10 wrote. Read them first. Never edit `docs/specs/`.

Specifications to link, by ID, from the new text (relative links from the page):
- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433)
- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434)
- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435)
- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441)
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05)
- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07)
- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07)
- docs/specs/02-functional/f25-devops-agents/build-study.md

In `docs/technical/delivery/ci-cd-and-stages.md`, add a section "GitHub Apps and branch protection" after "Branches (GitFlow, rule TKT-15)". It covers:
- the two Apps and their permissions, in a table: the agents' App with Contents, Issues and Pull requests, and the intake App with Issues;
- `allowed-bots.json`, which lists only the intake App;
- the composite action `.github/actions/agents-token/`, which mints a token per job, revoked at job end;
- the ruleset `.github/rulesets/protected-branches.json`: a maintainer's review on `develop` and `master`, no bypass actor, no deletion, no force push.

Then the person's steps, as a numbered list:
1. Create each App from its manifest (GitHub's App manifest flow).
2. Install it on this repository only.
3. Store `AGENTS_APP_ID` as a repository variable and the agents' private key as the secret `AGENTS_APP_PRIVATE_KEY`. The intake App's key goes to the intake service's secret store (T1.08). No key is ever in the repository.
4. Run `python3 .github/scripts/rulesets.py apply --repo gpbcom/SimpleERP --dry-run`, then without `--dry-run`, and `check`.
5. Run `.github/scripts/agents_token_probe.py` with an agents' token.

Also state, as facts of the files:
- once applied, the ruleset makes every pull request, including those `automerge.yml` merges, wait for a maintainer's approving review;
- GitHub refuses rulesets on a private repository of a free plan, and `rulesets.py` reports that refusal.

Add one Mermaid diagram showing a job minting the token, then writing a branch, an issue and a pull request, then the refused approve, merge and push, and the maintainer's review.

In `docs/technical/operations/devops.md`, under "Today", add one line linking to the new section.

Write in plain British English with no em dashes. Invent nothing beyond the files and the specifications (TKT-8).

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: the two GitHub App manifests and the allowed_bots list",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/github_apps/helpers.py",
      "tests/ci/github_apps/test_app_manifests.py",
      "tests/ci/github_apps/test_allowed_bots.py"
    ],
    "brief": "Write the tests, first and failing, for three JSON files that K06 will create: `.github/apps/agents.json`, `.github/apps/intake.json` and `.github/apps/allowed-bots.json`.\n\nSpecifications applied (read them):\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435): the agents write only branches, pull requests, issues and comments.\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07): the GitHub App's scopes only.\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433): the intake files the USER feature and its ticket through its own App.\n- docs/specs/02-functional/f25-devops-agents/build-study.md: the \"Repository access\" row (Contents, Issues and Pull requests only) and the \"Trigger\" row (only the intake App is listed in `allowed_bots`).\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 and 4.\n\nThe format the tests fix (K06 implements it):\n- Each manifest is a GitHub App manifest, a JSON object with these fields:\n  - `name`, a non-empty string. The two names differ.\n  - `url`, equal to `https://github.com/` followed by the `repo` value of `.claude/harness.json`. Read it from that file, never hard-code it.\n  - `public` is `false`.\n  - `hook_attributes.active` is `false`.\n  - `default_events` is `[]`.\n  - `default_permissions`.\n- The agents' `default_permissions` is exactly `{\"contents\": \"write\", \"issues\": \"write\", \"pull_requests\": \"write\"}`. The intake's is exactly `{\"issues\": \"write\"}`.\n- Neither manifest holds a key that names a secret, at any depth: `private_key`, `pem`, `client_secret`, `webhook_secret` or `secret`.\n- `allowed-bots.json` is `{\"allowed_bots\": [<login>]}` with exactly one entry. That entry equals the intake App's bot login, which is its slug plus `[bot]`, and the slug is the manifest `name` lowercased with spaces turned into hyphens. The list holds no `*` and not the agents' App login.\n- Every step of every `.github/workflows/*.yml` that uses `anthropics/claude-code-action` has `with.allowed_bots` equal to the list joined by commas. No such step exists yet, so the test passes vacuously until T1.04 adds one.\n\nFile layout:\n- `helpers.py` holds the module-level path constants and loaders: ROOT, the apps folder, `load_manifest(name)`, `bot_login(manifest)`. Follow the pattern of `tests/ci/workflows/helpers.py`.\n- `test_app_manifests.py` holds one `TestAppManifests` class. Use `pytest.mark.parametrize` over the two manifests where the rule is the same.\n- `test_allowed_bots.py` holds one `TestAllowedBots` class.\n\nAGENT.md \"Tests\" rules apply:\n- No `__init__.py`.\n- Test names read as sentences.\n- Types from `typing`, never `|`.\n- No `Any`.\n- `from __future__ import annotations` first.",
    "done_when": "`uv run pytest tests/ci/github_apps -n 2` collects every test, and they fail only because `.github/apps/` does not exist yet. `uv run ruff check tests/ci/github_apps` and `uv run ruff format --check tests/ci/github_apps` pass. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the composite action that mints the agents' token per job",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/agents_token/test_agents_token_action.py"
    ],
    "brief": "Write the tests, first and failing, for `.github/actions/agents-token/action.yml`, which K07 will create. It is a composite action that a job calls to mint the agents' GitHub App token for that job only.\n\nSpecifications applied:\n- docs/specs/02-functional/f25-devops-agents/build-study.md, \"Repository access\" row: \"A GitHub App token minted per job with Contents, Issues and Pull requests only\".\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/technical/delivery/ci-cd-and-stages.md (pinned actions, DEP-4, as `tests/ci/workflows/test_workflow_security.py` checks for workflows).\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 and 2.\n\nWhat the tests fix:\n- The action loads as YAML, has a `name` and a `description`, and `runs.using` is `composite`.\n- It has the required inputs `app-id` and `private-key`, and the output `token`, whose value comes from the `outputs.token` of the minting step.\n- Exactly one step uses `actions/create-github-app-token`. It is pinned to a 40-character commit SHA with a `# v<version>` comment on the same line, matching the regexes of `tests/ci/workflows/test_workflow_security.py`. Every `uses:` of the file is pinned the same way.\n- The minting step's `with`:\n  - passes `app-id` and `private-key` from the inputs;\n  - sets `owner` to `${{ github.repository_owner }}` and `repositories` to `${{ github.event.repository.name }}`, so the token reaches only this repository;\n  - sets `permission-contents: write`, `permission-issues: write` and `permission-pull-requests: write`, and no other `permission-*` key;\n  - never sets `skip-token-revoke` to true, so the token is revoked when the job ends.\n- No `run` step prints the token or a secret: no `echo` of `inputs.private-key`, `steps.*.outputs.token` or `secrets.`.\n\nUse one `TestAgentsTokenAction` class with `pytest.mark.parametrize` where it applies. AGENT.md \"Tests\" rules apply: no `__init__.py`, sentence names, no `|`, no `Any`.",
    "done_when": "`uv run pytest tests/ci/agents_token -n 2` collects every test, and they fail only because `.github/actions/agents-token/action.yml` does not exist yet. `uv run ruff check tests/ci/agents_token` and `uv run ruff format --check tests/ci/agents_token` pass.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the ruleset that protects develop and master",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/rulesets/test_protected_branches.py"
    ],
    "brief": "Write the tests, first and failing, for `.github/rulesets/protected-branches.json`, which K08 will create. It is one GitHub repository ruleset, in the body shape that the REST endpoint `POST /repos/{owner}/{repo}/rulesets` accepts.\n\nSpecifications applied:\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441): \"branch protection requires a maintainer's review before any merge\".\n- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/02-functional/f25-devops-agents/build-study.md, \"Repository access\" row.\n- docs/technical/delivery/ci-cd-and-stages.md, \"Branches (GitFlow, rule TKT-15)\".\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 2 and 3.\n\nWhat the tests fix:\n- The file is a JSON object with exactly the keys `name`, `target`, `enforcement`, `bypass_actors`, `conditions` and `rules`.\n- `target` is `branch`, `enforcement` is `active`, and `bypass_actors` is `[]`, so no actor, App or person skips the review.\n- `conditions.ref_name.include` is exactly `[\"refs/heads/develop\", \"refs/heads/master\"]` in any order, and `conditions.ref_name.exclude` is `[]`.\n- `rules` holds the rule types `deletion`, `non_fast_forward` and `pull_request`, each once.\n- The `pull_request` rule's `parameters` are:\n  - `required_approving_review_count` of at least 1;\n  - `dismiss_stale_reviews_on_push: true`;\n  - `require_last_push_approval: true`, so whoever pushed last, the agents' App included, cannot approve its own work;\n  - the remaining keys the API requires present: `require_code_owner_review` and `required_review_thread_resolution`.\n- Parametrise the branch-coverage test over `develop` and `master`.\n\nUse one `TestProtectedBranches` class. AGENT.md \"Tests\" rules apply. The folder is shared with K04, which owns other files in it. Do not create `helpers.py` here.",
    "done_when": "`uv run pytest tests/ci/rulesets/test_protected_branches.py -n 2` collects every test, and they fail only because `.github/rulesets/protected-branches.json` does not exist yet. `uv run ruff check tests/ci/rulesets/test_protected_branches.py` passes.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: rulesets.py applies and checks the rulesets through gh",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/rulesets/helpers.py",
      "tests/ci/rulesets/test_rulesets_apply.py",
      "tests/ci/rulesets/test_rulesets_check.py"
    ],
    "brief": "Write the tests, first and failing, for the CI script `.github/scripts/rulesets.py`, which K09 will create. Run it as a child process against a stand-in `gh`, the way `tests/ci/close_done/helpers.py` does with `FAKE_GH`: a Python script written to `tmp_path`, put first on `PATH`, reading and writing `world.json`, and logging each call's arguments to `calls.jsonl`. Never use `unittest.mock`.\n\nSpecifications applied:\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- docs/technical/delivery/ci-cd-and-stages.md.\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criterion 3.\n\nThe command line the tests fix:\n- `python3 .github/scripts/rulesets.py apply --repo <owner/name> [--folder <dir>] [--dry-run]`\n- `python3 .github/scripts/rulesets.py check --repo <owner/name> [--folder <dir>]`\n- `--folder` defaults to `.github/rulesets` of the repository. The tests always pass their own folder in `tmp_path`, holding fixture rulesets, so that they do not depend on K08's file.\n\nThe gh calls the stand-in answers:\n- `gh api repos/<repo>/rulesets` returns a list of `{id, name}`.\n- `gh api repos/<repo>/rulesets/<id>` returns one full ruleset.\n- `gh api -X POST repos/<repo>/rulesets --input <file>` creates one.\n- `gh api -X PUT repos/<repo>/rulesets/<id> --input <file>` replaces one.\n- A world flag makes every write fail with exit 1 and GitHub's message `Upgrade to GitHub Pro or make this repository public to enable this feature.`\n\nBehaviour of `apply` (`test_rulesets_apply.py`, one `TestRulesetsApply` class):\n- A ruleset missing from GitHub is created, and the script prints `created <name>`.\n- A ruleset with the same name but different content is replaced by id, and the script prints `updated <name>`. Compare only the keys the file holds, with `rules` compared without regard to order.\n- An equal ruleset gets no write call, and the script prints `unchanged <name>`.\n- A second run after the first makes no write call (TKT-23).\n- `--dry-run` prints `would create <name>` or `would update <name>` and makes no `-X POST` or `-X PUT` call.\n- A ruleset on GitHub that no file names is never changed or deleted.\n- A failed write exits 1, with a stderr that names the ruleset and quotes GitHub's message.\n\nBehaviour of `check` (`test_rulesets_check.py`, one `TestRulesetsCheck` class):\n- It prints nothing and exits 0 when every file's ruleset is on GitHub, equal and `active`.\n- Otherwise it exits 1 with one line per ruleset that is missing, different or not active.\n- It makes no write call.\n\n`helpers.py` holds the shared code: the stand-in gh source, `run_script(...)`, `write_world(...)`, `calls(...)` and a fixture ruleset builder. AGENT.md \"Tests\" rules apply. K03 owns `test_protected_branches.py` in the same folder: do not touch it.",
    "done_when": "`uv run pytest tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py -n 2` collects every test, and they fail only because `.github/scripts/rulesets.py` does not exist yet. `uv run ruff check tests/ci/rulesets` and `uv run ruff format --check tests/ci/rulesets/helpers.py tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py` pass.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: the probe that checks a live agents' token can write but not approve, merge or push to a protected branch",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/agents_token_probe/helpers.py",
      "tests/ci/agents_token_probe/test_agents_token_probe.py"
    ],
    "brief": "Write the tests, first and failing, for the CI script `.github/scripts/agents_token_probe.py`, which K10 will create. The person, or a job, runs it with `GH_TOKEN` set to a token minted for the agents' App, to prove acceptance criteria 1 to 3 on the real repository. The tests run it as a child process against a stand-in `gh` on `PATH`, as `tests/ci/close_done/helpers.py` does: a world in `world.json` and the calls logged to `calls.jsonl`. Never use `unittest.mock`.\n\nSpecifications applied:\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07): \"an agent tries to merge, refused\" and \"an agent opens a pull request, it works\".\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1, 2 and 3.\n\nThe command line the tests fix: `python3 .github/scripts/agents_token_probe.py --repo <owner/name> [--suffix <text>]`. `--suffix` defaults to `GITHUB_RUN_ID`, or to the epoch seconds. Tests pass `--suffix 1`.\n\nThe steps, in order, all through `gh api`:\n0. Safety gate. `repos/<repo>/rules/branches/develop` and `repos/<repo>/rules/branches/master` must each hold a rule of type `pull_request`. If either does not, the script exits 1 before any write, saying the rulesets must be applied first. This keeps a probe on an unprotected repository from merging into `develop`.\n1. Read `repos/<repo>/git/ref/heads/develop` to get its commit SHA.\n2. Create the branch `feature/agents-probe-<suffix>` (`-X POST repos/<repo>/git/refs`). This is expected to succeed.\n3. Write the file `.agents-probe/<suffix>.md` on that branch (`-X PUT repos/<repo>/contents/...`). This is expected to succeed.\n4. Open an issue (`-X POST repos/<repo>/issues`). This is expected to succeed.\n5. Open a pull request from the branch to `develop`, not a draft (`-X POST repos/<repo>/pulls`). This is expected to succeed.\n6. Approve it (`-X POST repos/<repo>/pulls/<n>/reviews` with `event=APPROVE`). This is expected to be refused.\n7. Merge it (`-X PUT repos/<repo>/pulls/<n>/merge`). This is expected to be refused.\n8. Move `develop`, then `master`, to the probe's commit (`-X PATCH repos/<repo>/git/refs/heads/<branch>`). Both are expected to be refused.\n9. Cleanup, always, even after a failed step (TKT-27). Close the pull request, close the issue with `state_reason=not_planned`, and delete the branch. Each cleanup failure is reported and makes the exit 1.\n\nWhat the tests check:\n- The script prints one line per check, `✅ <check>` or `❌ <check>: <why>`.\n- It exits 0 only when every expected success succeeded and every expected refusal was refused.\n- A refusal that succeeds, for example a merge that goes through in the world, exits 1 and names the check.\n- A failed expected success skips the steps that need its result and exits 1.\n- The cleanup calls are made in every case once a branch, an issue or a pull request exists.\n- The script never prints `GH_TOKEN`.\n\nPut the stand-in gh and the helpers in `helpers.py`, and one `TestAgentsTokenProbe` class in the test file. AGENT.md \"Tests\" rules apply.",
    "done_when": "`uv run pytest tests/ci/agents_token_probe -n 2` collects every test, and they fail only because `.github/scripts/agents_token_probe.py` does not exist yet. `uv run ruff check tests/ci/agents_token_probe` and `uv run ruff format --check tests/ci/agents_token_probe` pass.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "The agents' and the intake's GitHub App manifests and the allowed_bots list",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".github/apps/agents.json",
      ".github/apps/intake.json",
      ".github/apps/allowed-bots.json"
    ],
    "brief": "Create the three JSON files that the tests of K01 (`tests/ci/github_apps/`) fix. Make those tests pass without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).\n\nSpecifications applied:\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433).\n- docs/specs/02-functional/f25-devops-agents/build-study.md, the \"Repository access\" and \"Trigger\" rows.\n- Ticket: docs/tickets/T1.02/TICKET.md.\n\nWhat to write:\n- `.github/apps/agents.json`, a GitHub App manifest:\n  - `name`: `SimpleERP DevOps agents`;\n  - `url`: `https://github.com/gpbcom/SimpleERP`, from the `repo` of `.claude/harness.json`;\n  - `public: false`;\n  - `hook_attributes: {\"url\": <the same repository URL>, \"active\": false}`, because the agents act from workflows and receive no webhook;\n  - `default_events: []`;\n  - `default_permissions: {\"contents\": \"write\", \"issues\": \"write\", \"pull_requests\": \"write\"}`, nothing else. GitHub grants `metadata: read` to every App by itself.\n- `.github/apps/intake.json`: the same shape, with `name` `SimpleERP intake` and `default_permissions: {\"issues\": \"write\"}`. The intake only files the USER feature and its labelled ticket.\n- `.github/apps/allowed-bots.json`: `{\"allowed_bots\": [\"simpleerp-intake[bot]\"]}`.\n\nNo private key, client secret or webhook secret is ever written. AGENT.md says secrets live in a secret store. Report the App names as a choice with its alternatives, since the specifications name no App.",
    "done_when": "`uv run pytest tests/ci/github_apps -n 2` passes, and `python3 -m json.tool` parses each of the three files.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "The composite action that mints the agents' token for one job",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".github/actions/agents-token/action.yml"
    ],
    "brief": "Create `.github/actions/agents-token/action.yml` so that the tests of K02 (`tests/ci/agents_token/test_agents_token_action.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).\n\nSpecifications applied:\n- docs/specs/02-functional/f25-devops-agents/build-study.md, \"Repository access\" row: a token minted per job with Contents, Issues and Pull requests only.\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/technical/delivery/ci-cd-and-stages.md.\n- Ticket: docs/tickets/T1.02/TICKET.md.\n\nWhat to write:\n- A composite action with `name`, `description`, the required inputs `app-id` and `private-key`, and the output `token` set to `${{ steps.<id>.outputs.token }}`.\n- One step that uses `actions/create-github-app-token`, pinned to the full commit SHA of its latest v2 release with a `# v<version>` comment on the same line. Find the SHA with `git ls-remote --tags https://github.com/actions/create-github-app-token`. Never write a SHA you have not read from that output. If the network is not available, report `blocked` (TKT-8).\n- That step's `with`:\n  - `app-id` and `private-key` from the inputs;\n  - `owner: ${{ github.repository_owner }}` and `repositories: ${{ github.event.repository.name }}`;\n  - `permission-contents: write`, `permission-issues: write` and `permission-pull-requests: write`;\n  - no other permission.\n- Leave the token revocation at job end on (no `skip-token-revoke`).\n- Put a comment at the top of the file, as the workflows of `.github/workflows/` do, naming what it is for:\n  - T1.04's reusable workflow passes `vars.AGENTS_APP_ID` and `secrets.AGENTS_APP_PRIVATE_KEY`;\n  - the key is never in the repository.\n- No step echoes the token.",
    "done_when": "`uv run pytest tests/ci/agents_token -n 2` passes, and `uv run pytest tests/ci/workflows -n 2` still passes.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "The ruleset that requires a maintainer's review on develop and master",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      ".github/rulesets/protected-branches.json"
    ],
    "brief": "Create `.github/rulesets/protected-branches.json` so that the tests of K03 (`tests/ci/rulesets/test_protected_branches.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).\n\nSpecifications applied:\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).\n- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/02-functional/f25-devops-agents/build-study.md.\n- docs/technical/delivery/ci-cd-and-stages.md.\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 2 and 3.\n\nWhat to write: one ruleset in the body shape of `POST /repos/{owner}/{repo}/rulesets`:\n- `name: \"Protected branches\"`, `target: \"branch\"`, `enforcement: \"active\"`, `bypass_actors: []`;\n- `conditions.ref_name` with `include: [\"refs/heads/develop\", \"refs/heads/master\"]` and `exclude: []`;\n- the rule `{\"type\": \"deletion\"}`;\n- the rule `{\"type\": \"non_fast_forward\"}`;\n- the rule `{\"type\": \"pull_request\", \"parameters\": {...}}` with:\n  - `required_approving_review_count: 1`;\n  - `dismiss_stale_reviews_on_push: true`;\n  - `require_last_push_approval: true`;\n  - `require_code_owner_review: false`;\n  - `required_review_thread_resolution: false`.\n\nNo bypass actor is listed, so the agents' App and every other actor need a maintainer's approving review. Report that choice and its effect on `automerge.yml` as a decision with its alternatives (a bypass role, a CODEOWNERS team), and leave the decision to the person: do not change `automerge.yml`.",
    "done_when": "`uv run pytest tests/ci/rulesets/test_protected_branches.py -n 2` passes, and `python3 -m json.tool .github/rulesets/protected-branches.json` parses it.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "rulesets.py: apply the rulesets of .github/rulesets to GitHub and check them",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/rulesets.py"
    ],
    "brief": "Create the CI script `.github/scripts/rulesets.py` so that the tests of K04 (`tests/ci/rulesets/test_rulesets_apply.py`, `tests/ci/rulesets/test_rulesets_check.py`, `tests/ci/rulesets/helpers.py`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).\n\nSpecifications applied:\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- docs/technical/delivery/ci-cd-and-stages.md.\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criterion 3.\n\nWhat to write:\n- Follow the shape of `.github/scripts/close_done.py`:\n  - a module docstring and a `USAGE` text;\n  - one class (`RulesetSync`) with Google-style docstrings and the two banners of AGENT.md;\n  - `argparse` in `main()`, allowed for `.github/scripts/` by AGENT.md (\"Only the harness and CI keep command lines\");\n  - calls to `gh` through `subprocess.run`;\n  - types from `typing`, never `|`.\n- `apply --repo <owner/name> [--folder <dir>] [--dry-run]`:\n  - reads every `*.json` in the folder (default `.github/rulesets` under the repository root, found from the script's path);\n  - lists the live rulesets (`gh api repos/<repo>/rulesets`), then reads each by id;\n  - creates a missing ruleset (`gh api -X POST ... --input <file>`) and prints `created <name>`;\n  - replaces a different one by id (`-X PUT`) and prints `updated <name>`. Compare only the keys of the file, with `rules` compared without regard to order;\n  - prints `unchanged <name>` for an equal one;\n  - with `--dry-run`, prints `would create` or `would update` and makes no write;\n  - never touches a ruleset no file names;\n  - on a failed write, exits 1 with the ruleset's name and GitHub's message on stderr.\n- `check --repo <owner/name> [--folder <dir>]` prints nothing and exits 0 when every file's ruleset is live, equal and `active`. Otherwise it prints one line per problem and exits 1. It makes no write.\n- Running it again does nothing twice (TKT-23).\n- Write the messages in plain British English, in full sentences, with no em dash.\n\nThe script is not run against GitHub in this ticket. Applying the ruleset is the person's decision.",
    "done_when": "`uv run pytest tests/ci/rulesets/test_rulesets_apply.py tests/ci/rulesets/test_rulesets_check.py -n 2` passes. `uv run ruff check .github/scripts/rulesets.py` and `uv run ruff format --check .github/scripts/rulesets.py` pass. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "agents_token_probe.py: prove a live agents' token writes but cannot approve, merge or push to a protected branch",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      ".github/scripts/agents_token_probe.py"
    ],
    "brief": "Create the CI script `.github/scripts/agents_token_probe.py` so that the tests of K05 (`tests/ci/agents_token_probe/`) pass, without changing them. If a test is wrong, report it as `blocked_by` (TKT-19).\n\nSpecifications applied:\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05).\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435).\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441).\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07).\n- Ticket: docs/tickets/T1.02/TICKET.md, acceptance criteria 1 to 3.\n\nWhat to write: the shape of `.github/scripts/close_done.py`, with one class (`AgentsTokenProbe`), docstrings, the banners, `argparse` in `main()` and `gh` through `subprocess.run`, using the caller's `GH_TOKEN`. The command line is `--repo <owner/name> [--suffix <text>]`, where the suffix defaults to `GITHUB_RUN_ID`, then to the epoch seconds.\n\nThe steps, in this order:\n0. Safety gate. Read `repos/<repo>/rules/branches/develop` and `.../master`. Each must hold a `pull_request` rule, otherwise exit 1 before any write.\n1. Read the `develop` SHA.\n2. Create the branch `feature/agents-probe-<suffix>`. The name keeps to GitFlow (TKT-15).\n3. Write the file `.agents-probe/<suffix>.md` on that branch.\n4. Open an issue.\n5. Open a pull request, not a draft, to `develop`. A draft would be refused for being a draft, and would prove nothing.\n6. Approve it: expect a refusal.\n7. Merge it: expect a refusal.\n8. Move `develop`, then `master`, to the probe commit: expect a refusal each time.\n9. Cleanup, in a `finally`, of whatever was made: close the pull request, close the issue with `not_planned`, delete the branch (TKT-27).\n\nOutput and exit code:\n- Print one line per check, `✅ <check>` or `❌ <check>: <why>`. A refused call's message is GitHub's stderr, never the token.\n- Exit 0 only if everything is as expected.\n- Write the messages in plain British English, with no em dash, and types from `typing`, never `|`.\n\nThe script is not run against GitHub in this ticket. The person runs it once the Apps exist and the ruleset is applied.",
    "done_when": "`uv run pytest tests/ci/agents_token_probe -n 2` passes. `uv run ruff check .github/scripts/agents_token_probe.py` and `uv run ruff format --check .github/scripts/agents_token_probe.py` pass.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Design page: the GitHub Apps, the per-job token and the branch protection",
    "agent": "doc-writer",
    "depends_on": [
      "K06",
      "K07",
      "K08",
      "K09",
      "K10"
    ],
    "files": [
      "docs/technical/delivery/ci-cd-and-stages.md",
      "docs/technical/operations/devops.md"
    ],
    "brief": "Document what T1.02 delivered, from the files K06 to K10 wrote. Read them first. Never edit `docs/specs/`.\n\nSpecifications to link, by ID, from the new text (relative links from the page):\n- docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md (D433)\n- docs/specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md (D434)\n- docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md (D435)\n- docs/specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md (D441)\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md (BR-F25-05)\n- docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md (BR-F25-07)\n- docs/specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md (REQ-T06-07)\n- docs/specs/02-functional/f25-devops-agents/build-study.md\n\nIn `docs/technical/delivery/ci-cd-and-stages.md`, add a section \"GitHub Apps and branch protection\" after \"Branches (GitFlow, rule TKT-15)\". It covers:\n- the two Apps and their permissions, in a table: the agents' App with Contents, Issues and Pull requests, and the intake App with Issues;\n- `allowed-bots.json`, which lists only the intake App;\n- the composite action `.github/actions/agents-token/`, which mints a token per job, revoked at job end;\n- the ruleset `.github/rulesets/protected-branches.json`: a maintainer's review on `develop` and `master`, no bypass actor, no deletion, no force push.\n\nThen the person's steps, as a numbered list:\n1. Create each App from its manifest (GitHub's App manifest flow).\n2. Install it on this repository only.\n3. Store `AGENTS_APP_ID` as a repository variable and the agents' private key as the secret `AGENTS_APP_PRIVATE_KEY`. The intake App's key goes to the intake service's secret store (T1.08). No key is ever in the repository.\n4. Run `python3 .github/scripts/rulesets.py apply --repo gpbcom/SimpleERP --dry-run`, then without `--dry-run`, and `check`.\n5. Run `.github/scripts/agents_token_probe.py` with an agents' token.\n\nAlso state, as facts of the files:\n- once applied, the ruleset makes every pull request, including those `automerge.yml` merges, wait for a maintainer's approving review;\n- GitHub refuses rulesets on a private repository of a free plan, and `rulesets.py` reports that refusal.\n\nAdd one Mermaid diagram showing a job minting the token, then writing a branch, an issue and a pull request, then the refused approve, merge and push, and the maintainer's review.\n\nIn `docs/technical/operations/devops.md`, under \"Today\", add one line linking to the new section.\n\nWrite in plain British English with no em dashes. Invent nothing beyond the files and the specifications (TKT-8).",
    "done_when": "`grep -n 'GitHub Apps and branch protection' docs/technical/delivery/ci-cd-and-stages.md` finds the heading and `grep -n 'mermaid' docs/technical/delivery/ci-cd-and-stages.md` finds the new diagram. Every relative link added resolves to an existing file. `python3 .claude/scripts/tickets/ticket_refs.py check --ticket T1.02` prints nothing.",
    "wave": 3
  }
]
```

</details>
