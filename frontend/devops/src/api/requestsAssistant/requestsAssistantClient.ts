import { toApiError } from '@simpleerp/api-client'

import type {
  AssistantAnswer,
  AssistantCall,
  AssistantOutcome,
  AssistantOutcomeWire,
  AssistantPartWire,
  AssistantRpcWire,
  RequestsAssistantClientOptions,
} from './requestsAssistantTypes'

const A2A_PATH = '/a2a/'

/** The client of the A2A agent of the requests assistant (UC-F25-20, T1.27). */
export interface RequestsAssistantClient {
  /** Send one structured skill call and read the task it answers with. */
  ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>
}

function toOutcome(wire: AssistantOutcomeWire): AssistantOutcome {
  return {
    tool: wire.tool,
    status: wire.status,
    message: wire.message,
    httpStatus: wire.http_status ?? null,
    content: wire.content ?? null,
  }
}

function textOf(parts: AssistantPartWire[] | undefined): string {
  return (parts ?? [])
    .filter((part) => part.kind === 'text')
    .map((part) => part.text ?? '')
    .join('\n')
}

/**
 * Build the requests assistant client. It retries once on a network failure or a 5xx, never on a 4xx, then rejects
 * with the typed error of `toApiError`, and rejects on a JSON-RPC `error`. It sends no free text: the skills are the
 * tools of the catalogue.
 */
export function createRequestsAssistantClient(options: RequestsAssistantClientOptions = {}): RequestsAssistantClient {
  const baseUrl = (options.baseUrl ?? window.location.origin).replace(/\/+$/, '')
  const send = options.fetch ?? ((input: RequestInfo | URL, init?: RequestInit) => fetch(input, init))
  let counter = 0

  async function attempt(body: unknown): Promise<Response | null> {
    try {
      return await send(`${baseUrl}${A2A_PATH}`, {
        method: 'POST',
        headers: { accept: 'application/json', 'content-type': 'application/json' },
        body: JSON.stringify(body),
      })
    } catch {
      return null
    }
  }

  async function post(body: unknown): Promise<AssistantRpcWire> {
    let response = await attempt(body)
    if (response === null || response.status >= 500) {
      response = (await attempt(body)) ?? response
    }
    if (response === null) {
      throw new TypeError('The devops service did not answer.')
    }
    if (response.ok) {
      return (await response.json()) as AssistantRpcWire
    }
    const problem: unknown = await response.json().catch(() => null)
    throw toApiError(response.status, response.headers.get('content-type'), problem)
  }

  return {
    async ask(call, contextId) {
      counter += 1
      const wire = await post({
        jsonrpc: '2.0',
        id: counter,
        method: 'message/send',
        params: {
          message: {
            kind: 'message',
            role: 'user',
            messageId: `m-${Date.now()}-${counter}`,
            ...(contextId === undefined ? {} : { contextId }),
            parts: [
              {
                kind: 'data',
                data: { skill: call.skill, arguments: call.arguments, confirmed: call.confirmed },
              },
            ],
          },
        },
      })
      if (wire.error !== undefined) {
        throw new Error(wire.error.message)
      }
      const result = wire.result
      if (result?.status === undefined) {
        throw new Error('The assistant answered with no task.')
      }
      const artifact = (result.artifacts ?? []).flatMap((item) => item.parts ?? []).find((part) => part.kind === 'data')
      const text = textOf(result.status.message?.parts)
      const outcome: AssistantOutcome = artifact
        ? toOutcome(artifact.data as AssistantOutcomeWire)
        : { tool: call.skill, status: 'failed', message: text, httpStatus: null, content: null }
      return { state: result.status.state, text, outcome, contextId: result.contextId ?? contextId ?? '' }
    },
  }
}
