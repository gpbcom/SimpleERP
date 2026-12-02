// Rows of S-F25-L22 Verifications: E-F25-22 records in snake_case, as GET verifications serves them.
// `owner` is a hidden field (personal data): the server may send it, the list never shows it.

export const VERIFICATION_STATES = [
  'Running',
  'Checked',
  'ChangesRequested',
  'Blocked',
  'Passed',
  'Superseded',
] as const

export type VerificationState = (typeof VERIFICATION_STATES)[number]
export type VerificationVerdict = 'PASS' | 'CHANGES_REQUESTED' | null

export type VerificationRow = {
  id: string
  ticket: string
  candidate_commit: string
  cycle: number
  verdict: VerificationVerdict
  started_at: string
  state: VerificationState
  owner: string
}

export type VerificationsPage = {
  items: VerificationRow[]
  total: number
  page: number
  page_size: number
}

export const PAGE_SIZE = 50
export const TOTAL = 51
export const OWNER = 'Claire P.'
export const VERDICT_BY_STATE: Record<VerificationState, VerificationVerdict> = {
  Running: null,
  Checked: null,
  ChangesRequested: 'CHANGES_REQUESTED',
  Blocked: null,
  Passed: 'PASS',
  Superseded: 'PASS',
}

const TICKETS = ['#314', '#312', '#307']
const CYCLES = [0, 1, 2]

export function commitOf(seed: number): string {
  return seed.toString(16).padStart(7, '0').padEnd(40, 'a')
}

export function startedThisMonth(day: number): string {
  const now = new Date()
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), Math.min(day, 28), 10, 42)).toISOString()
}

export function startedLastYear(day: number): string {
  const now = new Date()
  return new Date(Date.UTC(now.getUTCFullYear() - 1, 0, Math.min(day, 28), 10, 42)).toISOString()
}

export function buildRows(count: number = TOTAL): VerificationRow[] {
  return Array.from({ length: count }, (_, index) => {
    const state = VERIFICATION_STATES[index % VERIFICATION_STATES.length]
    return {
      id: `v${index + 1}`,
      ticket: TICKETS[index % TICKETS.length],
      candidate_commit: commitOf(0x9f2c4e1 + index),
      cycle: CYCLES[index % CYCLES.length],
      verdict: VERDICT_BY_STATE[state],
      started_at: index % 2 === 0 ? startedThisMonth(index + 1) : startedLastYear(index + 1),
      state,
      owner: OWNER,
    }
  })
}

export function pageOf(rows: VerificationRow[], total: number = rows.length): VerificationsPage {
  return { items: rows.slice(0, PAGE_SIZE), total, page: 1, page_size: PAGE_SIZE }
}

export function countBy(rows: VerificationRow[], field: 'ticket' | 'state' | 'verdict'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    const key = String(row[field])
    counts[key] = (counts[key] ?? 0) + 1
  }
  return counts
}

// Criterion 9 (BR-F25-27, UC-F25-34): the Passed verification of the old commit is Superseded
// beside the Running verification of the new commit of the same ticket.
export const OLD_COMMIT = commitOf(0xaaaaaaa)
export const NEW_COMMIT = commitOf(0xbbbbbbb)

export function supersededPair(): VerificationRow[] {
  return [
    {
      id: 'v-old',
      ticket: '#314',
      candidate_commit: OLD_COMMIT,
      cycle: 0,
      verdict: 'PASS',
      started_at: startedThisMonth(2),
      state: 'Superseded',
      owner: OWNER,
    },
    {
      id: 'v-new',
      ticket: '#314',
      candidate_commit: NEW_COMMIT,
      cycle: 1,
      verdict: null,
      started_at: startedThisMonth(3),
      state: 'Running',
      owner: OWNER,
    },
  ]
}
