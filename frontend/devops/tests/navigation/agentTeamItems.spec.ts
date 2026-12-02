// @vitest-environment jsdom
import { flushPromises, mount } from '@vue/test-utils'
import { createPinia } from 'pinia'
import { createMemoryHistory, createRouter } from 'vue-router'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createDevopsI18n } from '../../src/i18n/createDevopsI18n'
import { navigationItems } from '../../src/navigation/items'
import { requireRole } from '../../src/router/requireRole'
import { routes } from '../../src/router/routes'
import AppShell from '../../src/shell/AppShell.vue'

const ENTRIES: Array<{ href: string; label: string; roles: string[] }> = [
  { href: '/agent-team/runs', label: 'agentTeam.navigation.runResume', roles: ['hosting_engineer', 'maintainer', 'owner'] },
  { href: '/agent-team/approvals', label: 'agentTeam.navigation.contractApproval', roles: ['maintainer'] },
  { href: '/agent-team/work-contracts', label: 'agentTeam.navigation.workContracts', roles: ['maintainer'] },
  { href: '/agent-team/agent-roles', label: 'agentTeam.navigation.agentRoles', roles: ['maintainer', 'hosting_engineer'] },
  { href: '/agent-team/worker-handoffs', label: 'agentTeam.navigation.workerHandoffs', roles: ['maintainer'] },
  { href: '/agent-team/verifications', label: 'agentTeam.navigation.verifications', roles: ['maintainer'] },
  { href: '/agent-team/run-checkpoints', label: 'agentTeam.navigation.runCheckpoints', roles: ['hosting_engineer', 'maintainer', 'owner'] },
]

const ROLES = ['maintainer', 'hosting_engineer', 'owner', 'customer']

async function sidebarFor(role: string): Promise<string[]> {
  vi.stubGlobal(
    'fetch',
    async (): Promise<Response> =>
      new Response(JSON.stringify({ roles: [role] }), { status: 200, headers: { 'content-type': 'application/json' } }),
  )
  const router = createRouter({ history: createMemoryHistory(), routes })
  router.beforeEach(requireRole)
  await router.push('/requests')
  const wrapper = mount(AppShell, { global: { plugins: [createPinia(), router, createDevopsI18n('en')] } })
  await flushPromises()
  const hrefs = wrapper.findAll('nav a').map((link) => link.attributes('href') ?? '')
  wrapper.unmount()
  return hrefs.filter((href) => href.startsWith('/agent-team'))
}

beforeEach(() => {
  window.matchMedia = ((query: string) => ({
    matches: false,
    media: query,
    addEventListener: () => undefined,
    removeEventListener: () => undefined,
  })) as unknown as typeof window.matchMedia
})

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('the agent-team sidebar entries', () => {
  it.each(ROLES)('shows the right entries to the role %s', async (role) => {
    const shown = await sidebarFor(role)
    const expected = ENTRIES.filter((entry) => entry.roles.includes(role)).map((entry) => entry.href)
    expect([...shown].sort()).toEqual([...expected].sort())
  })

  it.each(ENTRIES)('labels $href with $label', ({ href, label }) => {
    expect(navigationItems.find((candidate) => candidate.to === href)?.labelKey).toBe(label)
  })

  it('adds no entry for the detail screens', () => {
    expect(navigationItems.filter((item) => item.to.startsWith('/agent-team'))).toHaveLength(ENTRIES.length)
  })
})
