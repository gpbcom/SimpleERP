// Records of S-F25-33 Integration, shaped as E-F25-21 Worker handoff and served by GET runs/{run_id}/integration.

export type PickResult = 'applied' | 'conflict_aborted' | 'waiting'

export interface Pick {
  order: number
  role: string
  commit: string
  message: string
  result: PickResult
}

export interface Conflict {
  files: string[]
  roles: string[]
  commits: string[]
  sent_to_architect_at: string
  contract_version_waiting: number
}

export interface Check {
  command: string
  exit_code: number
}

export interface Integration {
  run: number
  ticket: number
  branch: string
  branch_url: string
  starting_commit: string
  state: string
  picks: Pick[]
  conflict: Conflict | null
  candidate_commit: string | null
  checks: Check[]
  verification_id: string | null
}

export interface IntegrationDetail {
  item: Integration | null
  context: {
    run: number
    ticket: { number: number; title: string }
    roles_waiting?: string[]
  }
}

export const RUN = 57
export const TICKET = 314
export const VERIFICATION_ID = 'ver-57-1'
export const ROUTE = `/agent-team/runs/${RUN}/integration`
export const READ_PATH = `runs/${RUN}/integration`
export const STOP_PATH = `runs/${RUN}/stop`
export const BRANCH_URL = 'https://github.com/gpbcom/SimpleERP/tree/team/314/integration'
export const ROLES_WAITING = ['Backend Engineer', 'Frontend Engineer']

const CONTEXT = { run: RUN, ticket: { number: TICKET, title: 'Export the payslips per period' } }
const STARTING_COMMIT = 'a3f9c21d0e5b47788c1a2b3c4d5e6f708192a3b4'
const CANDIDATE_COMMIT = '7c2d9e1f0a3b4c5d6e7f8091a2b3c4d5e6f70812'

export function aConflictingIntegration(state = 'stopped'): Integration {
  return {
    run: RUN,
    ticket: TICKET,
    branch: 'team/314/integration',
    branch_url: BRANCH_URL,
    starting_commit: STARTING_COMMIT,
    state,
    picks: [
      { order: 1, role: 'Test Engineer', commit: '5be2d10', message: 'Add the export tests, failing', result: 'applied' },
      { order: 2, role: 'Backend Engineer', commit: 'c41e0b2', message: 'Add the export line shape', result: 'applied' },
      {
        order: 3,
        role: 'Backend Engineer',
        commit: '9d07a1e',
        message: 'Write the export file per period',
        result: 'applied',
      },
      {
        order: 4,
        role: 'Frontend Engineer',
        commit: 'e88f3c4',
        message: 'Export button on the payslip list',
        result: 'conflict_aborted',
      },
      { order: 5, role: 'Documenter', commit: '1a2b3c4', message: 'Document the export', result: 'waiting' },
    ],
    conflict: {
      files: ['services/payroll/routes'],
      roles: ['Backend Engineer', 'Frontend Engineer'],
      commits: ['9d07a1e', 'e88f3c4'],
      sent_to_architect_at: '2026-03-10T14:22:00Z',
      contract_version_waiting: 3,
    },
    candidate_commit: null,
    checks: [],
    verification_id: null,
  }
}

export function aVerifiedIntegration(state = 'active'): Integration {
  const conflicting = aConflictingIntegration(state)
  return {
    ...conflicting,
    picks: conflicting.picks.map((pick) => ({ ...pick, result: 'applied' as const })),
    conflict: null,
    candidate_commit: CANDIDATE_COMMIT,
    checks: [
      { command: 'uv run ruff check', exit_code: 0 },
      { command: 'pnpm run typecheck', exit_code: 1 },
    ],
    verification_id: VERIFICATION_ID,
  }
}

export function aDetail(item: Integration): IntegrationDetail {
  return { item, context: CONTEXT }
}

export function anEmptyDetail(): IntegrationDetail {
  return { item: null, context: { ...CONTEXT, roles_waiting: ROLES_WAITING } }
}
