// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import StateBadge from '../../src/work/StateBadge.vue'

describe('StateBadge', () => {
  it.each([
    ['recorded', 'Recorded'],
    ['reproduced', 'Reproduced'],
    ['ready', 'Ready'],
    ['backlog', 'Backlog'],
  ])('renders the %s badge with its label', (state, label) => {
    const wrapper = mount(StateBadge, { props: { state, label } })
    const badge = wrapper.get('[data-testid="state-badge"]')
    expect(badge.attributes('data-state')).toBe(state)
    expect(badge.text()).toBe(label)
  })

  it('follows its props when they change', async () => {
    const wrapper = mount(StateBadge, { props: { state: 'recorded', label: 'Recorded' } })
    await wrapper.setProps({ state: 'ready', label: 'Ready' })
    const badge = wrapper.get('[data-testid="state-badge"]')
    expect(badge.attributes('data-state')).toBe('ready')
    expect(badge.text()).toBe('Ready')
  })
})
