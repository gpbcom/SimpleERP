# T1.02: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The agents' token has Contents, Issues and Pull requests only, and never merges or approves ([`TICKET.md`](TICKET.md), AC 1 and 2, BR-F25-05, REQ-T06-07).
- `develop` and `master` need a review before a merge, and only the intake App may start a workflow as a bot (AC 3 and 4, D433, D441).
- The Apps' private keys are never in the repository ([`TICKET.md`](TICKET.md), assumptions, [`AGENT.md`](../../../AGENT.md) "Secrets").
- Python follows [`AGENT.md`](../../../AGENT.md): one class per file, no module-level constants or nested functions, no `Any`, no mocks, at most five files per folder.
- A harness command runs again safely (TKT-23) and leaves no temporary file (TKT-27).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Who may bypass the ruleset | Nobody | A bypass role for the admin or the App | Automerge waits for a person's approval |
| [D2](#d2) | How the ruleset is compared with GitHub | Only the file's top-level keys, `rules` unordered | Whole live ruleset minus server keys | Parameters GitHub adds inside a rule still show as a difference |
| [D3](#d3) | How the ruleset is sent | The file itself with `--input` | A normalised temporary file, or `-f` fields | The file must already be in the API's shape |
| [D4](#d4) | Shape of the ruleset script | One `RulesetSync` class | Two classes, or a shell script | A less focused class |
| [D5](#d5) | The token action's action and scope | Pinned SHA of v2.2.2, repository scope, three permissions, revoked | Floating tag, org-wide token, extra reads | Manual bump of the pin |
| [D6](#d6) | How the stand-in `gh` is built | A script with real state, driven by a world file | Canned answers per call | A longer stand-in |
| [D7](#d7) | How helpers return results | Plain functions and tuples | A result class in its own file | A little repeated asserting |
| [D8](#d8) | Where test helpers live | Class helpers, `ClassVar`s, one class per test file | Module-level constants and fixtures | Files re-read in each test |
| [D9](#d9) | How secrets and the version comment are checked | A recursive key walk and a text scan of `uses:` lines | A regex over raw JSON, a parsed `uses` only | A small recursive helper |
| [D10](#d10) | Names of the Apps | `SimpleERP DevOps agents` and `SimpleERP intake` | `simpleerp-agents`, `simpleerp-intake` | A taken slug means a rename |
| [D11](#d11) | Where the documentation goes | A section between Branches and Workflows, with a sequence diagram | The end of the page, or a new page | The page grows by about 90 lines |

## <a id="d1"></a>D1: Who may bypass the ruleset

**Chosen:** `bypass_actors` empty · **Where:** [`.github/rulesets/protected-branches.json:5`](../../../.github/rulesets/protected-branches.json#L5) · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ No bypass | Matches BR-F25-05 and BR-F25-07: nothing merges on an agent's word | Blocks `automerge.yml` until a person approves, against TKT-26 |
| A bypass role for the admin or the agents' App | Keeps automerge working | Weakens the gate the ticket exists to build |
| CODEOWNERS with `require_code_owner_review` true | Limits approvals to maintainers | Needs a CODEOWNERS file this ticket does not own |

**Trade-off:** the strictest reading of the specifications, with automerge affected. The worker left the choice to the person, and the review lists it as a follow-up.

**Revisit when:** the person decides how the ruleset fits TKT-15, TKT-26 and TKT-28, or moves to a plan that allows rulesets on a private repository.

## <a id="d2"></a>D2: How the ruleset is compared with GitHub

**Chosen:** compare only the keys of the file, lists under `rules` sorted · **Where:** [`.github/scripts/rulesets.py:92-117`](../../../.github/scripts/rulesets.py#L92-L117) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ File's keys only | No list of GitHub-only keys (`id`, `node_id`, timestamps) to keep; a new server key never causes an update | A key missing from the file is never enforced; extra parameters inside a rule still differ (review follow-up) |
| Whole live ruleset minus server keys | Detects a key the file forgot | A list to maintain |
| Whole JSON, no normalisation | Simplest | Every run would differ |

**Trade-off:** fewer false updates at the top level, but the review found the same problem remains one level down, inside `rules`.

**Revisit when:** the follow-up on `allowed_merge_methods` is done, or a live `check` shows a false difference.

## <a id="d3"></a>D3: How the ruleset is sent

**Chosen:** `gh api --input <file>` · **Where:** [`.github/scripts/rulesets.py:119`](../../../.github/scripts/rulesets.py#L119) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ The file itself | No temporary file to clean (TKT-27); GitHub gets the committed JSON | The file must be in the API's shape |
| A normalised temporary file | The file could differ from the API | A file to create and remove |
| `-f` fields | No file | Nested rules do not fit flat fields |

**Trade-off:** the committed file is the API body, so it cannot hold comments.

**Revisit when:** the file needs a field the API does not accept.

## <a id="d4"></a>D4: Shape of the ruleset script

**Chosen:** one `RulesetSync` class with `apply` and `check`, and `argparse` in `main` · **Where:** [`.github/scripts/rulesets.py:31`](../../../.github/scripts/rulesets.py#L31), [`:175`](../../../.github/scripts/rulesets.py#L175) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ One class | One class per file; the live reading is shared, as in `close_done.py` | A little less focused |
| Two classes | Each does one thing | Two files and a duplicated reading |
| Shell around `gh` | Short | Cannot be tested like the rest, and [`AGENT.md`](../../../AGENT.md) keeps Python for scripts of `.github/scripts/` |

**Trade-off:** shared reading over single purpose.

**Revisit when:** a third command needs a different reading.

## <a id="d5"></a>D5: The token action

**Chosen:** `actions/create-github-app-token` at the SHA of v2.2.2, one `mint` step, this repository only, three write permissions, revoked by default · **Where:** [`.github/actions/agents-token/action.yml:25-34`](../../../.github/actions/agents-token/action.yml#L25-L34) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ SHA pin, repository scope | Immutable (DEP-4, and the test); least privilege; revoked at job end | One mint per job; manual bump |
| Floating `v2` tag | Takes updates | Refused by the pinning test |
| Org-wide token or extra read permissions | Fewer failures | Breaks "Contents, Issues and Pull requests only" |
| `skip-token-revoke` | Token outlives the job | Weakens the per-job token |

**Trade-off:** updates are manual.

**Revisit when:** a dependency tool bumps pinned actions, or T1.04 needs a permission this token lacks.

## <a id="d6"></a>D6: The stand-in `gh`

**Chosen:** a script that keeps state in `world.json` (rulesets) or a `deny` list and `rules` map (probe) · **Where:** [`tests/ci/rulesets/helpers.py:96`](../../../tests/ci/rulesets/helpers.py#L96), [`tests/ci/agents_token_probe/helpers.py:21`](../../../tests/ci/agents_token_probe/helpers.py#L21) · **Source:** K04, K05

| Option | For | Against |
| --- | --- | --- |
| ✅ A stateful script | A second run sees the first's writes, so the TKT-23 idempotence test is real; each test names the refusal that breaks, whatever the call order | A path classifier inside the stand-in |
| One scripted answer per call index | Simple | Depends on call order |
| A local HTTP server | Closer to GitHub | `gh` talks to github.com |
| Mocks | None | Forbidden by [`AGENT.md`](../../../AGENT.md) |

**Trade-off:** a longer stand-in, and the real GitHub is still untested until the person's live run.

**Revisit when:** the live run shows a shape the stand-in gets wrong.

## <a id="d7"></a>D7: Results of the test helpers

**Chosen:** plain `CompletedProcess` or a `(CompletedProcess, calls)` tuple, with small functions · **Where:** [`tests/ci/rulesets/helpers.py:118`](../../../tests/ci/rulesets/helpers.py#L118), [`tests/ci/agents_token_probe/helpers.py:97`](../../../tests/ci/agents_token_probe/helpers.py#L97) · **Source:** K04, K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Plain functions | Keeps each folder within five files (the probe's brief allowed two) | Some repeated asserting |
| A result class in its own file, as [`tests/ci/close_done/closing.py`](../../../tests/ci/close_done/closing.py) | Tidier tests | One more file per folder |

**Trade-off:** readability of the tests for the folder limit.

**Revisit when:** the folders are split into sub-folders.

## <a id="d8"></a>D8: Where test helpers live

**Chosen:** helper methods and `ClassVar` constants in one test class; `cast` for untyped JSON · **Where:** [`tests/ci/agents_token/test_agents_token_action.py:15`](../../../tests/ci/agents_token/test_agents_token_action.py#L15), [`tests/ci/rulesets/test_protected_branches.py:15-24`](../../../tests/ci/rulesets/test_protected_branches.py#L15-L24) · **Source:** K02, K03

| Option | For | Against |
| --- | --- | --- |
| ✅ In the class | Respects [`AGENT.md`](../../../AGENT.md) (no module constants or functions) | The file is re-read in each test; `cast` needed since `Any` is banned |
| Module constants and fixtures | Faster | Banned by [`AGENT.md`](../../../AGENT.md) |
| The workflow helpers `every_uses` and `steps` | Reuse | They read `.github/workflows`, not an action file |
| A `helpers.py` or conftest for K03 | Shared | K04 owns the folder's shared files |

**Trade-off:** a little speed and some repetition for the file-shape rule. K03 also parametrises over branches and flags so a failure names its own case, at the cost of more collected tests.

**Revisit when:** the folder gets a shared fixture file.

## <a id="d9"></a>D9: How secrets and the version comment are checked

**Chosen:** `keys_at_any_depth` walks parsed JSON; the `# v<version>` comment is found by a text scan of `uses:` lines · **Where:** [`tests/ci/github_apps/helpers.py:40`](../../../tests/ci/github_apps/helpers.py#L40), [`tests/ci/agents_token/test_agents_token_action.py:77`](../../../tests/ci/agents_token/test_agents_token_action.py#L77) · **Source:** K01, K02

| Option | For | Against |
| --- | --- | --- |
| ✅ Key walk, text scan | Exact key names, no hit on a value containing "secret"; comments survive only in text | A small recursive helper |
| Regex over raw JSON | No helper | Trips on values |
| Top-level keys only | Simple | Misses nested secrets |
| Parsed `uses` only | Simple | YAML parsing drops the comment |

K01 also reads the repository from [`.claude/harness.json`](../../../.claude/harness.json) and derives the bot login from the manifest name rather than hard-coding them, so tests follow the configuration.

**Trade-off:** a little derivation logic in tests.

**Revisit when:** a manifest field needs a different secret-name list.

## <a id="d10"></a>D10: Names of the Apps

**Chosen:** `SimpleERP DevOps agents` and `SimpleERP intake` · **Where:** [`.github/apps/agents.json:2`](../../../.github/apps/agents.json#L2), [`.github/apps/intake.json:2`](../../../.github/apps/intake.json#L2), [`.github/apps/allowed-bots.json:3`](../../../.github/apps/allowed-bots.json#L3) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Readable names | The brief fixed them; the bot login is derived from the intake name | App slugs are unique across GitHub |
| `simpleerp-agents`, `simpleerp-intake` | Already slugs | Less readable |
| `SimpleERP agents`, `SimpleERP intake bot` | Similar | Nothing favoured them in the brief |

**Trade-off:** no specification names an App, so this is an open point for the person.

**Revisit when:** GitHub refuses a name as taken, which needs a change here and in `allowed-bots.json`.

## <a id="d11"></a>D11: Where the documentation goes

**Chosen:** a section between Branches and Workflows, a `sequenceDiagram`, and an anchored pointer in `devops.md` · **Where:** [`docs/technical/delivery/ci-cd-and-stages.md:42`](../../../docs/technical/delivery/ci-cd-and-stages.md#L42), [`docs/technical/operations/devops.md:8`](../../../docs/technical/operations/devops.md#L8) · **Source:** K11

| Option | For | Against |
| --- | --- | --- |
| ✅ In place | Next to the branch rules it enforces; a sequence diagram shows order and refusals | About 90 lines more; the anchor breaks on a rename |
| End of the page, or a new page | Smaller diff, or a focused page | Far from the branch rules |
| `flowchart` or `gitGraph` | More compact | Does not show the order of calls |

**Trade-off:** a longer page.

**Revisit when:** the page needs the review's wording fixes, or grows past what one page holds.

## 📝 Assumptions behind the choices

- K06: the App names come from the brief, with the bot login derived from the slug: supports [D10](#d10).
- K08: no bypass actor, accepted as the person's decision: supports [D1](#d1).
- K04, K05: stand-in `gh` shapes and the stateful world, with real subprocesses: supports [D6](#d6).
- K07: v2.2.2 pinned by SHA under DEP-4: supports [D5](#d5).
- K09: one check line per ruleset, only `rules` compared without order: supports [D2](#d2).
- K11: the links were checked by reading, not by script: supports [D11](#d11).
