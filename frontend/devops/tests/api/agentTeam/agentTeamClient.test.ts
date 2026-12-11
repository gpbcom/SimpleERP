import { afterEach, describe, expect, it } from 'vitest'

import {
  fetchApprovals,
  fetchCheckpoint,
  fetchCheckpoints,
  fetchContract,
  fetchContracts,
  fetchDraft,
  fetchHandoff,
  fetchHandoffs,
  fetchIntegration,
  fetchRepairs,
  fetchRoles,
  fetchRuns,
  fetchVerification,
  fetchVerifications,
  fetchWorkers,
} from '../../../src/api/agentTeam/agentTeamClient'
import { startStandInDevops, type StandInAnswer, type StandInDevops } from '../shared/standInDevops'

const BASE = '/v1/agent-team'
const COMMIT = '0123456789abcdef0123456789abcdef01234567'
const OTHER_COMMIT = 'fedcba9876543210fedcba9876543210fedcba98'

const LIST = { items: [{ id: 'c-1', commit: COMMIT, state: 'changes-requested' }], total: 1, page: 1, page_size: 50 }
const DETAIL = {
  item: { id: 'c-1', commit: COMMIT, state: 'changes-requested' },
  context: {
    run: { id: 'r-1' },
    ticket: { number: 'T1.34', title: 'Agent team screens' },
    cost_so_far: { amount: '12.50', currency: 'EUR' },
  },
}
const EMPTY = { item: null, context: { run: null, ticket: { number: 'T1.34', title: 'Agent team screens' } } }

function ok(body: unknown): () => StandInAnswer {
  return () => ({ status: 200, body })
}

function problem(status: number): StandInAnswer {
  return {
    status,
    contentType: 'application/problem+json',
    body: {
      type: 'about:blank',
      title: 'Refused',
      status,
      detail: 'A secret detail.',
      code: 'DEVOPS-CONTRACT-01',
      values: { commit: COMMIT },
    },
  }
}

describe('agentTeamClient', () => {
  let stand: StandInDevops | undefined

  afterEach(async () => {
    await stand?.close()
    stand = undefined
  })

  async function start(handlers: Parameters<typeof startStandInDevops>[0]): Promise<string> {
    stand = await startStandInDevops(handlers)
    return stand.url
  }

  describe('the detail reads', () => {
    it('reads a contract on its path', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts/c-1`]: ok(DETAIL) })
      expect(await fetchContract('c-1', { baseUrl })).toEqual(DETAIL)
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/contracts/c-1` })
    })

    it('reads a handoff on its path', async () => {
      const baseUrl = await start({ [`GET ${BASE}/handoffs/h-1`]: ok(DETAIL) })
      await fetchHandoff('h-1', { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/handoffs/h-1` })
    })

    it('reads a verification on its path', async () => {
      const baseUrl = await start({ [`GET ${BASE}/verifications/v-1`]: ok(DETAIL) })
      await fetchVerification('v-1', { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/verifications/v-1` })
    })

    it('keeps a null item of the Empty state', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts/c-9`]: ok(EMPTY) })
      expect(await fetchContract('c-9', { baseUrl })).toEqual(EMPTY)
    })
  })

  describe('the list reads', () => {
    it('reads the contracts with a page of 50 by default', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts`]: ok(LIST) })
      expect(await fetchContracts({}, { baseUrl })).toEqual(LIST)
      expect(stand?.requests[0].path).toBe(`${BASE}/contracts`)
      expect(stand?.requests[0].query.get('page_size')).toBe('50')
    })

    it('passes the page, sort, view and facet parameters of a list', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts`]: ok(LIST) })
      await fetchContracts(
        { page: 2, page_size: 10, sort: 'created_at', view: 'mine', state: 'proposed', repository: 'erp' },
        { baseUrl },
      )
      expect(Object.fromEntries(stand?.requests[0].query ?? [])).toEqual({
        page: '2',
        page_size: '10',
        sort: 'created_at',
        view: 'mine',
        state: 'proposed',
        repository: 'erp',
      })
    })

    it('leaves out a parameter that is not set', async () => {
      const baseUrl = await start({ [`GET ${BASE}/handoffs`]: ok(LIST) })
      await fetchHandoffs({ state: 'blocked' }, { baseUrl })
      const query = stand?.requests[0].query
      expect(query?.get('state')).toBe('blocked')
      expect(query?.has('sort')).toBe(false)
      expect(query?.has('page')).toBe(false)
    })

    it('reads the approvals as the proposed contracts', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts`]: ok(LIST) })
      await fetchApprovals({}, { baseUrl })
      expect(stand?.requests[0].path).toBe(`${BASE}/contracts`)
      expect(stand?.requests[0].query.get('state')).toBe('proposed')
    })

    it('reads the roles', async () => {
      const baseUrl = await start({ [`GET ${BASE}/roles`]: ok(LIST) })
      await fetchRoles({}, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/roles` })
    })

    it('reads the runs of a repository', async () => {
      const baseUrl = await start({ [`GET ${BASE}/runs`]: ok(LIST) })
      await fetchRuns({ repository: 'gpbcom/SimpleERP' }, { baseUrl })
      expect(stand?.requests[0].path).toBe(`${BASE}/runs`)
      expect(stand?.requests[0].query.get('repository')).toBe('gpbcom/SimpleERP')
    })

    it('reads the handoffs', async () => {
      const baseUrl = await start({ [`GET ${BASE}/handoffs`]: ok(LIST) })
      await fetchHandoffs({}, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/handoffs` })
    })

    it('reads the verifications', async () => {
      const baseUrl = await start({ [`GET ${BASE}/verifications`]: ok(LIST) })
      await fetchVerifications({}, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/verifications` })
    })

    it('reads the checkpoints', async () => {
      const baseUrl = await start({ [`GET ${BASE}/checkpoints`]: ok(LIST) })
      await fetchCheckpoints({}, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/checkpoints` })
    })
  })

  describe('the reads of one run', () => {
    it.each([
      ['checkpoint', fetchCheckpoint],
      ['workers', fetchWorkers],
      ['integration', fetchIntegration],
      ['repairs', fetchRepairs],
      ['draft', fetchDraft],
    ])('reads the %s of a run on its path', async (segment, read) => {
      const baseUrl = await start({ [`GET ${BASE}/runs/r-1/${segment}`]: ok(DETAIL) })
      expect(await read('r-1', { baseUrl })).toEqual(DETAIL)
      expect(stand?.requests[0]).toMatchObject({ method: 'GET', path: `${BASE}/runs/r-1/${segment}` })
    })
  })

  describe('the answers', () => {
    it('returns the full 40-character commit identifiers unchanged', async () => {
      const baseUrl = await start({
        [`GET ${BASE}/contracts/c-1`]: ok({ item: { commit: COMMIT, integrated_commit: OTHER_COMMIT }, context: {} }),
      })
      const answer = await fetchContract('c-1', { baseUrl })
      expect(answer).toMatchObject({ item: { commit: COMMIT, integrated_commit: OTHER_COMMIT } })
      expect(COMMIT).toHaveLength(40)
    })

    it('turns a refusal into an ApiProblemError with its code and status', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts/c-1`]: () => problem(409) })
      await expect(fetchContract('c-1', { baseUrl })).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-CONTRACT-01',
        status: 409,
      })
    })

    it('never carries the raw body of a refusal', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts/c-1`]: () => problem(409) })
      const error = await fetchContract('c-1', { baseUrl }).catch((caught: unknown) => caught)
      expect(JSON.stringify(error)).not.toContain('A secret detail.')
      expect(error).not.toHaveProperty('detail')
      expect(error).not.toHaveProperty('body')
    })

    it('reports a network failure as such, not as a refusal', async () => {
      const baseUrl = await start({ [`GET ${BASE}/contracts`]: () => ({ status: 0 }) })
      const error = await fetchContracts({}, { baseUrl }).catch((caught: unknown) => caught)
      expect(error).toBeInstanceOf(TypeError)
      expect(error).not.toMatchObject({ name: 'ApiProblemError' })
    })
  })
})
