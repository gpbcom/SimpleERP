# Graph Report - helm

## Corpus Check
- 10 files · ~1,114 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 84 nodes · 78 edges · 9 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- backoffice/values.yaml
- platform/values.yaml
- Chart.yaml
- image
- backoffice/Chart.yaml
- platform/Chart.yaml
- image
- image
- service

## God Nodes (most connected - your core abstractions)
1. `dependencies` - 4 edges
2. `image` - 4 edges
3. `image` - 4 edges
4. `image` - 4 edges
5. `service` - 3 edges
6. `service` - 3 edges
7. `global` - 2 edges
8. `image` - 2 edges
9. `probe` - 2 edges
10. `global` - 2 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (9 total, 0 thin omitted)

### Community 0 - "backoffice/values.yaml"
Cohesion: 0.11
Nodes (17): affinity, clusterDomain, containerPort, enabled, env, image, name, nodeSelector (+9 more)

### Community 1 - "platform/values.yaml"
Cohesion: 0.11
Nodes (17): affinity, containerPort, enabled, env, image, name, nodeSelector, podSecurityContext (+9 more)

### Community 2 - "Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 3 - "image"
Cohesion: 0.20
Nodes (9): backoffice, enabled, global, image, prefix, pullPolicy, tag, platform (+1 more)

### Community 4 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 5 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 6 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

### Community 7 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

### Community 8 - "service"
Cohesion: 0.67
Nodes (3): service, port, type

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `global` connect `image` to `backoffice/values.yaml`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `global` connect `image` to `platform/values.yaml`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._