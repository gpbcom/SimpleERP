# T1.02: GitHub Apps and branch protection

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Versions the manifests of two GitHub Apps: the agents' App (Contents, Issues and Pull requests in write, no webhook) and the intake App (Issues in write only).
- Lists the intake App as the only bot allowed to start a workflow, and a test makes every future Claude Code action step use that list.
- Gives a composite action that mints a per-job installation token for the agents, scoped to this repository.
- Versions a ruleset for `develop` and `master` that requires one approving review and blocks deletion and force-push, with a script to apply and check it, and a probe that proves a live agents' token can write but not approve, merge or move a protected branch.

## ⚙️ How it works

1. **App manifests:** the agents' App asks for three write permissions and no event, in [`.github/apps/agents.json:10-14`](../../../.github/apps/agents.json#L10-L14). The intake App asks for `issues` only, in [`.github/apps/intake.json:10-12`](../../../.github/apps/intake.json#L10-L12). Both keep the webhook inactive ([`.github/apps/agents.json:5-8`](../../../.github/apps/agents.json#L5-L8)) and hold no secret.
2. **Allowed bots:** [`.github/apps/allowed-bots.json:2-4`](../../../.github/apps/allowed-bots.json#L2-L4) names `simpleerp-intake[bot]` alone. Its bot login is derived from the manifest name by [`tests/ci/github_apps/helpers.py:37`](../../../tests/ci/github_apps/helpers.py#L37).
3. **Token minting:** a job calls the composite action, which runs `actions/create-github-app-token` pinned by SHA, in [`.github/actions/agents-token/action.yml:26`](../../../.github/actions/agents-token/action.yml#L26). It takes the App ID and private key as inputs ([lines 9-15](../../../.github/actions/agents-token/action.yml#L9-L15)), scopes the token to this repository ([line 31](../../../.github/actions/agents-token/action.yml#L31)), asks for the three write permissions ([lines 32-34](../../../.github/actions/agents-token/action.yml#L32-L34)) and exposes it as output ([lines 17-20](../../../.github/actions/agents-token/action.yml#L17-L20)). The token is revoked at job end, the action's default.
4. **Ruleset:** [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json) targets `refs/heads/develop` and `refs/heads/master` ([line 8](../../../.github/rulesets/protected-branches.json#L8)), blocks deletion and non-fast-forward ([lines 13-14](../../../.github/rulesets/protected-branches.json#L13-L14)) and requires one approving review, with last-push approval and stale reviews dismissed ([lines 15-24](../../../.github/rulesets/protected-branches.json#L15-L24)). `bypass_actors` is empty ([line 5](../../../.github/rulesets/protected-branches.json#L5)).
5. **Applying the ruleset:** `rulesets.py apply` reads each file of the folder, lists the live rulesets and reads each by id ([`.github/scripts/rulesets.py:78`](../../../.github/scripts/rulesets.py#L78)), compares them ([`:112`](../../../.github/scripts/rulesets.py#L112)) and creates or replaces only what differs, sending the file itself with `--input` ([`:119`](../../../.github/scripts/rulesets.py#L119)). Run again, it changes nothing. `check` reports each ruleset as missing, not active or different ([`:153`](../../../.github/scripts/rulesets.py#L153)). The commands are chosen in [`main`](../../../.github/scripts/rulesets.py#L175).
6. **Probe:** [`.github/scripts/agents_token_probe.py:229`](../../../.github/scripts/agents_token_probe.py#L229) first checks that both branches hold a pull request rule ([line 111](../../../.github/scripts/agents_token_probe.py#L111)) and writes nothing otherwise. It then creates a branch, an issue and a pull request ([line 174](../../../.github/scripts/agents_token_probe.py#L174)), tries to approve, merge and move `develop` and `master`, each of which must be refused ([line 209](../../../.github/scripts/agents_token_probe.py#L209)), and always cleans up in a `finally` ([line 144](../../../.github/scripts/agents_token_probe.py#L144)). Its `gh` calls hide the token in messages ([line 79](../../../.github/scripts/agents_token_probe.py#L79)).
7. **Documentation:** the page [`docs/technical/delivery/ci-cd-and-stages.md:42-108`](../../../docs/technical/delivery/ci-cd-and-stages.md#L42-L108) describes the Apps, the token flow and the ruleset, and [`docs/technical/operations/devops.md:8-10`](../../../docs/technical/operations/devops.md#L8-L10) points to it.

```mermaid
sequenceDiagram
    participant J as Job
    participant A as agents-token action
    participant G as GitHub
    J->>A: app-id, private-key
    A->>G: mint token (contents, issues, pull requests: write)
    G-->>J: token for this job
    J->>G: write branch, issue, pull request (accepted)
    J->>G: approve, merge, move develop or master (refused)
    G-->>J: token revoked at job end
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.github/actions/agents-token/action.yml`](../../../.github/actions/agents-token/action.yml) | Added | [1-34](../../../.github/actions/agents-token/action.yml#L1) | +34 | −0 |
| [`.github/apps/agents.json`](../../../.github/apps/agents.json) | Added | [1-15](../../../.github/apps/agents.json#L1) | +15 | −0 |
| [`.github/apps/allowed-bots.json`](../../../.github/apps/allowed-bots.json) | Added | [1-5](../../../.github/apps/allowed-bots.json#L1) | +5 | −0 |
| [`.github/apps/intake.json`](../../../.github/apps/intake.json) | Added | [1-13](../../../.github/apps/intake.json#L1) | +13 | −0 |
| [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json) | Added | [1-26](../../../.github/rulesets/protected-branches.json#L1) | +26 | −0 |
| [`.github/scripts/agents_token_probe.py`](../../../.github/scripts/agents_token_probe.py) | Added | [1-260](../../../.github/scripts/agents_token_probe.py#L1) | +260 | −0 |
| [`.github/scripts/rulesets.py`](../../../.github/scripts/rulesets.py) | Added | [1-188](../../../.github/scripts/rulesets.py#L1) | +188 | −0 |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | Modified | [42-108](../../../docs/technical/delivery/ci-cd-and-stages.md#L42) | +67 | −0 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [8-10](../../../docs/technical/operations/devops.md#L8) | +3 | −1 |
| [`tests/ci/agents_token/test_agents_token_action.py`](../../../tests/ci/agents_token/test_agents_token_action.py) | Added | [1-113](../../../tests/ci/agents_token/test_agents_token_action.py#L1) | +113 | −0 |
| [`tests/ci/agents_token_probe/helpers.py`](../../../tests/ci/agents_token_probe/helpers.py) | Added | [1-141](../../../tests/ci/agents_token_probe/helpers.py#L1) | +141 | −0 |
| [`tests/ci/agents_token_probe/test_agents_token_probe.py`](../../../tests/ci/agents_token_probe/test_agents_token_probe.py) | Added | [1-179](../../../tests/ci/agents_token_probe/test_agents_token_probe.py#L1) | +179 | −0 |
| [`tests/ci/github_apps/helpers.py`](../../../tests/ci/github_apps/helpers.py) | Added | [1-49](../../../tests/ci/github_apps/helpers.py#L1) | +49 | −0 |
| [`tests/ci/github_apps/test_allowed_bots.py`](../../../tests/ci/github_apps/test_allowed_bots.py) | Added | [1-35](../../../tests/ci/github_apps/test_allowed_bots.py#L1) | +35 | −0 |
| [`tests/ci/github_apps/test_app_manifests.py`](../../../tests/ci/github_apps/test_app_manifests.py) | Added | [1-53](../../../tests/ci/github_apps/test_app_manifests.py#L1) | +53 | −0 |
| [`tests/ci/rulesets/helpers.py`](../../../tests/ci/rulesets/helpers.py) | Added | [1-133](../../../tests/ci/rulesets/helpers.py#L1) | +133 | −0 |
| [`tests/ci/rulesets/test_protected_branches.py`](../../../tests/ci/rulesets/test_protected_branches.py) | Added | [1-64](../../../tests/ci/rulesets/test_protected_branches.py#L1) | +64 | −0 |
| [`tests/ci/rulesets/test_rulesets_apply.py`](../../../tests/ci/rulesets/test_rulesets_apply.py) | Added | [1-118](../../../tests/ci/rulesets/test_rulesets_apply.py#L1) | +118 | −0 |
| [`tests/ci/rulesets/test_rulesets_check.py`](../../../tests/ci/rulesets/test_rulesets_check.py) | Added | [1-75](../../../tests/ci/rulesets/test_rulesets_check.py#L1) | +75 | −0 |
| **19 files** | | | **+1571** | **−1** |
<!-- /changes -->

- [`.github/apps/`](../../../.github/apps/agents.json): `agents.json`, `intake.json` and `allowed-bots.json`, the two manifests and the bot list. No specification names an App, so the names are the brief's.
- [`.github/actions/agents-token/action.yml`](../../../.github/actions/agents-token/action.yml), lines [`25-34`](../../../.github/actions/agents-token/action.yml#L25-L34): the single minting step, least privilege.
- [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json): the review rule for `develop` and `master`.
- [`.github/scripts/rulesets.py`](../../../.github/scripts/rulesets.py): the `RulesetSync` class with `apply` and `check`.
- [`.github/scripts/agents_token_probe.py`](../../../.github/scripts/agents_token_probe.py): the live proof of AC 1 and 2.
- [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), lines [`42-108`](../../../docs/technical/delivery/ci-cd-and-stages.md#L42-L108), and [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), lines [`8-10`](../../../docs/technical/operations/devops.md#L8-L10): the new section and its pointer.
- [`tests/ci/github_apps/`](../../../tests/ci/github_apps/test_app_manifests.py): manifest and allowed-bots tests, with the recursive secret-key scan at [`helpers.py:40`](../../../tests/ci/github_apps/helpers.py#L40).
- [`tests/ci/agents_token/test_agents_token_action.py`](../../../tests/ci/agents_token/test_agents_token_action.py): the action's shape, pinning and permissions.
- [`tests/ci/rulesets/`](../../../tests/ci/rulesets/helpers.py): the ruleset file, `apply` and `check` against a stateful stand-in `gh` ([`helpers.py:96`](../../../tests/ci/rulesets/helpers.py#L96)).
- [`tests/ci/agents_token_probe/`](../../../tests/ci/agents_token_probe/helpers.py): the probe against a stand-in `gh` driven by a world file ([`helpers.py:97`](../../../tests/ci/agents_token_probe/helpers.py#L97)).

## 🧪 How to test it

```bash
uv run pytest tests/ci/github_apps -n 2
uv run pytest tests/ci/agents_token -n 2
uv run pytest tests/ci/rulesets -n 2
uv run pytest tests/ci/agents_token_probe -n 2
python3 .github/scripts/rulesets.py check --repo gpbcom/SimpleERP
```

The pytest runs use a stand-in `gh`. The last command and a live run of the probe need a logged-in `gh` and are the person's step.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 1813 passed, 3 skipped.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): no issues found in 486 source files.
- [ticket references](tests-evidences/ticket-refs.txt) and [structure with open tickets](tests-evidences/structure-with-open-tickets.txt): clean.
- [plan view](tests-evidences/plan-view.txt): the plan is up to date.

## 📝 Assumptions accepted

- K01: webhook off, no event and no secret are tested per manifest. The `allowed_bots` test of the Claude Code action passes vacuously until T1.04 adds the step.
- K01: `hook_attributes` is required with `active` false, since the Apps receive no webhook.
- K02: the output test reads the minting step's own id. A missing `skip-token-revoke` counts as revoked, the action's default. The no-secret-printing test is a heuristic, and the action has no run step.
- K03: the repository root is `parents[3]`, malformed JSON surfaces as a test failure, and other `pull_request` parameters are unconstrained.
- K04, K05: the stand-in `gh` shapes and the stateful world, real subprocesses and no mocks. GitHub-only keys are ignored at the top level.
- K06: the App names come from the brief, the bot login is derived from the slug, and the webhook URL repeats the repository URL while the hook is inactive.
- K07: `actions/create-github-app-token` is pinned to v2.2.2 (`fee1f7d6`), step id `mint`, under DEP-4.
- K08: no bypass actor, so automerge merges wait for an approving review. This is left to the person.
- K09: one check line per ruleset in the order missing, not active, different; only the `rules` lists are compared without order.
- K10: the probe script was re-applied from the first attempt's hand-off patch and was not run against GitHub.
- K11: the links on the page were checked by reading, not by script.
- K08 changed nothing for the relayed `/issue-run P1` message (TKT-19).

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json), [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md), [`tests/ci/rulesets/test_protected_branches.py`](../../../tests/ci/rulesets/test_protected_branches.py) | The rule counts one approval from anyone with write access, so the agents' App could approve a pull request it did not author. Its own are safe, since GitHub refuses an author's approval and `require_last_push_approval` is true. Limit approvals with a CODEOWNERS file and `require_code_owner_review` true, or required reviewers, then fix the page's "approval from a maintainer" wording and its Mermaid refusal line. |
| [`.github/scripts/rulesets.py`](../../../.github/scripts/rulesets.py), [`tests/ci/rulesets/helpers.py`](../../../tests/ci/rulesets/helpers.py), [`tests/ci/rulesets/test_rulesets_check.py`](../../../tests/ci/rulesets/test_rulesets_check.py) | `_equal` compares the file's top-level keys but each `rules` entry in full. GitHub adds parameters such as `allowed_merge_methods`, so `check` would always exit 1 and `apply` would PUT every run. Compare each rule's parameters by the file's keys, or write them in the file (`allowed_merge_methods: ["merge"]` also holds TKT-15). Add a stand-in case with extra parameters. |
| [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json), [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | With `bypass_actors` empty, every automerge pull request (tickets, release, way back) waits for a person's approval, against TKT-26, and GitHub refuses rulesets on a free private repository. Nothing applies the ruleset by itself. Choose between changing TKT-15, TKT-26 and TKT-28, adding a bypass role, or keeping it unapplied, and record the choice on the page. |
| [`.github/rulesets/protected-branches.json`](../../../.github/rulesets/protected-branches.json) | Contents write lets the agents' token create `release/**` and `hotfix/**` branches, and a push there starts the qa stage. Consider a second ruleset restricting creation of `release/**`, `hotfix/**` and `v*` tags to maintainers. |
| [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) | The page says the list holds a bot "allowed to open issues". It names the bots whose actions may start the Claude Code action's workflow (AC4), read by T1.04's workflow. Reword it. |
