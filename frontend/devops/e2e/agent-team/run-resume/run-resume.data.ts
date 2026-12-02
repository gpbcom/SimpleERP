// Records of S-F25-37 Run resume, shaped as E-F25-23 Run checkpoint in snake_case.

export type RunState = 'queued' | 'active' | 'interrupted' | 'finished' | 'abandoned'
export type RunStage = 'started' | 'workers_done' | 'integrated' | 'verified' | 'pull_request_open'

export type RunCheckpoint = {
  run: number
  ticket: number
  repository: string
  starting_commit: string
  worker_branches: { branch: string; commits: number }[]
  stage: RunStage
  next_stage: RunStage | null
  verified_commit: string | null
  draft_pull_request: number | null
  stop_cause: 'lost_runner' | 'timeout' | 'turn_limit' | 'budget' | null
  metrics: {
    elapsed_min: number
    cost: { amount: number; currency: string }
    repair_cycles: number
    maintainer_interventions: number
  }
  saved_at: string
  state: RunState
}

export const REPOSITORY = 'SimpleERP'
export const RUNS_PATH = `runs?repository=${REPOSITORY}`
export const STARTING_COMMIT = '1a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4d'
export const MISSING_COMMIT = '7e9f0a1b2c3d4e5f60718293a4b5c6d7e8f90a1b'

export function checkpointPath(run: number): string {
  return `runs/${run}/checkpoint`
}

export function aRun(state: RunState, overrides: Partial<RunCheckpoint> = {}): RunCheckpoint {
  const base: RunCheckpoint = {
    run: 81,
    ticket: 314,
    repository: REPOSITORY,
    starting_commit: STARTING_COMMIT,
    worker_branches: [
      { branch: 'team/T1.34/backend', commits: 2 },
      { branch: 'team/T1.34/frontend', commits: 2 },
      { branch: 'team/T1.34/tests', commits: 1 },
    ],
    stage: 'integrated',
    next_stage: 'verified',
    verified_commit: null,
    draft_pull_request: null,
    stop_cause: null,
    metrics: {
      elapsed_min: 30,
      cost: { amount: 4.1, currency: 'USD' },
      repair_cycles: 0,
      maintainer_interventions: 0,
    },
    saved_at: '2026-11-16T11:12:00Z',
    state,
  }
  if (state === 'interrupted') base.stop_cause = 'timeout'
  if (state === 'finished') {
    base.stage = 'pull_request_open'
    base.next_stage = null
    base.verified_commit = '9f2c4e1a0b3d5c7e8f9a1b2c3d4e5f6071829304'
    base.draft_pull_request = 57
  }
  if (state === 'abandoned') base.next_stage = null
  if (state === 'queued') {
    base.stage = 'started'
    base.next_stage = 'workers_done'
    base.worker_branches = []
    base.metrics = { elapsed_min: 0, cost: { amount: 0, currency: 'USD' }, repair_cycles: 0, maintainer_interventions: 0 }
  }
  return { ...base, ...overrides }
}

export function aRunList(items: RunCheckpoint[]): {
  items: RunCheckpoint[]
  total: number
  page: number
  page_size: number
} {
  return { items, total: items.length, page: 1, page_size: 50 }
}

export function aCheckpoint(item: RunCheckpoint): { item: RunCheckpoint; context: Record<string, never> } {
  return { item, context: {} }
}

export function theThreeRuns(): RunCheckpoint[] {
  return [
    aRun('interrupted'),
    aRun('active', {
      run: 82,
      ticket: 318,
      stage: 'workers_done',
      next_stage: 'integrated',
      stop_cause: null,
      metrics: { elapsed_min: 12, cost: { amount: 1.3, currency: 'USD' }, repair_cycles: 0, maintainer_interventions: 0 },
    }),
    aRun('queued', { run: 83, ticket: 320 }),
    aRun('queued', { run: 84, ticket: 321 }),
  ]
}

export function theRerunAnswer(): RunCheckpoint {
  return aRun('active', { stop_cause: null })
}
