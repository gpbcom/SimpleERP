import type { ContractState } from '@/api/agentTeam/agentTeamTypes'

/** The six states of E-F25-19, in the order of the state facet. */
export const CONTRACT_STATES: ContractState[] = ['draft', 'proposed', 'approved', 'refused', 'closed', 'abandoned']

/** The tone of each state's badge. */
export const STATE_TONES: Record<ContractState, string> = {
  draft: 'neutral',
  proposed: 'warning',
  approved: 'success',
  refused: 'error',
  closed: 'neutral',
  abandoned: 'neutral',
}

/** The states a contract leaves no more: Change state is not offered on them. */
export const FINAL_STATES: ContractState[] = ['closed', 'abandoned']

/** The roles that may use each action of the list (the maintainer, U47). */
export const ACTION_ROLES = ['maintainer']

/** The key of a state's badge text. */
export function badgeKey(state: string): string {
  return `badges.${state}`
}
