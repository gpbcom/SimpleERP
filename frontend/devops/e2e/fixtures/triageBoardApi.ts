import type { Page, Route } from '@playwright/test'

// The triage API of S-F25-21, stood in with page.route. Contract fixed by the plan of T1.24 (no specification page
// defines it): GET /v1/triages (view, sort, order, limit, cursor), POST /v1/triages/{ticket}/confirm and
// PATCH /v1/triages/{ticket}. The service computes the targets and the state, the screen shows them.

export type Severity = 'critical' | 'high' | 'normal' | 'low'

export type TriageState = 'triaged' | 'acknowledged' | 'late' | 'resolved'

export interface TriageItem {
  ticket: number
  title: string
  severity: Severity
  priority: number
  acknowledge_by: string | null
  resolve_by: string | null
  state: TriageState
  flagged: boolean
  confirmed: boolean
}

export interface TriageBoardOptions {
  items?: TriageItem[]
  readOnly?: boolean
  delayMs?: number
  listFailures?: number
  confirmed?: TriageItem
  changed?: TriageItem
}

export interface TriageWrite {
  method: string
  path: string
  body: Record<string, string | number> | null
}

export interface TriageBoardStandIn {
  lists: URL[]
  writes: TriageWrite[]
}

export const LIST_PATH = '/v1/triages'
export const HOUR_MS = 3_600_000
export const DAY_MS = 24 * HOUR_MS

export function inHours(hours: number): string {
  return new Date(Date.now() + hours * HOUR_MS).toISOString()
}

export function aTriage(overrides: Partial<TriageItem> = {}): TriageItem {
  return {
    ticket: 313,
    title: 'Invoices fail to send',
    severity: 'critical',
    priority: 1,
    acknowledge_by: inHours(4),
    resolve_by: inHours(48),
    state: 'triaged',
    flagged: false,
    confirmed: true,
    ...overrides,
  }
}

export function aLowTriage(overrides: Partial<TriageItem> = {}): TriageItem {
  return aTriage({
    ticket: 320,
    title: 'Label typo',
    severity: 'low',
    priority: 14,
    acknowledge_by: null,
    resolve_by: null,
    ...overrides,
  })
}

export function aLateTriage(overrides: Partial<TriageItem> = {}): TriageItem {
  return aTriage({
    ticket: 301,
    title: 'Payment export is empty',
    severity: 'high',
    priority: 2,
    acknowledge_by: inHours(-30),
    resolve_by: inHours(-6),
    state: 'late',
    flagged: true,
    ...overrides,
  })
}

export function problemBody(status: number): string {
  return JSON.stringify({
    type: 'about:blank',
    title: 'The triage board cannot be loaded',
    status,
    detail: 'The triage list could not be read.',
    code: 'DEVOPS-TRIAGE-01',
    action: 'Try again in a moment.',
    reference: 'DEVOPS-TRIAGE-01',
  })
}

function sorted(items: TriageItem[], url: URL): TriageItem[] {
  const direction = url.searchParams.get('order') === 'desc' ? -1 : 1
  return [...items].sort((left, right) => (left.priority - right.priority) * direction)
}

function body(items: TriageItem[], readOnly: boolean): string {
  return JSON.stringify({
    items,
    total: items.length,
    late_count: items.filter((item) => item.state === 'late').length,
    critical_count: items.filter((item) => item.severity === 'critical').length,
    facets: {},
    next_cursor: null,
    read_only: readOnly,
  })
}

function json(route: Route, payload: string): Promise<void> {
  return route.fulfill({ status: 200, contentType: 'application/json', body: payload })
}

function parsed(route: Route): Record<string, string | number> | null {
  const text = route.request().postData()
  return text ? (JSON.parse(text) as Record<string, string | number>) : null
}

export async function standInTriageBoard(page: Page, options: TriageBoardOptions = {}): Promise<TriageBoardStandIn> {
  const items = options.items ?? [aTriage(), aLowTriage()]
  const standIn: TriageBoardStandIn = { lists: [], writes: [] }
  let failures = options.listFailures ?? 0

  await page.route(
    (url) => url.pathname === LIST_PATH,
    async (route) => {
      const url = new URL(route.request().url())
      standIn.lists.push(url)
      if (options.delayMs) {
        await new Promise((resolve) => setTimeout(resolve, options.delayMs))
      }
      if (failures > 0) {
        failures -= 1
        await route.fulfill({ status: 503, contentType: 'application/problem+json', body: problemBody(503) })
        return
      }
      await json(route, body(sorted(items, url), options.readOnly ?? false))
    },
  )
  await page.route(
    (url) => url.pathname.startsWith(`${LIST_PATH}/`),
    async (route) => {
      const request = route.request()
      const path = new URL(request.url()).pathname
      standIn.writes.push({ method: request.method(), path, body: parsed(route) })
      const ticket = Number(path.split('/')[3])
      const current = items.find((item) => item.ticket === ticket) ?? items[0]
      const answer = path.endsWith('/confirm') ? options.confirmed : options.changed
      await json(route, JSON.stringify(answer ?? current))
    },
  )
  return standIn
}
