export type ApprovalState = 'proposed' | 'approved' | 'refused' | 'closed' | 'abandoned'

export interface Overlap {
  kind: 'overlap' | 'gap'
  path?: string
  criterion?: number
  roles?: string[]
}

export interface ApprovalTask {
  id: string
  role: string
  depends_on: string[]
}

/** A contract waiting for approval, as `GET contracts?state=proposed` serves it (E-F25-19). */
export interface ApprovalContract {
  id: string
  ticket: number
  title: string
  version: number
  starting_commit: string
  gaps_and_overlaps: Overlap[]
  tasks: ApprovalTask[]
  acceptance_criteria: string[]
  required_checks: string[]
  handoff_evidence: string[]
  changes_since_last_version: string
  cost_so_far: { amount: string; currency: string }
  state: ApprovalState
}

export const LOCKED_STATES: ApprovalState[] = ['approved', 'refused', 'closed', 'abandoned']

/** What a refused action shows: the title, and the reason with its overlap named. */
export interface Failure {
  title: string
  why: string
}
