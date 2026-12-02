export type ContractState = 'draft' | 'proposed' | 'approved' | 'refused' | 'closed' | 'abandoned'

export type Criterion = {
  number: number
  text: string
  check: string | null
}

export type Ownership = {
  role: string
  paths: string[]
  tasks: string[]
  depends_on: string[]
}

export interface Flag {
  kind: 'gap' | 'overlap'
  criterion?: number
  path?: string
  roles?: string[]
}

/** The contract as `GET contracts/{id}` serves it, with the ticket's number and title. */
export interface ContractRecord {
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

export interface ContractContext {
  progress: number
  cost_so_far: number
}

export const FINAL_STATES: ContractState[] = ['refused', 'closed', 'abandoned']

export const STATE_TONES: Record<ContractState, string> = {
  draft: 'neutral',
  proposed: 'warning',
  approved: 'success',
  refused: 'error',
  closed: 'neutral',
  abandoned: 'error',
}
