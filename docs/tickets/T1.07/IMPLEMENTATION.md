# T1.07: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- BR-F25-23 asks the tooling, not the agents' instructions, to enforce approval before any worker starts ([PLAN.md](PLAN.md)).
- An overlap can never be accepted, and an approval holds for one version only (BR-F25-22, UC-F25-30, see [TICKET.md](TICKET.md)).
- The agents' App has Contents, Issues and Pull requests only, so it must not be able to forge an approval ([PLAN.md](PLAN.md)).
- The reusable agent workflow already exists from T1.04 and other callers must not change ([`.github/workflows/agent.yml`](../../../.github/workflows/agent.yml)).
- AGENT.md bans a command line in `backend/`, `plugins/` and `sdk/` only, so `.claude/` and `.github/` may keep scripts.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where an approval is recorded | Commit status written only by `decide` | A comment or label | Needs `statuses: write` on one job |
| [D2](#d2) | Who builds roles and file ownership | The build script | The Architect | The Architect's graph must fit the script's shape |
| [D3](#d3) | Upload failure mode | `if-no-files-found: error` | `warn` or `ignore` | A missing file fails the architect job |
| [D4](#d4) | Upload on a failed agent run | No `always()` | `always()` | No partial files kept for debugging |
| [D5](#d5) | Format of `artifact_paths` | Multi-line string | A JSON list | A path cannot hold a newline |
| [D6](#d6) | How a maintainer decides | `/contract` comments | Another interface | Screens are left to T1.34 |

## <a id="d1"></a>D1: Where an approval is recorded

**Chosen:** a commit status `work-contract/#<issue>` on the starting commit, with version and digest · **Where:** [`.github/scripts/work_contract_github.py:172`](../../../.github/scripts/work_contract_github.py#L172) · **Source:** PLAN.md, reviewed

| Option | For | Against |
| --- | --- | --- |
| ✅ Commit status | The agents' App has no statuses right, so it cannot forge it; the gate checks the creator ([`.github/scripts/work_contract_github.py:158`](../../../.github/scripts/work_contract_github.py#L158)) | Only `decide` holds `statuses: write` ([`.github/workflows/work-contract.yml:116`](../../../.github/workflows/work-contract.yml#L116)) |
| A comment | No extra permission | The agents' App can edit comments |

**Trade-off:** one job with a wider permission, in return for an approval agents cannot write.

**Revisit when:** the permissions of the agents' App change (T1.02).

## <a id="d2"></a>D2: Who builds roles and file ownership

**Chosen:** the build script maps roles, gives files and orders the failing test first · **Where:** [`.claude/scripts/contracts/contract_build.py:100`](../../../.claude/scripts/contracts/contract_build.py#L100) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Script | Enforced by tooling as BR-F25-23 asks; testable | The graph must fit its shape; an unmapped agent such as `doc-writer` is refused at build |
| The Architect | Simpler prompt | An agent could skip the rules |

**Trade-off:** the Architect's output is validated, never trusted.

**Revisit when:** D567 adds a role for an agent that has none.

## <a id="d3"></a>D3: What the upload does when a file is missing

**Chosen:** `if-no-files-found: error` · **Where:** [`.github/workflows/agent.yml:150`](../../../.github/workflows/agent.yml#L150) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ `error` | The architect job fails at once, not `propose` later | A caller must write every file it lists |
| `warn` (the default) | Never stops | `propose` fails later on a missing file |
| `ignore` | Never stops | Same, with no warning |

**Trade-off:** a failure earlier and clearer. A caller with no `artifact_name` is unaffected.

**Revisit when:** a caller needs optional files.

## <a id="d4"></a>D4: Upload on a failed agent run

**Chosen:** the upload step has no `always()`, so a failed run uploads nothing · **Where:** [`.github/workflows/agent.yml:144`](../../../.github/workflows/agent.yml#L144) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ Skip on failure | No partial file can become a contract | No partial files kept for debugging |
| `if: always() && inputs.artifact_name != ''` | Keeps files for debugging | `propose` could build from partial files |

**Trade-off:** debugging a failed run uses the run log only.

**Revisit when:** a failed run needs its files, with a safe way to keep them apart.

## <a id="d5"></a>D5: Format of `artifact_paths`

**Chosen:** a multi-line string passed to `path` · **Where:** [`.github/workflows/work-contract.yml:59-62`](../../../.github/workflows/work-contract.yml#L59-L62) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ Multi-line string | Simpler; the action's own format | A path cannot contain a newline |
| A JSON list parsed in a step | Explicit | An extra step and parsing |

**Trade-off:** a newline in a path is not allowed, which no file here needs.

**Revisit when:** a caller needs a path with a newline.

## <a id="d6"></a>D6: How a maintainer decides

**Chosen:** `/contract approve|revise|refuse|accept-gap` issue comments, handled by `decide` · **Where:** [`.github/workflows/work-contract.yml:107`](../../../.github/workflows/work-contract.yml#L107) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Comments | Works with GITHUB_TOKEN and no screen; the specifications do not settle the interface | The body reaches the script through `env` and a file, never `run`, to avoid injection |
| The screens S-F25-29 and S-F25-30 | The specified interface | They belong to T1.34 |

**Trade-off:** a text command until T1.34 builds the screens.

**Revisit when:** T1.34 delivers the screens.

## 📝 Assumptions behind the choices

- Upload-artifact pinned to the repository's SHA, and artifact named `work-contract-architect`: supports [D3](#d3), [D4](#d4).
- The start is refused in the `.github` workflow while the label is on, and the screens go to T1.34: supports [D1](#d1), [D6](#d6).
