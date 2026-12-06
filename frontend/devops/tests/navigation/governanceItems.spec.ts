import { describe, expect, it } from 'vitest'

import { navigationItems } from '../../src/navigation/items'

interface Entry {
  id: string
  to: string
  labelKey: string
  roles: string[]
}

const ENTRIES: Entry[] = [
  { id: 'approvals', to: '/approvals', labelKey: 'approval.approvalsList.title', roles: ['maintainer'] },
  { id: 'revisions', to: '/revisions', labelKey: 'agentPullRequest.revisions.title', roles: ['maintainer', 'owner'] },
  { id: 'agent-rights', to: '/agent-rights', labelKey: 'agentRun.agentRights.title', roles: ['hosting-engineer', 'maintainer'] },
  { id: 'agent-costs', to: '/agent-costs', labelKey: 'agentRun.agentCosts.title', roles: ['hosting-engineer', 'maintainer', 'owner'] },
  { id: 'agent-quality', to: '/agent-quality', labelKey: 'approval.agentQuality.title', roles: ['maintainer'] },
  { id: 'agent-runs', to: '/agent-runs', labelKey: 'agentRun.agentRuns.title', roles: ['maintainer', 'hosting-engineer'] },
]

function itemOf(id: string): (typeof navigationItems)[number] | undefined {
  return navigationItems.find((candidate) => candidate.id === id)
}

describe('TestGovernanceItems', () => {
  it.each(ENTRIES)('has the item $id', ({ id }) => {
    expect(itemOf(id)).toBeDefined()
  })

  it.each(ENTRIES)('$id goes to $to', ({ id, to }) => {
    expect(itemOf(id)?.to).toBe(to)
  })

  it.each(ENTRIES)('$id is labelled $labelKey', ({ id, labelKey }) => {
    expect(itemOf(id)?.labelKey).toBe(labelKey)
  })

  it.each(ENTRIES)('$id is shown to the roles $roles', ({ id, roles }) => {
    expect([...(itemOf(id)?.roles ?? [])].sort()).toEqual([...roles].sort())
  })

  it('has no item for the review screen', () => {
    expect(navigationItems.some((item) => item.to === '/approvals/review')).toBe(false)
  })
})
