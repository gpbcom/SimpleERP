import { toApiError } from '@simpleerp/api-client'

import type { BudgetNoticePage, BudgetStatus, RequestCostsPage } from './agentCostTypes'

/** The options of the client: the address of the devops service, the origin of the page by default. */
export interface AgentCostClientOptions {
  baseUrl?: string
}

/** The client of the costs and budgets API of the devops service (UC-F25-18, BR-F25-11). */
export interface AgentCostClient {
  /** Read one page of the costs of the requests. */
  costs(page: number, size: number): Promise<RequestCostsPage>
  /** Read the budget of a request. */
  budget(requestId: number): Promise<BudgetStatus>
  /** Set the budget of a request, an amount in euros written as a decimal string. */
  setBudget(requestId: number, amountEur: string): Promise<BudgetStatus>
  /** Read one page of the budget notices. */
  notices(page: number, size: number): Promise<BudgetNoticePage>
}

function pageSearch(page: number, size: number): string {
  return new URLSearchParams({ page: String(page), size: String(size) }).toString()
}

/**
 * Build the agent costs client. It retries once on a network failure or a 5xx (BR-F3-32), then rejects with the typed
 * error of `toApiError`. The default address is read at the first call, so that importing the module needs no `window`.
 */
export function createAgentCostClient(options: AgentCostClientOptions = {}): AgentCostClient {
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
    costs(page, size) {
      return call<RequestCostsPage>('GET', `/v1/costs/requests?${pageSearch(page, size)}`)
    },
    budget(requestId) {
      return call<BudgetStatus>('GET', `/v1/requests/${encodeURIComponent(String(requestId))}/budget`)
    },
    setBudget(requestId, amountEur) {
      return call<BudgetStatus>('PUT', `/v1/requests/${encodeURIComponent(String(requestId))}/budget`, {
        amount_eur: amountEur,
      })
    },
    notices(page, size) {
      return call<BudgetNoticePage>('GET', `/v1/budget-notices?${pageSearch(page, size)}`)
    },
  }
}

/** The client on the origin of the window. */
export const agentCostClient: AgentCostClient = createAgentCostClient()
