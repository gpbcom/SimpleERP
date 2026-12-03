import { afterEach, describe, expect, it } from 'vitest'

import {
  abandonRun,
  approveContract,
  askDraftChanges,
  clearBlocker,
  decideRepairs,
  followDraft,
  moveRun,
  refuseContract,
  rerunRun,
  reviseContract,
  sendBlockers,
  sendToRepair,
  stopContractRun,
  stopRun,
  stopWorker,
} from '../../../src/api/agentTeam/agentTeamActions'
import { startStandInDevops, type StandInAnswer, type StandInDevops } from '../shared/standInDevops'

const BASE = '/v1/agent-team'
const COMMIT = '0123456789abcdef0123456789abcdef01234567'
const UPDATED = {
  item: { id: 'x-1', commit: COMMIT, state: 'approved' },
  context: { run: { id: 'r-1' }, ticket: { number: 'T1.34', title: 'Agent team screens' } },
}

type Act = (baseUrl: string) => Promise<unknown>

function problem(status: number): StandInAnswer {
  return {
    status,
    contentType: 'application/problem+json',
    body: { type: 'about:blank', title: 'Refused', status, detail: 'A secret detail.', code: 'DEVOPS-CONTRACT-02' },
  }
}

describe('agentTeamActions', () => {
  let stand: StandInDevops | undefined

  afterEach(async () => {
    await stand?.close()
    stand = undefined
  })

  async function start(path: string, answer: StandInAnswer = { status: 200, body: UPDATED }): Promise<string> {
    stand = await startStandInDevops({ [`POST ${BASE}/${path}`]: () => answer })
    return stand.url
  }

  describe('the actions with a body', () => {
    it('approves a contract at a version', async () => {
      const baseUrl = await start('contracts/c-1/approve')
      expect(await approveContract('c-1', { version: COMMIT }, { baseUrl })).toEqual(UPDATED)
      expect(stand?.requests[0]).toMatchObject({
        method: 'POST',
        path: `${BASE}/contracts/c-1/approve`,
        body: { version: COMMIT },
      })
    })

    it('asks a contract to be revised with a comment', async () => {
      const baseUrl = await start('contracts/c-1/revise')
      await reviseContract('c-1', { comment: 'Split it.' }, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ method: 'POST', body: { comment: 'Split it.' } })
    })

    it('refuses a contract with a comment', async () => {
      const baseUrl = await start('contracts/c-1/refuse')
      await refuseContract('c-1', { comment: 'Out of scope.' }, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({
        path: `${BASE}/contracts/c-1/refuse`,
        body: { comment: 'Out of scope.' },
      })
    })

    it('moves a run to a position', async () => {
      const baseUrl = await start('runs/r-1/move')
      await moveRun('r-1', { position: 2 }, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({ path: `${BASE}/runs/r-1/move`, body: { position: 2 } })
    })

    it('clears a blocker with a decision', async () => {
      const baseUrl = await start('handoffs/h-1/clear-blocker')
      await clearBlocker('h-1', { decision: 'Use the new schema.' }, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({
        path: `${BASE}/handoffs/h-1/clear-blocker`,
        body: { decision: 'Use the new schema.' },
      })
    })

    it.each(['change_contract', 'ask_changes', 'take_over', 'decline'] as const)(
      'decides the repairs with %s and a comment',
      async (decision) => {
        const baseUrl = await start('runs/r-1/repairs/decision')
        await decideRepairs('r-1', { decision, comment: 'Because.' }, { baseUrl })
        expect(stand?.requests[0]).toMatchObject({
          path: `${BASE}/runs/r-1/repairs/decision`,
          body: { decision, comment: 'Because.' },
        })
      },
    )

    it('asks changes on the draft with a comment', async () => {
      const baseUrl = await start('runs/r-1/draft/ask-changes')
      await askDraftChanges('r-1', { comment: 'Rename it.' }, { baseUrl })
      expect(stand?.requests[0]).toMatchObject({
        path: `${BASE}/runs/r-1/draft/ask-changes`,
        body: { comment: 'Rename it.' },
      })
    })
  })

  describe('the actions without a body', () => {
    const cases: Array<[string, string, Act]> = [
      ['stops the run of a contract', 'contracts/c-1/stop', (baseUrl) => stopContractRun('c-1', { baseUrl })],
      ['stops a run', 'runs/r-1/stop', (baseUrl) => stopRun('r-1', { baseUrl })],
      ['stops a worker by its role', 'runs/r-1/workers/tests/stop', (baseUrl) => stopWorker('r-1', 'tests', { baseUrl })],
      ['reruns a run', 'runs/r-1/rerun', (baseUrl) => rerunRun('r-1', { baseUrl })],
      ['abandons a run', 'runs/r-1/abandon', (baseUrl) => abandonRun('r-1', { baseUrl })],
      ['sends a verification to repair', 'verifications/v-1/repair', (baseUrl) => sendToRepair('v-1', { baseUrl })],
      ['sends the blockers of a verification', 'verifications/v-1/send-blockers', (baseUrl) => sendBlockers('v-1', { baseUrl })],
      ['follows the draft', 'runs/r-1/draft/follow', (baseUrl) => followDraft('r-1', { baseUrl })],
    ]

    it.each(cases)('%s with a POST and no body', async (_name, path, act) => {
      const baseUrl = await start(path)
      expect(await act(baseUrl)).toEqual(UPDATED)
      expect(stand?.requests[0]).toMatchObject({ method: 'POST', path: `${BASE}/${path}` })
      expect(stand?.requests[0].body).toBeUndefined()
    })
  })

  describe('the answers', () => {
    it('returns the full 40-character commit identifier unchanged', async () => {
      const baseUrl = await start('contracts/c-1/approve')
      const answer = await approveContract('c-1', { version: COMMIT }, { baseUrl })
      expect(answer).toMatchObject({ item: { commit: COMMIT } })
      expect(COMMIT).toHaveLength(40)
    })

    it('turns a refusal into an ApiProblemError with its code and status', async () => {
      const baseUrl = await start('contracts/c-1/approve', problem(409))
      await expect(approveContract('c-1', { version: COMMIT }, { baseUrl })).rejects.toMatchObject({
        name: 'ApiProblemError',
        code: 'DEVOPS-CONTRACT-02',
        status: 409,
      })
    })

    it('never carries the raw body of a refusal', async () => {
      const baseUrl = await start('runs/r-1/stop', problem(403))
      const error = await stopRun('r-1', { baseUrl }).catch((caught: unknown) => caught)
      expect(JSON.stringify(error)).not.toContain('A secret detail.')
      expect(error).not.toHaveProperty('detail')
    })

    it('reports a network failure as such, not as a refusal', async () => {
      const baseUrl = await start('runs/r-1/rerun', { status: 0 })
      const error = await rerunRun('r-1', { baseUrl }).catch((caught: unknown) => caught)
      expect(error).toBeInstanceOf(TypeError)
      expect(error).not.toMatchObject({ name: 'ApiProblemError' })
    })
  })
})
