/** Milliseconds in one minute, one hour and one day. */
const MINUTE_MS = 60 * 1000
const HOUR_MS = 60 * MINUTE_MS
const DAY_MS = 24 * HOUR_MS

/** Write one amount with its unit label taken from Intl, kept short (`d`, `h`, `min`). */
function formatAmount(amount: number, unit: 'day' | 'hour' | 'minute', locale: string): string {
  const display = unit === 'minute' ? 'short' : 'narrow'
  const parts = new Intl.NumberFormat(locale, { style: 'unit', unit, unitDisplay: display }).formatToParts(
    unit === 'minute' ? 1 : amount,
  )
  const label = parts.find((part) => part.type === 'unit')?.value ?? ''
  return `${amount} ${label}`
}

/**
 * Format the time left before a triage target (S-F25-21, BR-F25-14).
 *
 * @param target - The ISO 8601 target, or `null` when none is set.
 * @param now - The clock, passed in so that the function reads no global time.
 * @param locale - The BCP 47 locale the unit labels are written in.
 * @returns The two largest non-zero units among days, hours and minutes, such as `2 d 4 h`, or `null` for a
 * null target or one that is not after `now`.
 */
export function formatTimeLeft(target: string | null, now: Date, locale: string): string | null {
  if (target === null) {
    return null
  }
  const left = new Date(target).getTime() - now.getTime()
  if (left <= 0) {
    return null
  }
  const units: Array<['day' | 'hour' | 'minute', number]> = [
    ['day', Math.floor(left / DAY_MS)],
    ['hour', Math.floor((left % DAY_MS) / HOUR_MS)],
    ['minute', Math.floor((left % HOUR_MS) / MINUTE_MS)],
  ]
  const first = units.findIndex(([, amount]) => amount > 0)
  if (first === -1) {
    return formatAmount(0, 'minute', locale)
  }
  return units
    .slice(first, first + 2)
    .filter(([, amount]) => amount > 0)
    .map(([unit, amount]) => formatAmount(amount, unit, locale))
    .join(' ')
}
