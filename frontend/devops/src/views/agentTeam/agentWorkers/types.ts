import { inject } from 'vue'

import { i18nKey, type Params } from '@/i18n/createDevopsI18n'

export type RoleState = 'Active' | 'Suspended' | 'Retired'
export type WorkerState = 'handed_over' | 'working' | 'waiting' | 'stopped'

export interface Money {
  amount: string
  currency: string
}

/** A refused write or a failed check that holds a worker (BR-F25-22). */
export interface Blocker {
  kind: 'refused_write' | 'failed_check'
  message: string
  path?: string
  check?: string
  exit_code?: number
}

/** One worker: an E-F25-20 role in its own branch and worktree (BR-F25-24). */
export interface Worker {
  role: {
    name: string
    tools: string[]
    writes: boolean
    max_turns: number
    time_limit_min: number
    budget: Money
    state: RoleState
  }
  branch: string | null
  worktree: string | null
  task: string | null
  turns: number | null
  cost: Money | null
  worker_state: WorkerState
  blockers: Blocker[]
}

/** What `GET runs/{run_id}/workers` answers: the run, its one starting commit and its workers. */
export interface WorkersItem {
  run: number
  ticket: number
  starting_commit: string
  contract: { version: number; state: string }
  workers: Worker[]
  run_budget: { spent: string; total: string; currency: string }
  time: { elapsed_min: number; limit_min: number }
}

const PREFIX = 'agentTeam.agentWorkers.agentTeam.agentWorkers.'

export type WorkersText = (key: string, params?: Params) => string

/**
 * The texts of the screen, in the language of the installed i18n. The catalogue file nests its texts under
 * `agentTeam.agentWorkers` (the path the Playwright tests read), and the i18n merge adds the same prefix again.
 */
export function useWorkersText(): WorkersText {
  const i18n = inject(i18nKey, null)
  return (key, params) => (i18n ? i18n.t(`${PREFIX}${key}`, params) : key)
}
