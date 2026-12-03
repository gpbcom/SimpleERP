import { toApiError } from '@simpleerp/api-client'

import type { Revision, RevisionPage } from './revisionTypes'

/** The options of the revision client: the address of the devops service, the origin of the page by default. */
export interface RevisionClientOptions {
  baseUrl?: string
}

/** The client of the revisions asked on the agents' pull requests (UC-F25-13, E-F25-06, E-F25-08). */
export interface RevisionClient {
  /** Read the revisions. */
  list(): Promise<RevisionPage>
  /** Add a comment to a revision and read the revision back. */
  comment(revisionId: string, body: string): Promise<Revision>
}

/**
 * Build the revision client. It retries once on a network failure or a 5xx (BR-F3-32), rejects a missing answer with
 * a `TypeError` and any other failure with the typed error of `toApiError`. The default address is read at the first
 * call, so that importing the module needs no `window`.
 */
export function createRevisionClient(options: RevisionClientOptions = {}): RevisionClient {
  async function attempt(method: string, path: string, body: string | undefined): Promise<Response | null> {
    const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
    const headers: Record<string, string> = { accept: 'application/json' }
    if (body !== undefined) {
      headers['content-type'] = 'application/json'
    }
    try {
      return await fetch(`${baseUrl}${path}`, { method, headers, body })
    } catch {
      return null
    }
  }

  async function send<T>(method: string, path: string, payload?: unknown): Promise<T> {
    const body = payload === undefined ? undefined : JSON.stringify(payload)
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
    list(): Promise<RevisionPage> {
      return send<RevisionPage>('GET', '/v1/revisions')
    },
    comment(revisionId: string, body: string): Promise<Revision> {
      return send<Revision>('POST', `/v1/revisions/${encodeURIComponent(revisionId)}/comments`, { body })
    },
  }
}

/** The revision client of the console, on the origin of the page. */
export const revisionClient: RevisionClient = createRevisionClient()
