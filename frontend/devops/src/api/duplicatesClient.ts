import { toApiError } from '@simpleerp/api-client'

import type {
  DuplicatesAnswer,
  DuplicatesClientOptions,
  DuplicatesWireAnswer,
  FiledRequest,
} from './types/duplicates'

/** The client of the duplicates API of the devops service (UC-F25-04). */
export interface DuplicatesClient {
  /** Read the candidate duplicates of a request. */
  fetchDuplicates(requestId: string): Promise<DuplicatesAnswer>
  /** Link a request to a ticket as a voice or file. */
  linkDuplicate(requestId: string, ticket: string): Promise<FiledRequest>
  /** File a request as a new ticket. */
  fileRequest(requestId: string): Promise<FiledRequest>
}

/**
 * Build the duplicates client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects with the
 * typed error of `toApiError`.
 */
export function createDuplicatesClient(options: DuplicatesClientOptions = {}): DuplicatesClient {
  const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
  const send = options.fetch ?? ((input: RequestInfo | URL, init?: RequestInit) => fetch(input, init))

  async function attempt(method: string, path: string): Promise<Response | null> {
    try {
      return await send(`${baseUrl}${path}`, { method, headers: { accept: 'application/json' } })
    } catch {
      return null
    }
  }

  async function call<T>(method: string, path: string): Promise<T> {
    let response = await attempt(method, path)
    if (response === null || response.status >= 500) {
      response = (await attempt(method, path)) ?? response
    }
    if (response === null) {
      throw new TypeError('The devops service did not answer.')
    }
    if (response.ok) {
      return (await response.json()) as T
    }
    const body: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), body)
  }

  return {
    async fetchDuplicates(requestId) {
      const wire = await call<DuplicatesWireAnswer>('GET', `/v1/requests/${encodeURIComponent(requestId)}/duplicates`)
      return {
        requestId: wire.request_id,
        title: wire.title,
        readOnly: wire.read_only,
        candidates: wire.candidates.map((candidate) => ({ ...candidate })),
      }
    },
    linkDuplicate: (requestId, ticket) =>
      call('POST', `/v1/requests/${encodeURIComponent(requestId)}/duplicates/${encodeURIComponent(ticket)}/link`),
    fileRequest: (requestId) => call('POST', `/v1/requests/${encodeURIComponent(requestId)}/file`),
  }
}
