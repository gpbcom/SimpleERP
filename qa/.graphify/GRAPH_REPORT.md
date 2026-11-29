# Graph Report - qa

## Corpus Check
- 51 files · ~15,198 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 478 nodes · 949 edges · 33 communities (11 shown, 22 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 80 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- CheckReport
- cli.py
- AgentSpec
- ContractModel
- registry.py
- AgentRunner
- documents.py
- .blocks
- agents.py
- package.json
- typing
- budgets
- RunContext
- config.py
- logs.py
- AgentResult
- TokenCounts
- .render_prompt
- feature_request.py
- SEAgentStopped
- TestEnvRef

## God Nodes (most connected - your core abstractions)
1. `ContractModel` - 35 edges
2. `CheckReport` - 32 edges
3. `ContractRegistry` - 21 edges
4. `MarkdownDocument` - 21 edges
5. `AgentRunner` - 20 edges
6. `Check` - 19 edges
7. `AgentSpec` - 18 edges
8. `SchemaCheck` - 17 edges
9. `not_built()` - 15 edges
10. `Validation` - 15 edges

## Surprising Connections (you probably didn't know these)
- `AgentFilesCheck` --uses--> `SEAgentFileError`  [INFERRED]
  src/qa_orchestrator/validate/agents_check.py → src/qa_orchestrator/agentfile.py
- `AgentRunner` --uses--> `AgentSpec`  [INFERRED]
  src/qa_orchestrator/agents.py → src/qa_orchestrator/agentfile.py
- `RunContext` --uses--> `AgentSpec`  [INFERRED]
  src/qa_orchestrator/context.py → src/qa_orchestrator/agentfile.py
- `RunContext` --uses--> `AgentFileReader`  [INFERRED]
  src/qa_orchestrator/context.py → src/qa_orchestrator/agentfile.py
- `AgentFilesCheck` --uses--> `AgentFileReader`  [INFERRED]
  src/qa_orchestrator/validate/agents_check.py → src/qa_orchestrator/agentfile.py

## Import Cycles
- None detected.

## Communities (33 total, 22 thin omitted)

### Community 0 - "CheckReport"
Cohesion: 0.06
Nodes (12): AgentFilesCheck, AppendixCheck, Check, CheckReport, Issue, json_path(), LinkCheck, MarkdownDocument (+4 more)

### Community 1 - "cli.py"
Cohesion: 0.09
Nodes (15): approve_dossier(), compile_scenarios(), doctor(), explore(), ledger_sync(), main(), not_built(), outbox_replay() (+7 more)

### Community 2 - "AgentSpec"
Cohesion: 0.12
Nodes (4): AgentFileReader, AgentSpec, load_agent(), SEAgentFileError

### Community 3 - "ContractModel"
Cohesion: 0.09
Nodes (13): ContractModel, Evidence, FindingRefs, Occurrence, SinkRef, SpecBundleRef, Counts, PersonaVerdict (+5 more)

### Community 4 - "registry.py"
Cohesion: 0.13
Nodes (9): FeatureRequest, Finding, MilestoneEvent, MilestoneVerdict, PersonaDossier, Contract, ContractRegistry, ReleaseManifest (+1 more)

### Community 9 - "package.json"
Cohesion: 0.12
Nodes (16): description, devDependencies, jsdom@29.1.1, mermaid@12.3.0, engines, node, license, name (+8 more)

### Community 10 - "typing"
Cohesion: 0.20
Nodes (5): Build, OpenContractModel, BlockingGap, Contradiction, Ambiguity

### Community 11 - "budgets"
Cohesion: 0.11
Nodes (17): agents, default, overrides, budgets, compile_retries, missions_per_persona_per_milestone, parallel_persona_agents, per_run_usd_hard (+9 more)

### Community 13 - "config.py"
Cohesion: 0.21
Nodes (4): AgentBudget, AgentsConfig, Budgets, PersonaMissionBudget

### Community 15 - "AgentResult"
Cohesion: 0.17
Nodes (3): AgentResult, AttemptRecord, run_agent()

### Community 19 - "feature_request.py"
Cohesion: 0.22
Nodes (4): Channel, Impact, RequestEvidence, SpecSearch

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CheckReport` connect `CheckReport` to `agents.py`, `AgentRunner`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `CheckReport` (e.g. with `AgentRunner` and `AgentFilesCheck`) actually correct?**
  _`CheckReport` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `CheckReport` be split into smaller, more focused modules?**
  _Cohesion score 0.05640203154236835 - nodes in this community are weakly interconnected._
- **Why does `ContractRegistry` connect `registry.py` to `CheckReport`, `AgentRunner`, `documents.py`, `agents.py`, `AgentResult`, `.get`, `.__init__`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `ContractRegistry` (e.g. with `AgentRunner` and `FeatureRequest`) actually correct?**
  _`ContractRegistry` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `cli.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09302325581395349 - nodes in this community are weakly interconnected._
- **Why does `AgentRunner` connect `AgentRunner` to `CheckReport`, `AgentSpec`, `registry.py`, `agents.py`, `RunContext`, `config.py`, `AgentResult`, `TokenCounts`, `._log_line`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._