import { defineStore } from 'pinia'
import { ref } from 'vue'

import {
  createRequestsAssistantClient,
  type RequestsAssistantClient,
} from '../../api/requestsAssistant/requestsAssistantClient'
import type {
  AssistantAnswer,
  AssistantCall,
  AssistantExample,
  AssistantMessage,
} from '../../api/requestsAssistant/requestsAssistantTypes'
import { useConnection } from '../../composables/connection/useConnection'

/** The phases of the conversation. */
export type RequestsAssistantPhase = 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'

/** The example questions: one skill of the catalogue each, with a request number when it needs one (UC-F25-20). */
const EXAMPLES: AssistantExample[] = [
  { key: 'requestsAssistant.examples.statusOne', skill: 'request-status-get', needsRequest: true },
  { key: 'requestsAssistant.examples.statusAll', skill: 'request-status-list', needsRequest: false },
  { key: 'requestsAssistant.examples.votes', skill: 'request-vote-list', needsRequest: false },
  { key: 'requestsAssistant.examples.vote', skill: 'request-vote-cast', needsRequest: true },
  { key: 'requestsAssistant.examples.withdraw', skill: 'request-vote-withdraw', needsRequest: true },
  { key: 'requestsAssistant.examples.comment', skill: 'request-comment-add', needsRequest: true },
]

/**
 * The store of the requests assistant (S-F25-20): the conversation, the confirmation of a write, the typed draft kept
 * on error, and the queue of the calls asked offline (D182). It interprets no free text in P1 (F3 comes in P3), and
 * tells each answer in the words the assistant sends (BR-F25-09), the refusal for another company's request too.
 */
export const useRequestsAssistantStore = defineStore('requestsAssistant', () => {
  const connection = useConnection()
  const examples = ref<AssistantExample[]>(EXAMPLES.map((example) => ({ ...example })))
  const messages = ref<AssistantMessage[]>([])
  const phase = ref<RequestsAssistantPhase>('idle')
  const pending = ref<AssistantCall | null>(null)
  const queue = ref<AssistantCall[]>([])
  const draft = ref('')
  const contextId = ref<string | null>(null)
  const error = ref<unknown>(null)
  let client: RequestsAssistantClient | null = null

  function useClient(next: RequestsAssistantClient): void {
    client = next
  }

  function theClient(): RequestsAssistantClient {
    if (!client) client = createRequestsAssistantClient()
    return client
  }

  function record(answer: AssistantAnswer, call: AssistantCall): void {
    contextId.value = answer.contextId || contextId.value
    const text = answer.text || answer.outcome.message
    messages.value.push({ role: 'assistant', text, state: answer.state, outcome: answer.outcome })
    if (answer.state === 'input-required') {
      pending.value = { ...call, confirmed: false }
      phase.value = 'confirming'
    } else {
      pending.value = null
      phase.value = 'answered'
    }
  }

  async function send(call: AssistantCall): Promise<AssistantAnswer> {
    return theClient().ask(call, contextId.value ?? undefined)
  }

  /** Ask one call: offline it is queued, a write waits for the confirmation, an error keeps the draft. */
  async function ask(call: AssistantCall, text: string): Promise<void> {
    messages.value.push({ role: 'user', text })
    error.value = null
    if (!connection.online.value) {
      queue.value.push(call)
      phase.value = 'queued'
      return
    }
    phase.value = 'asking'
    try {
      record(await send(call), call)
      draft.value = ''
    } catch (failure) {
      error.value = failure
      phase.value = 'error'
    }
  }

  /** Resend the pending write with `confirmed: true`. */
  async function confirm(): Promise<void> {
    const call = pending.value
    if (!call) return
    error.value = null
    phase.value = 'asking'
    try {
      record(await send({ ...call, confirmed: true }), call)
    } catch (failure) {
      error.value = failure
      phase.value = 'error'
    }
  }

  /** Drop the pending write and send nothing. */
  function cancel(): void {
    pending.value = null
    phase.value = 'idle'
  }

  /** Send the queue once online, and resolve the number of calls answered. */
  async function flush(): Promise<number> {
    if (!connection.online.value || queue.value.length === 0) return 0
    let answered = 0
    while (queue.value.length > 0) {
      const call = queue.value[0]
      try {
        record(await send(call), call)
      } catch (failure) {
        error.value = failure
        phase.value = 'error'
        break
      }
      queue.value.shift()
      answered += 1
    }
    return answered
  }

  return { examples, messages, phase, pending, queue, draft, contextId, error, useClient, ask, confirm, cancel, flush }
})
