# T1.41: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every open package ends with one `enums.py` per folder and grouped exceptions, and leaves the transition list of T1.38's rules (acceptance criteria of [TICKET.md](TICKET.md), [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- No folder holds more than five Python files, and a file holds one class except grouped enums and exceptions ([`AGENT.md`](../../../AGENT.md), "File shape").
- Callers keep importing exceptions from their package, so the work stays inside each package's folders (PLAN assumption, [`PLAN.md`](PLAN.md)).
- The rules of T1.39, T1.42 and T1.43 must not apply early, because they read `LAYOUT_PENDING` ([`tests/conventions/helpers.py:50`](../../../tests/conventions/helpers.py#L50)).
- READMEs and graphs follow their folder's code (TKT-29).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the open packages leave the skip list | New `SHAPES_PENDING`, empty | Remove them from `LAYOUT_PENDING` | Two lists exist until T1.44 |
| [D2](#d2) | Where the SE roots live | `base_exceptions.py` with a one-file exemption | Force them into the grouped patterns | The scanner knows one path |
| [D3](#d3) | The `platform` pending test case | Dropped | Keep it with `monkeypatch` | The skip path is uncovered for now |
| [D4](#d4) | Import mode of two test suites | `--import-mode=importlib` | Rename the `test_enums.py` files | A different import mode than other packages |
| [D5](#d5) | The logging errors file name | `logging_setup_errors.py` | `logging_errors.py` | The brief's name differs from the code |
| [D6](#d6) | The `erp_models` README enum rules | Two bullets | One bullet | One extra line |
| [D7](#d7) | Test helper exceptions of `erp_models` | Grouped in `sample_catalog_exceptions.py` | Leave two one-exception files | One more file in a tests folder |

## <a id="d1"></a>D1: How the open packages leave the skip list

**Chosen:** a new empty `SHAPES_PENDING` · **Where:** [`tests/conventions/helpers.py:66`](../../../tests/conventions/helpers.py#L66) · **Source:** PLAN assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ `SHAPES_PENDING`, read by `layout_converted` ([line 175](../../../tests/conventions/helpers.py#L175)) | The T1.38 rules judge every package now. `LAYOUT_PENDING` still feeds `ENTITY_LAYERS_PENDING` ([line 70](../../../tests/conventions/helpers.py#L70)), so T1.39, T1.42 and T1.43 stay off. | Two lists with close names. The comment above `LAYOUT_PENDING` is now stale (follow-up). |
| Remove the packages from `LAYOUT_PENDING` | One list. | It would apply the entity-layer rules of later tickets early. |

**Trade-off:** a second constant, to keep each ticket's rules switching on at its own ticket.

**Revisit when:** T1.44 removes the transition lists.

## <a id="d2"></a>D2: Where the SE roots live

**Chosen:** the three roots in `base_exceptions.py`, exempted in the scanner · **Where:** [`tests/conventions/shapes/shape_scanner.py:51-52`](../../../tests/conventions/shapes/shape_scanner.py#L51-L52) · **Source:** PLAN assumption and task K26

| Option | For | Against |
| --- | --- | --- |
| ✅ Exempt exactly these names in exactly this file ([line 188](../../../tests/conventions/shapes/shape_scanner.py#L188)) | [`docs/technical/delivery/ci-cd-and-stages.md`](../../../docs/technical/delivery/ci-cd-and-stages.md) already uses the name `base_exceptions.py`. The exemption cannot hide another file. | The scanner holds a repository path. |
| Fit the roots into `<model>_exceptions.py` or `<domain>_errors.py` | No exemption. | They are the bases every grouped file derives from, so they fit neither pattern. |

**Trade-off:** one hard-coded path in a test helper.

**Revisit when:** the roots move or are renamed.

## <a id="d3"></a>D3: The `platform` pending test case

**Chosen:** drop the case, make it a no-name test · **Where:** [`tests/conventions/shapes/test_grouped_files.py:57-87`](../../../tests/conventions/shapes/test_grouped_files.py#L57-L87) · **Source:** task FIX-tests/conventions/shapes/test_grouped_files.py

| Option | For | Against |
| --- | --- | --- |
| ✅ Drop the case | No package is pending, so nothing real is left to cover. | `ExceptionScanner`'s skip path is untested by this file. |
| Patch `SHAPES_PENDING` to keep a pending case | Keeps the skip path covered. The worker called it forbidden mocks and fragile, but the reviewer notes `monkeypatch` is not `unittest.mock` and `test_shape_scanner.py` already uses it. | The worker judged it fragile. |

**Trade-off:** coverage of the skip path is lost until T1.44 removes it.

**Revisit when:** the follow-up restores the case, or T1.44 lands.

## <a id="d4"></a>D4: Import mode of two test suites

**Chosen:** `--import-mode=importlib` for `platform` and `erp_context` · **Where:** [`backend/platform/pyproject.toml:38`](../../../backend/platform/pyproject.toml#L38), [`backend/shared/context/pyproject.toml:26`](../../../backend/shared/context/pyproject.toml#L26) · **Source:** task K26 (read from the diff)

| Option | For | Against |
| --- | --- | --- |
| ✅ importlib mode | The new `test_enums.py` files of two folders of one package no longer collide, and [`AGENT.md`](../../../AGENT.md) forbids `__init__.py` in tests. `devops` already uses it ([`backend/devops/pyproject.toml:30`](../../../backend/devops/pyproject.toml#L30)). | These suites differ from those on the default mode. |
| Name each file after its enum | No config change. | Each `enums.py` must be mirrored by a `test_enums.py` ([`AGENT.md`](../../../AGENT.md), "Tests"). |

**Trade-off:** a config difference between packages.

**Revisit when:** all suites move to one import mode. The reason is not stated by a worker beyond the blocker K26 clears, so confirm it.

## <a id="d5"></a>D5: The logging errors file name

**Chosen:** `logging_setup_errors.py` · **Where:** [`backend/shared/logging/README.md:80`](../../../backend/shared/logging/README.md#L80) · **Source:** task K12 and K27

| Option | For | Against |
| --- | --- | --- |
| ✅ Link the file that exists, [`logging_setup_errors.py`](../../../backend/models/src/erp_models/exceptions/errors/configuration/logging_setup_errors.py) | Links resolve (TKT-14, TKT-29). | The brief named `logging_errors.py`. |
| Create `logging_errors.py` | Matches the brief. | Out of scope, and it changes code. |

**Trade-off:** the brief's name is out of date with the code.

**Revisit when:** the file is renamed again.

## <a id="d6"></a>D6: The `erp_models` README enum rules

**Chosen:** two bullets · **Where:** [`backend/models/README.md:182-183`](../../../backend/models/README.md#L182-L183) · **Source:** task K20

| Option | For | Against |
| --- | --- | --- |
| ✅ Two bullets: `enums.py` with sorted enums, and no folder named `enums` | Matches the list's shape and the separate checks of [`test_str_enum_conventions.py:62-84`](../../../backend/models/tests/test_str_enum_conventions.py#L62-L84). | One more line. |
| One bullet, or a sentence above the list | Shorter. | Merges two checks. |

**Trade-off:** one extra line.

**Revisit when:** the test checks change.

## <a id="d7"></a>D7: Test helper exceptions of `erp_models`

**Chosen:** group in [`sample_catalog_exceptions.py`](../../../backend/models/tests/catalogs/sample_catalogs/exceptions/sample_catalog_exceptions.py) · **Source:** PLAN assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Group them | Criterion 1 leaves no one-exception file in an open package. | A new `exceptions/` folder under tests. |
| Leave the two files | No change. | Breaks the criterion. |

**Trade-off:** one more folder in the tests.

**Revisit when:** the helpers move.

## 📝 Assumptions behind the choices

- The codemod and shape rules are those T1.38 delivers: supports [D1](#d1) and [D2](#d2).
- No file outside an `exceptions/` or `enums/` folder imports a sub-module by path: supports the whole conversion.
