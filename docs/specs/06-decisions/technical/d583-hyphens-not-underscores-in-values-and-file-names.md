🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D583 Hyphens, not underscores, in values and file names

# 📜 D583 Hyphens, not underscores, in values and file names

**Status:** ✅ decided

## Context

The string values of the product and the names of its data files join their words with underscores:

- **Enum values**: `AuditAction.RIGHT_CHANGED` is `"right_changed"` in
  `erp_models/records/audit_entry/enums.py`, and on 4 December 2026 the enums of `devops` and `erp_models` held 32
  such values, among them `"time_to_triage"`, `"public_issue"` and `"masked_copy"`.
- **String codes and keys**: the error code catalogues (`conf/catalogs/error_codes.yaml`) name their message keys
  `errors.devops_intake_01.title`, and the end-to-end tests of `frontend/devops` compare the values
  (`'run_recorded'`, `'right_changed'`).
- **Data file names**: `error_codes.yaml`, `sanitiser_patterns.yaml`, `security_terms.yaml`, `refusal_codes.yaml`,
  `openapi_before.json` and the company fixtures (`health_practice.json`).

The owner does not want underscores in these strings and names: `"right_changed"` becomes `"right-changed"`.

Python cannot import a module or a package whose name holds a hyphen, and the code's identifiers and the JSON field
names of the contracts (`company_id`) follow Python's and Pydantic's snake case.

## Options

- **Keep underscores.** Nothing changes.
- **Hyphens in values and in the names of non-Python files.** Enum values, string codes and keys, and the names of
  the data, configuration, template and document files use hyphens. Python modules, packages and identifiers, and
  JSON field names, keep snake case.
- **Hyphens everywhere, JSON field names included.** Every public contract would carry kebab-case keys through
  Pydantic aliases, a larger change to every API and event.
- **No separator in Python file names** (`customerservice.py`), so that no file name holds an underscore: 1,105
  Python files renamed, and their names harder to read.

## Choice

**Hyphens, not underscores, in string values and in the names of non-Python files** (kebab case):

- **Enum values**: every `StrEnum` value is kebab case (`RIGHT_CHANGED = "right-changed"`). The member names stay
  `UPPER_CASE`.
- **String codes and keys**: the codes, keys and identifiers the product writes as strings, among them the event
  types, the problem and error codes, the keys of `conf/catalogs/` and the message keys of the translation
  catalogues (`errors.devops-intake-01.title`), are kebab case.
- **Non-Python file names**: a YAML, JSON, template, Markdown, Docker or front-end file is named in kebab case
  (`error-codes.yaml`, `openapi-before.json`).
- **Snake case stays where Python or the contracts need it**: Python modules, packages and folders that hold Python
  code, Python identifiers, the configuration keys a Pydantic model reads, and the JSON field names of the API and
  event contracts.

## Decided by

The owner, on 4 December 2026, during phase P1, choosing the scope above, to be applied by
[T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47) together with
[D582](d582-folders-grouped-by-domain.md), so that one ticket renames the files once.

## Consequences

- **New code follows D583 at once**, and T1.47 converts what exists in `backend/devops`, `backend/models`,
  `backend/platform`, `backend/shared` and `frontend/devops`: the values, the codes and keys, the files, and every
  reader of them (tests, fixtures, catalogues, translation catalogues, front-end code and tests, documents).
- **A test of `tests/conventions/`** fails on an enum value, a catalogue key or a non-Python file name that holds an
  underscore outside the exceptions below, and passes on the repository; `AGENT.md`'s Data and enums and Naming say
  the rule.
- **No stored value is migrated**: no release of the product exists, so no stored data, event log or client holds the
  old spellings.
- **Exceptions**, the spellings another system fixes:
  - a value that names something of an external system in that system's spelling, such as a GitHub App permission
    (`pull_requests`), a GitHub webhook event or an OpenAPI keyword;
  - a file name a tool requires, such as Helm's `_helpers.tpl`, whose leading underscore keeps Helm from rendering it;
  - the names `AGENT.md` fixes for Python files (`<model>_exceptions.py`, `<domain>_errors.py`), which are Python.
- Rules out: `"right_changed"` as a value, and `error_codes.yaml` as a file name.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - The exceptions above are listed one by one in T1.47's plan, each with the system that fixes its spelling, and
    the convention test names them; the owner approves the list with the plan (TKT-3).
  - CSS class names (`topbar__button`, BEM) are not string codes, and keep their shape.
  - The JSON field names stay snake case, as the owner chose; changing them would need another decision.

## Related

- [D582 Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md): applied
  by the same ticket.
- [D579 Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md)
- [D122 Error message standard](../ux/d122-error-message-standard.md): the error code catalogues whose keys D583 renames.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D582 Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md) · ⬆️ [Up](README.md) · ➡️ [D584 No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md)
