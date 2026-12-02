// Rows of E-F25-21 Worker handoff as GET handoffs serves them (snake_case), for S-F25-L21 Worker handoffs.

export type HandoffState = 'submitted' | 'accepted' | 'refused' | 'blocked' | 'integrated' | 'abandoned'

export interface WorkerHandoff {
  id: string
  contract_id: string
  contract: string
  role: string
  worktree: string
  branch: string
  starting_commit: string
  commits: string[]
  changed_files: string[]
  checks: Array<{ command: string; exit_code: number }>
  blockers: string[]
  reason: string | null
  handed_over_at: string
  state: HandoffState
  owner: string
}

export interface HandoffPage {
  items: WorkerHandoff[]
  total: number
  page: number
  page_size: number
}

export const HANDOFF_PAGE_SIZE = 50
export const HANDOFF_OWNER = 'Claire P.'
export const HANDOFF_NOW = new Date('2026-11-20T10:00:00Z')

// The first 50 rows hold every row of the states that count in the KPI strip, so that a count on the page
// and a count on the whole list agree. The 12 rows after them are old Integrated handoffs.
const PAGE_STATES: Array<[HandoffState, number]> = [
  ['submitted', 15],
  ['accepted', 10],
  ['refused', 10],
  ['blocked', 8],
  ['abandoned', 7],
]
const TAIL_COUNT = 12
const THIS_MONTH_COUNT = 12
const ROLES = ['Backend Engineer', 'Frontend Engineer', 'Release Engineer']
const CONTRACTS = ['the contract of 314, version 2', 'Other']

function hex(seed: number): string {
  return seed.toString(16).padStart(7, '0').slice(-7)
}

function commit(seed: number): string {
  return hex(seed).repeat(6).slice(0, 40)
}

export function buildHandoffs(): WorkerHandoff[] {
  const states: HandoffState[] = []
  for (const [state, count] of PAGE_STATES) {
    for (let index = 0; index < count; index += 1) states.push(state)
  }
  for (let index = 0; index < TAIL_COUNT; index += 1) states.push('integrated')
  return states.map((state, index) => {
    const number = 314 - index
    const role = index === 0 ? ROLES[0] : ROLES[index % ROLES.length]
    const slug = role.split(' ')[0].toLowerCase()
    const other = index % 7 === 6
    const day = String(1 + (index % 19)).padStart(2, '0')
    return {
      id: `wh-${number}`,
      contract_id: other ? 'wc-other' : 'wc-314-2',
      contract: other ? CONTRACTS[1] : CONTRACTS[0],
      role,
      worktree: `team-${number}-${slug}`,
      branch: `team/${number}/${slug}`,
      starting_commit: commit(0xa3f9c21 - index),
      commits: [commit(0xc41e0b2), commit(0x9d07a1e)],
      changed_files: ['backend/devops/src/a.py', 'backend/devops/src/b.py'],
      checks: [
        { command: 'unit', exit_code: 0 },
        { command: 'lint', exit_code: state === 'blocked' ? 1 : 0 },
      ],
      blockers: [`budget reached at task T${index === 0 ? 2 : 1}`],
      reason: state === 'refused' ? `commit ${hex(0x77ab3e0)} not listed` : null,
      handed_over_at: index < THIS_MONTH_COUNT ? `2026-11-${day}T08:05:00Z` : `2026-0${1 + (index % 8)}-${day}T08:05:00Z`,
      state,
      owner: HANDOFF_OWNER,
    }
  })
}

export function pageOf(rows: WorkerHandoff[], page = 1): HandoffPage {
  const start = (page - 1) * HANDOFF_PAGE_SIZE
  return { items: rows.slice(start, start + HANDOFF_PAGE_SIZE), total: rows.length, page, page_size: HANDOFF_PAGE_SIZE }
}

export function countBy(rows: WorkerHandoff[], field: 'role' | 'contract' | 'state'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) counts[row[field]] = (counts[row[field]] ?? 0) + 1
  return counts
}

export function shortCommit(commitId: string): string {
  return commitId.slice(0, 7)
}
