🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D603 The tests run the same way locally and in the CI

# 📜 D603 The tests run the same way locally and in the CI

**Status:** ✅ decided

## Context

On 10 December 2026, some tests do not prove the same thing on every machine:

- The PostgreSQL tests used the PostgreSQL programs installed on the machine, and were skipped without them.
- Other tests are skipped when Docker, Helm or another tool is missing.
- Many tests have no docstring, so a reader must guess what they prove.

## Options

- **Skip a test when its tool is missing.** It runs on any machine, but a green result can hide a test that never ran.
- **Two paths, one for a laptop and one for the CI.** Each is easy to start, but a failure of one cannot be repeated on
  the other.
- **One path everywhere, which fails when a tool is missing.** A green result always means the same thing. A developer
  needs Docker and the tools of the CI.

## Choice

The third option: **a test does the same thing on a laptop and in the CI.**

- **One path.** No test reads whether it runs in the CI.
- **A missing tool is a failure**, with a message that names the tool and how to get it, never a skip.
- **PostgreSQL always comes from the image of the one Compose file**, `infra/compose/compose.yaml`
  ([D595](d595-everything-runs-locally-from-one-compose-file.md)), at the version it names. No test uses a PostgreSQL
  installed on the machine, or another database in its place.
- **Every test, fixture and test helper has a Google docstring**, which says what it checks. `AGENT.md`, "Tests", gives
  its form.

## Decided by

The owner, on 10 December 2026, during phase P1: "The tests Must work the same way locally and in the CI." The owner
had asked the same day for the missing docstrings of the tests.

## Consequences

- **Completes [D426](d426-testing-strategy.md)**, which sets what is tested.
- **Applied in steps:**

  | What | Where |
  | --- | --- |
  | The docstrings, with their test in `tests/conventions/docstrings/` | Merged on 10 December 2026. The older files are in a backlog that only shrinks |
  | PostgreSQL from the Compose image | [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) and [T1.54](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54) |
  | The other tests that a missing tool skips, and a test that refuses a new one | A change of the harness, after T1.53 and T1.54 |

- **[Tests and traceability](../../../technical/delivery/tests-and-traceability.md) is updated by T1.54** for the
  PostgreSQL helper.
- Rules out: a test skipped because a tool is missing, and a test that takes another path in the CI.
- **Assumption**, the most conservative option where the owner did not say (TKT-8): "the same way" also means failing
  instead of skipping. The owner was told so.

## Related

- [D426 Testing strategy](d426-testing-strategy.md)
- [D593 Data in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md)
- [D595 Everything runs locally from one Compose file](d595-everything-runs-locally-from-one-compose-file.md)

---

⬅️ [D602 A repository has only `create`, `read`, `update`, `delete` and `list`](d602-repositories-have-five-operations-only.md) ·
⬆️ [Up](README.md) ·
➡️ [D604 A customer's need goes to the product or to the factory](../f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md)
