/** The fields every work record carries; `readOnly` is always true on production (BR-F25-04). */
export interface WorkRecordBase {
  id: string
  state: string
  readOnly: boolean
}

/** A study note of an agent (E-F25-04). */
export interface StudyNote extends WorkRecordBase {
  state: 'recorded'
  request: string
  specsRead: string[]
  codeRead: string[]
  summary: string
  notices: string[]
}

/** A pull request an agent opened; agents never merge or deploy it (E-F25-05, BR-F25-05). */
export interface AgentPullRequest extends WorkRecordBase {
  state: 'in-review' | 'proposed' | 'checked' | 'open' | 'waiting' | 'declined'
  number: number
  repository: string
  branch: string
  kind: 'spec' | 'fix' | 'feature' | 'docs'
  url: string
  changes: { change: string; pages: string }[]
  checks: { name: string; passed: boolean }[]
  tests: { name: string; beforeFix: 'failed' | 'passed'; afterFix: 'failed' | 'passed' | null }[]
  specCheckReport: { id: string } | null
}

/** The report of the checks run on a specification pull request (E-F25-13). */
export interface SpecCheckReport extends WorkRecordBase {
  state: 'run' | 'passed' | 'failed'
  pullRequest: { id: string; number: number; state: string }
  unsourced: string[]
  contradictions: string[]
  toolChecks: { name: 'links' | 'templates' | 'prose' | 'coverage'; passed: boolean; findings: string[] }[]
  result: 'passed' | 'back-to-agent'
}

/** A ticket an agent wrote (E-F25-06). */
export interface AgentTicket extends WorkRecordBase {
  state: 'active'
  issue: string
  title: string
  family: string
  approvalLabel: boolean
  boardStatus: 'Backlog' | 'Ready'
  links: { label: string; url: string }[]
  triage: { severity: string; priority: string; targets: string[] } | null
}

/** A specifications feature with its tickets (E-F25-15). */
export interface SpecsFeature extends WorkRecordBase {
  state: 'active'
  title: string
  issue: string
  family: 'SPECS'
  specPullRequest: { id: string; number: number }
  tickets: AgentTicket[]
  approvalLabel: boolean
  boardStatus: 'Backlog' | 'Ready'
}

/** The reproduction of a bug by an agent (E-F25-07). */
export interface Reproduction extends WorkRecordBase {
  state: 'active'
  request: string
  steps: string[]
  evidence: string[]
  logs: { text: string; masked: boolean }[]
  healthDataExcluded: boolean
  reproduced: boolean | null
}

/** The root cause found for a reproduction. */
export interface RootCause {
  readOnly: boolean
  trace: string[]
  cause: string | null
  location: { path: string; line: number; url: string } | null
}

/** An approval waiting on a ticket (E-F25-06). */
export interface ApprovalRecord extends WorkRecordBase {
  state: 'active'
  ticket: string
  title: string
}

/** A recorded run of an agent, with its cost in euros. */
export interface AgentRunRecord extends WorkRecordBase {
  state: 'recorded'
  request: number
  cost: number
  workKind: string | null
}

/** The work resources of the devops API, as their path segment under `/v1/`. */
export type WorkResource =
  | 'study-notes'
  | 'agent-pull-requests'
  | 'spec-check-reports'
  | 'specs-features'
  | 'agent-tickets'
  | 'reproductions'
  | 'approvals'
  | 'agent-runs'

/** The record type each work resource returns. */
export interface WorkRecordMap {
  'study-notes': StudyNote
  'agent-pull-requests': AgentPullRequest
  'spec-check-reports': SpecCheckReport
  'specs-features': SpecsFeature
  'agent-tickets': AgentTicket
  reproductions: Reproduction
  approvals: ApprovalRecord
  'agent-runs': AgentRunRecord
}

/** The query of a list: its page, its optional view and sort, and its filters, each sent as a repeated parameter. */
export interface WorkListQuery {
  page: number
  size: number
  view?: 'all' | 'recent'
  sort?: string
  filters?: Record<string, string[]>
}

/** One page of a list, with the total and the count of each facet value. */
export interface WorkList<T> {
  items: T[]
  total: number
  facets: Record<string, Record<string, number>>
  totals?: Record<string, number>
}
