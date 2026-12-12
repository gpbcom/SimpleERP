# T1.76: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A repository has five public methods and no other, and its options are typed `TypedDict`s of `internals/` ([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), [`AGENT.md`](../../../AGENT.md#L51)).
- Repositories are built like the devops ones ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)).
- Behaviour, SQL statements and the OpenAPI of devops and platform stay the same (acceptance criteria 5 and 6 of [TICKET.md](TICKET.md)).
- No `Any` and no plain dictionary in a public signature (D577, D590, [`AGENT.md`](../../../AGENT.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the option types relate to the bases | The 16 `TypedDict`s extend the base's `RepositoryOptions` | Change the docs to say each is its own `TypedDict` | `internals/` is no longer fully private |
| [D2](#d2) | How other records are reached | `record` enum, `@overload` per kind, `match` to private helpers | Keep the named `read_<record>` methods | A longer operation body |
| [D3](#d3) | Metering log wording | Document the code's lines | Change the log text back | README must follow log rewording |
| [D4](#d4) | How the entities README names the operations | `**kwargs: Unpack[RepositoryOptions]` on the five operations | Keep "constructors" with a note | None |
| [D5](#d5) | Unsupported or absent key and query (plan) | `read` gives `None`, `list` gives `[]`, no statement | Raise | A wrong call can be silent |

## <a id="d1"></a>D1: How the option types relate to the bases

**Chosen:** extend `RepositoryOptions` · **Where:** [`backend/devops/src/erp_devops/storage/agent/internals/devops_agent/read.py:14`](../../../backend/devops/src/erp_devops/storage/agent/internals/devops_agent/read.py#L14), [`tests/conventions/repository_options/repository_option_scanner.py:409`](../../../tests/conventions/repository_options/repository_option_scanner.py#L409) · **Source:** plan change approved by the person, review

| Option | For | Against |
| --- | --- | --- |
| ✅ Extend the base's `RepositoryOptions` | [`AGENT.md`](../../../AGENT.md#L53) and D602 already said so, so the code matches the written rule | An `internals/` module imports another folder's `internals/options.py`, so the scanner, D602 and AGENT.md gained an exemption |
| Plain `TypedDict`, change the docs | No exemption, `internals/` stays private | Weakens AGENT.md and two architecture pages that stated the extension. D602 asks only for "its own TypedDict", so this was possible |

**Trade-off:** one narrow exemption, tested by 2 allowed and 3 refused fixtures, rather than weaker docs.

**Revisit when:** the base's `RepositoryOptions` gains keys, or the exemption is tied to `erp_entities` and `storage/bases/` (a follow-up).

## <a id="d2"></a>D2: How other records are reached

**Chosen:** `record` option, one `@overload` per kind, a `match` that calls private helpers · **Where:** [`backend/devops/src/erp_devops/storage/agent/devops_agent.py:686-720`](../../../backend/devops/src/erp_devops/storage/agent/devops_agent.py#L686-L720) · **Source:** plan, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ `record` dispatch | Only five public methods, as D602 requires. Each kind keeps a typed return through its overload | The operation holds a `match` and stubs. The first INFO line lost the ids (follow-up) |
| Named `read_<record>` methods | Simple, one method one result | Refused by D602 and by `RepositoryOptionScanner` |

**Trade-off:** more code in each operation, for a fixed public surface.

**Revisit when:** a repository holds so many kinds that its file is hard to read. The scanner would then be tested against a split.

## <a id="d3"></a>D3: Metering log wording

**Chosen:** document the log lines as the code has them · **Where:** [`backend/shared/metering/README.md:114`](../../../backend/shared/metering/README.md#L114) · **Source:** K47

| Option | For | Against |
| --- | --- | --- |
| ✅ Update the README | No code change | The README quotes message text, so a rewording needs a README edit. Line 114 runs past 120 characters |
| Change the log text back | README stays | Touches code for a documentation fix |

**Trade-off:** a README that follows the log text.

**Revisit when:** the metering log lines are next reworded.

## <a id="d4"></a>D4: How the entities README names the operations

**Chosen:** the five operations end with `**kwargs: Unpack[RepositoryOptions]` · **Where:** [`backend/shared/entities/README.md:39`](../../../backend/shared/entities/README.md#L39) · **Source:** K47

| Option | For | Against |
| --- | --- | --- |
| ✅ Name the operations | Matches [`base.py`](../../../backend/shared/entities/src/erp_entities/storage/base.py#L56) exactly, and records that the read key and list query are optional | None known |
| Keep "constructors" with a note | Smaller edit | `BaseRepository` has no constructor of that kind |

**Trade-off:** none worth noting.

**Revisit when:** the base signatures change.

## <a id="d5"></a>D5: Absent key, query or `record`

**Chosen:** `read` returns `None`, `list` returns `[]`, with no statement · **Where:** [`backend/devops/src/erp_devops/storage/agent/devops_agent.py:703-720`](../../../backend/devops/src/erp_devops/storage/agent/devops_agent.py#L703-L720) · **Source:** PLAN.md assumption (TKT-8)

| Option | For | Against |
| --- | --- | --- |
| ✅ `None` or `[]` | The most conservative option: D602 makes the key and query optional without saying what absence means | The `case _` for an unsupported `record` hides a wrong call (follow-up) |
| Raise `SEOperationNotSupportedError` | Wrong calls are loud | Changes behaviour for callers that passed no key |

**Trade-off:** a quiet answer now, to keep behaviour unchanged.

**Revisit when:** the follow-up on `self._unsupported(...)` is done.

## 📝 Assumptions behind the choices

- The option TypedDicts extend `RepositoryOptions` (plan change approved on 2026-12-12 at 21:57): supports [D1](#d1).
- OutboxStore and RequestContextStore are not repositories, as D602 assumes: supports [D2](#d2).
- The criteria cite only D602 and D578 because the roadmap row names nothing else: supports [D1](#d1) and [D2](#d2).
- A key or query left out gives `None` or `[]` (PLAN.md assumption): supports [D5](#d5).
