# T1.23: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A maintainer's comment starts a revision on the same branch, and anyone else's starts nothing (criteria 1 and 2 of [TICKET.md](TICKET.md)).
- An approval or refusal names who gave it and when, and a refusal stays public (criteria 3 and 4, [BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)).
- An agent never merges or deploys ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)).
- The agents run through the reusable [`agent.yml`](../../../.github/workflows/agent.yml) ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)).
- The harness code follows [`AGENT.md`](../../../AGENT.md): classes in `erp_ci`, thin command files.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the branch reaches the agent | A `ref` input of `agent.yml` | The branch named in the stable prompt | One more input on a shared workflow |
| [D2](#d2) | Secrets given to the revise job | Only the App private key | `secrets: inherit` | A new secret of `agent.yml` is added by hand |
| [D3](#d3) | Git tools of the revising agent | Status, diff, add, commit, push | `Bash(git:*)`, or the prompt alone | The push is limited by the prompt, not by the tool list |
| [D4](#d4) | Choice of the report outcome | Shell in the step | A GitHub expression in `env` | A few more lines of shell |
| [D5](#d5) | Place of the docs row and paragraph | Beside the other agent workflows | At the end of the table and section | A larger diff in the middle of the table |

## <a id="d1"></a>D1: How the branch reaches the agent

**Chosen:** a new optional `ref` input · **Where:** [`.github/workflows/agent.yml:47-51`](../../../.github/workflows/agent.yml#L47-L51), [`.github/workflows/agent.yml:126`](../../../.github/workflows/agent.yml#L126), [`.github/workflows/revisions.yml:97`](../../../.github/workflows/revisions.yml#L97) · **Source:** task K08

| Option | For | Against |
| --- | --- | --- |
| ✅ `ref` input | The agent starts on the right branch. An empty value keeps the default checkout, so other callers are unaffected | The shared workflow gains an input |
| Branch in `stable_prompt`, the agent checks it out | No change to `agent.yml` | The agent would need a git tool to switch branch, and it could start on the wrong one |

**Trade-off:** one more optional input on the shared workflow, for a branch that is certain at the start.

**Revisit when:** `agent.yml` gets other callers that need a branch, which could then share the input.

## <a id="d2"></a>D2: Secrets given to the revise job

**Chosen:** an explicit map with `AGENTS_APP_PRIVATE_KEY` only, and `contents: read` plus `id-token: write` · **Where:** [`.github/workflows/revisions.yml:92-94`](../../../.github/workflows/revisions.yml#L92-L94), [`.github/workflows/revisions.yml:110-111`](../../../.github/workflows/revisions.yml#L110-L111) · **Source:** FIX-K08+K03, review round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Explicit map | Least privilege, and matches the other callers of `agent.yml` | A secret `agent.yml` adds later must be added by hand |
| `secrets: inherit` | Nothing to maintain | Passes every repository secret to a job that runs on a comment |

**Trade-off:** a manual step when `agent.yml` needs a new secret, against a smaller blast radius.

**Revisit when:** `agent.yml` needs several more secrets.

## <a id="d3"></a>D3: Git tools of the revising agent

**Chosen:** git status, diff, add, commit and push through `extra_allowed_tools`, and the branch named in the stable prompt · **Where:** [`.github/workflows/revisions.yml:98-101`](../../../.github/workflows/revisions.yml#L98-L101), [`.github/workflows/revisions.yml:109`](../../../.github/workflows/revisions.yml#L109) · **Source:** FIX-K08+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Five named git commands | No merge or `gh` command is possible ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)). The push lets the head move, so the report can see it | The push target is limited by the prompt and branch protection, not by the tool list |
| `Bash(git:*)` | Simple | Allows merge, reset and other commands |
| The prompt alone | No tool list to keep | The agent could not push, so the head would never move |

**Trade-off:** the review noted that the push is not narrowed to the branch. `spec-checks.yml` has the same gap, so this ticket did not introduce it.

**Revisit when:** the follow-ups are done: the branch name moves out of the cached stable prompt, and the push rule is narrowed or checked after the run.

## <a id="d4"></a>D4: Choice of the report outcome

**Chosen:** shell in the step, with `--pull-request` added only when set · **Where:** [`.github/workflows/revisions.yml:138-157`](../../../.github/workflows/revisions.yml#L138-L157) · **Source:** task K08

| Option | For | Against |
| --- | --- | --- |
| ✅ Shell from `DECISION` and `REVISE_RESULT` | Handles an empty pull request, and no gate output is inlined in `run:` | A few more lines of shell |
| A GitHub expression in `env` | Shorter | An empty pull request is not handled |

**Trade-off:** more shell for a safe, complete report.

**Revisit when:** the report script takes the outcome rules itself.

## <a id="d5"></a>D5: Place of the docs row and paragraph

**Chosen:** the row between the agent-draft and feature-study rows, the paragraph after the table · **Where:** [`docs/technical/delivery/ci-cd-and-stages.md:128`](../../technical/delivery/ci-cd-and-stages.md#L128), [`docs/technical/delivery/ci-cd-and-stages.md:135`](../../technical/delivery/ci-cd-and-stages.md#L135) · **Source:** task K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Beside the other agent workflows | Related rows stay together, and the paragraph sits next to its table | A larger diff in the middle of the table |
| End of the table and section | A smaller diff | The row is far from the other agent workflows |

**Trade-off:** a larger diff for a better reading order.

**Revisit when:** the table is reordered.

## 📝 Assumptions behind the choices

None.
