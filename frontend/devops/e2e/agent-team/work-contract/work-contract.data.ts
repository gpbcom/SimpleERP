// Records of E-F25-19 Work contract, as GET contracts/{contract_id} serves them: {item, context}.

export type ContractState = 'draft' | 'proposed' | 'approved' | 'refused' | 'closed' | 'abandoned'

export type Criterion = { number: number; text: string; check: string | null }

export type Ownership = { role: string; paths: string[]; tasks: string[]; depends_on: string[] }

export type Flag = { kind: 'gap' | 'overlap'; criterion?: number; path?: string; roles?: string[] }

export type WorkContract = {
  ticket: { number: number; title: string }
  study_note_url: string
  starting_commit: string
  acceptance_criteria: Criterion[]
  shared_contracts: string[]
  file_ownership: Ownership[]
  required_checks: string[]
  handoff_evidence: string[]
  gaps_and_overlaps: Flag[]
  version: number
  state: ContractState
}

export type ContractResponse = {
  item: WorkContract | null
  context: { progress: number; cost_so_far: number }
}

export const CONTRACT_ID = 'contract-314-v2'
export const CONTRACT_PATH = `contracts/${CONTRACT_ID}`
export const CONTRACT_ROUTE = `/agent-team/contracts/${CONTRACT_ID}`
export const APPROVALS_ROUTE = '/agent-team/approvals'
export const OVERLAP_PATH = 'services/payroll/routes'
export const OVERLAP_ROLES = ['Backend Engineer', 'Frontend Engineer']
export const UNCHECKED_CRITERION = 2
export const STARTING_COMMIT = 'a3f9c21d4e5b6a7980c1d2e3f4a5b6c7d8e9f012'
export const CONTEXT = { progress: 40, cost_so_far: 1.2 }

export const CONTRACT_STATES: ContractState[] = ['draft', 'proposed', 'approved', 'refused', 'closed', 'abandoned']
export const FINAL_STATES: ContractState[] = ['refused', 'closed', 'abandoned']

export function aContract(state: ContractState = 'proposed', overrides: Partial<WorkContract> = {}): WorkContract {
  return {
    ticket: { number: 314, title: 'Payslip export file' },
    study_note_url: '/studies/314',
    starting_commit: STARTING_COMMIT,
    acceptance_criteria: [
      { number: 1, text: 'The export holds one line per payslip', check: 'test export lines' },
      { number: UNCHECKED_CRITERION, text: 'The file name carries the period', check: null },
    ],
    shared_contracts: ['GET /payroll/exports/{period}', 'Payslip export line (7 fields)'],
    file_ownership: [
      { role: 'Test Engineer', paths: ['tests/payroll/export/'], tasks: ['T0'], depends_on: [] },
      {
        role: 'Backend Engineer',
        paths: ['services/payroll/export/', OVERLAP_PATH],
        tasks: ['T1', 'T2'],
        depends_on: ['T0'],
      },
      {
        role: 'Frontend Engineer',
        paths: ['web/payroll/exports/', OVERLAP_PATH],
        tasks: ['T3'],
        depends_on: ['T0', 'shared contract'],
      },
    ],
    required_checks: ['unit', 'lint', 'specs', 'end-to-end'],
    handoff_evidence: ['commits in order', 'changed files', 'checks with exit codes', 'blockers'],
    gaps_and_overlaps: [
      { kind: 'gap', criterion: UNCHECKED_CRITERION },
      { kind: 'overlap', path: OVERLAP_PATH, roles: OVERLAP_ROLES },
    ],
    version: 2,
    state,
    ...overrides,
  }
}

export function served(state: ContractState = 'proposed', overrides: Partial<WorkContract> = {}): ContractResponse {
  return { item: aContract(state, overrides), context: CONTEXT }
}

export function servedEmpty(): ContractResponse {
  return { item: null, context: CONTEXT }
}
