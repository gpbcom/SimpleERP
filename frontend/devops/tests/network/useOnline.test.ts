// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { defineComponent, effectScope, h, nextTick, type Ref } from 'vue'
import { afterEach, describe, expect, it } from 'vitest'

import { useOnline } from '../../src/network/useOnline'

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function mountProbe() {
  const holder: { online?: Readonly<Ref<boolean>> } = {}
  const Probe = defineComponent({
    setup() {
      holder.online = useOnline().online
      return () => h('span', String(holder.online?.value))
    },
  })
  const wrapper = mount(Probe)
  return { wrapper, online: () => holder.online as Readonly<Ref<boolean>> }
}

describe('useOnline', () => {
  const scopes: Array<ReturnType<typeof effectScope>> = []

  function inScope<T>(run: () => T): T {
    const scope = effectScope()
    scopes.push(scope)
    return scope.run(run) as T
  }

  afterEach(() => {
    scopes.splice(0).forEach((scope) => scope.stop())
    setNavigatorOnline(true)
  })

  it('starts online when the browser says it is online', () => {
    setNavigatorOnline(true)
    const { online } = inScope(() => useOnline())
    expect(online.value).toBe(true)
  })

  it('starts offline when the browser says it is offline', () => {
    setNavigatorOnline(false)
    const { online } = inScope(() => useOnline())
    expect(online.value).toBe(false)
  })

  it('goes offline when the window fires offline', async () => {
    setNavigatorOnline(true)
    const { online } = inScope(() => useOnline())
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online.value).toBe(false)
  })

  it('comes back online when the window fires online', async () => {
    setNavigatorOnline(false)
    const { online } = inScope(() => useOnline())
    setNavigatorOnline(true)
    window.dispatchEvent(new Event('online'))
    await nextTick()
    expect(online.value).toBe(true)
  })

  it('stops following the window once its scope is stopped', async () => {
    setNavigatorOnline(true)
    const scope = effectScope()
    const { online } = scope.run(() => useOnline())!
    scope.stop()
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online.value).toBe(true)
  })

  it('follows the offline and online events alone, as the work screens need', async () => {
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

  it('removes its listeners when the component unmounts', async () => {
    setNavigatorOnline(true)
    const { wrapper, online } = mountProbe()
    wrapper.unmount()
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online().value).toBe(true)
  })
})
