/** A permission an agent may hold on a repository (BR-F25-05). */
export type AgentPermission =
  | 'contents'
  | 'deploy'
  | 'issues'
  | 'masked-copy-read'
  | 'merge'
  | 'pull_requests'
  | 'remove-approval-label'
  | 'set-ready'

/** Every permission, in the order the rights editor lists them. */
export const AGENT_PERMISSIONS: AgentPermission[] = [
  'contents',
  'deploy',
  'issues',
  'masked-copy-read',
  'merge',
  'pull_requests',
  'remove-approval-label',
  'set-ready',
]

/** What a right change does. */
export type RightAction = 'grant' | 'revoke'

/** The role of the person who acts. */
export type ActorRole = 'maintainer' | 'hosting-engineer'

/** One right of the agents on a repository, as the service answers it. */
export interface AgentRight {
  repository: string
  permission: AgentPermission
  granted: boolean
  changed_by: ActorRole
  changed_at: string
}

/** The body of a right change. */
export interface RightChange {
  repository: string
  permission: AgentPermission
  action: RightAction
  actor: ActorRole
}

/** The kind of an audit entry. */
export type AuditKind = 'run-recorded' | 'read' | 'write' | 'right-changed' | 'right-refused'

/** One entry of the audit trail. */
export interface AuditEntry {
  entry_id: string
  at: string
  kind: AuditKind
  decision: 'allowed' | 'refused'
  repository: string | null
  request: number | null
  run_id: string | null
  subject: string | null
  actor: ActorRole | null
}

/** One page of the audit trail. */
export interface AuditPage {
  entries: AuditEntry[]
  total: number
  offset: number
  limit: number
}

/** The query of the audit trail. */
export interface AuditQuery {
  kind?: AuditKind
  runId?: string
  offset: number
  limit: number
}
