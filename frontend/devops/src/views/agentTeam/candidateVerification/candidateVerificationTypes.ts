/** The verification as `GET verifications/{id}` serves it for S-F25-34: E-F25-22 in snake_case (BR-F25-27, BR-F25-28). */

export type VerificationVerdict = 'PASS' | 'CHANGES_REQUESTED'

export interface VerificationCheckRecord {
  name: string
  command: string
  exit_code: number | null
  evidence: { label: string; url: string }
  result: string
}

export interface VerificationFindingRecord {
  file: string
  line: number | null
  consequence: string
  correction: string
}

export interface VerificationRecord {
  ticket: { number: number; title: string }
  candidate_commit: string
  cycle: number
  checks: VerificationCheckRecord[]
  signals: string[]
  verdict: VerificationVerdict | null
  findings: VerificationFindingRecord[]
  started_at: string
  state: string
  superseded_by: { verification_id: string; candidate_commit: string } | null
}

/** The most repair cycles a run has (BR-F25-28). */
export const MAX_CYCLES = 2

/** The compact key of a state, whether it is written `Changes requested` or `ChangesRequested`. */
export function badgeKey(state: string): string {
  return state.replace(/[\s_-]+/g, '').toLowerCase()
}

export const BADGE_TONES: Record<string, string> = {
  running: 'neutral',
  checked: 'neutral',
  changesrequested: 'warning',
  blocked: 'error',
  passed: 'success',
  superseded: 'neutral',
}

/** The badge text key of each compact state. */
export const BADGE_TEXT_KEYS: Record<string, string> = {
  running: 'running',
  checked: 'checked',
  changesrequested: 'changesRequested',
  blocked: 'blocked',
  passed: 'passed',
  superseded: 'superseded',
}
