// Records of E-F25-21 Worker handoff in snake_case, as GET handoffs/{handoff_id} serves them ({item, context}).

export type HandoffState = 'Submitted' | 'Accepted' | 'Refused' | 'Blocked' | 'Integrated' | 'Abandoned'

export type HandoffCommit = { id: string; message: string }

export type HandoffCheck = { name: string; command: string; exit_code: number; matches_recorded_run: boolean }

export type Handoff = {
  contract: { id: string; version: number }
  role: string
  worktree: string
  branch: string
  branch_url: string
  starting_commit: string
  commits: HandoffCommit[]
  branch_commits: string[]
  changed_files: string[]
  checks: HandoffCheck[]
  blockers: string[]
  reason: string | null
  handed_over_at: string
  state: HandoffState
}

export type HandoffContext = { run_id: string; turns: number; cost_so_far: string }

export type HandoffPayload = { item: Handoff | null; context: HandoffContext }

export const HANDOFF_ID = 'handoff-314-backend'
export const RUN_ID = '57'
export const CONTRACT_ID = 'contract-314'
export const STARTING_COMMIT = 'a3f9c21b7d0e4f5a6b8c9d0e1f2a3b4c5d6e7f80'
export const FIRST_COMMIT = 'c41e0b2a1b2c3d4e5f60718293a4b5c6d7e8f901'
export const SECOND_COMMIT = '9d07a1e0a1b2c3d4e5f60718293a4b5c6d7e8f02'
export const MISSING_COMMIT = '77ab3e0f0a1b2c3d4e5f60718293a4b5c6d7e803'
export const OTHER_ROLE_FILE = 'services/payroll/ui/screen'
export const TURNS = 14
export const COST_SO_FAR = '3.20'

export const HANDOFF_PATH = `handoffs/${HANDOFF_ID}`
export const CLEAR_BLOCKER_PATH = `handoffs/${HANDOFF_ID}/clear-blocker`
export const STOP_RUN_PATH = `runs/${RUN_ID}/stop`
export const HANDOFF_ROUTE = `/agent-team/handoffs/${HANDOFF_ID}`
export const CONTRACT_ROUTE = `/agent-team/contracts/${CONTRACT_ID}`

export const ALL_STATES: HandoffState[] = ['Submitted', 'Accepted', 'Refused', 'Blocked', 'Integrated', 'Abandoned']

export function aHandoff(overrides: Partial<Handoff> = {}): Handoff {
  return {
    contract: { id: CONTRACT_ID, version: 2 },
    role: 'Backend Engineer',
    worktree: 'team-314-backend',
    branch: 'team/314/backend',
    branch_url: 'https://github.com/gpbcom/SimpleERP/tree/team/314/backend',
    starting_commit: STARTING_COMMIT,
    commits: [
      { id: FIRST_COMMIT, message: 'Add the export line shape' },
      { id: SECOND_COMMIT, message: 'Write the export file per period' },
    ],
    branch_commits: [FIRST_COMMIT, SECOND_COMMIT],
    changed_files: ['services/payroll/export/line', 'services/payroll/export/file'],
    checks: [
      { name: 'unit tests', command: 'run unit payroll', exit_code: 0, matches_recorded_run: true },
      { name: 'lint', command: 'run lint', exit_code: 0, matches_recorded_run: true },
    ],
    blockers: [],
    reason: null,
    handed_over_at: '2026-11-16T14:05:00Z',
    state: 'Accepted',
    ...overrides,
  }
}

export function aHandoffIn(state: HandoffState): Handoff {
  switch (state) {
    case 'Refused':
      return aHandoff({ state, reason: `Commit ${MISSING_COMMIT.slice(0, 7)} is not listed.` })
    case 'Blocked':
      return aHandoff({ state, blockers: ['Budget reached at task T2'] })
    default:
      return aHandoff({ state })
  }
}

export function aPayload(item: Handoff | null): HandoffPayload {
  return { item, context: { run_id: RUN_ID, turns: TURNS, cost_so_far: COST_SO_FAR } }
}

export function aRefusedForAMissingCommit(): Handoff {
  return aHandoff({
    state: 'Refused',
    branch_commits: [FIRST_COMMIT, SECOND_COMMIT, MISSING_COMMIT],
    reason: `Commit ${MISSING_COMMIT.slice(0, 7)} is not listed.`,
  })
}

export function aRefusedForAnotherRolesFile(): Handoff {
  return aHandoff({
    state: 'Refused',
    changed_files: ['services/payroll/export/line', OTHER_ROLE_FILE],
    reason: `The file ${OTHER_ROLE_FILE} belongs to another role.`,
  })
}
