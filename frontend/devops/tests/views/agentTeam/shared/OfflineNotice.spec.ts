// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'

import { createDevopsI18n } from '../../../../src/i18n/createDevopsI18n'
import DesktopOnlyNotice from '../../../../src/views/agentTeam/shared/DesktopOnlyNotice.vue'
import OfflineNotice from '../../../../src/views/agentTeam/shared/OfflineNotice.vue'

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function setPhoneWidth(): void {
  Object.defineProperty(window, 'innerWidth', { configurable: true, value: 375 })
  Object.defineProperty(window, 'matchMedia', {
    configurable: true,
    value: (query: string) => ({
      matches: /max-width/.test(query),
      media: query,
      addEventListener: () => undefined,
      removeEventListener: () => undefined,
      addListener: () => undefined,
      removeListener: () => undefined,
    }),
  })
}

describe('OfflineNotice', () => {
  afterEach(() => {
    setOnline(true)
  })

  function mountNotice(reload: () => void = () => undefined) {
    return mount(OfflineNotice, {
      props: { reload },
      slots: { default: '<p data-testid="screen">The screen</p>' },
      global: { plugins: [createDevopsI18n('en')] },
    })
  }

  it('shows the offline notice and its explanation while the browser is offline', () => {
    setOnline(false)
    const text = mountNotice().text()
    expect(text).toContain('Not available offline')
    expect(text).toContain('A back-office screen on live, shared data.')
    expect(text).toContain('reloads the screen when the network is back.')
  })

  it('shows no notice while the browser is online', () => {
    setOnline(true)
    expect(mountNotice().text()).not.toContain('Not available offline')
  })

  it('calls reload when the network comes back', async () => {
    setOnline(false)
    let reloads = 0
    const wrapper = mountNotice(() => {
      reloads += 1
    })
    setOnline(true)
    window.dispatchEvent(new Event('online'))
    await wrapper.vm.$nextTick()
    expect(reloads).toBe(1)
  })

  it('takes precedence over the desktop-only notice on a phone', () => {
    setOnline(false)
    setPhoneWidth()
    const wrapper = mount(OfflineNotice, {
      props: { reload: () => undefined },
      slots: { default: DesktopOnlyNotice },
      global: { plugins: [createDevopsI18n('en')] },
    })
    expect(wrapper.text()).toContain('Not available offline')
    expect(wrapper.text()).not.toContain('Continue on a larger screen')
  })
})
