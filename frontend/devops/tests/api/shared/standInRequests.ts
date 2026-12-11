import { createServer } from 'node:http'
import type { AddressInfo } from 'node:net'

/** One request the stand-in received, as the `devops` API would have seen it. */
export interface RecordedCall {
  method: string
  path: string
  query: URLSearchParams
  body: CallBody | undefined
}

/** The fields of a JSON body that the stand-in reads: a vote, a comment, a rating, a choice or an A2A message. */
export interface CallBody {
  request_id?: number
  text?: string
  rating?: number
  choice?: string
  params?: {
    message?: {
      contextId?: string
      parts?: Array<{
        kind?: string
        data?: { skill?: string; arguments?: Record<string, unknown>; confirmed?: boolean }
      }>
    }
  }
}

/** A running stand-in of the tell-the-customer paths: its address, its calls, its data and its switches. */
export interface StandInRequests {
  url: string
  calls: RecordedCall[]
  statuses: Array<Record<string, unknown>>
  publicRequests: Array<Record<string, unknown>>
  votes: Array<Record<string, unknown>>
  voted: Set<number>
  chosen: Set<number>
  /** Answer the next call with a D122 problem. */
  refuseNext(status: number, code: string): void
  /** Close the connection of the next calls with no answer, like a network failure. */
  dropNext(count?: number): void
  /** The calls received with a method on a path. */
  received(method: string, path: string): RecordedCall[]
  close(): Promise<void>
}

export const OWN_REQUEST = 41
export const OTHER_COMPANY_REQUEST = 99
export const DECLINED_REQUEST = 7

interface Answer {
  status: number
  contentType?: string
  body?: unknown
}

function problem(status: number, code: string): Answer {
  return {
    status,
    contentType: 'application/problem+json',
    body: { type: 'about:blank', title: 'Refused', status, detail: 'Why.', code },
  }
}

function page(items: unknown[], extra: Record<string, unknown> = {}): Answer {
  return { status: 200, body: { items, next_cursor: null, total: items.length, ...extra } }
}

function task(state: string, text: string, outcome: Record<string, unknown>, context: string): Answer {
  return {
    status: 200,
    body: {
      jsonrpc: '2.0',
      id: 1,
      result: {
        kind: 'task',
        id: 'task-1',
        contextId: context,
        status: {
          state,
          message: { kind: 'message', role: 'agent', messageId: 'm-2', parts: [{ kind: 'text', text }] },
        },
        artifacts: [{ artifactId: 'a-1', parts: [{ kind: 'data', data: outcome }] }],
      },
    },
  }
}

function outcomeOf(tool: string, status: string, message: string, httpStatus: number | null): Record<string, unknown> {
  return { tool, status, message, http_status: httpStatus, content: httpStatus === 200 ? { votes: 4 } : null }
}

/**
 * Start a real local HTTP server that answers like the tell-the-customer paths of the `devops` service: the request
 * statuses, notices, comments, rating and factory offer of T1.26 and T1.35, the request votes, and `POST /a2a/` of T1.27.
 *
 * The data starts with the requests 41 and 42 of the own company, one public declined request, one counted vote on the
 * declined request 7, and the request 99 of another company, which the assistant rejects. A write skill of the
 * assistant (`request-vote-cast`, `request-comment-add`) needs `confirmed: true`, and the skill `boom` answers a
 * JSON-RPC error.
 */
export async function startStandInRequests(): Promise<StandInRequests> {
  const calls: RecordedCall[] = []
  const comments: Array<Record<string, unknown>> = []
  const state = { refusal: null as { status: number; code: string } | null, drops: 0 }
  const stand: StandInRequests = {
    url: '',
    calls,
    statuses: [
      {
        reference: 'REQ-41',
        request: OWN_REQUEST,
        kind: 'feature',
        status: 'studied',
        release: null,
        reason: null,
        changed_at: '2026-12-01T10:00:00Z',
      },
      {
        reference: 'REQ-42',
        request: 42,
        kind: 'bug',
        status: 'planned',
        state: 'studied',
        release: '1.4.0',
        reason: null,
        changed_at: null,
      },
    ],
    publicRequests: [
      {
        title: 'Export payslips',
        status: 'declined',
        reason: 'custom need',
        votes: 3,
        company: 'Acme SAS',
        person: 'Jane Doe',
        email: 'jane@acme.example',
      },
    ],
    votes: [{ request: DECLINED_REQUEST, state: 'counted', company: 'acme', date: '2026-12-02' }],
    voted: new Set<number>(),
    chosen: new Set<number>(),
    refuseNext(status, code) {
      state.refusal = { status, code }
    },
    dropNext(count = 1) {
      state.drops = count
    },
    received(method, path) {
      return calls.filter((call) => call.method === method && call.path === path)
    },
    close: async () => undefined,
  }

  function assistant(call: RecordedCall): Answer {
    const data = call.body?.params?.message?.parts?.[0]?.data ?? {}
    const context = call.body?.params?.message?.contextId ?? 'ctx-new'
    const skill = String(data.skill)
    if (skill === 'boom') {
      return { status: 200, body: { jsonrpc: '2.0', id: 1, error: { code: -32602, message: 'Invalid params.' } } }
    }
    if (data.arguments?.request_id === OTHER_COMPANY_REQUEST) {
      return task('rejected', 'Not your request.', outcomeOf(skill, 'refused', 'Not your request.', 404), context)
    }
    const write = skill === 'request-vote-cast' || skill === 'request-comment-add'
    if (write && data.confirmed !== true) {
      return task('input-required', 'Confirm?', outcomeOf(skill, 'confirmation-needed', 'Confirm?', null), context)
    }
    return task('completed', 'Done.', outcomeOf(skill, 'served', 'Done.', 200), context)
  }

  function answer(call: RecordedCall): Answer {
    const route = `${call.method} ${call.path}`
    const parts = call.path.split('/')
    const request = Number(parts[3])
    if (route === 'GET /v1/request-statuses') {
      const wanted = call.query.get('state') ?? call.query.get('status')
      const items = stand.statuses.filter((row) => wanted === null || row.status === wanted)
      return page(items, { facets: { status: { studied: 1, planned: 1 } } })
    }
    if (route === 'GET /v1/request-statuses/notices') {
      return page([
        {
          request: OWN_REQUEST,
          reporter: 'jane',
          kind: 'shipped',
          status: 'shipped',
          release: '1.4.0',
          reason: null,
          text: 'It shipped. An AI wrote this notice.',
          ai_disclosed: true,
          factory_link: null,
          created_at: '2026-12-02T10:00:00Z',
        },
      ])
    }
    if (route === 'GET /v1/request-votes/public') return page(stand.publicRequests)
    if (route === 'GET /v1/request-votes') {
      const wanted = call.query.get('state')
      const items = stand.votes.filter((row) => wanted === null || row.state === wanted)
      return page(items, { facets: { state: { counted: 1 } }, new_this_month: 2 })
    }
    if (route === 'POST /v1/request-votes') {
      const id = Number(call.body?.request_id)
      if (stand.voted.has(id)) return problem(409, 'SE-DEVOPS-VOTE-DUPLICATE')
      stand.voted.add(id)
      return { status: 201, body: { request: id, state: 'counted', voted_at: '2026-12-03T10:00:00Z' } }
    }
    if (call.method === 'DELETE' && call.path.startsWith('/v1/request-votes/')) {
      stand.voted.delete(Number(parts[3]))
      return { status: 204 }
    }
    if (route === 'POST /a2a/') return assistant(call)
    if (route === 'GET /v1/request-statuses/41') return { status: 200, body: stand.statuses[0] }
    if (route === 'GET /v1/request-statuses/42') return { status: 200, body: stand.statuses[1] }
    if (call.path.startsWith('/v1/request-statuses/') && parts[4] === 'comments') {
      if (call.method === 'GET') return { status: 200, body: comments.filter((row) => row.request === request) }
      const created = { request, text: call.body?.text, created_at: '2026-12-03T10:00:00Z' }
      comments.push(created)
      return { status: 201, body: created }
    }
    if (route === `PUT /v1/request-statuses/${request}/rating`) {
      return { status: 200, body: { request, rating: call.body?.rating, rated_at: '2026-12-03T10:00:00Z' } }
    }
    const offer = {
      request,
      text: 'We can build it in the Feature Factory.',
      offered_at: '2026-12-02T10:00:00Z',
      factory_link: 'https://factory.example/o/41',
      choice: stand.chosen.has(request) ? 'accepted' : null,
      chosen_at: stand.chosen.has(request) ? '2026-12-03T10:00:00Z' : null,
    }
    if (route === `GET /v1/request-statuses/${request}/factory-offer`) return { status: 200, body: offer }
    if (route === `POST /v1/request-statuses/${request}/factory-offer`) return { status: 201, body: { notices: 2 } }
    if (route === `POST /v1/request-statuses/${request}/factory-offer/choice`) {
      if (stand.chosen.has(request)) return problem(409, 'SE-DEVOPS-OFFER-CHOSEN')
      stand.chosen.add(request)
      return { status: 201, body: { ...offer, choice: call.body?.choice, chosen_at: '2026-12-03T10:00:00Z' } }
    }
    return problem(404, 'SE-DEVOPS-READ-NOT-FOUND')
  }

  const server = createServer((incoming, response) => {
    const chunks: Buffer[] = []
    incoming.on('data', (chunk: Buffer) => chunks.push(chunk))
    incoming.on('end', () => {
      const parsed = new URL(incoming.url ?? '/', 'http://stand-in')
      const raw = Buffer.concat(chunks).toString('utf-8')
      const call: RecordedCall = {
        method: incoming.method ?? 'GET',
        path: parsed.pathname,
        query: parsed.searchParams,
        body: raw === '' ? undefined : (JSON.parse(raw) as CallBody),
      }
      calls.push(call)
      if (state.drops > 0) {
        state.drops -= 1
        incoming.socket.destroy()
        return
      }
      const refusal = state.refusal
      state.refusal = null
      const result = refusal === null ? answer(call) : problem(refusal.status, refusal.code)
      response.writeHead(result.status, { 'content-type': result.contentType ?? 'application/json' })
      response.end(result.body === undefined ? undefined : JSON.stringify(result.body))
    })
  })
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve))
  const { port } = server.address() as AddressInfo
  stand.url = `http://127.0.0.1:${port}`
  stand.close = async () => {
    server.closeAllConnections()
    await new Promise<void>((resolve, reject) => {
      server.close((error) => (error ? reject(error) : resolve()))
    })
  }
  return stand
}
