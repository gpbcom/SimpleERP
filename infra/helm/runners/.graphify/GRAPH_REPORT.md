# Graph Report - runners

## Corpus Check
- 10 files · ~1,228 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 71 nodes · 70 edges · 9 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- egressProxy
- containers
- runner-scale-set.yaml
- Chart.yaml
- image
- flags
- dns
- proxy
- template

## God Nodes (most connected - your core abstractions)
1. `egressProxy` - 7 edges
2. `containers` - 6 edges
3. `securityContext` - 5 edges
4. `dns` - 4 edges
5. `image` - 4 edges
6. `tests` - 4 edges
7. `image` - 4 edges
8. `aiGateway` - 3 edges
9. `flags` - 3 edges
10. `proxy` - 3 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (9 total, 0 thin omitted)

### Community 0 - "egressProxy"
Cohesion: 0.17
Nodes (11): aiGateway, host, port, clusterDomain, controllerNamespace, egressProxy, allowedHosts, deniedCidrs (+3 more)

### Community 1 - "containers"
Cohesion: 0.17
Nodes (12): command, env, image, name, securityContext, name, value, allowPrivilegeEscalation (+4 more)

### Community 2 - "runner-scale-set.yaml"
Cohesion: 0.20
Nodes (9): controllerServiceAccount, name, namespace, githubConfigSecret, githubConfigUrl, maxRunners, minRunners, runnerGroup (+1 more)

### Community 3 - "Chart.yaml"
Cohesion: 0.22
Nodes (8): annotations, simpleerp.io/arc-chart-version, apiVersion, appVersion, description, name, type, version

### Community 4 - "image"
Cohesion: 0.32
Nodes (8): image, pullPolicy, repository, tag, tests, allowedUrl, image, refusedHost

### Community 5 - "flags"
Cohesion: 0.40
Nodes (4): flags, logLevel, watchSingleNamespace, replicaCount

### Community 6 - "dns"
Cohesion: 0.40
Nodes (5): dns, namespace, podLabels, port, k8s-app

### Community 7 - "proxy"
Cohesion: 0.40
Nodes (5): url, url, proxy, http, https

### Community 8 - "template"
Cohesion: 0.40
Nodes (5): simpleerp.io/role, labels, template, metadata, spec

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `template` connect `template` to `runner-scale-set.yaml`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Why does `containers` connect `containers` to `template`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Why does `spec` connect `template` to `containers`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._