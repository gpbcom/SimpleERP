import type { RequestState } from '../../requests/requestTypes'

/** The saved views of the Request status list (S-F25-L09). */
export type RequestStatusView = 'all' | 'recently-changed'

/** The filters and the cursor of the Request status list. */
export interface RequestStatusQuery {
  cursor?: string
  limit?: number
  view?: RequestStatusView
  state?: RequestState
  status?: RequestState
}

/** The status of one request, as its reporter sees it (E-F25-09). It holds no company and no person name. */
export interface RequestStatus {
  reference: string
  request: number | null
  kind: 'bug' | 'feature'
  status: RequestState
  /** The state the API sends, or the status when it sends none. */
  state: RequestState
  release: string | null
  reason: string | null
  changedAt: string | null
}

/** One page of the Request status list, with its facets (D408: 50 rows a page). */
export interface RequestStatusPage {
  items: RequestStatus[]
  nextCursor: string | null
  total: number
  facets: Record<string, Record<string, number>>
}

/** What a notice tells the reporter (UC-F25-15). */
export type NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'

/** One notice written to the reporter of a request. */
export interface RequestNotice {
  request: number
  reporter: string | null
  kind: NoticeKind
  status: RequestState
  release: string | null
  reason: string | null
  text: string
  aiDisclosed: boolean
  factoryLink: string | null
  createdAt: string
}

/** One page of notices. */
export interface RequestNoticePage {
  items: RequestNotice[]
  nextCursor: string | null
  total: number
}

/** One comment of a reporter on a request (UC-F25-14). */
export interface RequestComment {
  request: number
  text: string
  createdAt: string
}

/** The rating a reporter gave to a shipped request (UC-F25-15). */
export interface RequestRating {
  request: number
  rating: number
  ratedAt: string
}

/** The options of the request status client. */
export interface RequestStatusClientOptions {
  /** Where the devops service is served. Defaults to the origin of the page. */
  baseUrl?: string
  /** The fetch to use. Defaults to the global one. */
  fetch?: typeof fetch
}

/** A request status as the API sends it. */
export interface RequestStatusWire {
  reference: string
  request: number | null
  kind: 'bug' | 'feature'
  status: RequestState
  state?: RequestState | null
  release?: string | null
  reason?: string | null
  changed_at?: string | null
}

/** A page of request statuses as the API sends it. */
export interface RequestStatusPageWire {
  items: RequestStatusWire[]
  next_cursor?: string | null
  total: number
  facets?: Record<string, Record<string, number>>
}

/** A notice as the API sends it. */
export interface RequestNoticeWire {
  request: number
  reporter?: string | null
  kind: NoticeKind
  status: RequestState
  release?: string | null
  reason?: string | null
  text: string
  ai_disclosed: boolean
  factory_link?: string | null
  created_at: string
}

/** A page of notices as the API sends it. */
export interface RequestNoticePageWire {
  items: RequestNoticeWire[]
  next_cursor?: string | null
  total: number
}

/** A comment as the API sends it. */
export interface RequestCommentWire {
  request: number
  text: string
  created_at: string
}

/** A rating as the API sends it. */
export interface RequestRatingWire {
  request: number
  rating: number
  rated_at: string
}
