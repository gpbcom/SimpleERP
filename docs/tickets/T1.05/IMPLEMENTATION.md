# T1.05: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The Code Reviewer writes no file and a write it attempts is refused (acceptance criterion 1, [UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md), [E-F25-20](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)).
- No role merges, sets Ready, removes the approval label or deploys ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)).
- The six roles map onto the agents of `.claude/agents/`, with no second set ([D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).
- The agents run on the Claude Code harness ([D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)), and the local harness must stay unchanged.
- Rule IDs never change, and every rule names enforcers ([`.claude/rules/tickets.md:918`](../../../.claude/rules/tickets.md#L918), TKT-22).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Stop command and process substitutions | Refuse `$(`, backtick, `<(`, `>(` by substring | Parse substitutions with a shell parser | Over-refuses harmless quoted text |
| [D2](#d2) | Wrappers in the never-merge check | Skip each wrapper's options to reach the real program | Refuse any wrapper | Option tables to maintain |
| [D3](#d3) | Wrappers in the Code Reviewer's allow-list | Strip only assignments, refuse a wrapper or `eval` first | Teach `after_wrapper()` every wrapper | Read-only commands behind a wrapper are refused |
| [D4](#d4) | `eval` | Re-parse its joined arguments like `sh -c` | Refuse `eval` entirely | A built-up string stays unreadable |
| [D5](#d5) | `gh api` and `gh pr create` | Substring match on `/merge` and the three mutations, draft required | Allow-list API methods, or parse GraphQL | A dynamic mutation can evade it |
| [D6](#d6) | Rule ID | TKT-31 | TKT-30 as the brief says | Differs from the brief's number |
| [D7](#d7) | Enforcers of the rule | One hook, seven tests, one agent | A script entry for the roles file | Settings covered by a test, not an entry |

## <a id="d1"></a>D1: Stop command and process substitutions

**Chosen:** substring refusal on the whole command, before the prefix check · **Where:** [`.claude/hooks/guard_role.py:36`](../../../.claude/hooks/guard_role.py#L36) and [`.claude/hooks/guard_role.py:285-289`](../../../.claude/hooks/guard_role.py#L285-L289) · **Source:** FIX-K06+K02+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Substring on the whole command | Quoting cannot bypass it, and a prefix match cannot be fooled by `git diff $(...)` | Refuses harmless quoted text |
| Parse substitutions with a shell parser | Exact | Not reported as tried; the hook reads commands with `shlex` only |
| Check only unquoted occurrences | Fewer false refusals | Quoting tricks can hide one |

**Trade-off:** a few harmless commands are refused, for a boundary that cannot be bypassed by quoting.

**Revisit when:** the Code Reviewer is refused commands it needs in practice.

## <a id="d2"></a>D2: Wrappers in the never-merge check

**Chosen:** `command_words()` loops over `WRAPPERS`, skipping options and the `timeout` duration · **Where:** [`.claude/hooks/guard_role.py:102-136`](../../../.claude/hooks/guard_role.py#L102-L136) · **Source:** FIX-K06+K02+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Skip wrappers to the real program | Harmless wrapper use keeps working, every check applies to the real program | Option tables must be kept up to date |
| Refuse any wrapper | Simple | Breaks legitimate `timeout` or `env` use by writing roles |
| Deny-list only `gh` behind wrappers | Small | `git merge` and deploy verbs would pass |

**Trade-off:** known gaps remain (listed in the follow-ups of [EXPLAIN.md](EXPLAIN.md)), such as `env -S` and wrappers outside the list.

**Revisit when:** T1.04 runs real jobs, or the follow-up on wrapper forms is taken.

## <a id="d3"></a>D3: Wrappers in the Code Reviewer's allow-list

**Chosen:** match prefixes against words with only `NAME=value` assignments removed, and refuse a command that starts with a wrapper or `eval` · **Where:** [`.claude/hooks/guard_role.py:119-124`](../../../.claude/hooks/guard_role.py#L119-L124) and [`.claude/hooks/guard_role.py:290-297`](../../../.claude/hooks/guard_role.py#L290-L297) · **Source:** FIX-K06+K02, after the round 2 review

| Option | For | Against |
| --- | --- | --- |
| ✅ Strip assignments only, refuse wrappers | Closes the `env -S` and `xargs` routes (xargs adds words from stdin) without parsing each wrapper | `env git diff` is refused |
| Teach `after_wrapper()` `env -S` and `xargs` | Keeps read-only commands behind wrappers | Option parsing for each wrapper, the cause of the earlier bypass |
| Keep `command_words()` and special-case them | Smaller change | The special cases were the source of the gaps |

**Trade-off:** stricter for the read-only role, which needs no wrapper. The `wrapped` test now repeats what the prefix match refuses (a follow-up).

**Revisit when:** the Code Reviewer needs a wrapper.

## <a id="d4"></a>D4: `eval`

**Chosen:** join its arguments and re-parse them with `segments_of`, like `sh -c` · **Where:** [`.claude/hooks/guard_role.py:201-205`](../../../.claude/hooks/guard_role.py#L201-L205) · **Source:** FIX-K06+K02+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Re-parse | Reuses the depth-limited recursion of `sh -c` ([`.claude/hooks/guard_role.py:206-210`](../../../.claude/hooks/guard_role.py#L206-L210)) | `eval` of a built-up string is unreadable |
| Refuse `eval` entirely | Simple | Blocks harmless uses for writing roles |

**Trade-off:** accepted for a rule the Code Reviewer already enforces more strictly (D3).

**Revisit when:** a role is found building commands in strings.

## <a id="d5"></a>D5: `gh api` and `gh pr create`

**Chosen:** refuse a `gh api` path ending in `/merge` or any word naming the three GraphQL mutations; refuse `gh pr create` without `--draft` · **Where:** [`.claude/hooks/guard_role.py:37`](../../../.claude/hooks/guard_role.py#L37) and [`.claude/hooks/guard_role.py:176-182`](../../../.claude/hooks/guard_role.py#L176-L182) · **Source:** FIX-K06+K02+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Substring match | Simple, covers the REST and GraphQL ways to merge | A mutation built dynamically can evade it |
| Allow-list `gh api` methods | Stronger | More to maintain |
| Parse GraphQL | Exact | Heavy for a hook with a 10 second timeout ([`.claude/ci/settings.json:13`](../../../.claude/ci/settings.json#L13)) |

**Trade-off:** the GitHub App's rights (T1.02) remain the real boundary; the hook is a second one.

**Revisit when:** the gaps in the follow-ups are closed.

## <a id="d6"></a>D6: Rule ID TKT-31

**Chosen:** TKT-31, after TKT-30 · **Where:** [`.claude/rules/tickets.md:59`](../../../.claude/rules/tickets.md#L59) and [`.claude/rules/tickets.md:918`](../../../.claude/rules/tickets.md#L918) · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ TKT-31 | IDs never change, and the tests already written use it | Differs from the number in the brief |
| Overwrite or renumber the existing TKT-30 | Matches the brief | Breaks the rule that IDs never change |
| TKT-30 under another heading | Matches the brief | Two rules with one ID |

**Trade-off:** a different number from the brief, for a stable rule list.

**Revisit when:** never; IDs do not change.

## <a id="d7"></a>D7: Enforcers of the rule

**Chosen:** one hook, seven tests and one agent, each with a sentence · **Where:** [`.claude/rules/enforcement.json:813-858`](../../../.claude/rules/enforcement.json#L813-L858) · **Source:** K08

| Option | For | Against |
| --- | --- | --- |
| ✅ Hook, tests, agent | Follows the brief, and has more than a reading (TKT-22) | The settings file has no entry of its own |
| A script entry for the roles file, or for the CI settings | Names the files | [`tests/harness/ci_mode/test_ci_settings.py`](../../../tests/harness/ci_mode/test_ci_settings.py) already covers the settings |

**Trade-off:** the settings are enforced through a test rather than a separate entry.

**Revisit when:** the settings gain logic of their own.

## 📝 Assumptions behind the choices

None.
