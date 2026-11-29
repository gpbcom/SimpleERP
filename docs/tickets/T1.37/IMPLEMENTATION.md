# T1.37: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

No agent reported a decision for this ticket. The choices below come from [PLAN.md](PLAN.md), the review note and the diff. Where the reason for a choice is not written anywhere, it is an open point.

## 🎯 Constraints

- The services move to `backend/<service>/` and the package names stay ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), revising [D438](../../specs/06-decisions/technical/d438-repository-layout.md)).
- `devops` is closed source and `platform` is the open image: no closed source may reach the open image's build context ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)), and the AGPL boundary test must pass on the moved `devops`.
- Harness code follows AGENT.md: classes in `erp_harness`, a thin command file, a docstring everywhere (TKT-33, [AGENT.md](../../../AGENT.md)).
- Done tickets' documents keep the old paths until T1.44, which also removes the support of the old layout from the harness and CI (the T1.37 and T1.44 rows of the roadmap).
- Every CI job must pass, and `uv lock --check` must hold (acceptance criteria of [TICKET.md](TICKET.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the paths are rewritten | A re-runnable harness codemod | Edit the files by hand or with one-off `sed` | A harness class to write, test and later delete |
| [D2](#d2) | Lines that name both the old and the new path | Kept as they are | Rewrite every occurrence | A rule to maintain, and some old paths remain on purpose |
| [D3](#d3) | How a dead path is caught | A new `RepositoryPaths` check built on `DocumentLinks`, with a repository test | Rely on the existing link check of `ticket_tree.py docs` | More harness code, and a list of scanned and skipped files |
| [D4](#d4) | What the platform image copies of `devops` | Only [`backend/devops/pyproject.toml`](../../../backend/devops/pyproject.toml) | Copy the whole `backend/devops/` tree | The build stage depends on one named file |
| [D5](#d5) | The workspace member glob | `backend/*` | Name `backend/platform` and `backend/devops` | A new folder under `backend/` is a member by default |
| [D6](#d6) | Done tickets' documents | Left with the old paths | Rewrite them in this ticket | Dead links in done documents until T1.44 |
| [D7](#d7) | Dual-layout support in the harness and CI | Kept until T1.44 | Remove it in this ticket | Old path names remain in harness code and tests |
| [D8](#d8) | `backend/services/README.md` | Merged into [`backend/README.md`](../../../backend/README.md) | Delete it, or keep a README in an empty folder | A longer [`backend/README.md`](../../../backend/README.md) |

## <a id="d1"></a>D1: How the paths are rewritten

**Chosen:** a codemod, `ServiceMove`, run by `MoveServicesCommand` · **Where:** [`service_move.py:17`](../../../.claude/scripts/erp_harness/layout/moves/service_move.py#L17), [`move_services_command.py:16`](../../../.claude/scripts/erp_harness/layout/commands/move_services_command.py#L16) · **Source:** PLAN.md (K07, K08)

| Option | For | Against |
| --- | --- | --- |
| ✅ Codemod | Re-runnable with no effect (TKT-23), tested ([`test_service_move.py`](../../../tests/harness/layout/moves/test_service_move.py)), and the open tickets can be rewritten with `--open-tickets` | A class, a report and an exception to write to AGENT.md standards; T1.44 deletes it |
| One-off edits by hand | No code to keep | The repository has many pages naming the folders (roadmap, technical pages, READMEs); a miss is silent, and a second run is not safe |

**Trade-off:** harness code that lives for a few tickets, against a move that can be checked and repeated.

**Revisit when:** T1.44 ends the transition; the codemod is then removed.

## <a id="d2"></a>D2: Lines that name both the old and the new path

**Chosen:** keep them · **Where:** [`retired_lines.py:60`](../../../.claude/scripts/erp_harness/layout/paths/retired_lines.py#L60) · **Source:** PLAN.md (K06)

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep lines that state the move | The roadmap, D576 and the ticket rows must still say what moved; rewriting them would erase the statement | A rule to keep right (`RETIRED_KEPT` in [`repository_paths.py:66`](../../../.claude/scripts/erp_harness/layout/paths/repository_paths.py#L66)) |
| Rewrite every occurrence | One simple rule | D576 would read "from `backend/<x>` to `backend/<x>`" |

**Trade-off:** the retired path still appears in a few places, each of which records the move.

**Revisit when:** T1.44 rewrites the done tickets' documents.

## <a id="d3"></a>D3: How a dead path is caught

**Chosen:** `RepositoryPaths`, with [`test_repository_paths.py`](../../../tests/layout/test_repository_paths.py) · **Where:** [`repository_paths.py:468`](../../../.claude/scripts/erp_harness/layout/paths/repository_paths.py#L468) · **Source:** ticket (AC6), PLAN.md (K06)

| Option | For | Against |
| --- | --- | --- |
| ✅ New check on `DocumentLinks` | Reuses the link check, and adds what it does not see: Dockerfile `COPY` sources, Compose context and dockerfile, Dependabot directories, `--input` files, the retired path | More code, and `SCANNED_*`, `LEFT_OUT` and `RETIRED_KEPT` to maintain |
| Link check of `ticket_tree.py docs` alone | Already there | Reads Markdown links only, so a broken Dockerfile or Compose path passes |

It reports only missing files from `DocumentLinks`, not other link problems. The review asks to read this scope first.

**Trade-off:** a bounded scan, with `docs/tickets/` left out.

**Revisit when:** a new kind of path appears (a Helm or Terraform path, which no file under `infra/` needed here).

## <a id="d4"></a>D4: What the platform image copies of `devops`

**Chosen:** only [`backend/devops/pyproject.toml`](../../../backend/devops/pyproject.toml) · **Where:** [`backend/platform/Dockerfile:14-15`](../../../backend/platform/Dockerfile#L14-L15) · **Source:** read from the diff, review note ("Look at first")

| Option | For | Against |
| --- | --- | --- |
| ✅ Copy [`backend/devops/pyproject.toml`](../../../backend/devops/pyproject.toml) only | uv needs the member for the workspace; no closed source is in the open image's build context (D388) | The stage depends on that one file |
| Copy `backend/devops/` | Simpler line | Before the move the build copied the whole closed `devops` tree into the open image's build stage |

**Trade-off:** one more explicit line, for a clean boundary.

**Revisit when:** the workspace no longer lists `devops` as a member of the platform build.

## <a id="d5"></a>D5: The workspace member glob

**Chosen:** `backend/*` with `backend/shared` excluded · **Where:** [`pyproject.toml:21`](../../../pyproject.toml#L21) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ `backend/*` | Matches the old `backend/services/*` form, so a new service is a member by itself ([AGENT.md](../../../AGENT.md): adding a service needs no other change) | A folder under `backend/` with no [`pyproject.toml`](../../../pyproject.toml) would break `uv sync`; an empty `backend/services/` did so once in this run |
| Named members | Explicit | Each new service edits the workspace |

**Trade-off:** convenience for new services, against a stricter folder rule.

**Revisit when:** non-package folders appear under `backend/`.

## <a id="d6"></a>D6: Done tickets' documents

**Chosen:** left as they are; the codemod and the new test skip `docs/tickets/` · **Where:** [`service_move.py:69`](../../../.claude/scripts/erp_harness/layout/moves/service_move.py#L69), [`repository_paths.py:62`](../../../.claude/scripts/erp_harness/layout/paths/repository_paths.py#L62) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Leave them | The T1.37 and T1.44 rows and D576 say T1.44 rewrites them; this ticket stays reviewable | Dead links in done documents until T1.44 |
| Rewrite them now | No dead link | A very large diff of other tickets' records, outside this ticket's file list |

**Trade-off:** accepted by the reviewer.

**Revisit when:** T1.44 runs.

## <a id="d7"></a>D7: Dual-layout support in the harness and CI

**Chosen:** keep it (`BackendLayout`, `detect_changes`, the conventions helpers, `layer-checks.json` and their tests) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep until T1.44 | The T1.44 row says it removes "the support of the old layout in the harness and CI"; fewer files change here | Old path names stay in harness code and tests |
| Remove now | No old path anywhere | Overlaps T1.44 and its file list |

**Trade-off:** acceptance criterion 5 is read as: no folder is left, and each other line is in a done ticket's documents, records the move, is D576, or is this support.

**Revisit when:** T1.44 runs. The agent prompts are different: they say where code goes, so they are a follow-up to fix before T1.38 or T1.40 (see [EXPLAIN.md](EXPLAIN.md)).

## <a id="d8"></a>D8: `backend/services/README.md`

**Chosen:** merge its content into [`backend/README.md`](../../../backend/README.md) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ Merge | The folder is gone; the `readme` skill and TKT-29 want each README to keep its Business logic and How it works | A longer README |
| Delete it | Less to write | Loses the content |

**Trade-off:** `readmes.py check` prints nothing.

**Revisit when:** the services' layers change in T1.38 to T1.43.

## 📝 Assumptions behind the choices

- Done tickets' documents keep the old paths until T1.44: supports [D2](#d2), [D6](#d6).
- `devops` is staged in this checkout and moves like `platform`: supports [D4](#d4).
- The README merge is accepted: supports [D8](#d8).
- The harness and CI dual-layout support stays until T1.44: supports [D7](#d7).
