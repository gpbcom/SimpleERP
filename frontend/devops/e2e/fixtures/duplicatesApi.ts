import type { Page, Route } from '@playwright/test'

/*
 * Stand-in of the duplicates API of the intake, for S-F25-04 (contract fixed by the plan of T1.24):
 *   GET  /v1/requests/{request_id}/duplicates                 the candidate duplicates of one request
 *   POST /v1/requests/{request_id}/duplicates/{ticket}/link   links the request to a candidate as a new voice
 *   POST /v1/requests/{request_id}/file                       files the request as a new ticket
 * Errors are application/problem+json.
 */

export const REQUEST_ID = 'rq-7'
export const SCREEN_ROUTE = `/requests/${REQUEST_ID}/duplicates`
export const PHONE_VIEWPORT = { width: 390, height: 844 }

export interface Candidate {
  ticket: number
  title: string
  similarity: number
  state: 'active'
  linked: boolean
  unsure: boolean
}

export interface Duplicates {
  request_id: string
  title: string
  read_only: boolean
  candidates: Candidate[]
}

export interface Problem {
  type: 'about:blank'
  title: string
  status: number
  detail: string
  code: string
  action: string
  reference: string
}

export interface DuplicatesApi {
  calls: string[]
  respondWith(body: Duplicates): void
  respondEmpty(): void
  respondLate(body: Duplicates, delayMs: number): void
  respondProblem(problem: Problem, status: number): void
  failLinkTimes(times: number, problem: Problem, status: number): void
  count(call: string): number
}

export function aCandidate(overrides: Partial<Candidate> = {}): Candidate {
  return {
    ticket: 313,
    title: 'Invoices fail to send',
    similarity: 0.92,
    state: 'active',
    linked: false,
    unsure: false,
    ...overrides,
  }
}

export function aDuplicates(overrides: Partial<Duplicates> = {}): Duplicates {
  return {
    request_id: REQUEST_ID,
    title: 'Durand: invoice emails fail',
    read_only: false,
    candidates: [
      aCandidate(),
      aCandidate({ ticket: 309, title: 'Emails of invoices are not delivered', similarity: 0.71 }),
    ],
    ...overrides,
  }
}

export function anEmptyDuplicates(): Duplicates {
  return aDuplicates({ candidates: [] })
}

export function aReadOnlyDuplicates(): Duplicates {
  return aDuplicates({
    read_only: true,
    candidates: [
      aCandidate({ linked: true }),
      aCandidate({ ticket: 309, title: 'Emails of invoices are not delivered', similarity: 0.71 }),
    ],
  })
}

export function anUnsureDuplicates(): Duplicates {
  return aDuplicates({
    candidates: [aCandidate({ ticket: 305, title: 'Mails sometimes missing', similarity: 0.55, unsure: true })],
  })
}

export function aProblem(overrides: Partial<Problem> = {}): Problem {
  return {
    type: 'about:blank',
    title: 'errors.devops-request-02.title',
    status: 503,
    detail: 'errors.devops-request-02.why',
    code: 'DEVOPS-REQUEST-02',
    action: 'errors.devops-request-02.action',
    reference: 'DEVOPS-REQUEST-02',
    ...overrides,
  }
}

function json(route: Route, status: number, body: object, media = 'application/json'): Promise<void> {
  return route.fulfill({ status, body: JSON.stringify(body), contentType: media })
}

function linked(body: Duplicates, ticket: number): Duplicates {
  return { ...body, candidates: body.candidates.map((c) => (c.ticket === ticket ? { ...c, linked: true } : c)) }
}

function recorded(route: Route): string {
  return `${route.request().method()} ${new URL(route.request().url()).pathname}`
}

export async function standInDuplicatesApi(page: Page, initial: Duplicates = aDuplicates()): Promise<DuplicatesApi> {
  const calls: string[] = []
  let current = initial
  let readHandler: (route: Route) => Promise<void> = (route) => json(route, 200, current)
  let linkFailures = 0
  let linkProblem = aProblem()
  let linkStatus = 503

  const api: DuplicatesApi = {
    calls,
    respondWith: (body) => {
      current = body
      readHandler = (route) => json(route, 200, current)
    },
    respondEmpty: () => api.respondWith(anEmptyDuplicates()),
    respondLate: (body, delayMs) => {
      current = body
      readHandler = async (route) => {
        await new Promise((resolve) => setTimeout(resolve, delayMs))
        await json(route, 200, current)
      }
    },
    respondProblem: (problem, status) => {
      readHandler = (route) => json(route, status, problem, 'application/problem+json')
    },
    failLinkTimes: (times, problem, status) => {
      linkFailures = times
      linkProblem = problem
      linkStatus = status
    },
    count: (call) => calls.filter((made) => made === call).length,
  }

  await page.route(`**/v1/requests/${REQUEST_ID}/duplicates`, async (route) => {
    calls.push(recorded(route))
    await readHandler(route)
  })
  await page.route(`**/v1/requests/${REQUEST_ID}/duplicates/*/link`, async (route) => {
    calls.push(recorded(route))
    if (linkFailures > 0) {
      linkFailures -= 1
      await json(route, linkStatus, linkProblem, 'application/problem+json')
      return
    }
    const ticket = Number(new URL(route.request().url()).pathname.split('/').at(-2))
    current = linked(current, ticket)
    await json(route, 200, current)
  })
  await page.route(`**/v1/requests/${REQUEST_ID}/file`, async (route) => {
    calls.push(recorded(route))
    await json(route, 200, { ticket: 400 })
  })
  return api
}
