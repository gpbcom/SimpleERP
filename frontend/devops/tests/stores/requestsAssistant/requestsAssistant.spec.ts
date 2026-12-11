// @vitest-environment jsdom
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createRequestsAssistantClient } from '../../../src/api/requestsAssistant/requestsAssistantClient'
import type { AssistantCall } from '../../../src/api/requestsAssistant/requestsAssistantTypes'
import { useRequestsAssistantStore } from '../../../src/stores/requestsAssistant/requestsAssistant'
import { OWN_REQUEST, startStandInRequests, type StandInRequests } from '../../api/shared/standInRequests'

function setOnline(value: boolean): void {
  Object.defineProperty(window.navigator, 'onLine', { configurable: true, value })
  window.dispatchEvent(new Event(value ? 'online' : 'offline'))
}

const STATUS_CALL: AssistantCall = {
  skill: 'request-status-get',
  arguments: { request_id: OWN_REQUEST },
  confirmed: false,
}

const VOTE_CALL: AssistantCall = {
  skill: 'request-vote-cast',
  arguments: { body: { request_id: 7 } },
  confirmed: false,
}

describe('useRequestsAssistantStore', () => {
  let stand: StandInRequests

  beforeEach(async () => {
    setActivePinia(createPinia())
    setOnline(true)
    stand = await startStandInRequests()
  })

  afterEach(async () => {
    setOnline(true)
    await stand.close()
  })

  function aStore(): ReturnType<typeof useRequestsAssistantStore> {
    const store = useRequestsAssistantStore()
    store.useClient(createRequestsAssistantClient({ baseUrl: stand.url }))
    return store
  }

  it('starts idle with no message and no pending call', () => {
    const store = aStore()
    expect(store.phase).toBe('idle')
    expect(store.messages).toEqual([])
    expect(store.pending).toBeNull()
    expect(store.queue).toEqual([])
  })

  it('answers a read: the question and the answer are the messages', async () => {
    const store = aStore()
    await store.ask(STATUS_CALL, 'Where is my request?')
    expect(store.phase).toBe('answered')
    expect(store.messages.map((message) => [message.role, message.text])).toEqual([
      ['user', 'Where is my request?'],
      ['assistant', 'Done.'],
    ])
    expect(store.messages[1].state).toBe('completed')
    expect(store.contextId).toBeTruthy()
  })

  describe('a write', () => {
    it('waits for the confirmation', async () => {
      const store = aStore()
      await store.ask(VOTE_CALL, 'Vote for the request 7.')
      expect(store.phase).toBe('confirming')
      expect(store.pending).toEqual(VOTE_CALL)
      expect(stand.calls).toHaveLength(1)
    })

    it('is resent with confirmed true once confirmed', async () => {
      const store = aStore()
      await store.ask(VOTE_CALL, 'Vote for the request 7.')
      await store.confirm()
      expect(stand.calls).toHaveLength(2)
      expect(stand.calls[1].body?.params?.message?.parts?.[0]?.data).toMatchObject({
        skill: 'request-vote-cast',
        confirmed: true,
      })
      expect(store.phase).toBe('answered')
      expect(store.pending).toBeNull()
    })

    it('is dropped when cancelled, and nothing more is sent', async () => {
      const store = aStore()
      await store.ask(VOTE_CALL, 'Vote for the request 7.')
      store.cancel()
      expect(store.pending).toBeNull()
      expect(store.phase).not.toBe('confirming')
      expect(stand.calls).toHaveLength(1)
    })
  })

  describe('offline', () => {
    it('queues the question and sends nothing', async () => {
      const store = aStore()
      setOnline(false)
      await store.ask(STATUS_CALL, 'Where is my request?')
      expect(store.phase).toBe('queued')
      expect(store.queue).toEqual([STATUS_CALL])
      expect(stand.calls).toHaveLength(0)
    })

    it('sends the queue with flush once online and resolves the number answered', async () => {
      const store = aStore()
      setOnline(false)
      await store.ask(STATUS_CALL, 'Where is my request?')
      await store.ask(STATUS_CALL, 'And now?')
      setOnline(true)
      await expect(store.flush()).resolves.toBe(2)
      expect(store.queue).toEqual([])
      expect(stand.calls).toHaveLength(2)
    })

    it('resolves 0 from flush when nothing is queued', async () => {
      const store = aStore()
      await expect(store.flush()).resolves.toBe(0)
    })
  })

  describe('an error', () => {
    it('keeps the typed draft and the error', async () => {
      const store = aStore()
      store.draft = 'Where is my request?'
      stand.refuseNext(403, 'SE-DEVOPS-RIGHT-MISSING')
      await store.ask(STATUS_CALL, 'Where is my request?').catch(() => undefined)
      expect(store.phase).toBe('error')
      expect(store.draft).toBe('Where is my request?')
      expect(store.error).toMatchObject({ name: 'ApiProblemError', status: 403 })
    })
  })
})
