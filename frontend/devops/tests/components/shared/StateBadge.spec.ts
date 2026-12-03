// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import StateBadge from '../../../src/components/shared/StateBadge.vue'

describe('StateBadge', () => {
  it.each(['neutral', 'success', 'warning', 'error'])('writes the state name as text in the %s tone', (tone) => {
    const wrapper = mount(StateBadge, { props: { label: 'Awaiting approval', tone } })
    expect(wrapper.text()).toBe('Awaiting approval')
  })

  it('never leaves the state to its colour alone', () => {
    const wrapper = mount(StateBadge, { props: { label: 'Refused', tone: 'error' } })
    expect(wrapper.text().length).toBeGreaterThan(0)
    expect(wrapper.find('[aria-hidden="true"]').exists()).toBe(false)
  })

  it('carries no test identifier when it has no state', () => {
    const wrapper = mount(StateBadge, { props: { label: 'Plain' } })
    expect(wrapper.find('[data-testid="state-badge"]').exists()).toBe(false)
  })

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
