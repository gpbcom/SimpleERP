// Records of S-F25-31 Agent workers: E-F25-20 roles turned into workers of one run (BR-F25-24, E-F25-19).

export type RoleState = 'Active' | 'Suspended' | 'Retired'
export type WorkerState = 'handed_over' | 'working' | 'waiting' | 'stopped'

export interface Blocker {
  kind: 'refused_write' | 'failed_check'
  message: string
  path?: string
  check?: string
  exit_code?: number
}

export interface Worker {
  role: {
    name: string
    tools: string[]
    writes: boolean
    max_turns: number
    time_limit_min: number
    budget: { amount: string; currency: string }
    state: RoleState
  }
  branch: string | null
  worktree: string | null
  task: string | null
  turns: number | null
  cost: { amount: string; currency: string } | null
  worker_state: WorkerState
  blockers: Blocker[]
}

export interface WorkersItem {
  run: number
  ticket: number
  starting_commit: string
  contract: { version: number; state: string }
  workers: Worker[]
  run_budget: { spent: string; total: string; currency: string }
  time: { elapsed_min: number; limit_min: number }
}

export const RUN_ID = 57
export const TICKET_ID = 314
export const STARTING_COMMIT = 'a3f9c21'
export const WORKERS_PATH = `runs/${RUN_ID}/workers`
export const RUN_STOP_PATH = `runs/${RUN_ID}/stop`
export const ROUTE = `/agent-team/runs/${RUN_ID}/workers`
export const ROLES_ROUTE = /\/agent-team\/agent-roles$/
export const REFUSED_WRITE_PATH = 'web/payroll/exports/list'
export const LAST_CHECK = 'pnpm --filter ./frontend/devops run typecheck'
export const LAST_EXIT_CODE = 2

export const ROLE_NAMES = {
  test: 'Test Engineer',
  backend: 'Backend Engineer',
  frontend: 'Frontend Engineer',
  reviewer: 'Code Reviewer',
} as const

export function stopWorkerPath(roleName: string): string {
  return `${WORKERS_PATH}/${encodeURIComponent(roleName)}/stop`
}

function money(amount: string): { amount: string; currency: string } {
  return { amount, currency: 'EUR' }
}

function writer(
  name: string,
  task: string,
  slug: string,
  turns: number,
  cost: string,
  state: WorkerState,
  roleState: RoleState,
): Worker {
  return {
    role: {
      name,
      tools: ['write', 'test'],
      writes: true,
      max_turns: name === ROLE_NAMES.test ? 40 : 60,
      time_limit_min: 90,
      budget: money('2.00'),
      state: roleState,
    },
    branch: `team/${TICKET_ID}/${slug}`,
    worktree: `.worktrees/${TICKET_ID}/${slug}`,
    task,
    turns,
    cost: money(cost),
    worker_state: state,
    blockers: [],
  }
}

export function reviewerWorker(roleState: RoleState = 'Active'): Worker {
  return {
    role: {
      name: ROLE_NAMES.reviewer,
      tools: ['read only'],
      writes: false,
      max_turns: 60,
      time_limit_min: 90,
      budget: money('2.00'),
      state: roleState,
    },
    branch: null,
    worktree: null,
    task: null,
    turns: null,
    cost: null,
    worker_state: 'waiting',
    blockers: [],
  }
}

export function refusedWrite(): Blocker {
  return {
    kind: 'refused_write',
    message: `write to ${REFUSED_WRITE_PATH} refused, owned by Frontend`,
    path: REFUSED_WRITE_PATH,
  }
}

export function threeWorkers(roleState: RoleState = 'Active'): Worker[] {
  const backend = writer(ROLE_NAMES.backend, 'T1', 'backend', 31, '0.64', 'working', roleState)
  backend.blockers = [refusedWrite()]
  return [
    writer(ROLE_NAMES.test, 'T0', 'test-engineer', 18, '0.21', 'handed_over', roleState),
    backend,
    writer(ROLE_NAMES.frontend, 'T3', 'frontend', 12, '0.18', 'working', roleState),
  ]
}

export function runOf(workers: Worker[]): WorkersItem {
  return {
    run: RUN_ID,
    ticket: TICKET_ID,
    starting_commit: STARTING_COMMIT,
    contract: { version: 2, state: 'Approved' },
    workers,
    run_budget: { spent: '1.03', total: '5.00', currency: 'EUR' },
    time: { elapsed_min: 22, limit_min: 90 },
  }
}

export function normalRun(roleState: RoleState = 'Active'): WorkersItem {
  return runOf([...threeWorkers(roleState), reviewerWorker(roleState)])
}

export function stoppedRun(): WorkersItem {
  const workers = threeWorkers()
  workers[1] = {
    ...workers[1],
    worker_state: 'stopped',
    blockers: [
      {
        kind: 'failed_check',
        message: 'last check failed',
        check: LAST_CHECK,
        exit_code: LAST_EXIT_CODE,
      },
    ],
  }
  return runOf(workers)
}

export function workersBody(item: WorkersItem | null): { item: WorkersItem | null; context: { company: string } } {
  return { item, context: { company: 'Head office' } }
}
