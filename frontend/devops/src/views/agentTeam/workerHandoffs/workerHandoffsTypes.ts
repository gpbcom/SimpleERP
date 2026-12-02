import type { HandoffState } from '@/api/agentTeam/agentTeamTypes'

/** The six states of E-F25-21, in the order of the state facet. */
export const HANDOFF_STATES: HandoffState[] = ['submitted', 'accepted', 'refused', 'blocked', 'integrated', 'abandoned']

/** The tone of each state's badge. */
export const STATE_TONES: Record<HandoffState, string> = {
  submitted: 'neutral',
  accepted: 'success',
  refused: 'error',
  blocked: 'error',
  integrated: 'success',
  abandoned: 'neutral',
}

/** The roles that may use each action of the list (the maintainer, U47). */
export const ACTION_ROLES = ['maintainer']

/** The key of a state's badge text: `blocked` is `badges.blocked`. */
export function badgeKey(state: string): string {
  return `badges.${state}`
}
