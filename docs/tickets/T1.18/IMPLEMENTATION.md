# T1.18: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Agents never merge, deploy or open the pull request themselves, and a maintainer alone merges ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [D435](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)).
- Every created issue carries `needs-maintainer-approval` and stays in Backlog until a maintainer removes the label ([BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)).
- The spec pull request touches `docs/specs/` only ([UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md)).
- The five acceptance criteria of [TICKET.md](TICKET.md), among them criterion 5: a maintainer's label removal and move to Ready must stand after a re-run.
- Harness code follows [`AGENT.md`](../../../AGENT.md) "Harness code" (TKT-33), and workflows are covered by [`tests/ci/workflows/test_workflow_security.py`](../../../tests/ci/workflows/test_workflow_security.py).
- The existing reusable agent workflow [`agent.yml`](../../../.github/workflows/agent.yml) of T1.04 is the way agents run in the CI.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the agent's spec edits reach a branch | Artifact, then an App token with `contents: write` in the open job | `use_commit_signing` with `mcp__github_file_ops__commit_files`, or git Bash for the agent | An extra step; the artifact is a whole folder, not a patch |
| [D2](#d2) | Who may start the paid planning agent | `author_association` guard in the job `if:` | Refuse later in the script | A CONTRIBUTOR maintainer is refused |
| [D3](#d3) | Where the project token lives | Constructor argument, read from the environment in the command only | Read `os.environ` inside the board or the reader | One more constructor parameter |
| [D4](#d4) | Whether the token is optional on `graphql` | Required parameter | Optional, falling back to `GH_TOKEN` | Callers must always pass it |
| [D5](#d5) | Where the empty-token refusal sits | First statement of `create` | In the command, or after the board file is read | None of note |
| [D6](#d6) | How the stand-in `gh` records the token | A separate `tokens.jsonl` | A token field in each `calls.jsonl` entry | A second file to align by line |
| [D7](#d7) | Who creates the issues | A script reading a marked JSON draft | The agent creates them | A comment parser to maintain |
| [D8](#d8) | How the draft reaches the script | The agent posts a marked comment | A JSON artifact | Needs the GitHub MCP server on the runner |
| [D9](#d9) | How a re-run finds earlier issues | Markers in issue bodies, searched among `SPECS` issues | Search without the label filter | Depends on the `SPECS` label staying |
| [D10](#d10) | How `agent.yml` gives one caller an extra tool | New `extra_allowed_tools` input | Add the tool to the shared list | One more input on a shared workflow |
| [D11](#d11) | Shape of the scripts | Thin command files and classes in `erp_ci` | One script file with its class | Several small files |

## <a id="d1"></a>D1: How the agent's spec edits reach a branch

**Chosen:** the draft job hands `docs/specs/` over as an artifact, and the open job pushes with an App token over an authenticated HTTPS URL built from env values · **Where:** [`spec-pull-request.yml:57-86`](../../../.github/workflows/spec-pull-request.yml#L57-L86) · **Source:** FIX-K07+K03+K08+K04 (review round 1)

| Option | For | Against |
| --- | --- | --- |
| ✅ Artifact, then push in the open job | The agent keeps no write right (D435). Only the open job holds `contents: write`, and the push step commits only `docs/specs/`. It follows the artifact hand-off that `feature-study` already uses | An extra step. The artifact is the whole folder, not a patch |
| `use_commit_signing` with `mcp__github_file_ops__commit_files` | The agent commits itself | The agent would hold write access to the repository |
| Git Bash for the draft job | Simplest to write | The agent would run git with write rights and a wider Bash than the agreed set |

**Trade-off:** one extra step and a folder-wide artifact, in exchange for an agent that cannot write to the repository.

**Revisit when:** the follow-ups on the push step are done: a re-run and a no-change run need handling, and a patch could replace the folder.

## <a id="d2"></a>D2: Who may start the paid planning agent

**Chosen:** the review author association is limited to OWNER, MEMBER and COLLABORATOR in the draft job's `if:` · **Where:** [`specs-feature.yml:14-18`](../../../.github/workflows/specs-feature.yml#L14-L18) · **Source:** FIX-K07+K03+K08+K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Guard in the job `if:` | The refusal comes before the agent runs, so an outsider's Approve review on a public repository costs nothing | A maintainer whose association is CONTRIBUTOR is refused |
| Refuse later in the script | One place for the maintainer rule, which already reads collaborator permissions | The paid agent would already have run |

**Trade-off:** a possible wrongful refusal against a paid run started by anyone.

**Revisit when:** a maintainer is found with another association.

## <a id="d3"></a>D3: Where the project token lives

**Chosen:** `project_token` is a constructor argument of [`SpecsFeatureCreator`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L30) and [`FeatureBoard`](../../../.github/scripts/erp_ci/specs/feature/feature_board.py#L38), read from the environment only in [`specs_feature_command.py:65`](../../../.github/scripts/erp_ci/specs/feature/commands/specs_feature_command.py#L65) · **Source:** FIX-K06+K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Constructor argument | Environment access stays in the command, as `approval_guard_command` does. Tests build the classes with a token | One more constructor parameter |
| Read `os.environ` inside the board or the reader | Fewer parameters | Environment reads spread into classes, against the rule that only commands read the process environment (TKT-33) |

**Trade-off:** a longer signature for one place that reads the environment.

**Revisit when:** a third token or secret enters the script.

## <a id="d4"></a>D4: Whether the token is optional on `graphql`

**Chosen:** required `token` parameter · **Where:** [`feature_draft_reader.py:176`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L176) · **Source:** FIX-K06+K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Required | A call to the project board cannot silently use `GITHUB_TOKEN`, which cannot reach Projects v2 | Every caller passes it |
| Optional | Shorter calls | A forgotten token would fall back to `GH_TOKEN` and fail late or act with the wrong right |

**Trade-off:** one argument at each call, for no silent fallback.

**Revisit when:** another call needs a separate token.

## <a id="d5"></a>D5: Where the empty-token refusal sits

**Chosen:** the first statement of `SpecsFeatureCreator.create` · **Where:** [`specs_feature_creator.py:58`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L58) · **Source:** FIX-K06+K02

| Option | For | Against |
| --- | --- | --- |
| ✅ First statement of `create` | All refusals stay `SECiError` through the existing exit-1 path, and nothing is read or created before it | None found |
| Check in the command before building the creator | Fails earlier | A second refusal path outside the creator |
| Check after the board file is loaded | Groups it with the board | Issues' reading would already have started |

**Trade-off:** none worth naming.

**Revisit when:** more tokens need the same check.

## <a id="d6"></a>D6: How the stand-in `gh` records the token

**Chosen:** `GH_TOKEN` goes to `tokens.jsonl`, read by `call_tokens` and aligned by line with `calls.jsonl` · **Where:** [`tests/ci/specs_feature/helpers.py`](../../../tests/ci/specs_feature/helpers.py) · **Source:** FIX-K06+K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Separate file | The shape of `Calls`, which many tests use, stays unchanged | Two files to keep aligned |
| Token in each `calls.jsonl` entry | One file | Every test reading `Calls` would change |

**Trade-off:** alignment by line against a stable shape.

**Revisit when:** the tests that read `Calls` are rewritten anyway.

## <a id="d7"></a>D7: Who creates the issues

**Chosen:** a script creates the issues from a marked JSON draft · **Where:** [`specs_feature_creator.py:47`](../../../.github/scripts/erp_ci/specs/feature/specs_feature_creator.py#L47) · **Source:** PLAN.md assumptions

| Option | For | Against |
| --- | --- | --- |
| ✅ Script | The label, the sub-issues and Backlog are enforced in code and tested, not trusted to a prompt (BR-F25-07, D434) | A draft parser to maintain |
| The agent creates the issues | No parser | The approval label and Backlog would rest on the prompt, and the agent would hold issue write rights |

**Trade-off:** a parser against enforcement that a test can check.

**Revisit when:** the issue format is specified by GIT-10, which the plan says is not in the repository.

## <a id="d8"></a>D8: How the draft reaches the script

**Chosen:** the agent posts one marked comment, read by the script · **Where:** [`specs-feature.yml:28-37`](../../../.github/workflows/specs-feature.yml#L28-L37) · **Source:** PLAN.md assumptions, review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ Marked comment | The comment is visible to the maintainer on the pull request | Needs `mcp__github__add_issue_comment`, so the GitHub MCP server, which runs in Docker and may be missing on the runner pods. Needs the `--author` check |
| `specs-feature-draft.json` as an artifact | No comment write by the agent, no `--author` check | Not visible on the pull request |

**Trade-off:** visibility against a dependency on the MCP server. Open point: whether the runner pods have it is not known.

**Revisit when:** the first run on the runner pods fails to post the comment.

## <a id="d9"></a>D9: How a re-run finds earlier issues

**Chosen:** markers in issue bodies, searched among issues labelled `SPECS` · **Where:** [`feature_draft_reader.py:293`](../../../.github/scripts/erp_ci/specs/feature/feature_draft_reader.py#L293) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Markers within `SPECS` issues | A small query, and a re-run creates only what is missing without touching existing issues (criterion 5) | If someone removes `SPECS`, a re-run creates everything again |
| Search by marker without the label filter | Survives a label removal | Heavier search over all issues |

**Trade-off:** a dependency on the `SPECS` label for a smaller query.

**Revisit when:** the follow-up on this is taken.

## <a id="d10"></a>D10: How `agent.yml` gives one caller an extra tool

**Chosen:** an `extra_allowed_tools` input appended to the agreed set · **Where:** [`agent.yml`](../../../.github/workflows/agent.yml) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Input per caller | Only `specs-feature.yml` gets the comment tool | A shared workflow gains an input, with tests of the new step |
| Add the tool to the shared list | No input | Every agent job would be able to comment |

**Trade-off:** a wider interface for a narrower tool set.

**Revisit when:** the JSON artifact of D8 is adopted, which removes the need.

## <a id="d11"></a>D11: Shape of the scripts

**Chosen:** thin command files at their paths, with classes in `erp_ci`, one per file · **Where:** [`specs_feature.py`](../../../.github/scripts/specs/specs_feature.py), [`spec_pull_request.py`](../../../.github/scripts/specs/spec_pull_request.py) · **Source:** plan change approved by the person (TKT-11)

| Option | For | Against |
| --- | --- | --- |
| ✅ Thin command and `erp_ci` classes | Follows TKT-33 and is judged by `tests/conventions/` | Several small files |
| One script file with one class, as `close_done.py` | The first shape of the plan | Not allowed for new harness code by TKT-33 |

**Trade-off:** more files for conformity to [`AGENT.md`](../../../AGENT.md).

**Revisit when:** TKT-33 changes.

## 📝 Assumptions behind the choices

- No design page is named, so devops.md is linked as Proposed: supports [D1](#d1) and [D8](#d8).
- Workflow names and the issue format are settled from the T1.04 workflows: supports [D7](#d7) and [D10](#d10).
- Criterion 4 is read as "the USER feature links the SPECS feature": supports [D7](#d7).
