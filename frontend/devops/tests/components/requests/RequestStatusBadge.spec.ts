// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import RequestStatusBadge from '../../../src/components/requests/RequestStatusBadge.vue'
import { createDevopsI18n } from '../../../src/i18n/createDevopsI18n'

type BadgeProps = InstanceType<typeof RequestStatusBadge>['$props']

function mountBadge(locale: string, props: Record<string, string>) {
  return mount(RequestStatusBadge, { props: props as unknown as BadgeProps, global: { plugins: [createDevopsI18n(locale)] } })
}

describe('RequestStatusBadge', () => {
  it.each([
    ['received', {}, /received/i],
    ['studied', {}, /studied/i],
    ['planned', { release: '3.4.0' }, /planned/i],
    ['shipped', { release: '3.4.0' }, /shipped/i],
    ['declined', { reason: 'custom need' }, /declined/i],
  ])('shows a %s request as text in English', (status, extra, pattern) => {
    const wrapper = mountBadge('en', { status, ...extra })
    expect(wrapper.text()).toMatch(pattern)
  })

  it('shows the release of a planned request', () => {
    expect(mountBadge('en', { status: 'planned', release: '3.4.0' }).text()).toContain('3.4.0')
  })

  it('shows the reason of a declined request', () => {
    expect(mountBadge('en', { status: 'declined', reason: 'custom need' }).text()).toContain('custom need')
  })

  it.each(['received', 'studied'])('words a %s request in French, never as a catalogue key', (status) => {
    const french = mountBadge('fr', { status }).text()
    expect(french.length).toBeGreaterThan(0)
    expect(french).not.toContain('requests.status')
    expect(french).not.toBe(mountBadge('en', { status }).text())
  })
})
