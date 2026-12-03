import { toApiError } from '@simpleerp/api-client'

import type { QualityReport } from './agentQualityTypes'

/** The options of the client: the address of the devops service, the origin of the page by default. */
export interface AgentQualityClientOptions {
  baseUrl?: string
}

/** The client of the quality API of the devops service (UC-F25-19). */
export interface AgentQualityClient {
  /** Read the quality report of a period, both bounds ISO date-times. */
  report(from: string, to: string): Promise<QualityReport>
}

/**
 * Build the agent quality client. It retries once on a network failure or a 5xx (BR-F3-32), then rejects with the typed
 * error of `toApiError`. The default address is read at the first call, so that importing the module needs no `window`.
 */
export function createAgentQualityClient(options: AgentQualityClientOptions = {}): AgentQualityClient {
  async function attempt(path: string): Promise<Response | null> {
    const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
    try {
      return await fetch(`${baseUrl}${path}`, { method: 'GET', headers: { accept: 'application/json' } })
    } catch {
      return null
    }
  }

  async function call<T>(path: string): Promise<T> {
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
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    report(from, to) {
      return call<QualityReport>(`/v1/quality?${new URLSearchParams({ from, to }).toString()}`)
    },
  }
}

/** The client on the origin of the window. */
export const agentQualityClient: AgentQualityClient = createAgentQualityClient()
