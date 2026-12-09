import { toApiError } from '@simpleerp/api-client'

import type { FactoryOffer, FactoryOfferClientOptions, FactoryOfferWire, OfferChoice } from './factoryOfferTypes'

const STATUSES_PATH = '/v1/request-statuses'

/** The client of the factory offer API of the devops service (UC-F25-16, BR-F25-10). */
export interface FactoryOfferClient {
  /** Read the offer made on a request. */
  getOffer(request: number): Promise<FactoryOffer>
  /** Choose once to accept or decline the offer. A second choice is refused with a 409. */
  choose(request: number, choice: OfferChoice): Promise<FactoryOffer>
  /** Make the offer, as the maintainer, and resolve the number of notices written. */
  makeOffer(request: number): Promise<number>
}

function toOffer(wire: FactoryOfferWire): FactoryOffer {
  return {
    request: wire.request,
    text: wire.text,
    offeredAt: wire.offered_at,
    factoryLink: wire.factory_link ?? null,
    choice: wire.choice ?? null,
    chosenAt: wire.chosen_at ?? null,
  }
}

/**
 * Build the factory offer client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects with
 * the typed error of `toApiError`.
 */
export function createFactoryOfferClient(options: FactoryOfferClientOptions = {}): FactoryOfferClient {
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

  function offerPath(request: number): string {
    return `${STATUSES_PATH}/${encodeURIComponent(String(request))}/factory-offer`
  }

  return {
    async getOffer(request) {
      return toOffer(await call<FactoryOfferWire>('GET', offerPath(request)))
    },
    async choose(request, choice) {
      return toOffer(await call<FactoryOfferWire>('POST', `${offerPath(request)}/choice`, { choice }))
    },
    async makeOffer(request) {
      const wire = await call<{ notices: number }>('POST', offerPath(request))
      return wire.notices
    },
  }
}
