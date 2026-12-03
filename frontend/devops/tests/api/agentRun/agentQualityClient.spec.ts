import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createAgentQualityClient } from '../../../src/api/agentRun/agentQualityClient'

interface Call {
  url: URL
  method: string
  body: unknown
  accept: string | null
}

const BASE = 'http://devops.test'
const FROM = '2026-11-03T00:00:00.000Z'
const TO = '2026-12-03T00:00:00.000Z'
const REPORT = { period_from: FROM, period_to: TO, overall: [], per_kind: [], enough: false, message: 'Few runs.' }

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

describe('TestAgentQualityClient', () => {
  it('reads the report with a GET and the period as from and to', async () => {
    answers = [json(200, REPORT)]
    expect(await createAgentQualityClient({ baseUrl: BASE }).report(FROM, TO)).toEqual(REPORT)
    expect(calls[0]).toMatchObject({ method: 'GET', body: undefined })
    expect(calls[0].url.pathname).toBe('/v1/quality')
    expect(Object.fromEntries(calls[0].url.searchParams)).toEqual({ from: FROM, to: TO })
    expect(calls[0].accept).toContain('application/json')
  })

  it('retries once a 5xx then answers', async () => {
    answers = [problem(500, 'DEVOPS-QUALITY-01'), json(200, REPORT)]
    await createAgentQualityClient({ baseUrl: BASE }).report(FROM, TO)
    expect(calls).toHaveLength(2)
  })

  it('retries once a network failure then answers', async () => {
    answers = [new TypeError('network'), json(200, REPORT)]
    await createAgentQualityClient({ baseUrl: BASE }).report(FROM, TO)
    expect(calls).toHaveLength(2)
  })

  it('rejects with a TypeError when nothing answers', async () => {
    answers = [new TypeError('network'), new TypeError('network')]
    const rejected = createAgentQualityClient({ baseUrl: BASE }).report(FROM, TO)
    await expect(rejected).rejects.toBeInstanceOf(TypeError)
    await expect(rejected).rejects.toThrow('The devops service did not answer.')
  })

  it.each([403, 409])('rejects a %i problem with its ApiError', async (status) => {
    answers = [problem(status, 'DEVOPS-QUALITY-02')]
    await expect(createAgentQualityClient({ baseUrl: BASE }).report(FROM, TO)).rejects.toMatchObject({
      name: 'ApiProblemError',
      code: 'DEVOPS-QUALITY-02',
      status,
    })
    expect(calls).toHaveLength(1)
  })
})
