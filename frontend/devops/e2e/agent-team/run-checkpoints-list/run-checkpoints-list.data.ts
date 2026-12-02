// Rows of E-F25-23 Run checkpoint for the tests of S-F25-L23, in snake_case as GET checkpoints serves them.
// One active run per repository (BR-F25-30): every Active row is on its own repository, and every Queued row is on a
// repository that has an Active run.

export type CheckpointState = 'Queued' | 'Active' | 'Interrupted' | 'Finished' | 'Abandoned'

export type StopCause = 'lost runner' | '30-minute limit' | 'turn limit' | 'budget' | 'none'

export interface RunCheckpoint {
  run: number
  repository: string
  starting_commit: string
  worker_branches: Array<{ branch: string; commits: number }>
  stage: string
  verified_commit: string | null
  draft_pull_request: number | null
  stop_cause: StopCause
  metrics: { elapsed_min: number; ai_cost_usd: number; repair_cycles: number; maintainer_interventions: number }
  saved_at: string
  state: CheckpointState
  owner: string
}

export interface CheckpointPage {
  items: RunCheckpoint[]
  total: number
  page: number
  page_size: number
}

export const PAGE_SIZE = 50
export const FIRST_RUN = 81
export const TEMPLATE_COUNT = 31
export const OWNER = 'Claire P.'
export const NOW = '2026-11-20T10:00:00Z'
export const THIS_MONTH = '2026-11'

export const STATES: CheckpointState[] = ['Queued', 'Active', 'Interrupted', 'Finished', 'Abandoned']

export const REPOSITORIES = [
  'SimpleERP',
  'simpleerp-hosted',
  'simpleerp-docs',
  'simpleerp-infra',
  'simpleerp-plugins',
  'simpleerp-sdk',
]

type Template = [CheckpointState, number, string, StopCause, string]

const PR_OPEN = 'pull request open'

// state, repository index, stage, stop cause, saved at
const TEMPLATES: Template[] = [
  ['Queued', 0, 'started', 'none', '2026-11-18T09:00:00Z'],
  ['Queued', 1, 'started', 'none', '2026-11-17T14:30:00Z'],
  ['Active', 0, 'workers done', 'none', '2026-11-19T08:15:00Z'],
  ['Finished', 2, PR_OPEN, 'none', '2026-11-12T16:45:00Z'],
  ['Interrupted', 1, 'integrated', 'lost runner', '2026-11-10T11:20:00Z'],
  ['Active', 1, 'integrated', 'none', '2026-11-19T07:40:00Z'],
  ['Finished', 3, PR_OPEN, 'none', '2026-11-05T10:05:00Z'],
  ['Interrupted', 3, 'workers done', '30-minute limit', '2026-11-03T13:10:00Z'],
  ['Queued', 2, 'started', 'none', '2026-10-29T15:00:00Z'],
  ['Active', 2, 'verified', 'none', '2026-11-18T18:25:00Z'],
  ['Finished', 0, PR_OPEN, 'none', '2026-10-28T09:50:00Z'],
  ['Abandoned', 4, 'started', 'lost runner', '2026-10-22T12:00:00Z'],
  ['Interrupted', 0, 'verified', 'turn limit', '2026-10-20T17:35:00Z'],
  ['Finished', 1, PR_OPEN, 'none', '2026-10-18T08:30:00Z'],
  ['Active', 3, 'started', 'none', '2026-11-19T09:05:00Z'],
  ['Finished', 5, PR_OPEN, 'none', '2026-10-15T14:15:00Z'],
  ['Interrupted', 2, 'integrated', 'budget', '2026-10-12T10:40:00Z'],
  ['Queued', 3, 'started', 'none', '2026-10-31T23:30:00Z'],
  ['Finished', 4, PR_OPEN, 'none', '2026-10-09T16:10:00Z'],
  ['Interrupted', 5, 'workers done', 'lost runner', '2026-10-07T11:55:00Z'],
  ['Finished', 0, PR_OPEN, 'none', '2026-10-05T13:20:00Z'],
  ['Abandoned', 2, 'workers done', 'budget', '2026-10-02T09:35:00Z'],
  ['Interrupted', 4, 'integrated', '30-minute limit', '2026-09-30T15:45:00Z'],
  ['Finished', 2, PR_OPEN, 'none', '2026-09-28T10:10:00Z'],
  ['Active', 4, 'integrated', 'none', '2026-11-19T06:50:00Z'],
  ['Finished', 3, PR_OPEN, 'none', '2026-09-25T12:30:00Z'],
  ['Interrupted', 1, 'workers done', 'lost runner', '2026-09-22T17:00:00Z'],
  ['Finished', 1, PR_OPEN, 'none', '2026-09-19T08:45:00Z'],
  ['Abandoned', 5, 'started', '30-minute limit', '2026-09-16T14:05:00Z'],
  ['Finished', 5, PR_OPEN, 'none', '2026-09-12T11:30:00Z'],
  ['Finished', 4, PR_OPEN, 'none', '2026-09-09T09:15:00Z'],
]

export function aCheckpoint(overrides: Partial<RunCheckpoint> = {}): RunCheckpoint {
  return {
    run: FIRST_RUN,
    repository: REPOSITORIES[0] ?? 'SimpleERP',
    starting_commit: '1a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4d',
    worker_branches: [{ branch: 'team/T1.34/frontend', commits: 2 }],
    stage: 'integrated',
    verified_commit: null,
    draft_pull_request: null,
    stop_cause: 'none',
    metrics: { elapsed_min: 30, ai_cost_usd: 4.1, repair_cycles: 0, maintainer_interventions: 0 },
    saved_at: '2026-11-16T11:12:00Z',
    state: 'Active',
    owner: OWNER,
    ...overrides,
  }
}

// The newest run first: the run numbers go down from 81, as the mock-ups list them.
export function buildCheckpoints(count: number = TEMPLATE_COUNT): RunCheckpoint[] {
  return Array.from({ length: count }, (_, index): RunCheckpoint => {
    const [state, repository, stage, stopCause, savedAt] = TEMPLATES[index % TEMPLATE_COUNT] as Template
    return aCheckpoint({
      run: FIRST_RUN - index,
      repository: REPOSITORIES[repository] ?? 'SimpleERP',
      stage,
      verified_commit: stage === 'verified' || stage === PR_OPEN ? '9f2c4e1a0b3d5c7e9f1a2b4c6d8e0f1a3b5c7d9e' : null,
      draft_pull_request: stage === PR_OPEN ? 57 + index : null,
      stop_cause: stopCause,
      saved_at: savedAt,
      state,
    })
  })
}

export function listPage(items: RunCheckpoint[], total: number = items.length): CheckpointPage {
  return { items: items.slice(0, PAGE_SIZE), total, page: 1, page_size: PAGE_SIZE }
}

export function countBy(rows: RunCheckpoint[], field: 'repository' | 'stop_cause' | 'state'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    counts[row[field]] = (counts[row[field]] ?? 0) + 1
  }
  return counts
}

export function interrupted(rows: RunCheckpoint[]): number {
  return rows.filter((row) => row.state === 'Interrupted').length
}

export function newThisMonth(rows: RunCheckpoint[]): number {
  return rows.filter((row) => row.saved_at.startsWith(THIS_MONTH)).length
}

export function byRecentChange(rows: RunCheckpoint[]): RunCheckpoint[] {
  return [...rows].sort((left, right) => right.saved_at.localeCompare(left.saved_at))
}

// The date and time the table shows, in the en-GB locale of the Playwright projects and the UTC time zone.
export function savedAtText(row: RunCheckpoint): string {
  const [day, time] = row.saved_at.split('T') as [string, string]
  const [year, month, date] = day.split('-') as [string, string, string]
  return `${date}/${month}/${year} ${time.slice(0, 5)}`
}
