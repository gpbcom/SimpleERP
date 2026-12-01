🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D577 No `Any` and no `object` in type annotations

# 📜 D577 No `Any` and no `object` in type annotations

**Status:** ✅ decided

## Context

`AGENT.md` already forbids `Any`, and a test of `tests/conventions/` enforces it. It still allows `object` "only for
something truly opaque, or a parameter a third-party signature forces on you". In practice `object` became the way
round the `Any` rule: on 29 November 2026 the code held about 104 annotations with `Any` or `object` in `backend/`,
about 230 in the repository's `tests/`, and about 940 in the harness's Python (`.claude/scripts/`, `.github/scripts/`),
most of them `Dict[str, object]` for JSON. An example is
`UserTicketRepository._post(self, path: str, body: Dict[str, object])` in `backend/devops`, whose body is JSON and
should say so. Such annotations tell mypy and the reader nothing about the value, so a wrong value passes every check.

## Options

- **Keep the rule as it is**: `Any` forbidden, `object` allowed when "opaque". Nothing to change, but the exception
  keeps being used for values whose type is known.
- **Forbid `Any` and `object` in the product code only** (`backend/`, `plugins/`, `sdk/` and their tests), and leave
  the harness as it is.
- **Forbid `Any` and `object` in every Python file of the repository**, the harness's included, with a short named
  list of the signatures that Python or a third-party base class forces, such as `__eq__(self, other: object)`.
- **Forbid them with no exception at all**, even where Python's own signatures require `object`.

## Choice

`Any` and `object` are never written in a type annotation of any Python file of the repository, the harness's
included; the only exceptions are the signatures that Python or a third-party base class forces, each listed by name
in `tests/conventions/helpers.py`.

## Decided by

The owner, on 29 November 2026, during phase P1, to be applied by [T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44).

## Consequences

- A value's type is always written: `JsonValue` (Pydantic) for raw JSON in the product code, a precise model, a
  `TypeVar` or a generic, a `Protocol`, or a `Union` of the real types. The harness, which uses the standard library
  only (`AGENT.md`, Harness code), gets its own typed JSON alias in `erp_harness` and `erp_ci`, defined as a class
  attribute rather than at module level, since nothing but `__all__` sits at module level.
- `AGENT.md`'s Typing section says so, and drops the sentence that allowed `object`.
- A test of `tests/conventions/` fails on any annotation that names `Any` or `object` (parameters, returns,
  attributes, variables, `ClassVar`s, type arguments such as `Dict[str, object]`, and string annotations), in
  `backend/`, `plugins/`, `sdk/`, `tests/` and the harness (`.claude/scripts/`, `.claude/hooks/`,
  `.claude/skills/*/scripts/`, `.github/scripts/`), the files of the TKT-33 backlog included. The allowlist of forced
  signatures lives beside the one of the names a third-party protocol owns.
- Every existing use is replaced in the same ticket, T1.44.
- `object` as a base class (`class X(object)`) and as a value (`object()` as a sentinel) are not type annotations and
  are not concerned, although a sentinel is better typed with its own class.
- This rules out typing a value as `Any` or `object` to pass mypy: mypy strict is meant to check the value.

## Related

- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the refactor whose last
  ticket, T1.44, applies this decision.
- [D426 Testing strategy](d426-testing-strategy.md): mypy strict on every package.

---

⬅️ [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md) · ⬆️ [Up](README.md) · ➡️ [D578](d578-every-service-and-repository-built-like-devops.md)
