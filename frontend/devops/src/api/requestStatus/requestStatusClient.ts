import { toApiError } from '@simpleerp/api-client'

import type {
  RequestComment,
  RequestCommentWire,
  RequestNoticePage,
  RequestNoticePageWire,
  RequestRating,
  RequestRatingWire,
  RequestStatus,
  RequestStatusClientOptions,
  RequestStatusPage,
  RequestStatusPageWire,
  RequestStatusQuery,
  RequestStatusWire,
} from './requestStatusTypes'

const STATUSES_PATH = '/v1/request-statuses'
const PAGE_SIZE = 50

/** The client of the request status API of the devops service (UC-F25-14, UC-F25-15). */
export interface RequestStatusClient {
  /** Read one page of the request statuses. */
  listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>
  /** Read the status of one request. */
  getStatus(request: number): Promise<RequestStatus>
  /** Read one page of the notices written to the reporter. */
  listNotices(cursor?: string): Promise<RequestNoticePage>
  /** Read the comments on a request. */
  listComments(request: number): Promise<RequestComment[]>
  /** Add a comment to a request. */
  addComment(request: number, text: string): Promise<RequestComment>
  /** Rate a shipped request. */
  rate(request: number, rating: number): Promise<RequestRating>
}

function toStatus(wire: RequestStatusWire): RequestStatus {
  return {
    reference: wire.reference,
    request: wire.request,
    kind: wire.kind,
    status: wire.status,
    state: wire.state ?? wire.status,
    release: wire.release ?? null,
    reason: wire.reason ?? null,
    changedAt: wire.changed_at ?? null,
  }
}

function toComment(wire: RequestCommentWire): RequestComment {
  return { request: wire.request, text: wire.text, createdAt: wire.created_at }
}

function toSearch(query: RequestStatusQuery): string {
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
 * Build the request status client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects with
 * the typed error of `toApiError` (BR-F3-32).
 */
export function createRequestStatusClient(options: RequestStatusClientOptions = {}): RequestStatusClient {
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

  async function call<T>(method: string, path: string, body?: unknown): Promise<T> {
    let response = await attempt(method, path, body)
    if (response === null || response.status >= 500) {
      response = (await attempt(method, path, body)) ?? response
    }
    if (response === null) {
      throw new TypeError('The devops service did not answer.')
    }
    if (response.ok) {
      return (await response.json()) as T
    }
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    async listStatuses(query) {
      const wire = await call<RequestStatusPageWire>('GET', `${STATUSES_PATH}?${toSearch(query)}`)
      return {
        items: wire.items.map(toStatus),
        nextCursor: wire.next_cursor ?? null,
        total: wire.total,
        facets: wire.facets ?? {},
      }
    },
    async getStatus(request) {
      return toStatus(await call<RequestStatusWire>('GET', `${STATUSES_PATH}/${request}`))
    },
    async listNotices(cursor) {
      const search = cursor === undefined ? '' : `?${new URLSearchParams({ cursor }).toString()}`
      const wire = await call<RequestNoticePageWire>('GET', `${STATUSES_PATH}/notices${search}`)
      return {
        items: wire.items.map((notice) => ({
          request: notice.request,
          reporter: notice.reporter ?? null,
          kind: notice.kind,
          status: notice.status,
          release: notice.release ?? null,
          reason: notice.reason ?? null,
          text: notice.text,
          aiDisclosed: notice.ai_disclosed,
          factoryLink: notice.factory_link ?? null,
          createdAt: notice.created_at,
        })),
        nextCursor: wire.next_cursor ?? null,
        total: wire.total,
      }
    },
    async listComments(request) {
      return (await call<RequestCommentWire[]>('GET', `${STATUSES_PATH}/${request}/comments`)).map(toComment)
    },
    async addComment(request, text) {
      return toComment(await call<RequestCommentWire>('POST', `${STATUSES_PATH}/${request}/comments`, { text }))
    },
    async rate(request, rating) {
      const wire = await call<RequestRatingWire>('PUT', `${STATUSES_PATH}/${request}/rating`, { rating })
      return { request: wire.request, rating: wire.rating, ratedAt: wire.rated_at }
    },
  }
}
