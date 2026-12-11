import { toApiError } from '@simpleerp/api-client'

import { toPublicRequest } from '../../requests/publicRequest'
import type {
  PublicRequestPage,
  PublicRequestPageWire,
  PublicRequestRow,
  RequestVoteClientOptions,
  RequestVotePage,
  RequestVotePageWire,
  RequestVoteQuery,
  VoteReceipt,
  VoteReceiptWire,
} from './requestVoteTypes'

const VOTES_PATH = '/v1/request-votes'
const PAGE_SIZE = 50

/** The client of the request votes API of the devops service (UC-F25-24). */
export interface RequestVoteClient {
  /** Read one page of the public declined requests. */
  listPublic(cursor?: string): Promise<PublicRequestPage>
  /** Read one page of the votes of the company. */
  listVotes(query: RequestVoteQuery): Promise<RequestVotePage>
  /** Vote on a declined request. A second vote rejects with the 409 problem error. */
  vote(request: number): Promise<VoteReceipt>
  /** Withdraw the vote of the company. */
  withdraw(request: number): Promise<void>
}

function toPublicRow(raw: Record<string, unknown>): PublicRequestRow {
  const row: Partial<PublicRequestRow> = toPublicRequest(raw)
  if (typeof raw.request === 'number') {
    row.request = raw.request
  }
  if (typeof raw.voted === 'boolean') {
    row.voted = raw.voted
  }
  return row as PublicRequestRow
}

function toSearch(query: RequestVoteQuery): string {
  const params = new URLSearchParams()
  for (const [name, value] of Object.entries(query)) {
    if (name !== 'limit' && value !== undefined && value !== '') {
      params.set(name, String(value))
    }
  }
  params.set('limit', String(query.limit ?? PAGE_SIZE))
  return params.toString()
}

/**
 * Build the request votes client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects with
 * the typed error of `toApiError`.
 */
export function createRequestVoteClient(options: RequestVoteClientOptions = {}): RequestVoteClient {
  const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
  const send = options.fetch ?? ((input: RequestInfo | URL, init?: RequestInit) => fetch(input, init))

  async function attempt(method: string, path: string, body?: unknown): Promise<Response | null> {
    const headers: Record<string, string> = { accept: 'application/json' }
    if (body !== undefined) {
      headers['content-type'] = 'application/json'
    }
    try {
      return await send(`${baseUrl}${path}`, {
        method,
        headers,
        ...(body === undefined ? {} : { body: JSON.stringify(body) }),
      })
    } catch {
      return null
    }
  }

  async function call(method: string, path: string, body?: unknown): Promise<Response> {
    let response = await attempt(method, path, body)
    if (response === null || response.status >= 500) {
      response = (await attempt(method, path, body)) ?? response
    }
    if (response === null) {
      throw new TypeError('The devops service did not answer.')
    }
    if (response.ok) {
      return response
    }
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    async listPublic(cursor) {
      const search = cursor === undefined || cursor === '' ? '' : `?${new URLSearchParams({ cursor }).toString()}`
      const wire = (await (await call('GET', `${VOTES_PATH}/public${search}`)).json()) as PublicRequestPageWire
      return { items: wire.items.map(toPublicRow), nextCursor: wire.next_cursor ?? null, total: wire.total }
    },
    async listVotes(query) {
      const wire = (await (await call('GET', `${VOTES_PATH}?${toSearch(query)}`)).json()) as RequestVotePageWire
      return {
        items: wire.items,
        nextCursor: wire.next_cursor ?? null,
        total: wire.total,
        facets: wire.facets ?? {},
        newThisMonth: wire.new_this_month ?? 0,
      }
    },
    async vote(request) {
      const wire = (await (await call('POST', VOTES_PATH, { request_id: request })).json()) as VoteReceiptWire
      return { request: wire.request, state: wire.state, votedAt: wire.voted_at }
    },
    async withdraw(request) {
      await call('DELETE', `${VOTES_PATH}/${request}`)
    },
  }
}
