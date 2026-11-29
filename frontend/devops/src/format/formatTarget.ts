/** Key of the translation shown when a resolve target is the next release, translated by the caller. */
const NEXT_RELEASE_KEY = 'triageBoard.nextRelease'

/** Whether two dates fall on the same local calendar day. */
function sameDay(first: Date, second: Date): boolean {
  return (
    first.getFullYear() === second.getFullYear() &&
    first.getMonth() === second.getMonth() &&
    first.getDate() === second.getDate()
  )
}

/** Pad a number to two digits. */
function twoDigits(value: number): string {
  return String(value).padStart(2, '0')
}

/**
 * Format the target time of a triage row (S-F25-21, BR-F25-14).
 *
 * @param target - The ISO 8601 target, or `null` when none is set.
 * @param kind - Whether the target is the acknowledge or the resolve one.
 * @param now - The clock, passed in so that the function reads no global time.
 * @param locale - The BCP 47 locale: `en-GB` writes `YYYY-MM-DD`, any other writes its short date.
 * @returns `HH:mm` on the day of `now`, otherwise the date; `-` for a null acknowledge target, and the key
 * `triageBoard.nextRelease` for a null resolve target, which the caller translates.
 */
export function formatTarget(
  target: string | null,
  kind: 'acknowledge' | 'resolve',
  now: Date,
  locale: string,
): string {
  if (target === null) {
    return kind === 'acknowledge' ? '-' : NEXT_RELEASE_KEY
  }
  const date = new Date(target)
  if (sameDay(date, now)) {
    return `${twoDigits(date.getHours())}:${twoDigits(date.getMinutes())}`
  }
  if (locale === 'en-GB') {
    return `${date.getFullYear()}-${twoDigits(date.getMonth() + 1)}-${twoDigits(date.getDate())}`
  }
  return new Intl.DateTimeFormat(locale, { dateStyle: 'short' }).format(date)
}
