import { ApiProblemError } from '@simpleerp/api-client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createApprovalClient } from '../../../src/api/approval/approvalClient'

interface Call {
  url: URL
  method: string
  body: unknown
  accept: string | null
}

const BASE = 'http://devops.test'
const TICKET = {
  id: 'T-1',
  issue: '#12',
  title: 'Add a field',
  family: 'f25',
  approval: { id: 'A-1', state: 'active' },
  specChecks: { state: 'passed', reportId: 'R-1' },
  approvalLabel: true,
  boardStatus: 'Ready',
  declined: false,
  vote: null,
}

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

describe('TestApprovalClient', () => {
  it('reads the waiting tickets with a GET and accepts JSON', async () => {
    answers = [json(200, { items: [TICKET] })]
    const queue = await createApprovalClient({ baseUrl: BASE }).waiting()
    expect(queue.items[0].issue).toBe('#12')
    expect(calls[0]).toMatchObject({ method: 'GET', body: undefined })
    expect(calls[0].url.pathname).toBe('/v1/approvals/waiting')
    expect(calls[0].accept).toContain('application/json')
  })

  it.each(['approve', 'refuse'] as const)('sends a POST with no body to %s a ticket', async (action) => {
    answers = [json(200, TICKET)]
    const answer = await createApprovalClient({ baseUrl: BASE })[action]('T-1')
    expect(answer.boardStatus).toBe('Ready')
    expect(calls[0]).toMatchObject({ method: 'POST', body: undefined })
    expect(calls[0].url.pathname).toBe(`/v1/approvals/T-1/${action}`)
    expect(calls[0].url.search).toBe('')
  })

  it('retries once a 5xx then answers', async () => {
    answers = [problem(503, 'DEVOPS-APPROVAL-01'), json(200, { items: [] })]
    expect(await createApprovalClient({ baseUrl: BASE }).waiting()).toEqual({ items: [] })
    expect(calls).toHaveLength(2)
  })

  it('retries once a network failure then answers', async () => {
    answers = [new TypeError('network'), json(200, TICKET)]
    await createApprovalClient({ baseUrl: BASE }).approve('T-1')
    expect(calls).toHaveLength(2)
  })

  it('rejects with a TypeError when nothing answers', async () => {
    answers = [new TypeError('network'), new TypeError('network')]
    const rejected = createApprovalClient({ baseUrl: BASE }).waiting()
    await expect(rejected).rejects.toBeInstanceOf(TypeError)
    await expect(rejected).rejects.toThrow('The devops service did not answer.')
    expect(calls).toHaveLength(2)
  })

  it.each([403, 409])('rejects a %i problem with its ApiError and never retries it', async (status) => {
    answers = [problem(status, 'DEVOPS-APPROVAL-02')]
    await expect(createApprovalClient({ baseUrl: BASE }).approve('T-1')).rejects.toMatchObject({
      name: 'ApiProblemError',
      code: 'DEVOPS-APPROVAL-02',
      status,
    })
    expect(calls).toHaveLength(1)
  })

  it('rejects an answer that is not a problem with an unexpected response error', async () => {
    answers = [json(409, { oops: true })]
    const rejected = createApprovalClient({ baseUrl: BASE }).refuse('T-1')
    await expect(rejected).rejects.not.toBeInstanceOf(ApiProblemError)
    await expect(rejected).rejects.toMatchObject({ name: 'ApiUnexpectedResponseError' })
  })
})
