import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { createAgentRightClient } from '../../../src/api/agentRun/agentRightClient'

interface Call {
  url: URL
  method: string
  body: unknown
  accept: string | null
}

const BASE = 'http://devops.test'
const RIGHT = {
  repository: 'gpbcom/SimpleERP',
  permission: 'issues',
  granted: true,
  changed_by: 'hosting_engineer',
  changed_at: '2026-12-01T10:00:00Z',
}
const CHANGE = {
  repository: 'gpbcom/SimpleERP',
  permission: 'issues',
  action: 'grant',
  actor: 'hosting_engineer',
} as const
const PAGE = { entries: [], total: 0, offset: 0, limit: 50 }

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

describe('TestAgentRightClient', () => {
  it('reads the rights of a repository with a GET and the repository in the query', async () => {
    answers = [json(200, [RIGHT])]
    const rights = await createAgentRightClient({ baseUrl: BASE }).rights('gpbcom/SimpleERP')
    expect(rights).toEqual([RIGHT])
    expect(calls[0]).toMatchObject({ method: 'GET', body: undefined })
    expect(calls[0].url.pathname).toBe('/v1/agent-rights')
    expect(calls[0].url.searchParams.get('repository')).toBe('gpbcom/SimpleERP')
    expect(calls[0].accept).toContain('application/json')
  })

  it('changes a right with a POST and the change as JSON body', async () => {
    answers = [json(200, RIGHT)]
    expect(await createAgentRightClient({ baseUrl: BASE }).change(CHANGE)).toEqual(RIGHT)
    expect(calls[0]).toMatchObject({ method: 'POST', body: CHANGE })
    expect(calls[0].url.pathname).toBe('/v1/agent-rights')
  })

  it('reads the audit with the offset and the limit only', async () => {
    answers = [json(200, PAGE)]
    await createAgentRightClient({ baseUrl: BASE }).audit({ offset: 50, limit: 50 })
    expect(calls[0].method).toBe('GET')
    expect(calls[0].url.pathname).toBe('/v1/audit')
    expect(Object.fromEntries(calls[0].url.searchParams)).toEqual({ offset: '50', limit: '50' })
  })

  it('reads the audit with the kind as kind and the run id as run_id', async () => {
    answers = [json(200, PAGE)]
    await createAgentRightClient({ baseUrl: BASE }).audit({
      kind: 'right_changed',
      runId: 'run-9',
      offset: 0,
      limit: 50,
    })
    expect(Object.fromEntries(calls[0].url.searchParams)).toEqual({
      offset: '0',
      limit: '50',
      kind: 'right_changed',
      run_id: 'run-9',
    })
  })

  it('retries once a 5xx then answers', async () => {
    answers = [problem(500, 'DEVOPS-RIGHT-01'), json(200, [])]
    expect(await createAgentRightClient({ baseUrl: BASE }).rights('r')).toEqual([])
    expect(calls).toHaveLength(2)
  })

  it('retries once a network failure then answers with the same body', async () => {
    answers = [new TypeError('network'), json(200, RIGHT)]
    await createAgentRightClient({ baseUrl: BASE }).change(CHANGE)
    expect(calls).toHaveLength(2)
    expect(calls[1].body).toEqual(CHANGE)
  })

  it('rejects with a TypeError when nothing answers', async () => {
    answers = [new TypeError('network'), new TypeError('network')]
    const rejected = createAgentRightClient({ baseUrl: BASE }).rights('r')
    await expect(rejected).rejects.toBeInstanceOf(TypeError)
    await expect(rejected).rejects.toThrow('The devops service did not answer.')
  })

  it('rejects a 403 change with its ApiError because agents never merge or deploy (BR-F25-05)', async () => {
    answers = [problem(403, 'DEVOPS-RIGHT-02')]
    await expect(
      createAgentRightClient({ baseUrl: BASE }).change({ ...CHANGE, permission: 'merge' }),
    ).rejects.toMatchObject({ name: 'ApiProblemError', code: 'DEVOPS-RIGHT-02', status: 403 })
    expect(calls).toHaveLength(1)
  })

  it('rejects a 409 problem with its ApiError', async () => {
    answers = [problem(409, 'DEVOPS-RIGHT-03')]
    await expect(createAgentRightClient({ baseUrl: BASE }).change(CHANGE)).rejects.toMatchObject({
      name: 'ApiProblemError',
      status: 409,
    })
  })
})
