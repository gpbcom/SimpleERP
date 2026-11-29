// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'
import { nextTick } from 'vue'

import { i18nKey, type DevopsI18n } from '../../../src/i18n/createDevopsI18n'
import OfflineBanner from '../../../src/components/states/OfflineBanner.vue'

const MESSAGES: Record<string, string> = { 'connection.lost': 'The connection is lost' }

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function mountBanner() {
  const t = (key: string): string => MESSAGES[key] ?? key
  const i18n: DevopsI18n = { locale: 'en', t, install: () => undefined }
  return mount(OfflineBanner, {
    global: { provide: { [i18nKey as symbol]: i18n }, mocks: { $t: t } },
  })
}

describe('OfflineBanner', () => {
  afterEach(() => {
    setNavigatorOnline(true)
  })

  it('renders nothing while the connection is up', () => {
    setNavigatorOnline(true)
    const wrapper = mountBanner()
    expect(wrapper.find('[role="status"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('renders a status banner saying the connection is lost when offline', () => {
    setNavigatorOnline(false)
    const wrapper = mountBanner()
    expect(wrapper.get('[role="status"]').text()).toContain('The connection is lost')
    wrapper.unmount()
  })

  it('appears when the window goes offline', async () => {
    setNavigatorOnline(true)
    const wrapper = mountBanner()
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(wrapper.find('[role="status"]').exists()).toBe(true)
    wrapper.unmount()
  })

  it('disappears when the connection is back', async () => {
    setNavigatorOnline(false)
    const wrapper = mountBanner()
    setNavigatorOnline(true)
    window.dispatchEvent(new Event('online'))
    await nextTick()
    expect(wrapper.find('[role="status"]').exists()).toBe(false)
    wrapper.unmount()
  })
})
