// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { createMemoryHistory, createRouter, type Router } from 'vue-router'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { requireRole } from '../../../src/router/requireRole'
import { routes } from '../../../src/router/routes'

let asked: string[] = []
let answer: string[] = []

function aRouter(): Router {
  const router = createRouter({ history: createMemoryHistory(), routes })
  router.beforeEach(requireRole)
  return router
}

beforeEach(() => {
  setActivePinia(createPinia())
  asked = []
  answer = ['maintainer']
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

describe('the current roles store', () => {
  it('calls GET /v1/me once for several guarded navigations', async () => {
    const router = aRouter()
    await router.push('/agent-team/approvals')
    await router.push('/agent-team/work-contracts')
    await router.push('/agent-team/runs')
    expect(asked.filter((url) => url.endsWith('/v1/me'))).toHaveLength(1)
  })

  it('does not call GET /v1/me before a guarded navigation', () => {
    aRouter()
    expect(asked).toEqual([])
  })

  it('keeps the roles it loaded when the answer later changes', async () => {
    const router = aRouter()
    await router.push('/agent-team/approvals')
    answer = []
    await router.push('/agent-team/work-contracts')
    expect(router.currentRoute.value.name).toBe('agentTeamWorkContracts')
  })
})
