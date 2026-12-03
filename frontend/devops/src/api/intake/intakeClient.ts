import { IntakeError, type IntakeProblem } from './intakeError'
import type {
  IntakeClientOptions,
  IntakeInput,
  IntakeReceipt,
  IntakeSubmission,
  ListPage,
  ListQuery,
  RequestItem,
  RequestKind,
  RequestListQuery,
  StateListQuery,
  TicketDraft,
  UserFeatureItem,
  UserTicketDetail,
  UserTicketItem,
} from './intakeTypes'

const PAGE_SIZE = 50
const RETRIED_STATUSES = new Set([502, 503, 504])

/** The client of the intake API of the devops service (UC-F25-01 to UC-F25-03). */
export interface IntakeClient {
  sendBugReport(input: IntakeInput): Promise<IntakeReceipt>
  sendFeatureRequest(input: IntakeInput): Promise<IntakeReceipt>
  listRequests(query: RequestListQuery): Promise<ListPage<RequestItem>>
  getRequest(reference: string): Promise<RequestItem>
  listUserFeatures(query: StateListQuery): Promise<ListPage<UserFeatureItem>>
  listUserTickets(query: StateListQuery): Promise<ListPage<UserTicketItem>>
  getUserTicketDraft(): Promise<TicketDraft>
  getUserTicket(issue: number): Promise<UserTicketDetail>
}

async function toBase64(blob: Blob): Promise<string> {
  const bytes = new Uint8Array(await blob.arrayBuffer())
  let binary = ''
  for (let start = 0; start < bytes.length; start += 0x8000) {
    binary += String.fromCharCode(...bytes.subarray(start, start + 0x8000))
  }
  return btoa(binary)
}

async function readProblem(response: Response): Promise<IntakeProblem | null> {
  try {
    return (await response.json()) as IntakeProblem
  } catch {
    return null
  }
}

function pause(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms))
}

function pagePath(path: string, query: ListQuery & Record<string, string | number | undefined>): string {
  const params = new URLSearchParams()
  for (const [name, value] of Object.entries({ ...query, limit: query.limit ?? PAGE_SIZE })) {
    if (value !== undefined) params.set(name, String(value))
  }
  return `${path}?${params.toString()}`
}

/** Build the client. Retries network errors and 502, 503 and 504 with the same body, never a 4xx. */
export function createIntakeClient(options: IntakeClientOptions): IntakeClient {
  const baseUrl = options.baseUrl.replace(/\/+$/, '')
  const retries = options.retries ?? 2
  const send = options.fetch ?? ((input: RequestInfo | URL, init?: RequestInit) => fetch(input, init))

  async function call<T>(method: string, path: string, body?: string): Promise<T> {
    if (typeof navigator !== 'undefined' && navigator.onLine === false) {
      throw new IntakeError('offline')
    }
    const headers: Record<string, string> = { accept: 'application/json' }
    if (body !== undefined) headers['content-type'] = 'application/json'
    for (let attempt = 0; ; attempt += 1) {
      let response: Response | null
      try {
        response = await send(`${baseUrl}${path}`, { method, headers, body })
      } catch {
        response = null
      }
      if (response !== null && response.ok) {
        return (await response.json()) as T
      }
      if (response !== null && !RETRIED_STATUSES.has(response.status)) {
        throw new IntakeError('refused', await readProblem(response), response.status)
      }
      if (attempt >= retries) {
        throw new IntakeError('unavailable', null, response?.status ?? null)
      }
      await pause(options.retryDelayMs)
    }
  }

  async function submit(kind: RequestKind, input: IntakeInput): Promise<IntakeReceipt> {
    const submission: IntakeSubmission = {
      submission_id: input.submissionId,
      request: { company: input.company, reporter: input.reporter, kind, text: input.text },
      examples: input.examples ?? [],
      security: input.security ?? false,
      company_sectors: input.companySectors ?? [],
      screenshot: input.screenshot
        ? { png_base64: await toBase64(input.screenshot.image), regions: input.screenshot.regions }
        : null,
    }
    return call<IntakeReceipt>('POST', '/v1/intake/requests', JSON.stringify(submission))
  }

  return {
    sendBugReport: (input) => submit('bug', input),
    sendFeatureRequest: (input) => submit('feature', input),
    listRequests: (query) => call('GET', pagePath('/v1/intake/requests', { ...query })),
    getRequest: (reference) => call('GET', `/v1/intake/requests/${encodeURIComponent(reference)}`),
    listUserFeatures: (query) => call('GET', pagePath('/v1/intake/user-features', { ...query })),
    listUserTickets: (query) => call('GET', pagePath('/v1/intake/user-tickets', { ...query })),
    getUserTicketDraft: () => call('GET', '/v1/intake/user-tickets/draft'),
    getUserTicket: (issue) => call('GET', `/v1/intake/user-tickets/${issue}`),
  }
}
