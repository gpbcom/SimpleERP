// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import LoadProgress from '../../../src/components/shared/LoadProgress.vue'

describe('LoadProgress', () => {
  beforeEach(() => {
    vi.useFakeTimers()
  })

  afterEach(() => {
    vi.useRealTimers()
  })

  it('renders nothing before the delay has passed', async () => {
    const wrapper = mount(LoadProgress, { props: { label: 'Loading triages', delayMs: 1000 } })
    await vi.advanceTimersByTimeAsync(999)
    expect(wrapper.find('[role="progressbar"]').exists()).toBe(false)
    wrapper.unmount()
  })

  it('shows a progress bar named by its label after the one second it is given', async () => {
    const wrapper = mount(LoadProgress, { props: { label: 'Loading triages', delayMs: 1000 } })
    await vi.advanceTimersByTimeAsync(1000)
    const bar = wrapper.get('[role="progressbar"]')
    expect(bar.attributes('aria-label')).toBe('Loading triages')
    wrapper.unmount()
  })

  it('shows at once when it is given no delay', () => {
    const wrapper = mount(LoadProgress, { props: { label: 'Loading', value: 40 } })
    const bar = wrapper.get('[role="progressbar"]')
    expect(bar.attributes('aria-valuenow')).toBe('40')
    wrapper.unmount()
  })

  it('waits for the delay it is given', async () => {
    const wrapper = mount(LoadProgress, { props: { label: 'Loading duplicates', delayMs: 300 } })
    await vi.advanceTimersByTimeAsync(299)
    expect(wrapper.find('[role="progressbar"]').exists()).toBe(false)
    await vi.advanceTimersByTimeAsync(1)
    expect(wrapper.find('[role="progressbar"]').exists()).toBe(true)
    wrapper.unmount()
  })

  it('never shows once unmounted before the delay', async () => {
    const wrapper = mount(LoadProgress, { props: { label: 'Loading triages', delayMs: 1000 } })
    wrapper.unmount()
    await vi.advanceTimersByTimeAsync(2000)
    expect(document.querySelector('[role="progressbar"]')).toBeNull()
  })
})
