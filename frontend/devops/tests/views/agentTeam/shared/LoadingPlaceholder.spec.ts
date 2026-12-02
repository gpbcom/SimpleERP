// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import LoadingPlaceholder from '../../../../src/views/agentTeam/shared/LoadingPlaceholder.vue'

describe('LoadingPlaceholder', () => {
  it('is marked busy for assistive technology', () => {
    const wrapper = mount(LoadingPlaceholder)
    expect(wrapper.attributes('aria-busy')).toBe('true')
  })

  it('draws placeholders for the headings and the table rows', () => {
    const wrapper = mount(LoadingPlaceholder)
    expect(wrapper.element.querySelectorAll('*').length).toBeGreaterThan(2)
  })

  it('shows no data text while it loads', () => {
    const wrapper = mount(LoadingPlaceholder)
    expect(wrapper.text().trim()).toBe('')
  })
})
