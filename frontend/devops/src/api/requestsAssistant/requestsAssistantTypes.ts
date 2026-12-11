/** The skills of the requests assistant: the tools of `assistant-tools.yaml` (BR-F3-34, D412). */
export type AssistantSkill =
  | 'request-status-list'
  | 'request-status-get'
  | 'request-comment-list'
  | 'request-comment-add'
  | 'request-vote-list'
  | 'request-vote-cast'
  | 'request-vote-withdraw'

/** One structured skill call, sent as the data part of an A2A message. */
export interface AssistantCall {
  skill: AssistantSkill
  arguments: Record<string, unknown>
  confirmed: boolean
}

/** The state of the A2A task that answers a call. */
export type AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'

/** The `AssistantToolOutcome` artifact of an answer. */
export interface AssistantOutcome {
  tool: string
  status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'
  message: string
  httpStatus: number | null
  content: unknown
}

/** What the assistant answered to one call. */
export interface AssistantAnswer {
  state: AssistantTaskState
  text: string
  outcome: AssistantOutcome
  contextId: string
}

/** One line of the conversation. */
export interface AssistantMessage {
  role: 'user' | 'assistant'
  text: string
  state?: AssistantTaskState
  outcome?: AssistantOutcome
}

/** One example call offered to the user. */
export interface AssistantExample {
  key: string
  skill: AssistantSkill
  needsRequest: boolean
}

/** The options of the client. */
export interface RequestsAssistantClientOptions {
  baseUrl?: string
  fetch?: typeof fetch
}

/** The outcome as the A2A agent sends it, in snake case. */
export interface AssistantOutcomeWire {
  tool: string
  status: AssistantOutcome['status']
  message: string
  http_status: number | null
  content: unknown
}

/** A part of an A2A message or artifact. */
export interface AssistantPartWire {
  kind?: string
  text?: string
  data?: unknown
}

/** The JSON-RPC 2.0 answer of `message/send`. */
export interface AssistantRpcWire {
  jsonrpc: string
  id: number | string | null
  result?: {
    contextId?: string
    status?: { state: AssistantTaskState; message?: { parts?: AssistantPartWire[] } }
    artifacts?: Array<{ parts?: AssistantPartWire[] }>
  }
  error?: { code: number; message: string; data?: unknown }
}
