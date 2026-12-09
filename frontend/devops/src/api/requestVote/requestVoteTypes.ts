import type { PublicRequest, VoteState } from '../../requests/requestTypes'

/** The saved views of the Votes list (S-F25-L14). */
export type RequestVoteView = 'all' | 'open-counted' | 'recently-changed'

/** The query of the Votes list of the company. */
export interface RequestVoteQuery {
  cursor?: string
  limit?: number
  view?: RequestVoteView
  state?: VoteState
  request?: string
  company?: string
}

/** One vote of the company (E-F25-14). */
export interface RequestVoteRow {
  request: number
  state: VoteState
  company: string
  date: string
}

/** One page of the votes of the company. */
export interface RequestVotePage {
  items: RequestVoteRow[]
  nextCursor: string | null
  total: number
  facets: Record<string, Record<string, number>>
  newThisMonth: number
}

/** A public row: no company or person name is kept (BR-F25-17). `request` and `voted` stay when the API sends them. */
export type PublicRequestRow = PublicRequest & { request: number; voted: boolean }

/** One page of the public declined requests. */
export interface PublicRequestPage {
  items: PublicRequestRow[]
  nextCursor: string | null
  total: number
}

/** The receipt of a vote. */
export interface VoteReceipt {
  request: number
  state: VoteState
  votedAt: string
}

/** What the client takes to build. */
export interface RequestVoteClientOptions {
  baseUrl?: string
  fetch?: typeof fetch
}

/** One page of the votes as the service answers it, in snake case. */
export interface RequestVotePageWire {
  items: RequestVoteRow[]
  next_cursor?: string | null
  total: number
  facets?: Record<string, Record<string, number>>
  new_this_month?: number
}

/** One page of the public requests as the service answers it. */
export interface PublicRequestPageWire {
  items: Array<Record<string, unknown>>
  next_cursor?: string | null
  total: number
}

/** A vote receipt as the service answers it. */
export interface VoteReceiptWire {
  request: number
  state: VoteState
  voted_at: string
}
