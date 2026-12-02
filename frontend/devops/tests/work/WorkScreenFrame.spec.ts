// @vitest-environment jsdom
import { flushPromises, mount } from '@vue/test-utils'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { nextTick } from 'vue'

import { i18nKey, type DevopsI18n } from '../../src/i18n/createDevopsI18n'
import WorkScreenFrame from '../../src/work/WorkScreenFrame.vue'

interface Rec {
  readOnly: boolean
  name?: string
}

const MESSAGES: Record<string, string> = {
  'work.title': 'Study',
  'work.empty': 'No study running',
  'work.readOnly': 'Always read-only',
}

function setNavigatorOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
}

function mountFrame(load: () => Promise<Rec | null>, extra: Record<string, unknown> = {}) {
  const t = (key: string): string => MESSAGES[key] ?? key
  const i18n: DevopsI18n = { locale: 'en', t, install: () => undefined }
  return mount(WorkScreenFrame, {
    props: {
      screenId: 'S-F25-05',
      titleKey: 'work.title',
      load,
      emptyKey: 'work.empty',
      readOnlyKey: 'work.readOnly',
      ...extra,
    },
    slots: {
      default: `<template #default="{ record, offline }"><p data-testid="content" :data-offline="String(offline)">{{ record.name }}</p></template>`,
      empty: `<template #empty><p data-testid="empty-slot">nothing</p></template>`,
    },
    global: { provide: { [i18nKey as symbol]: i18n }, mocks: { $t: t } },
  })
}

function stateOf(wrapper: ReturnType<typeof mountFrame>): string | undefined {
  return wrapper.get('[data-testid="S-F25-05"]').attributes('data-screen-state')
}

describe('WorkScreenFrame', () => {
  beforeEach(() => {
    setNavigatorOnline(true)
  })

  afterEach(() => {
    vi.useRealTimers()
    setNavigatorOnline(true)
  })

  it('shows placeholder rows at once while loading', async () => {
    const wrapper = mountFrame(() => new Promise<Rec | null>(() => undefined))
    await nextTick()
    expect(stateOf(wrapper)).toBe('loading')
    expect(wrapper.find('[data-testid="placeholder-row"]').exists()).toBe(true)
    expect(wrapper.find('[data-testid="loading-progress"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('shows the progress line once the load passes one second', async () => {
    vi.useFakeTimers()
    const wrapper = mountFrame(() => new Promise<Rec | null>(() => undefined))
    await vi.advanceTimersByTimeAsync(900)
    expect(wrapper.find('[data-testid="loading-progress"]').exists()).toBe(false)
    await vi.advanceTimersByTimeAsync(300)
    expect(wrapper.find('[data-testid="loading-progress"]').exists()).toBe(true)
    wrapper.unmount()
  })

  it('shows the content in the normal state', async () => {
    const wrapper = mountFrame(async () => ({ readOnly: false, name: 'note' }))
    await flushPromises()
    expect(stateOf(wrapper)).toBe('normal')
    expect(wrapper.get('[data-testid="content"]').text()).toBe('note')
    expect(wrapper.find('[data-testid="read-only-banner"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('shows the empty slot and the empty text when the load returns null', async () => {
    const wrapper = mountFrame(async () => null)
    await flushPromises()
    expect(stateOf(wrapper)).toBe('empty')
    expect(wrapper.text()).toContain('No study running')
    expect(wrapper.find('[data-testid="empty-slot"]').exists()).toBe(true)
    expect(wrapper.find('[data-testid="content"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('is empty when isEmpty says so', async () => {
    const wrapper = mountFrame(async () => ({ readOnly: false, name: '' }), {
      isEmpty: (record: Rec) => record.name === '',
    })
    await flushPromises()
    expect(stateOf(wrapper)).toBe('empty')
    wrapper.unmount()
  })

  it('shows the read-only banner with its text for a read-only record', async () => {
    const wrapper = mountFrame(async () => ({ readOnly: true, name: 'note' }))
    await flushPromises()
    expect(stateOf(wrapper)).toBe('read-only')
    expect(wrapper.get('[data-testid="read-only-banner"]').text()).toContain('Always read-only')
    expect(wrapper.get('[data-testid="content"]').text()).toBe('note')
    wrapper.unmount()
  })

  it('shows an alert with a Retry button when the load fails', async () => {
    const wrapper = mountFrame(async () => {
      throw new Error('boom')
    })
    await flushPromises()
    expect(stateOf(wrapper)).toBe('error')
    expect(wrapper.get('[role="alert"]').find('button').exists()).toBe(true)
    expect(wrapper.find('[data-testid="content"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('calls load again on Retry and shows the content when it succeeds', async () => {
    let calls = 0
    const load = async (): Promise<Rec | null> => {
      calls += 1
      if (calls === 1) {
        throw new Error('boom')
      }
      return { readOnly: false, name: 'back' }
    }
    const wrapper = mountFrame(load)
    await flushPromises()
    await wrapper.get('[role="alert"] button').trigger('click')
    await flushPromises()
    expect(calls).toBe(2)
    expect(stateOf(wrapper)).toBe('normal')
    expect(wrapper.get('[data-testid="content"]').text()).toBe('back')
    wrapper.unmount()
  })

  it('shows the offline banner at once, with the slot told it is offline', async () => {
    setNavigatorOnline(false)
    const wrapper = mountFrame(async () => ({ readOnly: false, name: 'note' }))
    await flushPromises()
    expect(stateOf(wrapper)).toBe('offline')
    expect(wrapper.get('[data-testid="offline-banner"]').attributes('role')).toBe('status')
    expect(wrapper.get('[data-testid="content"]').attributes('data-offline')).toBe('true')
    wrapper.unmount()
  })

  it('keeps the content on screen when the window goes offline after a load', async () => {
    const wrapper = mountFrame(async () => ({ readOnly: false, name: 'note' }))
    await flushPromises()
    setNavigatorOnline(false)
    window.dispatchEvent(new Event('offline'))
    await flushPromises()
    expect(stateOf(wrapper)).toBe('offline')
    expect(wrapper.get('[data-testid="content"]').text()).toBe('note')
    expect(wrapper.find('[data-testid="offline-banner"]').exists()).toBe(true)
    setNavigatorOnline(true)
    window.dispatchEvent(new Event('online'))
    await flushPromises()
    expect(stateOf(wrapper)).toBe('normal')
    expect(wrapper.find('[data-testid="offline-banner"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('puts offline before error', async () => {
    setNavigatorOnline(false)
    const wrapper = mountFrame(async () => {
      throw new Error('boom')
    })
    await flushPromises()
    expect(stateOf(wrapper)).toBe('offline')
    wrapper.unmount()
  })

  it('puts the screen id on its root', () => {
    const wrapper = mountFrame(async () => null)
    expect(wrapper.find('[data-testid="S-F25-05"]').exists()).toBe(true)
    wrapper.unmount()
  })
})
