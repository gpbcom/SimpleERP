import { describe, expect, it } from 'vitest'

import { plainStatus } from '../../src/requests/plainStatus'

describe('plainStatus', () => {
  it.each([
    ['received', undefined, 'requests.status.received', {}],
    ['studied', undefined, 'requests.status.studied', {}],
    ['planned', '3.4.0', 'requests.status.planned', { release: '3.4.0' }],
    ['shipped', '3.4.0', 'requests.status.shipped', { release: '3.4.0' }],
    ['declined', 'custom need', 'requests.status.declined', { reason: 'custom need' }],
  ])('tells a %s request in plain words', (status, extra, key, params) => {
    expect(plainStatus(status, extra)).toEqual({ key, params })
  })

  it('refuses a declined request without a reason', () => {
    expect(() => plainStatus('declined')).toThrow()
  })

  it('refuses a declined request with a blank reason', () => {
    expect(() => plainStatus('declined', '  ')).toThrow()
  })
})
