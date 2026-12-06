import type { RoleState } from '@/api/agentTeam/agentTeamTypes'

/** The three states of E-F25-20, in the order of the state facet. */
export const ROLE_STATES: RoleState[] = ['active', 'suspended', 'retired']

/** The tone of each state's badge. */
export const STATE_TONES: Record<RoleState, string> = {
  active: 'success',
  suspended: 'warning',
  retired: 'neutral',
}

/** The two values of the writes column and facet (D567: the Code Reviewer is `no`). */
export const WRITES_VALUES = ['yes', 'no'] as const

/** The roles that may use each action of the list (the maintainer, U47, and the hosting engineer, U48). */
export const ACTION_ROLES = ['maintainer', 'hosting-engineer']

/** The roles whose workspace opens the list on its Needs attention view (D493). */
export const ATTENTION_FIRST_ROLES = ['hosting-engineer']

/** The key of a state's badge text. */
export function badgeKey(state: string): string {
  return `badges.${state}`
}
