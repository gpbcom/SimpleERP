/** The run states of E-F25-23 Run checkpoint. */
export type RunState = 'queued' | 'active' | 'interrupted' | 'finished' | 'abandoned'

/** The stages a run records, in order. */
export type RunStage = 'started' | 'workers_done' | 'integrated' | 'verified' | 'pull_request_open'

/** One run of the repository, shaped as E-F25-23 Run checkpoint in snake_case. */
export interface RunRow {
  run: number
  ticket: number
  repository: string
  starting_commit: string
  worker_branches: Array<{ branch: string; commits: number | string[] }>
  stage: RunStage
  next_stage: RunStage | null
  verified_commit: string | null
  draft_pull_request: number | null
  stop_cause: string | null
  metrics: {
    elapsed_min: number
    cost: { amount: number | string; currency: string }
    repair_cycles: number
    maintainer_interventions?: number
    interventions?: number
  }
  saved_at: string
  state: RunState
}

/** A refusal shown by the screen: its code and the values the problem names. */
export interface RunFailure {
  code: string
  values: Record<string, string | number | boolean>
}
