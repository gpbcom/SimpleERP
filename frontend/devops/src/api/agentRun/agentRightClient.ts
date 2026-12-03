import { toApiError } from '@simpleerp/api-client'

import type { AgentRight, AuditPage, AuditQuery, RightChange } from './agentRightTypes'

const RIGHTS_PATH = '/v1/agent-rights'
const AUDIT_PATH = '/v1/audit'

/** The options of the client: the address of the devops service, the origin of the page by default. */
export interface AgentRightClientOptions {
  baseUrl?: string
}

/** The client of the agent rights and audit API of the devops service (UC-F25-17, BR-F25-05). */
export interface AgentRightClient {
  /** Read the rights of the agents on a repository. */
  rights(repository: string): Promise<AgentRight[]>
  /** Grant or revoke one right. A 403 rejects with the ApiError, since agents never merge or deploy. */
  change(change: RightChange): Promise<AgentRight>
  /** Read one page of the audit trail. */
  audit(query: AuditQuery): Promise<AuditPage>
}

/**
 * Build the agent rights client. It retries once on a network failure or a 5xx (BR-F3-32), then rejects with the typed
 * error of `toApiError`. The default address is read at the first call, so that importing the module needs no `window`.
 */
export function createAgentRightClient(options: AgentRightClientOptions = {}): AgentRightClient {
  async function attempt(method: string, path: string, body?: unknown): Promise<Response | null> {
    const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
    const headers: Record<string, string> = { accept: 'application/json' }
    if (body !== undefined) {
      headers['content-type'] = 'application/json'
    }
    try {
      return await fetch(`${baseUrl}${path}`, {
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
    rights(repository) {
      const params = new URLSearchParams({ repository })
      return call<AgentRight[]>('GET', `${RIGHTS_PATH}?${params.toString()}`)
    },
    change(change) {
      return call<AgentRight>('POST', RIGHTS_PATH, change)
    },
    audit(query) {
      const params = new URLSearchParams({ offset: String(query.offset), limit: String(query.limit) })
      if (query.kind !== undefined) {
        params.set('kind', query.kind)
      }
      if (query.runId !== undefined && query.runId !== '') {
        params.set('run_id', query.runId)
      }
      return call<AuditPage>('GET', `${AUDIT_PATH}?${params.toString()}`)
    },
  }
}

/** The client on the origin of the window. */
export const agentRightClient: AgentRightClient = createAgentRightClient()
