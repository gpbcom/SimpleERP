// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import StateBadge from '../../../../src/views/agentTeam/shared/StateBadge.vue'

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
})
