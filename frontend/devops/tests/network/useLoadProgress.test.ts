import { effectScope } from 'vue'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { useLoadProgress } from '../../src/network/useLoadProgress'

describe('useLoadProgress', () => {
  const scopes: Array<ReturnType<typeof effectScope>> = []

  function inScope<T>(run: () => T): T {
    const scope = effectScope()
    scopes.push(scope)
    return scope.run(run) as T
  }

  beforeEach(() => {
    vi.useFakeTimers()
  })

  afterEach(() => {
    scopes.splice(0).forEach((scope) => scope.stop())
    vi.useRealTimers()
  })

  it('is not slow before a load starts', () => {
    const { slow } = inScope(() => useLoadProgress())
    expect(slow.value).toBe(false)
  })

  it('is not slow just under the default threshold of one second', () => {
    const { slow, start } = inScope(() => useLoadProgress())
    start()
    vi.advanceTimersByTime(999)
    expect(slow.value).toBe(false)
  })

  it('turns slow once a load passes the default threshold of one second', () => {
    const { slow, start } = inScope(() => useLoadProgress())
    start()
    vi.advanceTimersByTime(1000)
    expect(slow.value).toBe(true)
  })

  it('uses the threshold it is given', () => {
    const { slow, start } = inScope(() => useLoadProgress(300))
    start()
    vi.advanceTimersByTime(299)
    expect(slow.value).toBe(false)
    vi.advanceTimersByTime(1)
    expect(slow.value).toBe(true)
  })

  it('never turns slow when the load stops in time', () => {
    const { slow, start, stop } = inScope(() => useLoadProgress())
    start()
    vi.advanceTimersByTime(500)
    stop()
    vi.advanceTimersByTime(5000)
    expect(slow.value).toBe(false)
  })

  it('clears slow when the load stops', () => {
    const { slow, start, stop } = inScope(() => useLoadProgress())
    start()
    vi.advanceTimersByTime(1500)
    stop()
    expect(slow.value).toBe(false)
  })

  it('times a second load from its own start', () => {
    const { slow, start, stop } = inScope(() => useLoadProgress())
    start()
    vi.advanceTimersByTime(1500)
    stop()
    start()
    vi.advanceTimersByTime(900)
    expect(slow.value).toBe(false)
    vi.advanceTimersByTime(100)
    expect(slow.value).toBe(true)
  })

  it('leaves no timer running once its scope is stopped', () => {
    const scope = effectScope()
    const { start } = scope.run(() => useLoadProgress())!
    start()
    scope.stop()
    expect(vi.getTimerCount()).toBe(0)
  })
})
