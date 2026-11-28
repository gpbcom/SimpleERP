# T1.05: Agent roles for the CI

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Records the six roles of D567 (architect, backend engineer, frontend engineer, test engineer, code reviewer, release engineer) as roles of E-F25-20, each mapped onto agents of `.claude/agents/` and holding only its own tools.
- Adds a CI mode of the harness: a settings file and a PreToolUse hook that refuse, for every role, a merge, a ready mark, a card move, the removal of the approval label and a deployment.
- Makes the Code Reviewer read only: no file tool, and Bash limited to read-only commands.
- Leaves the local harness unchanged, because the hook does nothing without the CI mode.

## ⚙️ How it works

1. **Switch on the CI mode:** the settings file sets `ERP_HARNESS_MODE=ci` and routes every tool call (matcher `*`) to the hook, in [`.claude/ci/settings.json:2-16`](../../../.claude/ci/settings.json#L2-L16). Its `permissions.deny` list repeats the main forbidden commands at [`.claude/ci/settings.json:18-31`](../../../.claude/ci/settings.json#L18-L31).
2. **Do nothing locally:** `main()` returns at once unless the mode is `ci`, in [`.claude/hooks/guard_role.py:303-304`](../../../.claude/hooks/guard_role.py#L303-L304). Otherwise it reads the payload and prints a `deny` decision when `decide()` gives a reason ([`.claude/hooks/guard_role.py:305-316`](../../../.claude/hooks/guard_role.py#L305-L316)).
3. **Find the role:** `find_role()` reads [`.claude/roles.json`](../../../.claude/roles.json) and picks the record whose `agents` hold the payload's `agent_type`, else the one named by `ERP_AGENT_ROLE` ([`.claude/hooks/guard_role.py:240-252`](../../../.claude/hooks/guard_role.py#L240-L252)). An unreadable file or an unknown role refuses the call ([`.claude/hooks/guard_role.py:257-268`](../../../.claude/hooks/guard_role.py#L257-L268)). The six records are at [`.claude/roles.json:4-142`](../../../.claude/roles.json#L4-L142).
4. **Never merge or deploy, for every role:** `decide_bash()` splits the command into simple commands with `segments_of()` ([`.claude/hooks/guard_role.py:77-99`](../../../.claude/hooks/guard_role.py#L77-L99)), and `refused_command()` checks each ([`.claude/hooks/guard_role.py:189-211`](../../../.claude/hooks/guard_role.py#L189-L211)). Wrappers such as `env` or `timeout` are skipped by `command_words()` ([`.claude/hooks/guard_role.py:102-116`](../../../.claude/hooks/guard_role.py#L102-L116)), `eval` and `sh -c` are re-parsed, and `gh` is judged by `refused_gh()` ([`.claude/hooks/guard_role.py:166-186`](../../../.claude/hooks/guard_role.py#L166-L186)): merge, ready, card move, approval label, `gh api` merge or GraphQL mutations, and a pull request that is not a draft. `git merge` and the deploy verbs of `kubectl`, `helm` and `terraform` are refused too.
5. **Tools of the record:** a tool missing from the role's `tools` is refused, and so is a file tool for a role whose `writes` is false, in [`.claude/hooks/guard_role.py:277-281`](../../../.claude/hooks/guard_role.py#L277-L281).
6. **Read-only Bash for the Code Reviewer:** a role with a `bash` list may run only commands that start with a listed prefix. Substitutions are refused first, then each simple command, with only its leading assignments removed, must not start with a wrapper or `eval`, must match a prefix and must not redirect or tee ([`.claude/hooks/guard_role.py:282-297`](../../../.claude/hooks/guard_role.py#L282-L297), helpers at [`.claude/hooks/guard_role.py:119-124`](../../../.claude/hooks/guard_role.py#L119-L124) and [`.claude/hooks/guard_role.py:214-224`](../../../.claude/hooks/guard_role.py#L214-L224)).
7. **The rule:** TKT-31 records all of this, in [`.claude/rules/tickets.md:918-942`](../../../.claude/rules/tickets.md#L918-L942), with its enforcers in [`.claude/rules/enforcement.json:813-858`](../../../.claude/rules/enforcement.json#L813-L858).

```mermaid
flowchart TD
    A[Tool call] --> B{ERP_HARNESS_MODE = ci?}
    B -- no --> Z[Allowed, hook silent]
    B -- yes --> C{Role found in roles.json?}
    C -- no --> X[Denied]
    C -- yes --> D{Bash merges or deploys?}
    D -- yes --> X
    D -- no --> E{Tool in the role record, and writes allowed?}
    E -- no --> X
    E -- yes --> F{Role has a bash list?}
    F -- no --> Z
    F -- yes --> G{Every command starts with a listed prefix and writes nothing?}
    G -- no --> X
    G -- yes --> Z
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/ci/settings.json`](../../../.claude/ci/settings.json) | Added | [1-35](../../../.claude/ci/settings.json#L1) | +35 | −0 |
| [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py) | Added | [1-320](../../../.claude/hooks/guard_role.py#L1) | +320 | −0 |
| [`.claude/roles.json`](../../../.claude/roles.json) | Added | [1-144](../../../.claude/roles.json#L1) | +144 | −0 |
| [`.claude/rules/enforcement.json`](../../../.claude/rules/enforcement.json) | Modified | [813-859](../../../.claude/rules/enforcement.json#L813) | +47 | −0 |
| [`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md) | Modified | [59](../../../.claude/rules/tickets.md#L59), [917-942](../../../.claude/rules/tickets.md#L917) | +27 | −0 |
| [`tests/harness/ci_mode/test_ci_mode_rule.py`](../../../tests/harness/ci_mode/test_ci_mode_rule.py) | Added | [1-58](../../../tests/harness/ci_mode/test_ci_mode_rule.py#L1) | +58 | −0 |
| [`tests/harness/ci_mode/test_ci_settings.py`](../../../tests/harness/ci_mode/test_ci_settings.py) | Added | [1-82](../../../tests/harness/ci_mode/test_ci_settings.py#L1) | +82 | −0 |
| [`tests/harness/guard_role/helpers.py`](../../../tests/harness/guard_role/helpers.py) | Added | [1-81](../../../tests/harness/guard_role/helpers.py#L1) | +81 | −0 |
| [`tests/harness/guard_role/test_guard_role_never_merge.py`](../../../tests/harness/guard_role/test_guard_role_never_merge.py) | Added | [1-74](../../../tests/harness/guard_role/test_guard_role_never_merge.py#L1) | +74 | −0 |
| [`tests/harness/guard_role/test_guard_role_reviewer.py`](../../../tests/harness/guard_role/test_guard_role_reviewer.py) | Added | [1-84](../../../tests/harness/guard_role/test_guard_role_reviewer.py#L1) | +84 | −0 |
| [`tests/harness/guard_role/test_guard_role_tools.py`](../../../tests/harness/guard_role/test_guard_role_tools.py) | Added | [1-78](../../../tests/harness/guard_role/test_guard_role_tools.py#L1) | +78 | −0 |
| [`tests/harness/roles/helpers.py`](../../../tests/harness/roles/helpers.py) | Added | [1-46](../../../tests/harness/roles/helpers.py#L1) | +46 | −0 |
| [`tests/harness/roles/test_roles_agents.py`](../../../tests/harness/roles/test_roles_agents.py) | Added | [1-58](../../../tests/harness/roles/test_roles_agents.py#L1) | +58 | −0 |
| [`tests/harness/roles/test_roles_file.py`](../../../tests/harness/roles/test_roles_file.py) | Added | [1-100](../../../tests/harness/roles/test_roles_file.py#L1) | +100 | −0 |
| **14 files** | | | **+1234** | **−0** |
<!-- /changes -->

- [`.claude/roles.json`](../../../.claude/roles.json), lines [`4-142`](../../../.claude/roles.json#L4-L142): the six roles, with their agents, tools, `writes`, limits and, for the Code Reviewer, the four read-only Bash prefixes ([`.claude/roles.json:114-119`](../../../.claude/roles.json#L114-L119)).
- [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py): the whole hook, described above.
- [`.claude/ci/settings.json`](../../../.claude/ci/settings.json): the CI mode settings.
- [`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md), lines [`59`](../../../.claude/rules/tickets.md#L59) and [`917-942`](../../../.claude/rules/tickets.md#L917-L942): the summary row and the section of TKT-31.
- [`.claude/rules/enforcement.json`](../../../.claude/rules/enforcement.json), lines [`813-858`](../../../.claude/rules/enforcement.json#L813-L858): one hook, seven tests and one agent as enforcers of TKT-31.
- [`tests/harness/roles/`](../../../tests/harness/roles/test_roles_file.py): the roles file and the mapping of every agent onto one role ([`tests/harness/roles/test_roles_agents.py`](../../../tests/harness/roles/test_roles_agents.py)).
- [`tests/harness/guard_role/`](../../../tests/harness/guard_role/test_guard_role_never_merge.py): never merge, the Code Reviewer, and the tools ([`tests/harness/guard_role/test_guard_role_reviewer.py`](../../../tests/harness/guard_role/test_guard_role_reviewer.py), [`tests/harness/guard_role/test_guard_role_tools.py`](../../../tests/harness/guard_role/test_guard_role_tools.py)), with [`tests/harness/guard_role/helpers.py`](../../../tests/harness/guard_role/helpers.py).
- [`tests/harness/ci_mode/`](../../../tests/harness/ci_mode/test_ci_settings.py): the settings file and the rule ([`tests/harness/ci_mode/test_ci_mode_rule.py`](../../../tests/harness/ci_mode/test_ci_mode_rule.py)); the roles helper is [`tests/harness/roles/helpers.py`](../../../tests/harness/roles/helpers.py).

## 🧪 How to test it

```bash
uv run pytest tests/harness/roles -n 2
uv run pytest tests/harness/guard_role -n 2
uv run pytest tests/harness/ci_mode -n 2
uv run pytest tests/harness/wiring -n 2
```

The first three run the roles, the hook and the CI settings. The last checks that TKT-31 has its enforcers.

## 🔗 Evidence

- [Pytest](tests-evidences/pytest.txt): 2291 passed, 3 skipped.
- [Ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt).
- [Mypy](tests-evidences/mypy.txt).
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt).
- [Ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt).

## 📝 Assumptions accepted

None.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py) | Owner K06. Every writing role can edit the hook or [`.claude/roles.json`](../../../.claude/roles.json), and both are read again at each call, so a role could widen its own rights. In CI mode refuse changes under `.claude/hooks/`, `.claude/ci/`, the roles file and `.claude/settings*.json`, or have T1.04 run them from a read-only copy. The GitHub App's rights (T1.02) stay the real boundary. |
| [`.claude/hooks/guard_role.py:301-316`](../../../.claude/hooks/guard_role.py#L301-L316) | Owner K06. `main()` raises on a malformed payload, which Claude Code treats as a non-blocking error, so the call runs. Catch any exception and print a deny decision. |
| [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py), [`tests/harness/guard_role/test_guard_role_tools.py`](../../../tests/harness/guard_role/test_guard_role_tools.py) | Owner K06 and K02. The hook ignores the role's `state`, so a Suspended or Retired record keeps its rights. Refuse such calls and test it. |
| [`.claude/roles.json`](../../../.claude/roles.json), [`tests/harness/roles/test_roles_file.py`](../../../tests/harness/roles/test_roles_file.py) | Owner K05 and K01. The records leave out `changed on` and `owner`, and the test pins the key set. Add both fields, or record that git history stands in for them. |
| [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py) | Owner K06, with T1.04. The matcher `*` refuses every tool missing from a record, including StructuredOutput, Agent or Task, TodoWrite and Skill. The Code Reviewer is also refused `git --no-pager diff`, `git -C <dir> diff` and `cd <dir> && git diff`. T1.04 needs to allow the structured-result tool and these read-only forms. |
| [`.claude/hooks/guard_role.py`](../../../.claude/hooks/guard_role.py), [`tests/harness/guard_role/test_guard_role_never_merge.py`](../../../tests/harness/guard_role/test_guard_role_never_merge.py) | Owner K06 for the hook, K03 for the tests. `after_wrapper()` still lets a few forms through: `env -S "gh pr merge 12"`, `env --split-string=...`, a long option with a separate value (`env --unset FOO gh pr merge 12`, `xargs --max-args 1 gh ...`), wrappers outside the list (`exec`, `time`, `sudo`, `stdbuf`, `setsid`), `gh api repos/o/r/merges`, and a GraphQL mutation read from a file (`gh api graphql -F query=@m.graphql`, `--input`). Parse the value of `-S`, and add the long valued options to `WRAPPER_VALUE_OPTIONS`. |
| [`.claude/hooks/guard_role.py:292`](../../../.claude/hooks/guard_role.py#L292) | The `wrapped` test is now redundant with the prefix match. Say so in the docstring of `decide()`, or remove it. |
| [`tests/harness/guard_role/test_guard_role_reviewer.py`](../../../tests/harness/guard_role/test_guard_role_reviewer.py) | Add `/usr/bin/env git diff`, `eval git diff` and `FOO=1 git diff` (allowed). |
