// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'
import { defineComponent, h, nextTick, type Ref } from 'vue'

import { useOnline } from '../../src/work/useOnline'

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function mountProbe() {
  const holder: { online?: Ref<boolean> } = {}
  const Probe = defineComponent({
    setup() {
      holder.online = useOnline()
      return () => h('span', String(holder.online?.value))
    },
  })
  const wrapper = mount(Probe)
  return { wrapper, online: () => holder.online as Ref<boolean> }
}

describe('useOnline', () => {
  afterEach(() => {
    setNavigatorOnline(true)
  })

  it.each([true, false])('starts from navigator.onLine, here %s', (initial) => {
    setNavigatorOnline(initial)
    const { wrapper, online } = mountProbe()
    expect(online().value).toBe(initial)
    wrapper.unmount()
  })

  it('turns false on the offline event and true on the online event', async () => {
    setNavigatorOnline(true)
    const { wrapper, online } = mountProbe()
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online().value).toBe(false)
    window.dispatchEvent(new Event('online'))
    await nextTick()
    expect(online().value).toBe(true)
    wrapper.unmount()
  })

  it('removes its listeners on unmount', async () => {
    setNavigatorOnline(true)
    const { wrapper, online } = mountProbe()
    wrapper.unmount()
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online().value).toBe(true)
  })
})
