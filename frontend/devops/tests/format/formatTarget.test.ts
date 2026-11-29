import { describe, expect, it } from 'vitest'

import { formatTarget } from '../../src/format/formatTarget'

const NOW = new Date(2026, 10, 12, 9, 0, 0)
const HOUR_MS = 60 * 60 * 1000

function after(hours: number): string {
  return new Date(NOW.getTime() + hours * HOUR_MS).toISOString()
}

function plain(text: string): string {
  return text.replace(/\s/g, ' ')
}

describe('formatTarget', () => {
  it('shows only the time of a target on the same day as now', () => {
    expect(formatTarget(after(4), 'acknowledge', NOW, 'en-GB')).toBe('13:00')
  })

  it('shows the time of a resolve target on the same day as now', () => {
    expect(formatTarget(after(2), 'resolve', NOW, 'en-GB')).toBe('11:00')
  })

  it('shows the date of a target two days away in en-GB', () => {
    expect(formatTarget(after(48), 'resolve', NOW, 'en-GB')).toBe('2026-11-14')
  })

  it('shows the date of a target in the fr-FR format', () => {
    expect(plain(formatTarget(after(48), 'resolve', NOW, 'fr-FR'))).toBe('14/11/2026')
  })

  it('shows the time of a same day target in fr-FR', () => {
    expect(plain(formatTarget(after(4), 'acknowledge', NOW, 'fr-FR'))).toMatch(/^13[:h]00$/)
  })

  it('shows the date once the target passes midnight', () => {
    const late = new Date(2026, 10, 12, 23, 0, 0)
    const target = new Date(2026, 10, 13, 1, 0, 0).toISOString()
    expect(formatTarget(target, 'acknowledge', late, 'en-GB')).toBe('2026-11-13')
  })

  it('shows the time for a target just before midnight', () => {
    const target = new Date(2026, 10, 12, 23, 59, 0).toISOString()
    expect(formatTarget(target, 'resolve', NOW, 'en-GB')).toBe('23:59')
  })

  it('shows a dash for a null acknowledge target', () => {
    expect(formatTarget(null, 'acknowledge', NOW, 'en-GB')).toBe('-')
  })

  it('returns the next release key for a null resolve target', () => {
    expect(formatTarget(null, 'resolve', NOW, 'en-GB')).toBe('triageBoard.nextRelease')
  })

  it('returns the same key for a null resolve target in fr-FR', () => {
    expect(formatTarget(null, 'resolve', NOW, 'fr-FR')).toBe('triageBoard.nextRelease')
  })
})
