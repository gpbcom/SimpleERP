export type DraftState = 'draft' | 'merged' | 'closed'

/** One command of the verification with its exit code (BR-F25-29). */
export interface DraftCommand {
  name: string
  exit_code: number
}

/** One specification screenshot of a FRONTEND ticket. */
export interface DraftScreenshot {
  label: string
  url: string
}

/** The draft pull request of a run, as `GET runs/{run_id}/draft` serves it. */
export interface DraftPullRequest {
  number: number
  url: string
  state: DraftState
  ticket: { number: number; title: string; kind: string }
  head_commit: string
  verified_commit: string
  verification_id: string
  issue_and_problem: string
  changes: string
  acceptance: { passed: number; total: number }
  commands: DraftCommand[]
  evidence_url: string
  specification_screenshots: DraftScreenshot[]
  known_limits: string
  how_to_review: string
  github_ci: { state: string; summary: string }
  plain_status: string
  status_read_at: string
}

/** The context of the read. */
export interface DraftContext {
  run_id: string
}

/** What the screen shows when the draft is refused: the problem code and the values it names (a head, a section). */
export interface DraftProblem {
  code: string
  values: Record<string, string | number | boolean>
}
