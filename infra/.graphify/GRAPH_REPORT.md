# Graph Report - infra

## Corpus Check
- 86 files · ~7,231 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 245 nodes · 244 edges · 19 communities (18 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- devops/values.yaml
- backoffice/values.yaml
- egressProxy
- platform/values.yaml
- containers
- platform
- healthcheck
- runner-scale-set.yaml
- helm/values.yaml
- helm/Chart.yaml
- postgres
- runners/Chart.yaml
- backoffice/Chart.yaml
- devops/Chart.yaml
- platform/Chart.yaml
- services
- install.sh script
- flags
- measure-memory.sh

## God Nodes (most connected - your core abstractions)
1. `postgres` - 7 edges
2. `egressProxy` - 7 edges
3. `healthcheck` - 6 edges
4. `platform` - 6 edges
5. `healthcheck` - 6 edges
6. `backoffice` - 6 edges
7. `healthcheck` - 6 edges
8. `containers` - 6 edges
9. `securityContext` - 5 edges
10. `services` - 4 edges

## Surprising Connections (you probably didn't know these)
- `install.sh script` --calls--> `check-machine.sh script`  [EXTRACTED]
  compose/install.sh → compose/check-machine.sh

## Import Cycles
- None detected.

## Communities (19 total, 1 thin omitted)

### Community 0 - "devops/values.yaml"
Cohesion: 0.07
Nodes (26): affinity, containerPort, enabled, env, global, image, image, name (+18 more)

### Community 1 - "backoffice/values.yaml"
Cohesion: 0.08
Nodes (25): affinity, clusterDomain, containerPort, enabled, env, global, image, image (+17 more)

### Community 2 - "egressProxy"
Cohesion: 0.09
Nodes (24): aiGateway, host, port, clusterDomain, controllerNamespace, dns, namespace, podLabels (+16 more)

### Community 3 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 4 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 5 - "platform"
Cohesion: 0.13
Nodes (14): postgres, name, depends_on, image, ports, restart, condition, file (+6 more)

### Community 6 - "healthcheck"
Cohesion: 0.21
Nodes (15): depends_on, healthcheck, image, ports, restart, platform, interval, retries (+7 more)

### Community 7 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 8 - "helm/values.yaml"
Cohesion: 0.17
Nodes (11): backoffice, enabled, devops, enabled, global, image, prefix, pullPolicy (+3 more)

### Community 9 - "helm/Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 10 - "postgres"
Cohesion: 0.22
Nodes (9): POSTGRES_DB, POSTGRES_PASSWORD_FILE, POSTGRES_USER, environment, image, restart, secrets, volumes (+1 more)

### Community 11 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 12 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 13 - "devops/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 14 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 15 - "services"
Cohesion: 0.33
Nodes (5): ports, ports, services, backoffice, platform

### Community 16 - "install.sh script"
Cohesion: 0.50
Nodes (3): check-machine.sh script, install.sh script, usage()

### Community 17 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `platform` to `postgres`, `healthcheck`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `devops/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Why does `postgres` connect `postgres` to `platform`, `healthcheck`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `template` connect `containers` to `runner-scale-set.yaml`?**
  _High betweenness centrality (0.009) - this node is a cross-community bridge._
- **Should `egressProxy` be split into smaller, more focused modules?**
  _Cohesion score 0.09 - nodes in this community are weakly interconnected._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._