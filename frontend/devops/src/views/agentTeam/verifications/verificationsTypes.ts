import type { VerificationState } from '@/api/agentTeam/agentTeamTypes'

/** The six states of E-F25-22, in the order of the state facet. */
export const VERIFICATION_STATES: VerificationState[] = [
  'Running',
  'Checked',
  'ChangesRequested',
  'Blocked',
  'Passed',
  'Superseded',
]

/** The tone of each state's badge. */
export const STATE_TONES: Record<VerificationState, string> = {
  Running: 'neutral',
  Checked: 'neutral',
  ChangesRequested: 'warning',
  Blocked: 'error',
  Passed: 'success',
  Superseded: 'neutral',
}

/** The roles that may use each action of the list (the maintainer, U47). */
export const ACTION_ROLES = ['maintainer']

/** The key of a state's badge text: `ChangesRequested` is `badges.changesRequested`. */
export function badgeKey(state: string): string {
  return `badges.${state.charAt(0).toLowerCase()}${state.slice(1)}`
}
