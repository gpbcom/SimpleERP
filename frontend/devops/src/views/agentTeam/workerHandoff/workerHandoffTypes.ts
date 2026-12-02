/** The handoff as `GET handoffs/{id}` serves it for S-F25-32: E-F25-21 with its commit messages and its branch. */

export type HandoffStateName = 'Submitted' | 'Accepted' | 'Refused' | 'Blocked' | 'Integrated' | 'Abandoned'

export interface HandoffCommit {
  id: string
  message: string
}

export interface HandoffCheck {
  name: string
  command: string
  exit_code: number
  matches_recorded_run: boolean
}

export interface HandoffRecord {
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
  state: HandoffStateName
}

export interface HandoffContext {
  run_id: string
  turns: number
  cost_so_far: string
}

export type BadgeTone = 'neutral' | 'success' | 'warning' | 'error'

export const BADGE_TONES: Record<HandoffStateName, BadgeTone> = {
  Submitted: 'neutral',
  Accepted: 'success',
  Refused: 'error',
  Blocked: 'error',
  Integrated: 'success',
  Abandoned: 'warning',
}

/** The states in which the maintainer may still stop the run (the others are read-only or final). */
export const STOPPABLE: HandoffStateName[] = ['Submitted', 'Refused', 'Blocked']
