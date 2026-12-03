import { toApiError } from '@simpleerp/api-client'

import type { ApprovalQueue, WaitingTicket } from './approvalTypes'

/** The options of the approval client: the address of the devops service, the origin of the page by default. */
export interface ApprovalClientOptions {
  baseUrl?: string
}

/** The client of the approvals of the maintainers (UC-F25-12, E-F25-05, E-F25-14). */
export interface ApprovalClient {
  /** Read the tickets waiting for an approval. */
  waiting(): Promise<ApprovalQueue>
  /** Approve a ticket. */
  approve(ticketId: string): Promise<WaitingTicket>
  /** Refuse a ticket. */
  refuse(ticketId: string): Promise<WaitingTicket>
}

/**
 * Build the approval client. It retries once on a network failure or a 5xx (BR-F3-32), rejects a missing answer with
 * a `TypeError` and any other failure with the typed error of `toApiError`. The default address is read at the first
 * call, so that importing the module needs no `window`.
 */
export function createApprovalClient(options: ApprovalClientOptions = {}): ApprovalClient {
  async function attempt(method: string, path: string): Promise<Response | null> {
    const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
    try {
      return await fetch(`${baseUrl}${path}`, { method, headers: { accept: 'application/json' } })
    } catch {
      return null
    }
  }

  async function send<T>(method: string, path: string): Promise<T> {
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
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    waiting(): Promise<ApprovalQueue> {
      return send<ApprovalQueue>('GET', '/v1/approvals/waiting')
    },
    approve(ticketId: string): Promise<WaitingTicket> {
      return send<WaitingTicket>('POST', `/v1/approvals/${encodeURIComponent(ticketId)}/approve`)
    },
    refuse(ticketId: string): Promise<WaitingTicket> {
      return send<WaitingTicket>('POST', `/v1/approvals/${encodeURIComponent(ticketId)}/refuse`)
    },
  }
}

/** The approval client of the console, on the origin of the page. */
export const approvalClient: ApprovalClient = createApprovalClient()
