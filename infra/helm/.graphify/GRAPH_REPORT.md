# Graph Report - helm

## Corpus Check
- 20 files · ~2,342 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 155 nodes · 148 edges · 13 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- platform/values.yaml
- backoffice/values.yaml
- egressProxy
- containers
- runner-scale-set.yaml
- Chart.yaml
- image
- runners/Chart.yaml
- backoffice/Chart.yaml
- platform/Chart.yaml
- image
- flags
- dns

## God Nodes (most connected - your core abstractions)
1. `egressProxy` - 7 edges
2. `containers` - 6 edges
3. `securityContext` - 5 edges
4. `dependencies` - 4 edges
5. `image` - 4 edges
6. `image` - 4 edges
7. `dns` - 4 edges
8. `image` - 4 edges
9. `tests` - 4 edges
10. `image` - 4 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (13 total, 0 thin omitted)

### Community 0 - "platform/values.yaml"
Cohesion: 0.09
Nodes (22): affinity, containerPort, enabled, env, global, image, image, name (+14 more)

### Community 1 - "backoffice/values.yaml"
Cohesion: 0.10
Nodes (20): affinity, clusterDomain, containerPort, enabled, env, image, name, nodeSelector (+12 more)

### Community 2 - "egressProxy"
Cohesion: 0.12
Nodes (19): aiGateway, host, port, clusterDomain, controllerNamespace, egressProxy, allowedHosts, deniedCidrs (+11 more)

### Community 3 - "containers"
Cohesion: 0.12
Nodes (17): command, env, image, name, securityContext, name, value, simpleerp.io/role (+9 more)

### Community 4 - "runner-scale-set.yaml"
Cohesion: 0.13
Nodes (14): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, url, url, maxRunners (+6 more)

### Community 5 - "Chart.yaml"
Cohesion: 0.18
Nodes (10): apiVersion, appVersion, dependencies, condition, name, version, description, name (+2 more)

### Community 6 - "image"
Cohesion: 0.20
Nodes (9): backoffice, enabled, global, image, prefix, pullPolicy, tag, platform (+1 more)

### Community 7 - "runners/Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 8 - "backoffice/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 9 - "platform/Chart.yaml"
Cohesion: 0.29
Nodes (6): apiVersion, appVersion, description, name, type, version

### Community 10 - "image"
Cohesion: 0.40
Nodes (5): global, image, prefix, pullPolicy, tag

### Community 11 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

### Community 12 - "dns"
Cohesion: 0.40
Nodes (5): dns, namespace, podLabels, port, k8s-app

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `template` connect `containers` to `runner-scale-set.yaml`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `platform/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._
- **Should `backoffice/values.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._
- **Should `egressProxy` be split into smaller, more focused modules?**
  _Cohesion score 0.11578947368421053 - nodes in this community are weakly interconnected._
- **Should `containers` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Should `runner-scale-set.yaml` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._