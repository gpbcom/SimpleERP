# T1.38: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- No `enums/` folder, one `enums.py` with its `test_enums.py`, and no one-exception file, per [TICKET.md](TICKET.md) criteria 1 and 2 ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- A package on `LAYOUT_PENDING` must be skipped by every new rule ([`tests/conventions/helpers.py:50`](../../../tests/conventions/helpers.py#L50)).
- The one-class-per-file rule of [`AGENT.md`](../../../AGENT.md) stays in force except for the two grouped shapes.
- The harness's Python follows [`AGENT.md`](../../../AGENT.md) (TKT-33): one class per file, no nested function, a docstring on each definition.
- The exception hierarchy must survive, since the API error mapping relies on it ([`problem_handler.py`](../../../backend/devops/src/erp_devops/api/exception_handlers/problem_handler.py)).
- The always-loaded rules have a byte budget (TKT-22, [`tkt-22.md:24`](../../../docs/harness/rules/tkt-22.md#L24)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the imports are rewritten | Splice each `ImportFrom` by position | Regex, or `ast.unparse` | Byte-offset care |
| [D2](#d2) | When the writing starts | Plan everything first, one method for plan and apply | Separate plan and apply logic | `plan()` renders text |
| [D3](#d3) | How a class is copied | `ast.get_source_segment` plus its decorators | `ast.unparse` | Slightly more code |
| [D4](#d4) | Where the shape rules apply | Converted packages only | Every package | Two shapes while T1.44 is pending |
| [D5](#d5) | How a grouped file is recognised | Name, folder and `SE` prefix, base first | Allow any several-class file | A stricter scanner |
| [D6](#d6) | Where the enums sit | One sorted `enums.py` per folder | One file per enum, or `enums/` with re-export | A larger file |
| [D7](#d7) | Where exceptions sit | `<model>_exceptions.py` and `<domain>_errors.py` | One per file, or one per package | Hidden classes |
| [D8](#d8) | Shared helpers between the two groupers | Duplicated small methods | A shared base class | A few duplicated lines |
| [D9](#d9) | The root of an exception | First base by name, among the input classes | Resolve imports, or require one root | First base wins |
| [D10](#d10) | Which imports are retargeted | The old module or a package above it, merged | Exact module only | Statements are merged and sorted |
| [D11](#d11) | Tests of the enums | One `TestEnums`, parametrised | One class per enum | Less specific failure ids |
| [D12](#d12) | Reading `test_enums.py` names | `--import-mode=importlib` | Unique file names | Pytest option for `devops` |
| [D13](#d13) | The always-loaded budget | Raise to 48,500 bytes with its reason | Trim [`AGENT.md`](../../../AGENT.md) | A larger context cost |
| [D14](#d14) | Refusal of the command | Printed by the command, exit 2 | Let `HarnessCommand.main` handle it | Not logged yet |
| [D15](#d15) | Second run and a half-converted tree | Return `[]` when there is no move | Always rewrite | A crashed tree is not repaired |
| [D16](#d16) | Parent re-exports and leftover imports | Fixed by hand in `devops` | Fix the codemod now | Codemod gap, a follow-up |
| [D17](#d17) | README links and tree | Link `enums.py`, one tree line per folder | Per-enum anchors or per-file tree | Coarser links |
| [D18](#d18) | The derived tests and the stale folders | `layout_converted` and `source in path.parents` | Filter every exception rule | Two rules still read everything |

## <a id="d1"></a>D1: How the imports are rewritten

**Chosen:** splice the exact range of each `ast.ImportFrom` from the last to the first · **Where:** [`import_rewriter.py:137`](../../../.claude/scripts/erp_harness/layout/shapes/import_rewriter.py#L137) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Splice by node position | Keeps every other character, CRLF endings and trailing comments | Needs byte-offset care |
| Regex on the text | Short | Breaks on multi-line imports |
| `ast.unparse` of the file | Simple | Reformats and drops comments |

**Trade-off:** the care on offsets buys a diff that only holds the moved imports.

**Revisit when:** a form of import the splice cannot express appears in T1.41.

## <a id="d2"></a>D2: When the writing starts

**Chosen:** one method per grouper (`_collect`, `_build`) returns the moves with the text, and `plan()` and `apply()` both call it · **Where:** [`enum_grouper.py:241`](../../../.claude/scripts/erp_harness/layout/shapes/enum_grouper.py#L241), [`exception_grouper.py:349`](../../../.claude/scripts/erp_harness/layout/shapes/exception_grouper.py#L349) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Shared planning method | `plan` and `apply` cannot disagree, and a refusal precedes the first write | `plan()` also renders the text |
| Separate plan and apply logic | Cheaper `plan` | The two can drift |
| Instance attributes holding the plan | Reuse | State between calls |

**Trade-off:** a little wasted rendering in `--check`.

**Revisit when:** `plan()` becomes slow on a large package.

## <a id="d3"></a>D3: How a class is copied

**Chosen:** `ast.get_source_segment`, prefixed by the lines from the first decorator to the `class` line · **Where:** [`enum_grouper.py:126`](../../../.claude/scripts/erp_harness/layout/shapes/enum_grouper.py#L126), [`exception_grouper.py:134`](../../../.claude/scripts/erp_harness/layout/shapes/exception_grouper.py#L134) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Source segment plus decorator lines | Keeps comments between decorators verbatim | Needs the prefix |
| Slice from the first decorator to `end_lineno` | Also verbatim | Not what the brief fixed |
| `ast.unparse` | Simple | Loses formatting and comments |

**Trade-off:** a few more lines for a faithful copy.

**Revisit when:** a class with a construct the segment cannot reach is found.

## <a id="d4"></a>D4: Where the shape rules apply

**Chosen:** converted packages only, those whose name is not in `LAYOUT_PENDING`; `devops` leaves the list · **Where:** [`helpers.py:163`](../../../tests/conventions/helpers.py#L163) · **Source:** PLAN.md, K08

| Option | For | Against |
| --- | --- | --- |
| ✅ Skip pending packages | Matches criterion 3, the repository stays green while T1.41 to T1.44 convert the rest | The text describes two shapes for a while |
| Apply to every package | One rule | Fails every unconverted package |

**Trade-off:** [`AGENT.md:165-167`](../../../AGENT.md#L165-L167) says the pending ones wait.

**Revisit when:** T1.44 empties the list: drop it and the two shapes.

## <a id="d5"></a>D5: How a grouped file is recognised

**Chosen:** `enums.py` with enum-derived classes only, or an `SE` class file in an `exceptions/` folder named `*_exceptions.py` or `*_errors.py`, opened by its base, with the file stem checked against the base name · **Where:** [`convention_scanner.py:245`](../../../tests/conventions/convention_scanner.py#L245), [`shape_scanner.py:105`](../../../tests/conventions/shapes/shape_scanner.py#L105) · **Source:** PLAN.md, review "Look at first"

| Option | For | Against |
| --- | --- | --- |
| ✅ Name, folder, prefix and base | The loosening of a hard rule stays narrow | More code in the scanner |
| Allow any file with several classes | Simple | Drops the rule it loosens |

**Trade-off:** the scanner reuses `ExceptionScanner.WORD_BOUNDARY` (K07) and `ShapeScanner` constants, so each rule is defined once at the price of an import between scanners (no cycle).

**Revisit when:** a third grouped shape is wanted.

## <a id="d6"></a>D6: Where the enums sit

**Chosen:** one `enums.py` per folder, sorted by name, with a separate `test_enums.py` · **Where:** [`models/github/enums.py`](../../../backend/devops/src/erp_devops/models/github/enums.py) · **Source:** K08, [Repository layout](../../technical/architecture/repository-layout.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ One `enums.py` | Fewer files, helps the five-files-per-folder limit | The rule has to allow several classes |
| One file per enum | The old rule | `enums/` folders, files over the limit |
| `enums/` with an `__init__` re-export | Keeps imports | Keeps the folder the criteria remove |

**Trade-off:** a bigger file for fewer folders.

**Revisit when:** a folder's `enums.py` grows hard to read.

## <a id="d7"></a>D7: Where the exceptions sit

**Chosen:** `exceptions/<model>_exceptions.py` with the base first, `exceptions/<domain>_errors.py` for a family, re-exported by `__init__` · **Where:** [`github_issue_draft_exceptions.py`](../../../backend/devops/src/erp_devops/models/github/issues/exceptions/github_issue_draft_exceptions.py), [`AGENT.md:205-206`](../../../AGENT.md#L205-L206) · **Source:** K08, D576

| Option | For | Against |
| --- | --- | --- |
| ✅ Grouped per model or family | Related errors together, under the five-file limit | A class sits in a larger file, so the rule must say where |
| One exception per file | The old rule | Deep folders |
| One file per package | Fewest files | Mixes models |

**Trade-off:** packages on `LAYOUT_PENDING` keep the old naming, described in [`AGENT.md`](../../../AGENT.md) ([`AGENT.md:165-167`](../../../AGENT.md#L165-L167)).

**Revisit when:** T1.44 removes the list.

## <a id="d8"></a>D8: Shared helpers between the two groupers

**Chosen:** duplicate `_refusal`, `_dotted`, `_parse`, `_class_text`, `_from_line` in both classes · **Where:** [`enum_grouper.py`](../../../.claude/scripts/erp_harness/layout/shapes/enum_grouper.py), [`exception_grouper.py`](../../../.claude/scripts/erp_harness/layout/shapes/exception_grouper.py) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ Duplicate | The brief fixed the file list, one class per file | A few repeated lines |
| Shared base class | No repetition | Needs a file the task could not add |

**Trade-off:** repetition for staying in the plan.

**Revisit when:** T1.41 touches the groupers again.

## <a id="d9"></a>D9: The root of an exception

**Chosen:** the first base, by last name segment, among the input classes of the same top folder, with a seen-set against cycles · **Where:** [`exception_grouper.py:161`](../../../.claude/scripts/erp_harness/layout/shapes/exception_grouper.py#L161) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ First base by name | Simple, meets the interface | A class with bases in several roots goes with its first |
| Resolve imports to the real module | Exact | More code |
| Take every base and require one root | Strict | Refuses valid trees |

**Trade-off:** a rare multi-base class may land in an unexpected file.

**Revisit when:** a package with multiple bases is converted.

## <a id="d10"></a>D10: Which imports are retargeted

**Chosen:** an import whose module is the old module or a package above it, with the names merged by module in a set · **Where:** [`exception_grouper.py:268`](../../../.claude/scripts/erp_harness/layout/shapes/exception_grouper.py#L268), [`import_rewriter.py:100`](../../../.claude/scripts/erp_harness/layout/shapes/import_rewriter.py#L100) · **Source:** K06, K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Old module or above | Covers imports through an old package | Merges and sorts statements |
| Exact old module only | Smaller diff | Misses imports through a package |
| Keep each statement | Original layout | Same |

**Trade-off:** the original layout is not kept. An untouched statement is left alone ([`import_rewriter.py:117`](../../../.claude/scripts/erp_harness/layout/shapes/import_rewriter.py#L117)), so a second call changes nothing.

**Revisit when:** a diff of unrelated import reformatting shows up.

## <a id="d11"></a>D11: Tests of the enums

**Chosen:** one `TestEnums` per file, each test parametrised over `(enum, expected)` · **Where:** [`tests/models/github/test_enums.py:17`](../../../backend/devops/tests/models/github/test_enums.py#L17) · **Source:** K02

| Option | For | Against |
| --- | --- | --- |
| ✅ One parametrised class | [`AGENT.md`](../../../AGENT.md) allows one class per file, names do not clash | A failure id is less specific |
| One nested or separate class per enum | Specific names | Breaks the one-class rule |
| Copy the old tests | No rewrite | Same clash |

K02 wrote the seven files with a throwaway generator kept in the scratchpad and not committed, so that they share one shape.

**Trade-off:** less specific failure ids.

**Revisit when:** a failure id is hard to read in CI.

## <a id="d12"></a>D12: Test files of the same name

**Chosen:** `--import-mode=importlib` in `backend/devops` pytest options, approved by the person · **Where:** [`pyproject.toml:30`](../../../backend/devops/pyproject.toml#L30) · **Source:** plan change, PROGRESS.md

| Option | For | Against |
| --- | --- | --- |
| ✅ importlib mode | Seven `test_enums.py` load, as [`AGENT.md`](../../../AGENT.md) names them | A change of option for one package |
| Unique names | Default mode | Breaks `test_<subject>.py` mirroring |

**Trade-off:** one option for one package. The reason for not picking unique names is not recorded: open point.

**Revisit when:** the other services convert and share the option.

## <a id="d13"></a>D13: The always-loaded budget

**Chosen:** raise `ALWAYS_LOADED_BUDGET` from 47,000 to 48,500 bytes · **Where:** [`tests/harness/rules/helpers.py:21`](../../../tests/harness/rules/helpers.py#L21), [`tkt-22.md:24`](../../../docs/harness/rules/tkt-22.md#L24) · **Source:** plan change approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Raise with its reason | TKT-22 allows it; [`AGENT.md`](../../../AGENT.md) needs the new shapes | Every session loads more |
| Trim [`AGENT.md`](../../../AGENT.md) elsewhere | No growth | Not tried, no source says it was weighed |

**Trade-off:** more always-loaded bytes.

**Revisit when:** the harness efficiency report (TKT-30) ranks it as a lever.

## <a id="d14"></a>D14: Refusal of the command

**Chosen:** `handle` prints a refusal to stderr and returns 2 · **Where:** [`shape_codemod_command.py:70-74`](../../../.claude/scripts/erp_harness/layout/shapes/commands/shape_codemod_command.py#L70-L74) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Catch in the command | Exit code exactly as the interface, stdout clean | Not yet logged at INFO |
| Let `HarnessCommand.main` handle it | No catch | Other exit code |

**Trade-off:** the review lists the missing log as a follow-up.

**Revisit when:** the follow-up lands.

## <a id="d15"></a>D15: Second run and half-converted trees

**Chosen:** `apply` returns `[]` when `plan()` has no move · **Where:** [`shape_codemod.py:90-91`](../../../.claude/scripts/erp_harness/layout/shapes/shape_codemod.py#L90-L91) · **Source:** K09

| Option | For | Against |
| --- | --- | --- |
| ✅ Early return | Idempotent and cheap (TKT-23) | A tree left half-converted is not repaired |
| Always rewrite imports | Repairs it | Rewrites on every run |

**Trade-off:** a crash after the groupers needs a manual fix.

**Revisit when:** a run is interrupted in practice.

## <a id="d16"></a>D16: Codemod gaps found in `devops`

**Chosen:** K10 fixed by hand the parent re-exports of [`reads/exceptions/__init__.py`](../../../backend/devops/src/erp_devops/models/reads/exceptions/__init__.py) and one leftover relative import in `triage_targets_config_exceptions.py` · **Source:** K10

| Option | For | Against |
| --- | --- | --- |
| ✅ Fix by hand and report | One line each, the pinned tests keep passing, callers unchanged | The codemod keeps the gaps |
| Edit the pinned tests | Smaller `__init__` | Tests were not to change |
| Report as `blocked_by` | Fix at source | Blocks a small fix in K10's own files |

**Trade-off:** T1.41 reuses the codemod with the same gaps. See the follow-ups in [EXPLAIN.md](EXPLAIN.md).

**Revisit when:** T1.41 starts.

## <a id="d17"></a>D17: README links and tree

**Chosen:** link each enum to its model's `enums.py`, and write one tree line per folder · **Where:** [`backend/devops/README.md`](../../../backend/devops/README.md) · **Source:** K11

| Option | For | Against |
| --- | --- | --- |
| ✅ File link, folder-level tree | Valid and checkable, does not go stale | The reader lands on the whole module |
| Anchor per enum, per-file tree | Exact | Goes stale with each ticket |

The models rule sits in the open-core bullet beside D388, rather than a new bullet.

**Trade-off:** coarser links.

**Revisit when:** `readmes.py check` starts to check anchors.

## <a id="d18"></a>D18: Scope of the exception rules

**Chosen:** `ExceptionScanner.misplaced_exceptions` skips converted `src/` folders, while the other exception rules read everything · **Where:** [`exception_scanner.py:116`](../../../tests/conventions/exceptions/exception_scanner.py#L116) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ `source in path.parents` in one rule | Only that rule changes | Naming and exports rules still read converted code |
| Filter every file listing | One place | Hides naming and export checks |
| A flag on `_exceptions()` | Explicit | More signature |

**Trade-off:** `ShapeScanner.enum_folders` also counts a folder holding only `__pycache__` (see the follow-ups in [EXPLAIN.md](EXPLAIN.md)).

**Revisit when:** the follow-up on empty folders lands.

## 📝 Assumptions behind the choices

- The rule covers converted packages only and `architecture.md` is left unchanged: supports [D4](#d4).
- A file already named `*_exceptions.py` or `*_errors.py` is kept, and the first module in path order gives the model folder: supports [D7](#d7).
- Non-sibling relative imports are not handled, with a follow-up: supports [D16](#d16).
- A plain import of a moved package is refused, and an unparsable file aborts before any write: supports [D1](#d1) and [D15](#d15).
- The grouped-file allowance needs SE-prefixed classes: supports [D5](#d5).
- The README link choice and the D576 citation from its title: supports [D17](#d17).
- The two plan changes approved by the person: support [D12](#d12) and [D13](#d13).
