import type { Page, Request, Route } from '@playwright/test'
import { deflateSync } from 'node:zlib'

// Stand-in of the intake API of the closed `devops` service (T1.08 `POST /v1/intake/requests`, K19
// `GET /v1/intake/requests/{reference}`), answered with `page.route`. Paths, methods and field names are those of
// `backend/services/devops` (models `IntakeSubmission`, `IntakeReceipt`, problem bodies of `ProblemHandler`).

export type RequestKind = 'bug' | 'feature'
export type CaseState = 'reported' | 'confirmed' | 'fixed' | 'closed'

export interface MaskRegionBody {
  x_px: number
  y_px: number
  width_px: number
  height_px: number
}

export interface SubmissionBody {
  submission_id: string
  request: { company: string; reporter: string; kind: RequestKind; text: string }
  examples: string[]
  security: boolean
  company_sectors: string[]
  screenshot?: { png_base64: string; regions: MaskRegionBody[] } | null
}

export interface ProblemBody {
  type: string
  title: string
  status: number
  detail: string
  code: string
  action: string
  reference: string
}

export interface StoredRequest {
  reference: string
  status: 'received' | 'studied' | 'planned' | 'shipped' | 'declined'
  company: string
  reporter: string
  kind: RequestKind
  text: string | null
  examples: string[]
  private: boolean
  issue: number | null
  case_state: CaseState | null
}

export interface StandInOptions {
  // The first POSTs answered 503 DEVOPS-INTAKE-01 before one succeeds.
  failFirst?: number
  // Every POST answered with this problem.
  alwaysFail?: ProblemBody
  // Every sent report is a possible vulnerability, whatever the customer ticked.
  alwaysPrivate?: boolean
  // Milliseconds the read of one request waits before it answers.
  readDelayMs?: number
  // What `GET /v1/intake/requests/{reference}` answers for a reference that was not sent in this test.
  stored?: Partial<StoredRequest>
}

export interface IntakeStandIn {
  posts: SubmissionBody[]
  attempts: number
  reads: string[]
}

const SECURITY_WORDS = /vulnerab|exploit|password leak|data leak/i
const REQUESTS_URL = /\/v1\/intake\/requests(\/[^/?#]+)?(\?.*)?$/

export function problem(code: string, status: number): ProblemBody {
  const key = code.toLowerCase().replace(/-/g, '_')
  return {
    type: 'about:blank',
    title: `errors.${key}.title`,
    status,
    detail: `errors.${key}.why`,
    code,
    action: `errors.${key}.action`,
    reference: code,
  }
}

export const SEND_FAILED = problem('DEVOPS-INTAKE-01', 503)
export const REFUSED_BY_GITHUB = problem('DEVOPS-INTAKE-02', 502)
export const INVALID_REQUEST = problem('DEVOPS-REQUEST-01', 422)

export function storedRequest(kind: RequestKind, override: Partial<StoredRequest> = {}): StoredRequest {
  const bug = kind === 'bug'
  return {
    reference: bug ? 'REQ-0042' : 'REQ-0043',
    status: 'received',
    company: 'Acme',
    reporter: 'owner',
    kind,
    text: bug
      ? 'Sending invoices by email fails since this morning.'
      : 'Let us split one invoice across two customers (insurer and tenant).',
    examples: bug ? [] : ['70 % insurer, 30 % tenant.'],
    private: false,
    issue: null,
    case_state: null,
    ...override,
  }
}

async function answerProblem(route: Route, body: ProblemBody): Promise<void> {
  await route.fulfill({ status: body.status, contentType: 'application/problem+json', body: JSON.stringify(body) })
}

function readBody(request: Request): SubmissionBody {
  return JSON.parse(request.postData() ?? '{}') as SubmissionBody
}

function toStored(body: SubmissionBody, reference: string, alwaysPrivate: boolean): StoredRequest {
  const isPrivate = alwaysPrivate || body.security || SECURITY_WORDS.test(body.request.text)
  return {
    reference,
    status: 'received',
    company: body.request.company,
    reporter: body.request.reporter,
    kind: body.request.kind,
    text: isPrivate ? null : body.request.text,
    examples: isPrivate ? [] : body.examples,
    private: isPrivate,
    issue: null,
    case_state: isPrivate ? 'reported' : null,
  }
}

export async function standInIntake(page: Page, options: StandInOptions = {}): Promise<IntakeStandIn> {
  const state: IntakeStandIn = { posts: [], attempts: 0, reads: [] }
  const sent = new Map<string, StoredRequest>()
  await page.route(REQUESTS_URL, async (route) => {
    const request = route.request()
    const match = REQUESTS_URL.exec(request.url())
    if (request.method() === 'POST') {
      state.attempts += 1
      if (options.alwaysFail) return answerProblem(route, options.alwaysFail)
      if (state.attempts <= (options.failFirst ?? 0)) return answerProblem(route, SEND_FAILED)
      const body = readBody(request)
      state.posts.push(body)
      const reference = `REQ-${String(100 + state.posts.length)}`
      sent.set(reference, toStored(body, reference, options.alwaysPrivate ?? false))
      return route.fulfill({
        status: 201,
        contentType: 'application/json',
        body: JSON.stringify({ reference, status: 'received' }),
      })
    }
    const reference = decodeURIComponent((match?.[1] ?? '').slice(1))
    state.reads.push(reference)
    if (options.readDelayMs) await new Promise((resolve) => setTimeout(resolve, options.readDelayMs))
    const known = sent.get(reference)
    const record = known ?? storedRequest(options.stored?.kind ?? 'bug', { ...options.stored, reference })
    return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(record) })
  })
  return state
}

const CRC_TABLE = Array.from({ length: 256 }, (_, n) => {
  let c = n
  for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1
  return c >>> 0
})

function crc32(data: Buffer): number {
  let c = 0xffffffff
  for (const byte of data) c = CRC_TABLE[(c ^ byte) & 0xff] ^ (c >>> 8)
  return (c ^ 0xffffffff) >>> 0
}

function chunk(type: string, data: Buffer): Buffer {
  const head = Buffer.alloc(8)
  head.writeUInt32BE(data.length, 0)
  head.write(type, 4, 'ascii')
  const tail = Buffer.alloc(4)
  tail.writeUInt32BE(crc32(Buffer.concat([head.subarray(4), data])), 0)
  return Buffer.concat([head, data, tail])
}

// A real PNG of one colour, to attach to the screenshot field.
export function solidPng(width: number, height: number, rgb: [number, number, number]): Buffer {
  const header = Buffer.alloc(13)
  header.writeUInt32BE(width, 0)
  header.writeUInt32BE(height, 4)
  header[8] = 8
  header[9] = 2
  const row = Buffer.alloc(1 + width * 3)
  for (let x = 0; x < width; x += 1) row.set(rgb, 1 + x * 3)
  const raw = Buffer.concat(Array.from({ length: height }, () => row))
  return Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    chunk('IHDR', header),
    chunk('IDAT', deflateSync(raw)),
    chunk('IEND', Buffer.alloc(0)),
  ])
}
