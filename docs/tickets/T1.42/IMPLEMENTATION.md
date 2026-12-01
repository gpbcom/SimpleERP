# T1.42: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every model, enum and exception of the open packages ends in `erp_models`, by kind, and no open package keeps a `models/` package ([TICKET.md](TICKET.md), criteria 1 and 2, D576).
- Only the closed devops service keeps its own models (D388, [`helpers.py`](../../../tests/conventions/helpers.py)).
- `importers.yaml` stays generated, never hand-edited ([`AGENT.md:106-108`](../../../AGENT.md#L106-L108)).
- AGENT.md is loaded by every session, so it must fit `ALWAYS_LOADED_BUDGET` of 48,500 bytes ([`tests/harness/rules/helpers.py`](../../../tests/harness/rules/helpers.py)).
- Harness code follows AGENT.md like the packages (TKT-33), and a harness command can run again on the same input (TKT-23).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the modules are moved | A harness command driven by a plan file, rewriting imports | Moving the files by hand | A new tool to maintain |
| [D2](#d2) | What AGENT.md loses to fit the budget | Cut four illustrative code blocks, keep the rules in prose | Raise the budget | The file loses concrete examples |
| [D3](#d3) | How same-named moved tests coexist | `--import-mode=importlib` in `erp-models` | Unique test file names | Test discovery differs from the other packages |
| [D4](#d4) | Where the synthetic catalogue's default path lives | In `SyntheticCatalog.DEFAULT_PATH`, climbing out of `erp_models` | In `erp_testing` | A hidden path dependency, open follow-up |
| [D5](#d5) | What the folder rule reports | Any `models/` directory | Only a folder holding a `.py` file | Fails in checkouts with stale `__pycache__` |

## <a id="d1"></a>D1: How the modules are moved

**Chosen:** a harness command with a plan file · **Where:** [`move_modules_command.py:51`](../../../.claude/scripts/erp_harness/layout/commands/move_modules_command.py#L51), [`module_mover.py:286`](../../../.claude/scripts/erp_harness/layout/moves/module_mover.py#L286) · **Source:** read from the diff, and the ticket ("with every import rewritten by a codemod of the harness")

| Option | For | Against |
| --- | --- | --- |
| ✅ Plan file and codemod | The ticket asks for a codemod. It is repeatable: `--check` lists the moves still pending, and a second run does nothing (TKT-23). Moved tests are rewritten per package | New harness code with its own tests and exceptions (TKT-33) |
| Move by hand | No new code | Every moved module and every import across the packages edited by hand, with no way to check the result |

**Trade-off:** the harness gains a tool that this ticket mainly uses, in return for a move that can be checked and replayed.

**Revisit when:** T1.43 or T1.44 need further moves, which would reuse the tool.

## <a id="d2"></a>D2: What AGENT.md loses to fit the budget

**Chosen:** cut the two banner examples, the `CustomerService` docstring example and the `DatabaseConfig` model example, and restore the six-tests rule as one prose bullet · **Where:** [`AGENT.md:454`](../../../AGENT.md#L454) · **Source:** FIX-K13+K10, review round 2

| Option | For | Against |
| --- | --- | --- |
| ✅ Cut the examples, keep the rules in prose | AGENT.md stays at 48,386 bytes, under the 48,500 budget, and every rule is still written | The file loses concrete shapes it had at HEAD |
| Restore the test code block only | Keeps the most used example | Does not fit the budget with the new Models library section |
| Restore all five blocks and find the room elsewhere | Keeps every example | Would need other text cut, and no worker named which |
| Raise `ALWAYS_LOADED_BUDGET` in [`tests/harness/rules/helpers.py`](../../../tests/harness/rules/helpers.py) | Keeps every example | Every session loads more, and raising a budget is a decision the person owns |

**Trade-off:** concrete examples for the budget. The reviewer accepted it for the merge and left the final say to the person.

**Revisit when:** the person prefers the examples to the budget. Then raise `ALWAYS_LOADED_BUDGET` and restore the blocks from HEAD. **Open point for the person:** keep the cut, or raise the budget.

## <a id="d3"></a>D3: How same-named moved tests coexist

**Chosen:** `--import-mode=importlib` · **Where:** [`backend/models/pyproject.toml:21`](../../../backend/models/pyproject.toml#L21) · **Source:** read from the diff; no worker reported it, so its reason is inferred from the review note

| Option | For | Against |
| --- | --- | --- |
| ✅ `--import-mode=importlib` | Several `test_enums.py` sit side by side with no `__init__.py`, as [`AGENT.md`](../../../AGENT.md) wants for tests | The option applies to the whole package |
| Unique test file names | Keeps pytest's default mode | Conflicts with the rule that each `enums.py` has a `test_enums.py` |

**Trade-off:** a different import mode in one package, against renaming tests that a rule names.

**Revisit when:** the other packages move their tests the same way. Open point: no agent gave the reason, so confirm it.

## <a id="d4"></a>D4: Where the synthetic catalogue's default path lives

**Chosen:** a `ClassVar` of `SyntheticCatalog` that climbs `parents[5]` · **Where:** [`synthetic_catalog.py:45-47`](../../../backend/models/src/erp_models/testing/synthetic/synthetic_catalog.py#L45-L47) · **Source:** read from the diff, and the review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep it on `SyntheticCatalog` | The catalogue moved with its model and its tests unchanged | `erp_models` depends on a file of `erp-testing`. It resolves only in an editable workspace, not from a wheel |
| Put it in `erp_testing` | The models library stays free of the dependency, and `load(path)` stays pure | One more change in this ticket |

**Trade-off:** a hidden dependency to keep the move a plain relocation.

**Revisit when:** a plugin or the SDK installs `erp-models` as a wheel. This is a follow-up in [EXPLAIN.md](EXPLAIN.md).

## <a id="d5"></a>D5: What the folder rule reports

**Chosen:** any `models/` directory · **Where:** [`convention_scanner.py:405-412`](../../../tests/conventions/convention_scanner.py#L405-L412) · **Source:** read from the diff, and the review follow-up

| Option | For | Against |
| --- | --- | --- |
| ✅ Any directory | One line, no reading of the folder | Reports folders left holding only `__pycache__` in a checkout, so the test fails locally, not in CI |
| Only a folder holding a `.py` file | Ignores stale caches | A little more code and a test for it |

**Trade-off:** simplicity against a false failure in a local checkout.

**Revisit when:** next, as a follow-up.

## 📝 Assumptions behind the choices

- Cutting AGENT.md's illustrative examples to fit the 48,500-byte budget is acceptable for the merge: supports [D2](#d2).
