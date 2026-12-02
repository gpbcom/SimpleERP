import { toApiError } from '@simpleerp/api-client'

import type { RootCause, WorkList, WorkListQuery, WorkRecordMap, WorkResource } from './workTypes'

/** The options of the work client: the address of the devops service, the origin of the page by default. */
export interface WorkClientOptions {
  baseUrl?: string
}

/** The read-only client of the work records of the agents (BR-F25-04, BR-F25-05): it has no write method. */
export interface WorkClient {
  /** Read one record, or null when it does not exist. */
  getRecord<R extends WorkResource>(resource: R, id: string): Promise<WorkRecordMap[R] | null>
  /** Read the root cause of a reproduction, or null when it has none. */
  getRootCause(id: string): Promise<RootCause | null>
  /** Read one page of a resource, with its total and facets. */
  list<R extends WorkResource>(resource: R, query: WorkListQuery): Promise<WorkList<WorkRecordMap[R]>>
}

function toSearch(query: WorkListQuery): string {
  const params = new URLSearchParams()
  params.set('page', String(query.page))
  params.set('size', String(query.size))
  if (query.view !== undefined) {
    params.set('view', query.view)
  }
  if (query.sort !== undefined) {
    params.set('sort', query.sort)
  }
  for (const [name, values] of Object.entries(query.filters ?? {})) {
    for (const value of values) {
      params.append(name, value)
    }
  }
  return params.toString()
}

/**
 * Build the work client. It only sends GET, retries once on a network failure or a 5xx (BR-F3-32), answers null on a
 * 404, and rejects any other failure with the typed error of `toApiError`. The default address is read at the first
 * call, so that importing the module needs no `window`.
 */
export function createWorkClient(options: WorkClientOptions = {}): WorkClient {
  async function attempt(path: string): Promise<Response | null> {
    const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
    try {
      return await fetch(`${baseUrl}${path}`, { method: 'GET', headers: { accept: 'application/json' } })
    } catch {
      return null
    }
  }

  async function read<T>(path: string): Promise<T | null> {
    let response = await attempt(path)
    if (response === null || response.status >= 500) {
      response = (await attempt(path)) ?? response
    }
    if (response === null) {
      throw new TypeError('The devops service did not answer.')
    }
    if (response.ok) {
      return (await response.json()) as T
    }
    if (response.status === 404) {
      return null
    }
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    getRecord<R extends WorkResource>(resource: R, id: string): Promise<WorkRecordMap[R] | null> {
      return read<WorkRecordMap[R]>(`/v1/${resource}/${encodeURIComponent(id)}`)
    },
    getRootCause(id: string): Promise<RootCause | null> {
      return read<RootCause>(`/v1/reproductions/${encodeURIComponent(id)}/root-cause`)
    },
    async list<R extends WorkResource>(resource: R, query: WorkListQuery): Promise<WorkList<WorkRecordMap[R]>> {
      const page = await read<WorkList<WorkRecordMap[R]>>(`/v1/${resource}?${toSearch(query)}`)
      return page ?? { items: [], total: 0, facets: {} }
    },
  }
}

/** The work client of the console, on the origin of the page. */
export const workClient: WorkClient = createWorkClient()
