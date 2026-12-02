// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'

import { createDevopsI18n } from '../../../../src/i18n/createDevopsI18n'
import DesktopOnlyNotice from '../../../../src/views/agentTeam/shared/DesktopOnlyNotice.vue'

function setWidth(widthPx: number): void {
  Object.defineProperty(window, 'innerWidth', { configurable: true, value: widthPx })
  const matches = (query: string): boolean => {
    const max = /max-width:\s*(\d+)px/.exec(query)
    const min = /min-width:\s*(\d+)px/.exec(query)
    return (!max || widthPx <= Number(max[1])) && (!min || widthPx >= Number(min[1]))
  }
  Object.defineProperty(window, 'matchMedia', {
    configurable: true,
    value: (query: string) => ({
      matches: matches(query),
      media: query,
      addEventListener: () => undefined,
      removeEventListener: () => undefined,
      addListener: () => undefined,
      removeListener: () => undefined,
    }),
  })
}

function mountNotice() {
  return mount(DesktopOnlyNotice, {
    slots: { default: '<p data-testid="screen">The screen</p>' },
    global: { plugins: [createDevopsI18n('en')] },
  })
}

describe('DesktopOnlyNotice', () => {
  afterEach(() => {
    setWidth(1024)
  })

  it.each([375, 767])('shows the larger screen notice and hides the slot at %i px', (widthPx) => {
    setWidth(widthPx)
    const wrapper = mountNotice()
    expect(wrapper.text()).toContain('Continue on a larger screen')
    expect(wrapper.find('[data-testid="screen"]').exists()).toBe(false)
  })

  it.each([768, 1280])('shows the slot and no notice at %i px', (widthPx) => {
    setWidth(widthPx)
    const wrapper = mountNotice()
    expect(wrapper.find('[data-testid="screen"]').exists()).toBe(true)
    expect(wrapper.text()).not.toContain('Continue on a larger screen')
  })
})
