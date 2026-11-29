import { toApiError } from '@simpleerp/api-client'

import type {
  Triage,
  TriageChange,
  TriagePage,
  TriagePageWire,
  TriageQuery,
  TriagesClientOptions,
  TriageWire,
} from './types/triages'

const TRIAGES_PATH = '/v1/triages'
const PAGE_SIZE = 50

/** The client of the triages API of the devops service (UC-F25-21). */
export interface TriagesClient {
  /** Read one page of the triages. */
  listTriages(query: TriageQuery): Promise<TriagePage>
  /** Confirm the triage of a ticket. */
  confirmTriage(ticket: string): Promise<Triage>
  /** Change the severity, the priority or the state of a triage. */
  updateTriage(ticket: string, change: TriageChange): Promise<Triage>
}

function toTriage(wire: TriageWire): Triage {
  return {
    ticket: wire.ticket,
    title: wire.title,
    severity: wire.severity,
    priority: wire.priority,
    acknowledgeBy: wire.acknowledge_by,
    resolveBy: wire.resolve_by,
    state: wire.state,
    flagged: wire.flagged,
    confirmed: wire.confirmed,
  }
}

function toSearch(query: TriageQuery): string {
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
 * Build the triages client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects with the
 * typed error of `toApiError`. It shows what the service returns and computes no target time and no Late state.
 */
export function createTriagesClient(options: TriagesClientOptions = {}): TriagesClient {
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
    async listTriages(query) {
      const wire = await call<TriagePageWire>('GET', `${TRIAGES_PATH}?${toSearch(query)}`)
      return {
        items: wire.items.map(toTriage),
        total: wire.total,
        lateCount: wire.late_count,
        criticalCount: wire.critical_count,
        facets: wire.facets,
        nextCursor: wire.next_cursor ?? null,
        readOnly: wire.read_only,
      }
    },
    async confirmTriage(ticket) {
      return toTriage(await call<TriageWire>('POST', `${TRIAGES_PATH}/${encodeURIComponent(ticket)}/confirm`))
    },
    async updateTriage(ticket, change) {
      return toTriage(await call<TriageWire>('PATCH', `${TRIAGES_PATH}/${encodeURIComponent(ticket)}`, change))
    },
  }
}
