<p align="center">
  <h1 align="center">🕵️ SimpleERP QA persona fleet</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="JSON Schema 2020-12" src="https://img.shields.io/badge/contracts-JSON%20Schema%202020--12-0B7285">
  <img alt="Claude Agent SDK" src="https://img.shields.io/badge/agents-Claude%20Agent%20SDK%200.2.182-D97757">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Mermaid" src="https://img.shields.io/badge/diagrams-mermaid%2012.3-FF3670?logo=mermaid&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  The <b>QA persona fleet</b> is a set of <b>AI agents that test SimpleERP as its real users would</b>: the
  accountant, the sales administrator and every other <b>persona</b> of the functional specifications, enriched by web
  research on how those people really work. It is a <b>black box tester</b>: it sees the specifications, the release
  manifest, the running UI and the public API, and <b>never the code</b>. Its verdicts come from deterministic scripts,
  so that every bug it reports is reproducible and cites the specification it contradicts.
</p>

> [!NOTE]
> **Status:** phase Q0 (bootstrap) is built: the restored design document, `CLAUDE.md`, the seven contracts as
> schemas, examples and pydantic models, the agent runtime and `qa validate` (QA-001 to QA-004). Every other command
> of `qa` is a stub that names its ticket. Q1 (isolation: runner image, egress allowlist, canary, deny rules) and Q2
> (the test-environment contract, its client and stub, the spec index) come next, then Q3 to Q11
> ([chapter 13](docs/SIMPLEERP-QA-FLEET.md#ch-13)).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The fleet runs for every customer-usable milestone of SimpleERP, P0 to P12: it checks that what the release manifest
declares delivered works as specified, that the specifications cover each persona's real job, and that the common and
persona rules are enforced. It reports bugs and UX issues to the SimpleERP section, and its personas file feature
requests through SimpleERP's own support menu.

It lives in `qa/` of the monorepo by decision [D-16](docs/SIMPLEERP-QA-FLEET.md#s-14-3), and keeps its isolation (C1)
by construction: it is a **separate uv project** with its own lock, it imports no monorepo code, its CI checks out
`qa/` only, and its Claude Code settings deny the monorepo's code folders. Nothing in the monorepo imports it either.

| Delivers | Design |
| --- | --- |
| The design document, its Markdown structure restored, and `CLAUDE.md`, its Appendix A | [QA-001](docs/SIMPLEERP-QA-FLEET.md#s-13-2), [Appendix A](docs/SIMPLEERP-QA-FLEET.md#app-a) |
| The contracts of Appendices C and D, their pydantic models and their validation | [QA-002](docs/SIMPLEERP-QA-FLEET.md#s-13-2), [Appendix C](docs/SIMPLEERP-QA-FLEET.md#app-c) |
| The agent runtime: agent files, `run_agent()`, limits, token accounting, one retry | [QA-003](docs/SIMPLEERP-QA-FLEET.md#s-13-2), [§11.4](docs/SIMPLEERP-QA-FLEET.md#s-11-4) |
| The docs checks of `qa validate`: appendix copies, Mermaid, relative links | [QA-004](docs/SIMPLEERP-QA-FLEET.md#s-13-2), [§12.3](docs/SIMPLEERP-QA-FLEET.md#s-12-3) |

## 💼 Business logic

- **The specs are the oracle.** A finding is a bug only when it contradicts a delivered spec item or decision record;
  the `finding` contract refuses a bug without a spec reference, a quote and its steps to reproduce
  ([§10.2.1](docs/SIMPLEERP-QA-FLEET.md#s-10-2-1)). A company gets tickets it can act on, not opinions.
- **Every expected result cites the spec.** The `scenario` contract refuses a `then` line that cites no `SPEC-` or
  `DR-` reference, and a judge oracle outside a UX scenario ([§5.3](docs/SIMPLEERP-QA-FLEET.md#s-5-3)).
- **Research never invents an obligation.** A dossier need can be mandatory only if it is a regulation
  ([§4.4.3](docs/SIMPLEERP-QA-FLEET.md#s-4-4-3)).
- **Agents stay within their budget.** Every agent call has a turn limit, a wall-clock timeout and a token ceiling, and
  records its tokens by model and type like the build harness's `PROGRESS.md`, so that the cost of QA can be compared
  with the cost of building ([§11.5](docs/SIMPLEERP-QA-FLEET.md#s-11-5)).
- **The design is one document.** `CLAUDE.md` and `contracts/` are copies of its appendices, and `qa validate` fails as
  soon as one drifts, so that agents and people read the same rules (CLAUDE.md §5).

## ⚙️ How it works

```mermaid
flowchart LR
    doc[("docs/SIMPLEERP-QA-FLEET.md")] -->|Appendix A| claude["CLAUDE.md"]
    doc -->|Appendices C, D| contracts[("contracts/")]
    contracts --> models["contracts models (pydantic)"]
    agents[(".claude/agents/*.md")] --> reader["AgentFileReader"]
    reader --> runner["AgentRunner / run_agent()"]
    runner -->|"query()"| sdk["Claude Agent SDK"]
    runner -->|outputs| schemas["SchemaCheck"]
    schemas --> contracts
    cli["qa validate"] --> schemas
    cli --> appendices["AppendixCheck"]
    cli --> mermaid["MermaidCheck"]
    cli --> links["LinkCheck"]
    cli --> agentcheck["AgentFilesCheck"]
    mermaid -->|stdin JSON| node["node tools/mermaid/parse.mjs"]
```

1. **The contracts.** Each schema of [`contracts/`](contracts/) has its pydantic model in
   [`src/qa_orchestrator/contracts/`](src/qa_orchestrator/contracts/), registered with the places its documents live in
   [`registry.py`](src/qa_orchestrator/contracts/registry.py).
2. **Agent files.** [`agentfile.py`](src/qa_orchestrator/agentfile.py) reads the frontmatter and the body of an agent
   of [`.claude/agents/`](.claude/agents/), refuses an unknown key, and fills its `{placeholders}` from the run.
3. **An agent call.** [`agents.py`](src/qa_orchestrator/agents.py) builds the SDK options from the agent (model,
   effort, tools, `maxTurns`), streams `query()` in the call's folder `runs/<run-id>/agents/<agent>/<n>/`, stops it at
   the timeout, the turn limit or the token ceiling, and logs every message. [`usage.py`](src/qa_orchestrator/usage.py)
   counts the tokens by model and type, each API call once.
4. **Validation and retry.** The files the call must write are validated against their contracts; an invalid output is
   retried once with the errors, then recorded as `agent_output_invalid`. The call is written to `call.json`.
5. **`qa validate`.** [`validate/runner.py`](src/qa_orchestrator/validate/runner.py) runs the checks: the schemas and
   every document ([`schemas.py`](src/qa_orchestrator/validate/schemas.py)), the agent files
   ([`agents_check.py`](src/qa_orchestrator/validate/agents_check.py)), the appendix copies
   ([`appendices.py`](src/qa_orchestrator/validate/appendices.py)), the Mermaid blocks, parsed by Node's
   `mermaid.parse` in [`tools/mermaid/parse.mjs`](tools/mermaid/parse.mjs)
   ([`mermaid.py`](src/qa_orchestrator/validate/mermaid.py)), and the relative links
   ([`links.py`](src/qa_orchestrator/validate/links.py)). Each problem is printed with its file and its JSON path or
   line, and any problem fails the command.
6. **The command.** [`cli.py`](src/qa_orchestrator/cli.py) is the `qa` command of §12.3, built with Typer.

## 🕸️ Code graph

![graphify graph of qa](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `ContractModel`,
`CheckReport`, `ContractRegistry`, `MarkdownDocument`, `AgentRunner`, `Check` and `AgentSpec`; the
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder qa
```

## 📁 Structure

```text
qa/
├── CLAUDE.md                     # Appendix A, verbatim: the rules of every agent working here
├── README.md                     # This file
├── pyproject.toml, uv.lock       # The separate uv project, its pinned dependencies, ruff, mypy and pytest
├── package.json, package-lock.json  # The pinned mermaid and jsdom of qa validate
├── .claude/
│   ├── settings.json             # Deny rules on the monorepo's code folders (second isolation layer)
│   └── agents/                   # The agent definitions of §11.3
├── config/
│   ├── qa.yaml                   # Budgets (§7.5) and agent limits (§11.5)
│   └── models.yaml               # Model IDs by role (§11.2)
├── contracts/                    # The schemas of Appendix C
│   └── examples/                 # The examples of Appendix D
├── docs/SIMPLEERP-QA-FLEET.md    # The design document, single source of the design
├── src/qa_orchestrator/
│   ├── cli.py                    # The `qa` command
│   ├── agentfile.py, agents.py   # Agent files and run_agent()
│   ├── context.py, usage.py      # The run context, the token accounting
│   ├── config.py, documents.py, logs.py, paths.py  # Configuration, document reading, JSON logs, the QA root
│   ├── contracts/                # The pydantic models of the contracts
│   ├── validate/                 # The checks of qa validate
│   ├── steps/                    # The steps of a run (QA-032)
│   └── report/                   # The run report (QA-104)
├── tools/
│   ├── qa_tools/                 # Clients, stub, simulators, sinks (Q2 to Q10)
│   └── mermaid/parse.mjs         # mermaid.parse for qa validate
├── tests/
│   ├── unit/                     # The offline unit tests, with a fake SDK transport
│   └── rules/, journeys/, upgrade/, candidates/  # The generated scripts (Q5 to Q7)
└── personas/, catalogue/, scenarios/, fixtures/, ledger/, outbox/, events/, templates/, docker/  # Filled by Q4 to Q11
```

## 🚀 Usage

```bash
cd qa
uv sync
npm ci
uv run qa --help
uv run qa validate
```

`qa validate` prints one line per problem, such as
`contracts/examples/persona-dossier.example.json:$.needs[1].sources[0]: 'S-3' does not match '^S-[0-9]{3}$' [schemas]`,
and exits with 1 when it finds any. An agent is called from Python:

```python
result = await run_agent(
    "triager", "Classify the failures of this run.", ctx, [ExpectedOutput("finding.json", "finding")]
)
```

## 🔧 Configuration

| File | Holds |
| --- | --- |
| [`config/qa.yaml`](config/qa.yaml) | The run budgets of §7.5, and the agent limits: `timeout_s`, `token_ceiling`, `max_turns`, `output_retries`, with overrides by agent |
| [`config/models.yaml`](config/models.yaml) | The model IDs by role; every agent file must use one |
| `QA_ROOT`, `QA_NODE` | The QA root and the Node executable, when they can't be found from the working directory and the path |

## ✅ Testing

```bash
cd qa
uv run ruff check . && uv run ruff format --check . && uv run mypy src tools && uv run pytest -m "not e2e" -n 2
uv run qa validate
```

No test calls a model: the agent tests drive the real SDK through a fake transport
([`tests/unit/fake_transport.py`](tests/unit/fake_transport.py)) that answers its control protocol and plays a script.
[`qa-ci.yml`](../.github/workflows/qa-ci.yml) runs these commands on every pull request that touches `qa/`.

## 📖 Related documentation

- [The design document](docs/SIMPLEERP-QA-FLEET.md), and its decision [D-16](docs/SIMPLEERP-QA-FLEET.md#s-14-3)
- [`CLAUDE.md`](CLAUDE.md), the rules of the agents
- [`AGENT.md`](../AGENT.md), the rules of the monorepo the fleet follows where they are enforced

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
