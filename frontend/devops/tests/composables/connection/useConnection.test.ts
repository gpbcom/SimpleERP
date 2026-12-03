// @vitest-environment jsdom
import { effectScope, nextTick } from 'vue'
import { afterEach, describe, expect, it } from 'vitest'

import { useConnection } from '../../../src/composables/connection/useConnection'

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

describe('useConnection', () => {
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
    const { online } = inScope(() => useConnection())
    expect(online.value).toBe(true)
  })

  it('starts offline when the browser says it is offline', () => {
    setNavigatorOnline(false)
    const { online } = inScope(() => useConnection())
    expect(online.value).toBe(false)
  })

  it('goes offline when the window fires offline', async () => {
    setNavigatorOnline(true)
    const { online } = inScope(() => useConnection())
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online.value).toBe(false)
  })

  it('comes back online when the window fires online', async () => {
    setNavigatorOnline(false)
    const { online } = inScope(() => useConnection())
    setNavigatorOnline(true)
    window.dispatchEvent(new Event('online'))
    await nextTick()
    expect(online.value).toBe(true)
  })

  it('stops following the window once its scope is stopped', async () => {
    setNavigatorOnline(true)
    const scope = effectScope()
    const { online } = scope.run(() => useConnection())!
    scope.stop()
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await nextTick()
    expect(online.value).toBe(true)
  })
})
