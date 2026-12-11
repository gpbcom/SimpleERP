🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D592 The caller comes from a verified token, never from a header

# 📜 D592 The caller comes from a verified token, never from a header

**Status:** ✅ decided

## Context

The closed `devops` service (F25, [D388](../vision/d388-hosted-edition-open-core.md)) learns who calls it from plain
request headers, and trusts them as given:

| What | Header | Read by |
| --- | --- | --- |
| The caller's role (`maintainer`, `hosting-engineer`, `owner`, `administrator`) | `X-SimpleERP-Role` | `RoleGuard` (`erp_devops/api/role_guard.py`), which answers 403 for any other role |
| The caller's company | `X-SimpleERP-Company` | `get_company` (`erp_devops/api/dependencies.py`) |
| The agent run that reads a masked copy | `X-SimpleERP-Run` | `CopyMcpServer` (`erp_devops/api/copy_mcp_server/`) |

Anyone who reaches the service can therefore name themselves a maintainer, or another company. On 10 December 2026, 18
of its 49 `/v1` routes check no role at all, and the console's `nginx.conf` forwards these headers unchanged. T1.25
recorded the trust as provisional, to revisit when the service gets real authentication.

Nothing exposes the service today. Its Helm chart is off by default, its service is a `ClusterIP`, and its network
policy lets in only the agents' runners. Sign-in, tokens and the gateway come in P2
([D410](d410-api-style-and-auth.md), [D414](d414-security-design.md)).

## Options

- **Keep the headers, set by the gateway.** The service trusts whatever reaches it, so one way round the gateway, or one
  gateway mistake, is enough to impersonate anyone.
- **Verify the token in the gateway only.** Same weakness: the service still believes a header.
- **Verify the token in the service, and clean the headers at the gateway.** Two guards, and the service depends on no
  other one for its security. It needs Keycloak, so it waits for P2.

## Choice

**The service verifies the token itself, and the gateway removes the headers**:

- **The gateway removes every `X-SimpleERP-*` header that a client sends**, for every service behind it.
- **The `devops` service takes the user, the company and the role from a signed Keycloak token that it verifies
  itself**: its signature, its issuer, its audience and its expiry. No header names any of the three.
- **Every route but health requires a verified caller**, on the HTTP API, the MCP servers and the A2A agent. Without a
  valid token the answer is 401, and with a valid token that lacks the role it is 403.
- **Until then, the `devops` service stays on a private network**: no ingress, no public address, and the network policy
  of its chart kept.

## Decided by

The owner, on 10 December 2026, during phase P1, after asking whether the roles are communicated through the headers of
the API. [T2.89](../../00-vision/roadmap/phases/03-p2-platform-core.md#t2-89) applies it.

## Consequences

- **Completes [D410](d410-api-style-and-auth.md) and [D414](d414-security-design.md)** for the closed service. It imports
  `erp_models` only (D388), so it has its own token verification and not the policy library of `backend/shared/`.
- **The console signs in through Keycloak** and sends its token, and the agents use their service account's token
  ([REQ-T02-05](../../03-technical/t02-identity-and-access/requirements/req-t02-05-service-accounts.md)).
- **The P1 tickets do not change**: T1.29, T1.30 and T1.31 keep today's headers, and T2.89 waits for them so that it
  covers their routes too.
- **Completed by [D599](../foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 5**: three read-only
  routes (the roadmap, the changelog and the declined requests) need no caller.
- Rules out: a role, a company or a user believed because a header says so, and a public address for the `devops`
  service before T2.89 is merged.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **The public roadmap asks for a caller too.**
    [UC-F25-25](../../02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
    says that anyone can read it, and the rule above excepts health only. Until the owner opens that one read, anyone
    means anyone signed in. **Opened on 2026-12-10** by
    [D599](../foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 5: the roadmap, the changelog and
    the declined requests are read without signing in, and a vote still asks for a caller.
  - **The OpenAPI document and the A2A agent card ask for a caller**, for the same reason.
  - **`X-SimpleERP-Run` names a run, not a caller.** It is still read, but only once the token is verified, and only
    from an agent's service account.
  - **The gateway also removes `X-Company-Id` and `X-User-Id`**, the headers from which `erp_context` reads the company
    and the user of the open services: a client could forge them in the same way.
  - **The open services are not covered beyond that cleaning.** How they receive the company behind the gateway is
    decided in [T2.12](../../00-vision/roadmap/phases/03-p2-platform-core.md#t2-12).

## Related

- [D410 API style and authentication](d410-api-style-and-auth.md): scoped, short-lived tokens.
- [D414 Security design](d414-security-design.md): Keycloak.
- [D388 Hosted edition, open core](../vision/d388-hosted-edition-open-core.md): why the service is closed and apart.
- [D452 Repository maintainers apart from hosting engineers](../ux/d452-repository-maintainer-and-hosting-engineer.md):
  two of the roles.
- [I-T05-01 API gateway](../../03-technical/t05-api-and-webhooks/interfaces/i-t05-01-api-gateway.md) and
  [I-T02-01 OpenID Connect and OAuth 2](../../03-technical/t02-identity-and-access/interfaces/i-t02-01-openid-connect-and-oauth-2.md)
- [P2 Platform core](../../00-vision/roadmap/phases/03-p2-platform-core.md), epic E2.2
- [D600 One layout for the `api` layer](d600-one-layout-for-the-api-layer.md): moves `RoleGuard` to
  `erp_devops/api/middlewares/role.py`.

---

⬅️ [D591 Every identifier is typed with its opaque id, never held as plain text](d591-identifiers-are-typed-never-plain-text.md) · ⬆️ [Up](README.md) ·
➡️ [D593 Data is stored in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md)
