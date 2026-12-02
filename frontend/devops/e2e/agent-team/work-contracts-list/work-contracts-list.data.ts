// Rows of E-F25-19 Work contract, in snake_case, as GET /v1/agent-team/contracts serves them for U47.
// The two hidden fields of S-F25-L19 (owner, approved_by) are in the rows on purpose: the page must never show them.

export type ContractState = 'draft' | 'proposed' | 'approved' | 'refused' | 'closed' | 'abandoned'

export interface WorkContract {
  id: string
  ticket: number
  study_note: string
  starting_commit: string
  version: number
  gaps_and_overlaps: string
  required_checks: string
  state: ContractState
  proposed_on: string | null
  approved_by: string | null
  owner: string
}

export interface ContractPage {
  items: WorkContract[]
  total: number
  page: number
  page_size: number
}

export const PAGE_SIZE = 50
export const MOCKUP_COUNT = 29
export const BIG_COUNT = 120
export const OWNER = 'Claire P.'
export const APPROVER = 'Maxime R.'
export const STATES: ContractState[] = ['draft', 'proposed', 'approved', 'refused', 'closed', 'abandoned']
export const NO_GAP = 'none'
export const ONE_GAP = '1 gap'

// The state counts of the mock-up (11, 3, 6, 6, 2 and 1 for 29 rows) and four tickets.
const STATE_CYCLE: ContractState[] = [
  ...Array<ContractState>(11).fill('draft'),
  ...Array<ContractState>(3).fill('proposed'),
  ...Array<ContractState>(6).fill('approved'),
  ...Array<ContractState>(6).fill('refused'),
  ...Array<ContractState>(2).fill('closed'),
  'abandoned',
]
const TICKET_CYCLE: number[] = [
  ...Array<number>(9).fill(314),
  ...Array<number>(8).fill(311),
  ...Array<number>(7).fill(310),
  ...Array<number>(5).fill(309),
]
const CHECKS = 'unit, lint, specs, end-to-end'
const NEW_THIS_MONTH = 9
const SHUFFLE_STEP = 7

function commit(index: number): string {
  return `a3f9c${index.toString(16).padStart(2, '0')}`.padEnd(40, '0')
}

function thisMonth(day: number): string {
  const now = new Date()
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), day, 12)).toISOString()
}

function earlier(): string {
  const now = new Date()
  return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth() - 2, 10, 12)).toISOString()
}

// Rows in a fixed, mixed order (a step coprime with 29 walks the cycles), so that no state is clustered.
// For 29 rows the counts are those of the mock-up: 11 Draft, 3 Proposed, 6 Approved, 6 Refused, 2 Closed, 1 Abandoned,
// and 9 contracts proposed this month.
export function buildContracts(count: number): WorkContract[] {
  let proposedSoFar = 0
  return Array.from({ length: count }, (_, index): WorkContract => {
    const slot = (index * SHUFFLE_STEP) % MOCKUP_COUNT
    const state = STATE_CYCLE[slot] ?? 'draft'
    const proposed = state !== 'draft'
    if (proposed) proposedSoFar += 1
    return {
      id: `wc-${String(index + 1).padStart(4, '0')}`,
      ticket: TICKET_CYCLE[(index * SHUFFLE_STEP + 3) % MOCKUP_COUNT] ?? 314,
      study_note: `sn-${index + 1}`,
      starting_commit: commit(index),
      version: (index % 3) + 1,
      gaps_and_overlaps: index % 4 === 0 ? NO_GAP : ONE_GAP,
      required_checks: CHECKS,
      state,
      proposed_on: proposed ? (proposedSoFar <= NEW_THIS_MONTH ? thisMonth(1 + proposedSoFar) : earlier()) : null,
      approved_by: state === 'approved' || state === 'closed' ? APPROVER : null,
      owner: OWNER,
    }
  })
}

export function pageOf(rows: WorkContract[], page = 1): ContractPage {
  return {
    items: rows.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE),
    total: rows.length,
    page,
    page_size: PAGE_SIZE,
  }
}

export function onlyState(rows: WorkContract[], state: ContractState): WorkContract[] {
  return rows.filter((row) => row.state === state)
}

export function countBy(rows: WorkContract[], field: 'ticket' | 'gaps_and_overlaps' | 'state'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    const value = String(row[field])
    counts[value] = (counts[value] ?? 0) + 1
  }
  return counts
}

export function newThisMonth(rows: WorkContract[]): number {
  const now = new Date()
  return rows.filter((row) => {
    if (row.proposed_on === null) return false
    const on = new Date(row.proposed_on)
    return on.getUTCFullYear() === now.getUTCFullYear() && on.getUTCMonth() === now.getUTCMonth()
  }).length
}
