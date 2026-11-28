# Graph Report - devops

## Corpus Check
- 91 files · ~5,748 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 396 nodes · 684 edges · 34 communities (8 shown, 26 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 14 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config_service.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- file
- enum
- ServiceHealth
- github/exceptions/__init__.py
- SEInvalidUserTicketException
- VulnerabilityCase
- RequestStatus
- SEConfigStorageError
- SEDevopsConfigError
- SELoggingConfigInvalidError

## God Nodes (most connected - your core abstractions)
1. `SEInvalidVulnerabilityCaseException` - 25 edges
2. `SEInvalidBugOrFeatureRequestException` - 12 edges
3. `SEInvalidRequestStatusException` - 12 edges
4. `AppBuilder` - 11 edges
5. `SEInvalidUserFeatureException` - 11 edges
6. `SEInvalidUserTicketException` - 11 edges
7. `HealthService` - 11 edges
8. `ConfigFileRepository` - 11 edges
9. `ServiceHealth` - 10 edges
10. `HealthRouter` - 9 edges

## Surprising Connections (you probably didn't know these)
- `HealthRouter` --uses--> `ServiceHealth`  [INFERRED]
  src/erp_devops/api/http/health_router.py → src/erp_devops/models/health/service_health.py
- `HealthService` --uses--> `ServiceHealth`  [INFERRED]
  src/erp_devops/service/health/health_service.py → src/erp_devops/models/health/service_health.py
- `AppFactory` --uses--> `AppBuilder`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/http/app_builder.py
- `AppFactory` --uses--> `ConfigService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/config/config_service.py
- `AppFactory` --uses--> `LoggingService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/logs/logging_service.py

## Import Cycles
- None detected.

## Communities (34 total, 26 thin omitted)

### Community 0 - "config_service.py"
Cohesion: 0.06
Nodes (9): AppFactory, AppBuilder, AppLifespan, HealthRouter, DevopsConfig, ConfigService, HealthService, LoggingService (+1 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.09
Nodes (11): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+3 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.12
Nodes (11): SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix, SEVulnerabilityCaseInvalidSeverity (+3 more)

### Community 3 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 4 - "enum"
Cohesion: 0.08
Nodes (5): UserFeatureLabel, UserTicketLabel, RequestKind, RequestState, VulnerabilitySeverity

### Community 5 - "ServiceHealth"
Cohesion: 0.11
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 6 - "github/exceptions/__init__.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 7 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

## Knowledge Gaps
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ConfigFileRepository` connect `config_service.py` to `SEConfigStorageError`, `.__init__`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `AppBuilder` (e.g. with `AppFactory` and `AppLifespan`) actually correct?**
  _`AppBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `config_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05888376856118792 - nodes in this community are weakly interconnected._
- **Why does `VulnerabilityCase` connect `VulnerabilityCase` to `SEInvalidVulnerabilityCaseException`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._
- **Why does `LoggingService` connect `config_service.py` to `.__init__`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `SEInvalidVulnerabilityCaseException` be split into smaller, more focused modules?**
  _Cohesion score 0.11794871794871795 - nodes in this community are weakly interconnected._