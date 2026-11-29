/** How urgent a triaged request is (E-F25-11, BR-F25-14). */
export type Severity = 'critical' | 'high' | 'normal' | 'low'

/** Where a triage stands. The devops service computes it, the front end never does (T1.11). */
export type TriageState = 'triaged' | 'acknowledged' | 'late' | 'resolved'

/** The saved views of the Triages list (S-F25-L11). */
export type TriageView = 'all' | 'open' | 'needs-attention' | 'recently-changed'

/** One triaged ticket, as the Triage board and the Triages list show it (E-F25-11). */
export interface Triage {
  /** The reference of the ticket. */
  ticket: string
  title: string
  severity: Severity
  priority: string
  /** The target time to acknowledge by, as the service computed it. */
  acknowledgeBy: string | null
  /** The target time to resolve by, as the service computed it. */
  resolveBy: string | null
  state: TriageState
  /** Whether the triage needs a person's attention. */
  flagged: boolean
  /** Whether a person confirmed the agent's triage (UC-F25-21). */
  confirmed: boolean
}

/** One page of the Triages list, with its counts and facets (D408: 50 rows a page). */
export interface TriagePage {
  items: Triage[]
  total: number
  lateCount: number
  criticalCount: number
  facets: Record<'ticket' | 'severity' | 'state', Record<string, number>>
  /** The cursor of the next page, or null on the last one. */
  nextCursor: string | null
  /** Whether the triages can no longer be changed. */
  readOnly: boolean
}

/** The parameters of the Triages list. Only those that are set are sent. */
export interface TriageQuery {
  view?: string
  severity?: string
  state?: string
  ticket?: string
  sort?: string
  order?: string
  cursor?: string
  /** The page size. Defaults to 50. */
  limit?: number
}

/** A change a person makes to a triage: its severity, its priority or its state (UC-F25-21). */
export type TriageChange =
  | { severity: string; priority?: string }
  | { priority: string; severity?: string }
  | { state: string }

/** The options of the triages client. */
export interface TriagesClientOptions {
  /** Where the devops service is served. Defaults to the origin of the page. */
  baseUrl?: string
  /** The fetch to use. Defaults to the global one. */
  fetch?: typeof fetch
}

/** One triage as the devops service answers it, in snake case. */
export interface TriageWire {
  ticket: string
  title: string
  severity: Severity
  priority: string
  acknowledge_by: string | null
  resolve_by: string | null
  state: TriageState
  flagged: boolean
  confirmed: boolean
}

/** One page as the devops service answers it, in snake case. */
export interface TriagePageWire {
  items: TriageWire[]
  total: number
  late_count: number
  critical_count: number
  facets: TriagePage['facets']
  next_cursor: string | null
  read_only: boolean
}
