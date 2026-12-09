import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestsAssistantClient } from '../../../src/api/requestsAssistant/requestsAssistantClient'
import type { AssistantCall } from '../../../src/api/requestsAssistant/requestsAssistantTypes'
import { OTHER_COMPANY_REQUEST, OWN_REQUEST, startStandInRequests, type StandInRequests } from '../shared/standInRequests'

const STATUS_CALL: AssistantCall = {
  skill: 'request-status-get',
  arguments: { request_id: OWN_REQUEST },
  confirmed: false,
}

describe('createRequestsAssistantClient', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    await stand.close()
  })

  function aClient(): ReturnType<typeof createRequestsAssistantClient> {
    return createRequestsAssistantClient({ baseUrl: stand.url })
  }

  describe('building the message', () => {
    it('posts a JSON-RPC 2.0 message/send to the A2A path', async () => {
      await aClient().ask(STATUS_CALL)
      expect(stand.calls[0]).toMatchObject({ method: 'POST', path: '/a2a/' })
      expect(stand.calls[0].body).toMatchObject({ jsonrpc: '2.0', method: 'message/send' })
    })

    it('puts the skill, the arguments and the confirmation in one data part', async () => {
      await aClient().ask({ skill: 'request-vote-cast', arguments: { body: { request_id: 7 } }, confirmed: true })
      const parts = stand.calls[0].body?.params?.message?.parts
      expect(parts).toHaveLength(1)
      expect(parts?.[0]).toMatchObject({
        kind: 'data',
        data: { skill: 'request-vote-cast', arguments: { body: { request_id: 7 } }, confirmed: true },
      })
    })

    it('sends the context id when it is given', async () => {
      await aClient().ask(STATUS_CALL, 'ctx-7')
      expect(stand.calls[0].body?.params?.message?.contextId).toBe('ctx-7')
    })
  })

  describe('reading the answer', () => {
    it('reads the state, the text, the outcome and the context', async () => {
      const answer = await aClient().ask(STATUS_CALL, 'ctx-7')
      expect(answer).toEqual({
        state: 'completed',
        text: 'Done.',
        outcome: {
          tool: 'request-status-get',
          status: 'served',
          message: 'Done.',
          httpStatus: 200,
          content: { votes: 4 },
        },
        contextId: 'ctx-7',
      })
    })

    it('reads input-required for a write that is not confirmed', async () => {
      const answer = await aClient().ask({ skill: 'request-vote-cast', arguments: {}, confirmed: false })
      expect(answer.state).toBe('input-required')
      expect(answer.outcome.status).toBe('confirmation-needed')
    })

    it('reads rejected for the request of another company', async () => {
      const answer = await aClient().ask({
        skill: 'request-status-get',
        arguments: { request_id: OTHER_COMPANY_REQUEST },
        confirmed: false,
      })
      expect(answer.state).toBe('rejected')
      expect(answer.outcome).toMatchObject({ status: 'refused', httpStatus: 404 })
    })

    it('rejects on a JSON-RPC error answer', async () => {
      const call = { skill: 'boom', arguments: {}, confirmed: false } as unknown as AssistantCall
      await expect(aClient().ask(call)).rejects.toBeInstanceOf(Error)
    })
  })

  describe('retrying', () => {
    it('retries once after a network failure', async () => {
      stand.dropNext()
      await aClient().ask(STATUS_CALL)
      expect(stand.calls).toHaveLength(2)
    })

    it('retries once after a 5xx', async () => {
      stand.refuseNext(503, 'SE-DEVOPS-DOWN')
      await aClient().ask(STATUS_CALL)
      expect(stand.calls).toHaveLength(2)
    })

    it('never retries a 4xx', async () => {
      stand.refuseNext(401, 'SE-DEVOPS-RIGHT-MISSING')
      await expect(aClient().ask(STATUS_CALL)).rejects.toMatchObject({ name: 'ApiProblemError', status: 401 })
      expect(stand.calls).toHaveLength(1)
    })
  })
})
