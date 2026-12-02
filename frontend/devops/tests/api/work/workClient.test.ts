import { ApiProblemError } from '@simpleerp/api-client'
import { afterEach, describe, expect, it } from 'vitest'

import { createWorkClient } from '../../../src/api/work/workClient'
import type { WorkResource } from '../../../src/api/work/workTypes'
import { startStandInConsole, type StandInConsole } from './standInConsole'

const RESOURCES: WorkResource[] = [
  'study-notes',
  'agent-pull-requests',
  'spec-check-reports',
  'specs-features',
  'agent-tickets',
  'reproductions',
]

const PROBLEM_503 = {
  status: 503,
  body: { type: 'about:blank', title: 'Unavailable', status: 503, detail: 'Try later.', code: 'DEVOPS-WORK-01' },
}

describe('TestWorkClient', () => {
  let stand: StandInConsole | undefined

  async function clientOnStand(): Promise<{ stand: StandInConsole; client: ReturnType<typeof createWorkClient> }> {
    stand = await startStandInConsole()
    return { stand, client: createWorkClient({ baseUrl: stand.url }) }
  }

  afterEach(async () => {
    await stand?.close()
    stand = undefined
  })

  it.each(RESOURCES)('returns the %s record the server sends', async (resource) => {
    const { stand: server, client } = await clientOnStand()
    const record = { id: 'R-1', title: 'A record' }
    server.answer(`/v1/${resource}/R-1`, { status: 200, body: record })

    expect(await client.getRecord(resource, 'R-1')).toEqual(record)
    expect(server.requests[0]).toMatchObject({ method: 'GET', path: `/v1/${resource}/R-1` })
  })

  it('returns null on a 404', async () => {
    const { client } = await clientOnStand()

    expect(await client.getRecord('study-notes', 'missing')).toBeNull()
  })

  it('returns the record after one retry of a 503', async () => {
    const { stand: server, client } = await clientOnStand()
    const record = { id: 'R-2' }
    server.answer('/v1/agent-tickets/R-2', PROBLEM_503, { status: 200, body: record })

    expect(await client.getRecord('agent-tickets', 'R-2')).toEqual(record)
    expect(server.requests).toHaveLength(2)
  })

  it('throws the problem of two 503 in a row', async () => {
    const { stand: server, client } = await clientOnStand()
    server.answer('/v1/agent-tickets/R-3', PROBLEM_503)

    const failure = await client.getRecord('agent-tickets', 'R-3').catch((error: unknown) => error)

    expect(failure).toBeInstanceOf(ApiProblemError)
    expect((failure as ApiProblemError).code).toBe('DEVOPS-WORK-01')
    expect(server.requests).toHaveLength(2)
  })

  it('sends page, size, view, sort and repeated filters of a list, and returns its items, total and facets', async () => {
    const { stand: server, client } = await clientOnStand()
    const page = { items: [{ id: 'A' }, { id: 'B' }], total: 42, facets: { state: { open: 30, closed: 12 } } }
    server.answer('/v1/study-notes', { status: 200, body: page })

    const list = await client.list('study-notes', {
      page: 2,
      size: 25,
      view: 'recent',
      sort: '-created_at',
      filters: { state: ['open', 'closed'], author: ['ann'] },
    })

    const query = server.requests[0].query
    expect(query.get('page')).toBe('2')
    expect(query.get('size')).toBe('25')
    expect(query.get('view')).toBe('recent')
    expect(query.get('sort')).toBe('-created_at')
    expect(query.getAll('state')).toEqual(['open', 'closed'])
    expect(query.getAll('author')).toEqual(['ann'])
    expect(list).toEqual(page)
  })

  it('leaves view and sort out of a list that names neither', async () => {
    const { stand: server, client } = await clientOnStand()
    server.answer('/v1/reproductions', { status: 200, body: { items: [], total: 0, facets: {} } })

    await client.list('reproductions', { page: 1, size: 10 })

    const query = server.requests[0].query
    expect([...query.keys()].sort()).toEqual(['page', 'size'])
  })

  it('reads the root cause on its own path', async () => {
    const { stand: server, client } = await clientOnStand()
    const cause = { reproduction_id: 'REP-1', summary: 'Rounding.' }
    server.answer('/v1/reproductions/REP-1/root-cause', { status: 200, body: cause })

    expect(await client.getRootCause('REP-1')).toEqual(cause)
    expect(server.requests[0]).toMatchObject({ method: 'GET', path: '/v1/reproductions/REP-1/root-cause' })
  })

  it('returns no root cause on a 404', async () => {
    const { client } = await clientOnStand()

    expect(await client.getRootCause('REP-9')).toBeNull()
  })

  it('only ever sends GET and exposes no write method (BR-F25-04, BR-F25-05)', async () => {
    const { stand: server, client } = await clientOnStand()
    server.answer('/v1/study-notes/N-1', { status: 200, body: {} })
    server.answer('/v1/study-notes', { status: 200, body: { items: [], total: 0, facets: {} } })
    server.answer('/v1/reproductions/REP-1/root-cause', { status: 200, body: {} })

    await client.getRecord('study-notes', 'N-1')
    await client.list('study-notes', { page: 1, size: 5 })
    await client.getRootCause('REP-1')

    expect(server.requests.map((request) => request.method)).toEqual(['GET', 'GET', 'GET'])
    expect(Object.keys(client).sort()).toEqual(['getRecord', 'getRootCause', 'list'])
  })
})
