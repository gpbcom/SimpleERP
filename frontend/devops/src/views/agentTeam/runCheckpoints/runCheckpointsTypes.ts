/** The five states of E-F25-23, in the order of the state facet (lower case, as the API types them). */
export const CHECKPOINT_STATES = ['queued', 'active', 'interrupted', 'finished', 'abandoned'] as const

/** The tone of each state's badge. */
export const STATE_TONES: Record<string, string> = {
  queued: 'neutral',
  active: 'info',
  interrupted: 'warning',
  finished: 'success',
  abandoned: 'neutral',
}

/** The roles that may use the actions of the list: U48, U13 and U47. */
export const ACTION_ROLES = ['hosting-engineer', 'owner', 'maintainer']

/** The default saved view of each role's workspace (D493). */
export const DEFAULT_VIEWS: Record<string, string> = {
  'hosting-engineer': 'needs-attention',
  owner: 'needs-attention',
  maintainer: 'all',
}

/** The saved views, as the API names them and as the texts key them. */
export const SAVED_VIEWS: Array<[string, string]> = [
  ['all', 'all'],
  ['needs-attention', 'needsAttention'],
  ['recently-changed', 'recentlyChanged'],
]

/** The state in lower case: the rows of the API may spell it with a capital. */
export function stateOf(value: unknown): string {
  return String(value).toLowerCase()
}

/** The key of a state's text. */
export function stateKey(value: unknown): string {
  return `state.${stateOf(value)}`
}

/** Whether a stop cause says anything: a checkpoint that was not stopped has none. */
export function hasCause(value: unknown): boolean {
  return value !== null && value !== undefined && value !== '' && value !== 'none'
}
