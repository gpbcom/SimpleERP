// @vitest-environment jsdom
import { createMemoryHistory, createRouter, type Router } from 'vue-router'
import { describe, expect, it } from 'vitest'

import { routes } from '../../src/router/routes'

interface Expected {
  name: string
  path: string
  titleKey: string
  roles: string[]
}

const EXPECTED: Expected[] = [
  { name: 'approvals-list', path: '/approvals', titleKey: 'approval.approvalsList.title', roles: ['maintainer'] },
  { name: 'approvals', path: '/approvals/review', titleKey: 'approval.approvals.title', roles: ['maintainer', 'hosting-engineer'] },
  { name: 'revisions', path: '/revisions', titleKey: 'agentPullRequest.revisions.title', roles: ['maintainer', 'owner'] },
  { name: 'agent-rights', path: '/agent-rights', titleKey: 'agentRun.agentRights.title', roles: ['hosting-engineer', 'maintainer'] },
  { name: 'agent-costs', path: '/agent-costs', titleKey: 'agentRun.agentCosts.title', roles: ['hosting-engineer', 'maintainer', 'owner'] },
  { name: 'agent-quality', path: '/agent-quality', titleKey: 'approval.agentQuality.title', roles: ['maintainer'] },
  { name: 'agent-runs-list', path: '/agent-runs', titleKey: 'agentRun.agentRuns.title', roles: ['maintainer', 'hosting-engineer'] },
]

function aRouter(): Router {
  return createRouter({ history: createMemoryHistory(), routes })
}

function recordOf(name: string): ReturnType<Router['getRoutes']>[number] | undefined {
  return aRouter()
    .getRoutes()
    .find((route) => route.name === name)
}

describe('TestGovernanceRoutes', () => {
  it.each(EXPECTED)('$name has its path $path', ({ name, path }) => {
    expect(recordOf(name)?.path).toBe(path)
  })

  it.each(EXPECTED)('$name resolves its path to its own name', ({ name, path }) => {
    expect(aRouter().resolve(path).name).toBe(name)
  })

  it.each(EXPECTED)('$name has the title key $titleKey', ({ name, titleKey }) => {
    expect(recordOf(name)?.meta.titleKey).toBe(titleKey)
  })

  it.each(EXPECTED)('$name reads the roles $roles', ({ name, roles }) => {
    expect([...((recordOf(name)?.meta.roles as string[] | undefined) ?? [])].sort()).toEqual([...roles].sort())
  })

  it('registers each of the seven governance routes exactly once', () => {
    const names = aRouter()
      .getRoutes()
      .map((route) => String(route.name ?? ''))
    const pinned = EXPECTED.map((entry) => entry.name)
    expect(pinned).toHaveLength(7)
    expect(names.filter((name) => pinned.includes(name)).sort()).toEqual([...pinned].sort())
  })
})
