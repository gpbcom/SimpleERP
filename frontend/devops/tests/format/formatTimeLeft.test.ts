import { describe, expect, it } from 'vitest'

import { formatTimeLeft } from '../../src/format/formatTimeLeft'

const NOW = new Date(2026, 10, 12, 9, 0, 0)
const MINUTE_MS = 60 * 1000
const HOUR_MS = 60 * MINUTE_MS

function after(minutes: number): string {
  return new Date(NOW.getTime() + minutes * MINUTE_MS).toISOString()
}

function plain(text: string | null): string {
  return (text ?? '').replace(/\s/g, ' ')
}

describe('formatTimeLeft', () => {
  it('shows the four hours of a critical acknowledge target', () => {
    expect(plain(formatTimeLeft(after(4 * 60), NOW, 'en-GB'))).toBe('4 h')
  })

  it('shows the two days of a critical resolve target', () => {
    expect(plain(formatTimeLeft(after(2 * 24 * 60), NOW, 'en-GB'))).toBe('2 d')
  })

  it('shows hours and minutes in en-GB', () => {
    expect(plain(formatTimeLeft(after(3 * 60 + 20), NOW, 'en-GB'))).toBe('3 h 20 min')
  })

  it('shows days and hours in en-GB', () => {
    expect(plain(formatTimeLeft(after(2 * 24 * 60 + 4 * 60), NOW, 'en-GB'))).toBe('2 d 4 h')
  })

  it('keeps only the two largest units', () => {
    expect(plain(formatTimeLeft(after(2 * 24 * 60 + 4 * 60 + 30), NOW, 'en-GB'))).toBe('2 d 4 h')
  })

  it('shows hours and minutes in fr-FR', () => {
    expect(plain(formatTimeLeft(after(3 * 60 + 20), NOW, 'fr-FR'))).toBe('3 h 20 min')
  })

  it('shows days and hours in fr-FR', () => {
    expect(plain(formatTimeLeft(after(2 * 24 * 60 + 4 * 60), NOW, 'fr-FR'))).toBe('2 j 4 h')
  })

  it('counts the time left across midnight', () => {
    const late = new Date(2026, 10, 12, 23, 0, 0)
    const target = new Date(late.getTime() + 2 * HOUR_MS + 15 * MINUTE_MS).toISOString()
    expect(plain(formatTimeLeft(target, late, 'en-GB'))).toBe('2 h 15 min')
  })

  it('returns null for a null target', () => {
    expect(formatTimeLeft(null, NOW, 'en-GB')).toBeNull()
  })

  it('returns null for a past target', () => {
    expect(formatTimeLeft(after(-30), NOW, 'en-GB')).toBeNull()
  })

  it('returns null for a target equal to now', () => {
    expect(formatTimeLeft(NOW.toISOString(), NOW, 'fr-FR')).toBeNull()
  })
})
