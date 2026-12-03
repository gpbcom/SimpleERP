import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createRevisionClient } from '../../../src/api/agentPullRequest/revisionClient'

interface Call {
  url: URL
  method: string
  body: unknown
  accept: string | null
}

const BASE = 'http://devops.test'
const REVISION = {
  id: 'V-1',
  pullRequest: { number: 7, repository: 'gpbcom/SimpleERP', url: 'https://example.test/7', state: 'in-review' },
  comments: [],
  rounds: [],
  handedOver: false,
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

describe('TestRevisionClient', () => {
  it('lists the revisions with a GET and accepts JSON', async () => {
    answers = [json(200, { items: [REVISION] })]
    const page = await createRevisionClient({ baseUrl: BASE }).list()
    expect(page.items[0].id).toBe('V-1')
    expect(calls[0]).toMatchObject({ method: 'GET', body: undefined })
    expect(calls[0].url.pathname).toBe('/v1/revisions')
    expect(calls[0].url.search).toBe('')
    expect(calls[0].accept).toContain('application/json')
  })

  it('posts a comment with the body as JSON', async () => {
    answers = [json(200, REVISION)]
    const revision = await createRevisionClient({ baseUrl: BASE }).comment('V-1', 'Please rename it')
    expect(revision.id).toBe('V-1')
    expect(calls[0]).toMatchObject({ method: 'POST', body: { body: 'Please rename it' } })
    expect(calls[0].url.pathname).toBe('/v1/revisions/V-1/comments')
  })

  it('retries once a 5xx then answers', async () => {
    answers = [problem(502, 'DEVOPS-REVISION-01'), json(200, { items: [] })]
    expect(await createRevisionClient({ baseUrl: BASE }).list()).toEqual({ items: [] })
    expect(calls).toHaveLength(2)
  })

  it('retries once a network failure then answers with the same body', async () => {
    answers = [new TypeError('network'), json(200, REVISION)]
    await createRevisionClient({ baseUrl: BASE }).comment('V-1', 'Hello')
    expect(calls).toHaveLength(2)
    expect(calls[1].body).toEqual({ body: 'Hello' })
  })

  it('rejects with a TypeError when nothing answers', async () => {
    answers = [new TypeError('network'), new TypeError('network')]
    const rejected = createRevisionClient({ baseUrl: BASE }).list()
    await expect(rejected).rejects.toBeInstanceOf(TypeError)
    await expect(rejected).rejects.toThrow('The devops service did not answer.')
  })

  it.each([403, 409])('rejects a %i problem with its ApiError', async (status) => {
    answers = [problem(status, 'DEVOPS-REVISION-02')]
    await expect(createRevisionClient({ baseUrl: BASE }).comment('V-1', 'x')).rejects.toMatchObject({
      name: 'ApiProblemError',
      code: 'DEVOPS-REVISION-02',
      status,
    })
    expect(calls).toHaveLength(1)
  })
})
