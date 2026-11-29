import type { Page, Route } from '@playwright/test'

/*
 * Stand-in of the read API of the intake, for S-F25-03 (paths and parameters fixed by the plan of T1.09):
 *   GET /v1/intake/user-tickets/draft    the next waiting request as a draft (404 when none waits)
 *   GET /v1/intake/user-tickets/{issue}  one filed USER ticket, with its feature and its triage
 * Errors use the problem body of backend/services/devops api/exception_handlers/problem_handler.py.
 */

export const DRAFT_PATTERN = '**/v1/intake/user-tickets/draft'
export const FILED_PATTERN = /\/v1\/intake\/user-tickets\/\d+$/

export type FeatureState = 'active'
export type TicketState = 'open' | 'late' | 'flagged'
export type TriageState = 'acknowledged' | 'late' | 'resolved'
export type TicketLabel = 'USER-REPORTED-BUG' | 'USER-FEATURE-REQUEST'

export interface UserFeature {
  issue: number
  label: 'USER'
  title: string
  state: FeatureState
  reporters: number
}

export interface Triage {
  severity: 'critical' | 'high' | 'normal' | 'low'
  priority: number
  state: TriageState
}

export interface UserTicket {
  issue: number
  label: TicketLabel
  title: string
  state: TicketState
  feature: UserFeature
  triage: Triage
  reporter: string
  reporter_url: string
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

export interface UserTicketApi {
  calls: string[]
  respondWith(ticket: UserTicket): void
  respondEmpty(): void
  respondProblem(problem: Problem, status: number): void
  respondLate(ticket: UserTicket, delayMs: number): void
}

export function aFeature(overrides: Partial<UserFeature> = {}): UserFeature {
  return {
    issue: 312,
    label: 'USER',
    title: 'Split an invoice across customers',
    state: 'active',
    reporters: 3,
    ...overrides,
  }
}

export function aTriage(overrides: Partial<Triage> = {}): Triage {
  return { severity: 'normal', priority: 1, state: 'acknowledged', ...overrides }
}

export function aTicket(overrides: Partial<UserTicket> = {}): UserTicket {
  return {
    issue: 313,
    label: 'USER-FEATURE-REQUEST',
    title: '[USER-FEATURE-REQUEST] Split an invoice across customers',
    state: 'open',
    feature: aFeature(),
    triage: aTriage(),
    reporter: 'reporter-7f3a',
    reporter_url: 'https://github.com/gpbcom/SimpleERP/issues/313',
    ...overrides,
  }
}

export function aProblem(overrides: Partial<Problem> = {}): Problem {
  return {
    type: 'about:blank',
    title: 'errors.devops_request_01.title',
    status: 422,
    detail: 'errors.devops_request_01.why',
    code: 'DEVOPS-REQUEST-01',
    action: 'errors.devops_request_01.action',
    reference: 'DEVOPS-REQUEST-01',
    ...overrides,
  }
}

function json(route: Route, status: number, body: object, media: string): Promise<void> {
  return route.fulfill({ status, body: JSON.stringify(body), contentType: media })
}

export async function standInUserTicketApi(page: Page): Promise<UserTicketApi> {
  const calls: string[] = []
  let handler: (route: Route) => Promise<void> = (route) =>
    json(route, 404, aProblem({ status: 404 }), 'application/problem+json')

  const api: UserTicketApi = {
    calls,
    respondWith: (ticket) => {
      handler = (route) => json(route, 200, ticket, 'application/json')
    },
    respondEmpty: () => {
      handler = (route) => json(route, 404, aProblem({ status: 404 }), 'application/problem+json')
    },
    respondProblem: (problem, status) => {
      handler = (route) => json(route, status, problem, 'application/problem+json')
    },
    respondLate: (ticket, delayMs) => {
      handler = async (route) => {
        await new Promise((resolve) => setTimeout(resolve, delayMs))
        await json(route, 200, ticket, 'application/json')
      }
    },
  }

  const answer = async (route: Route): Promise<void> => {
    const request = route.request()
    calls.push(`${request.method()} ${new URL(request.url()).pathname}`)
    await handler(route)
  }
  await page.route(DRAFT_PATTERN, answer)
  await page.route(FILED_PATTERN, answer)
  return api
}
