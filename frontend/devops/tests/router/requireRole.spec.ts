// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { createMemoryHistory, createRouter, type Router } from 'vue-router'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { requireRole } from '../../src/router/requireRole'
import { routes } from '../../src/router/routes'

const ROLES = ['maintainer', 'hosting_engineer', 'owner', 'customer']

const RULES: Array<[string, string, string[]]> = [
  ['agentTeamContractApproval', '/agent-team/approvals', ['maintainer']],
  ['agentTeamWorkers', '/agent-team/runs/r1/workers', ['maintainer', 'hosting_engineer']],
  ['agentTeamDraftPullRequest', '/agent-team/runs/r1/draft', ['maintainer', 'owner']],
  ['agentTeamRunResume', '/agent-team/runs', ['hosting_engineer', 'maintainer', 'owner']],
  ['agentTeamAgentRoles', '/agent-team/agent-roles', ['maintainer', 'hosting_engineer']],
  ['agentTeamRunCheckpoints', '/agent-team/run-checkpoints', ['hosting_engineer', 'maintainer', 'owner']],
]

const CASES = RULES.flatMap(([name, url, allowed]) =>
  ROLES.map((role) => ({ name, url, role, allowed: allowed.includes(role) })),
)

let asked: string[] = []
let answer: string[] = []

function aRouter(): Router {
  const router = createRouter({ history: createMemoryHistory(), routes })
  if (!router.hasRoute('home')) {
    router.addRoute({ path: '/home-for-tests', name: 'home', component: { template: '<div />' } })
  }
  router.beforeEach(requireRole)
  return router
}

beforeEach(() => {
  setActivePinia(createPinia())
  asked = []
  vi.stubGlobal('fetch', async (input: RequestInfo | URL): Promise<Response> => {
    asked.push(String(input))
    return new Response(JSON.stringify({ roles: answer }), {
      status: 200,
      headers: { 'content-type': 'application/json' },
    })
  })
})

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('requireRole', () => {
  it.each(CASES)('$role on $name is let in: $allowed', async ({ name, url, role, allowed }) => {
    answer = [role as string]
    const router = aRouter()
    await router.push(url as string)
    expect(router.currentRoute.value.name).toBe(allowed ? name : 'home')
  })

  it('turns a user with no role away', async () => {
    answer = []
    const router = aRouter()
    await router.push('/agent-team/runs')
    expect(router.currentRoute.value.name).toBe('home')
  })

  it('lets a user with several roles in when one is listed', async () => {
    answer = ['customer', 'maintainer']
    const router = aRouter()
    await router.push('/agent-team/approvals')
    expect(router.currentRoute.value.name).toBe('agentTeamContractApproval')
  })

  it('loads no data when it turns a user away', async () => {
    answer = ['customer']
    const router = aRouter()
    await router.push('/agent-team/approvals')
    expect(asked.filter((url) => !url.endsWith('/v1/me'))).toEqual([])
  })
})
