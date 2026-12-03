import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createAgentCostClient } from '../../../src/api/agentRun/agentCostClient'

interface Call {
  url: URL
  method: string
  body: unknown
  accept: string | null
}

const BASE = 'http://devops.test'
const BUDGET = {
  request_id: 42,
  amount_eur: '300.00',
  spent_eur: '214.00',
  share_pct: '71',
  state: 'within',
  thresholds_reached: [],
}
const PAGE = { items: [], page: 1, size: 50, total: 0 }

let calls: Call[] = []
let answers: Array<Response | Error> = []

function json(status: number, body: unknown, contentType = 'application/json'): Response {
  return new Response(JSON.stringify(body), { status, headers: { 'content-type': contentType } })
}

function problem(status: number, code: string): Response {
  return json(
    status,
    { type: 'about:blank', title: 'Refused', status, detail: 'Why.', code },
    'application/problem+json',
  )
}

beforeEach(() => {
  calls = []
  answers = []
  vi.stubGlobal('fetch', async (input: RequestInfo | URL, init?: RequestInit): Promise<Response> => {
    const headers = new Headers(init?.headers)
    calls.push({
      url: new URL(String(input), BASE),
      method: init?.method ?? 'GET',
      body: typeof init?.body === 'string' ? JSON.parse(init.body) : undefined,
      accept: headers.get('accept'),
    })
    const next = answers.shift()
    if (next === undefined) throw new TypeError('no answer scripted')
    if (next instanceof Error) throw next
    return next
  })
})

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('TestAgentCostClient', () => {
  it('reads the costs with a GET and the page and size in the query', async () => {
    answers = [json(200, PAGE)]
    expect(await createAgentCostClient({ baseUrl: BASE }).costs(2, 50)).toEqual(PAGE)
    expect(calls[0]).toMatchObject({ method: 'GET', body: undefined })
    expect(calls[0].url.pathname).toBe('/v1/costs/requests')
    expect(Object.fromEntries(calls[0].url.searchParams)).toEqual({ page: '2', size: '50' })
    expect(calls[0].accept).toContain('application/json')
  })

  it('reads the budget of a request with a GET', async () => {
    answers = [json(200, BUDGET)]
    expect(await createAgentCostClient({ baseUrl: BASE }).budget(42)).toEqual(BUDGET)
    expect(calls[0].method).toBe('GET')
    expect(calls[0].url.pathname).toBe('/v1/requests/42/budget')
  })

  it('sets the budget with a PUT and the amount as JSON body', async () => {
    answers = [json(200, BUDGET)]
    await createAgentCostClient({ baseUrl: BASE }).setBudget(42, '300.00')
    expect(calls[0]).toMatchObject({ method: 'PUT', body: { amount_eur: '300.00' } })
    expect(calls[0].url.pathname).toBe('/v1/requests/42/budget')
  })

  it('reads the budget notices with a GET and the page and size in the query', async () => {
    answers = [json(200, PAGE)]
    await createAgentCostClient({ baseUrl: BASE }).notices(1, 20)
    expect(calls[0].method).toBe('GET')
    expect(calls[0].url.pathname).toBe('/v1/budget-notices')
    expect(Object.fromEntries(calls[0].url.searchParams)).toEqual({ page: '1', size: '20' })
  })

  it('retries once a 5xx then answers', async () => {
    answers = [problem(503, 'DEVOPS-COST-01'), json(200, BUDGET)]
    await createAgentCostClient({ baseUrl: BASE }).budget(42)
    expect(calls).toHaveLength(2)
  })

  it('retries once a network failure then answers with the same body', async () => {
    answers = [new TypeError('network'), json(200, BUDGET)]
    await createAgentCostClient({ baseUrl: BASE }).setBudget(42, '10.00')
    expect(calls).toHaveLength(2)
    expect(calls[1].body).toEqual({ amount_eur: '10.00' })
  })

  it('rejects with a TypeError when nothing answers', async () => {
    answers = [new TypeError('network'), new TypeError('network')]
    const rejected = createAgentCostClient({ baseUrl: BASE }).costs(1, 50)
    await expect(rejected).rejects.toBeInstanceOf(TypeError)
    await expect(rejected).rejects.toThrow('The devops service did not answer.')
  })

  it.each([403, 409])('rejects a %i problem with its ApiError', async (status) => {
    answers = [problem(status, 'DEVOPS-COST-02')]
    await expect(createAgentCostClient({ baseUrl: BASE }).setBudget(42, '1.00')).rejects.toMatchObject({
      name: 'ApiProblemError',
      code: 'DEVOPS-COST-02',
      status,
    })
    expect(calls).toHaveLength(1)
  })
})
