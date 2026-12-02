// @vitest-environment jsdom
import { ApiProblemError } from '@simpleerp/api-client'
import { flushPromises, mount } from '@vue/test-utils'
import { createPinia } from 'pinia'
import { afterEach, describe, expect, it } from 'vitest'
import { defineComponent, h } from 'vue'

import { useScreenState } from '../../../../src/views/agentTeam/shared/useScreenState'

type Item = { name: string }
type Context = { roles: string[] }
type Loaded = { item: Item | null; context: Context }
type Screen = ReturnType<typeof useScreenState<Item, Context>>

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function run(load: () => Promise<Loaded>, readOnly = false) {
  const pinia = createPinia()
  let screen!: Screen
  const host = defineComponent({
    setup() {
      screen = useScreenState<Item, Context>(load, () => readOnly)
      return () => h('div')
    },
  })
  mount(host, { global: { plugins: [pinia] } })
  return { screen, pinia }
}

describe('useScreenState', () => {
  afterEach(() => {
    setOnline(true)
  })

  it('is loading until the load settles', () => {
    const { screen } = run(() => new Promise<Loaded>(() => undefined))
    expect(screen.state.value).toBe('loading')
  })

  it('is normal with its item and context once loaded', async () => {
    const { screen } = run(async () => ({ item: { name: 'C1' }, context: { roles: ['maintainer'] } }))
    await flushPromises()
    expect(screen.state.value).toBe('normal')
    expect(screen.item.value).toEqual({ name: 'C1' })
    expect(screen.context.value).toEqual({ roles: ['maintainer'] })
  })

  it('is empty when the item is null', async () => {
    const { screen } = run(async () => ({ item: null, context: { roles: [] } }))
    await flushPromises()
    expect(screen.state.value).toBe('empty')
  })

  it('is read only when the screen is read only and an item is loaded', async () => {
    const { screen } = run(async () => ({ item: { name: 'C1' }, context: { roles: [] } }), true)
    await flushPromises()
    expect(screen.state.value).toBe('readOnly')
  })

  it('goes to error on a thrown ApiProblemError and puts the refusal in the error store', async () => {
    const { screen, pinia } = run(async () => {
      throw new ApiProblemError('SE-DEVOPS-REFUSED', 409)
    })
    await flushPromises()
    expect(screen.state.value).toBe('error')
    expect(JSON.stringify(Object.values(pinia.state.value))).toContain('SE-DEVOPS-REFUSED')
  })

  it('is offline while the browser is offline', async () => {
    setOnline(false)
    const { screen } = run(async () => ({ item: { name: 'C1' }, context: { roles: [] } }))
    await flushPromises()
    expect(screen.state.value).toBe('offline')
  })

  it('leaves the error when reload succeeds', async () => {
    let calls = 0
    const { screen } = run(async () => {
      calls += 1
      if (calls === 1) throw new ApiProblemError('SE-DEVOPS-REFUSED', 409)
      return { item: { name: 'C1' }, context: { roles: [] } }
    })
    await flushPromises()
    await screen.reload()
    await flushPromises()
    expect(calls).toBe(2)
    expect(screen.state.value).toBe('normal')
  })

  it('reloads when the network comes back', async () => {
    setOnline(false)
    let calls = 0
    const { screen } = run(async () => {
      calls += 1
      return { item: { name: 'C1' }, context: { roles: [] } }
    })
    await flushPromises()
    setOnline(true)
    window.dispatchEvent(new Event('online'))
    await flushPromises()
    expect(calls).toBeGreaterThanOrEqual(1)
    expect(screen.state.value).toBe('normal')
  })
})
