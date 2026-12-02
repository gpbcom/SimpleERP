/** Types of the agent team API of the devops service (T1.12, T1.15), in snake_case as it serves them (D567). */

/** A commit identifier, always the full 40 characters as the service sends it (BR-F25-27). */
export type CommitId = string

export type ContractState = 'draft' | 'proposed' | 'approved' | 'refused' | 'closed' | 'abandoned'
export type RoleState = 'active' | 'suspended' | 'retired'
export type HandoffState = 'submitted' | 'accepted' | 'refused' | 'blocked' | 'integrated' | 'abandoned'
/** The states as the verifications list and the screens name them (S-F25-L22). */
export type VerificationState = 'Running' | 'Checked' | 'ChangesRequested' | 'Blocked' | 'Passed' | 'Superseded'
export type CheckpointState = 'queued' | 'active' | 'interrupted' | 'finished' | 'abandoned'
export type Verdict = 'PASS' | 'CHANGES_REQUESTED'

/** The decisions a maintainer takes on the repair cycles of a run (UC-F25-35). */
export type RepairDecision = 'change_contract' | 'ask_changes' | 'take_over' | 'decline'

/** The money of the screens: an amount as text and its currency. */
export interface Money {
  amount: string
  currency: string
}

/** A command of the required checks, with its exit code. */
export interface CheckResult {
  command: string
  exit_code: number
}

/** E-F25-19 Work contract. */
export interface WorkContract {
  id: string
  ticket: number
  starting_commit: CommitId
  acceptance_criteria: Array<{ number: number; text: string; check: string | null }>
  shared_contracts: string[]
  file_ownership: Array<{ role: string; paths: string[]; tasks: string[]; depends_on: string[] }>
  required_checks: string[]
  handoff_evidence: string[]
  gaps_and_overlaps: Array<{ kind: 'gap' | 'overlap'; criterion?: number; path?: string; roles?: string[] }>
  version: number
  proposed_on: string | null
  approved_by: string | null
  state: ContractState
  owner: string
}

/** E-F25-20 Agent role. */
export interface AgentRole {
  name: string
  purpose: string
  tools: string[]
  writes: boolean
  max_turns: number
  time_limit_min: number
  budget: Money
  changed_on: string
  state: RoleState
  owner: string
}

/** E-F25-21 Worker handoff. */
export interface WorkerHandoff {
  id: string
  contract: string
  role: string
  worktree: string
  branch: string
  starting_commit: CommitId
  commits: CommitId[]
  changed_files: string[]
  checks: CheckResult[]
  blockers: string[]
  reason: string | null
  handed_over_at: string
  state: HandoffState
  owner: string
}

/** E-F25-22 Verification. */
export interface Verification {
  id: string
  ticket: string
  candidate_commit: CommitId
  cycle: number
  checks: CheckResult[]
  signals: string[]
  verdict: Verdict | null
  findings: Array<{ file: string; line: number | null; consequence: string; correction: string }>
  started_at: string
  state: VerificationState
  owner: string
}

/** E-F25-23 Run checkpoint. */
export interface RunCheckpoint {
  run: number
  repository: string
  starting_commit: CommitId
  worker_branches: Array<{ branch: string; commits: CommitId[] }>
  stage: string
  verified_commit: CommitId | null
  draft_pull_request: number | null
  stop_cause: string | null
  metrics: { elapsed_min: number; cost: Money; repair_cycles: number; interventions: number }
  saved_at: string
  state: CheckpointState
  owner: string
}

/** One run of the agent team, as the runs list shows it. */
export interface AgentRun {
  id: string
  ticket: number
  repository: string
  state: string
  position: number | null
}

/** The workers of one run. */
export interface WorkersResource {
  run: number
  workers: Array<{ role: string; state: string; branch: string; commits: CommitId[]; cost: Money | null }>
}

/** The integration of one run: the picks applied on the integration branch. */
export interface IntegrationResource {
  run: number
  ticket: number
  branch: string
  branch_url: string
  starting_commit: CommitId
  state: string
  picks: Array<{ order: number; role: string; commit: CommitId; message: string; result: string }>
  conflict: {
    files: string[]
    roles: string[]
    commits: CommitId[]
    sent_to_architect_at: string
    contract_version_waiting: number
  } | null
  candidate_commit: CommitId | null
  checks: CheckResult[]
  verification_id: string | null
}

/** The repair cycles of one run. */
export interface RepairsResource {
  run: number
  cycles: Array<{ cycle: number; verification_id: string; verdict: Verdict | null; commit: CommitId }>
  cycles_left: number
}

/** The draft pull request of one run. */
export interface DraftResource {
  run: number
  pull_request: number | null
  url: string | null
  verified_commit: CommitId | null
  evidence: string[]
  state: string
}

/** One page of a list (D408: 50 rows a page). */
export interface ListPage<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

/** A read of one record: the item, or null for the Empty state, with its context. */
export interface Detail<T> {
  item: T | null
  context: Record<string, unknown>
}

/** What `GET /v1/me` says of the person. */
export interface CurrentRoles {
  roles: string[]
}

/** The parameters of a list read; any left out is not sent. */
export interface AgentTeamListQuery {
  page?: number
  page_size?: number
  sort?: string
  view?: string
  state?: string
  repository?: string
}

/** Where the client reaches the service: the page's own origin unless a test names another. */
export interface AgentTeamOptions {
  baseUrl?: string
}
