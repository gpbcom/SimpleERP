# T1.16: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Request text is data and cannot change the job's rights; policy stays outside the prompt (AC5, [D417](../../specs/06-decisions/technical/d417-ai-operations-design.md)).
- A duplicate is linked, not filed twice; an unsure case goes to the maintainer (AC1 to AC3, [BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)).
- Severity and priority are proposed and the maintainer sets them (AC4, [E-F25-11](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md), [UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)).
- A low-effort model (AC6, [build study](../../specs/02-functional/f25-devops-agents/build-study.md)).
- Harness Python follows [`AGENT.md`](../../../AGENT.md) (TKT-33): classes in `erp_ci`, command files that only run a command.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Who acts on the model's answer | Agent only answers, `apply` job decides and writes | Let the agent act with tools | More steps and scripts |
| [D2](#d2) | Shape of `verdict.py` | Thin command file, class and command in `erp_ci` | Keep the class in the file and list it in the backlog | More files |
| [D3](#d3) | What `links.py` accepts | Exactly the four severities, any positive integer priority | Widen only the numeric range, or share `TriageVerdict.SEVERITIES` | Severity list written twice |
| [D4](#d4) | Test of the contract between steps | End-to-end test fed by `verdict.py` | Hand-written decision file | Test depends on verdict helpers |

## <a id="d1"></a>D1: Who acts on the model's answer

**Chosen:** the agent has no tools and only answers; the workflow validates and writes · **Where:** [`.github/workflows/triage.yml:50-66`](../../../.github/workflows/triage.yml#L50-L66), [`.github/scripts/erp_ci/triage/triage_verdict.py:125`](../../../.github/scripts/erp_ci/triage/triage_verdict.py#L125) · **Source:** read from the diff, [D417](../../specs/06-decisions/technical/d417-ai-operations-design.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Answer only, policy in the workflow | Customer text cannot give the agent rights (AC5); an invalid answer becomes `unsure` | Needs a prompt step, a verdict step and a links step |
| Agent with GitHub tools | Fewer scripts | The fenced text would sit next to write rights, against D417's rule that policy lives outside the prompt |

**Trade-off:** more code to keep, for a job whose input is untrusted.

**Revisit when:** a measure shows the extra steps are a real cost, and rights can be enforced outside the prompt.

## <a id="d2"></a>D2: Shape of verdict.py

**Chosen:** the command file holds only the command block; `TriageVerdict` is in its own file and the argparse, threshold check and file I/O are in `TriageVerdictCommand.handle` · **Where:** [`.github/scripts/triage/verdict.py`](../../../.github/scripts/triage/verdict.py), [`.github/scripts/erp_ci/triage/commands/triage_verdict_command.py:45`](../../../.github/scripts/erp_ci/triage/commands/triage_verdict_command.py#L45) · **Source:** task K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Command file plus command class | Follows TKT-33; no backlog line; behaviour unchanged | More files |
| Keep the class in `verdict.py` and list it in the backlog | Fewer files | Adds a line to the per-file ignores of [`pyproject.toml`](../../../pyproject.toml), which a new harness file must not do |

**Trade-off:** more files for conformance.

**Revisit when:** TKT-33 changes the command file shape.

## <a id="d3"></a>D3: What links.py accepts

**Chosen:** severity is one of critical, high, normal, low and priority is any positive non-bool integer; the `PRIORITIES` set was removed · **Where:** [`.github/scripts/erp_ci/triage/triage_links.py:38`](../../../.github/scripts/erp_ci/triage/triage_links.py#L38), [`:99`](../../../.github/scripts/erp_ci/triage/triage_links.py#L99) · **Source:** FIX-K08+K03, round 1 review

| Option | For | Against |
| --- | --- | --- |
| ✅ Exact match with what `verdict.py` emits | Closes the gap that stopped the apply job on priority 6 or more; no dependency on the verdict step | The severity list is written twice |
| Keep word and string priorities, widen only the range | Smaller change | Keeps values E-F25-11 does not define and `verdict.py` never writes |
| Import `TriageVerdict.SEVERITIES` | One list | Couples `links.py` to the verdict step |

**Trade-off:** a duplicated four-word list. A change to a severity must edit both places.

**Revisit when:** E-F25-11 changes its severities or sets an upper bound on priority.

## <a id="d4"></a>D4: Test of the contract between steps

**Chosen:** `test_the_decision_file_of_verdict_py_is_accepted` runs `verdict.py` and feeds its file to `links.py` · **Where:** [`tests/ci/triage/links/test_triage_links.py:75`](../../../tests/ci/triage/links/test_triage_links.py#L75) · **Source:** FIX-K08+K03

| Option | For | Against |
| --- | --- | --- |
| ✅ Real output of `verdict.py` | Checks the real contract; would have caught the round 1 defect | Depends on [`tests/ci/triage/verdict/helpers.py`](../../../tests/ci/triage/verdict/helpers.py) |
| Hand-written decision file | Self-contained | Can drift from what `verdict.py` writes |

**Trade-off:** coupling between two test folders.

**Revisit when:** the decision file becomes a shared model with its own schema test.

## 📝 Assumptions behind the choices

- The priority is posted as its decimal string, since E-F25-11 sets no upper bound: supports [D3](#d3).
