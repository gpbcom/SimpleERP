import type { Page, Route } from '@playwright/test'

// The triage API of the DevOps service, stood in with page.route for the list S-F25-L11 (assumed contract of T1.24).
// GET /v1/triages?view&severity&state&ticket&sort&order&cursor&limit answers
// { items, total, late_count, critical_count, facets, next_cursor, read_only }.
// PATCH /v1/triages/{ticket} with { severity }, { priority } or { state } answers the changed item.

export const TRIAGE_API = '/v1/triages'
export const TRIAGE_PAGE_SIZE = 50
export const TRIAGE_ROW_COUNT = 60

export type TriageState = 'triaged' | 'acknowledged' | 'resolved' | 'late'
export type TriageSeverity = 'critical' | 'high' | 'normal' | 'low'

export interface TriageItem {
  ticket: string
  title: string
  severity: TriageSeverity
  priority: number
  acknowledge_by: string
  resolve_by: string
  state: TriageState
  flagged: boolean
  confirmed: boolean
}

export interface TriageFacets {
  ticket: Record<string, number>
  severity: Record<string, number>
  state: Record<string, number>
}

export interface TriagePatch {
  ticket: string
  body: Record<string, string | number>
}

export interface TriageStandIn {
  requests: URL[]
  patches: TriagePatch[]
}

export interface TriageOptions {
  rows?: TriageItem[]
  gate?: Promise<void>
  failures?: number
  noMatchWhenFiltered?: boolean
}

const STATES: TriageState[] = ['triaged', 'acknowledged', 'resolved', 'late']
const SEVERITIES: TriageSeverity[] = ['critical', 'high', 'normal', 'low']
const OPEN_STATES: TriageState[] = ['triaged', 'acknowledged', 'late']
const FIRST_TICKET = 100

export function buildTriages(count: number = TRIAGE_ROW_COUNT): TriageItem[] {
  return Array.from({ length: count }, (_, index): TriageItem => {
    const day = String((index % 27) + 1).padStart(2, '0')
    return {
      ticket: `T${FIRST_TICKET + index}`,
      title: `Invoice export fails, case ${index + 1}`,
      severity: SEVERITIES[index % SEVERITIES.length] ?? 'normal',
      priority: index + 1,
      acknowledge_by: `2026-11-${day}T13:00:00Z`,
      resolve_by: `2026-12-${day}T09:00:00Z`,
      state: STATES[index % STATES.length] ?? 'triaged',
      flagged: false,
      confirmed: true,
    }
  })
}

export function countTriages(rows: TriageItem[], field: 'ticket' | 'severity' | 'state'): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    counts[row[field]] = (counts[row[field]] ?? 0) + 1
  }
  return counts
}

function problem(status: number): string {
  return JSON.stringify({
    type: 'about:blank',
    title: 'The list cannot be loaded',
    status,
    detail: 'The triages could not be read.',
    code: 'DEVOPS-TRIAGE-01',
    action: 'Try again in a moment.',
    reference: 'DEVOPS-TRIAGE-01',
  })
}

function applyView(rows: TriageItem[], view: string | null): TriageItem[] {
  switch (view) {
    case 'open':
      return rows.filter((row) => OPEN_STATES.includes(row.state))
    case 'needs-attention':
      return rows.filter((row) => row.state === 'late')
    case 'recently-changed':
      return [...rows].reverse()
    default:
      return rows
  }
}

function applyFilters(rows: TriageItem[], url: URL, noMatch: boolean): TriageItem[] {
  let kept = rows
  for (const field of ['ticket', 'severity', 'state'] as const) {
    const value = url.searchParams.get(field)
    if (value !== null) {
      kept = noMatch ? [] : kept.filter((row) => row[field] === value)
    }
  }
  return kept
}

function applySort(rows: TriageItem[], url: URL): TriageItem[] {
  const sort = url.searchParams.get('sort')
  if (sort === null) {
    return rows
  }
  const field = sort as 'ticket' | 'state' | 'severity' | 'priority'
  const direction = url.searchParams.get('order') === 'desc' ? -1 : 1
  return [...rows].sort((a, b) => {
    if (a[field] === b[field]) {
      return 0
    }
    return a[field] < b[field] ? -direction : direction
  })
}

function answer(rows: TriageItem[], all: TriageItem[], url: URL): string {
  const limit = Number(url.searchParams.get('limit') ?? TRIAGE_PAGE_SIZE)
  const offset = Number(url.searchParams.get('cursor') ?? 0)
  const next = offset + limit
  const facets: TriageFacets = {
    ticket: countTriages(rows, 'ticket'),
    severity: countTriages(rows, 'severity'),
    state: countTriages(rows, 'state'),
  }
  return JSON.stringify({
    items: rows.slice(offset, next),
    total: rows.length,
    late_count: all.filter((row) => row.state === 'late').length,
    critical_count: all.filter((row) => row.severity === 'critical').length,
    facets,
    next_cursor: next < rows.length ? String(next) : null,
    read_only: false,
  })
}

async function handleGet(route: Route, stand: TriageStandIn, options: TriageOptions, rows: TriageItem[]): Promise<void> {
  const url = new URL(route.request().url())
  stand.requests.push(url)
  if (options.gate) {
    await options.gate
  }
  if ((options.failures ?? 0) > 0) {
    options.failures = (options.failures ?? 0) - 1
    await route.fulfill({ status: 503, contentType: 'application/problem+json', body: problem(503) })
    return
  }
  const view = applyView(rows, url.searchParams.get('view'))
  const visible = applySort(applyFilters(view, url, options.noMatchWhenFiltered ?? false), url)
  await route.fulfill({ status: 200, contentType: 'application/json', body: answer(visible, rows, url) })
}

async function handlePatch(route: Route, stand: TriageStandIn, rows: TriageItem[]): Promise<void> {
  const ticket = new URL(route.request().url()).pathname.split('/').at(-1) ?? ''
  const body = route.request().postDataJSON() as Record<string, string | number>
  stand.patches.push({ ticket, body })
  const row = rows.find((candidate) => candidate.ticket === ticket)
  if (row === undefined) {
    await route.fulfill({ status: 404, contentType: 'application/problem+json', body: problem(404) })
    return
  }
  const changed = { ...row, ...body }
  await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(changed) })
}

export async function standInTriages(page: Page, options: TriageOptions = {}): Promise<TriageStandIn> {
  const rows = options.rows ?? buildTriages()
  const stand: TriageStandIn = { requests: [], patches: [] }
  await page.route(
    (url) => url.pathname === TRIAGE_API || url.pathname.startsWith(`${TRIAGE_API}/`),
    async (route) => {
      if (route.request().method() === 'PATCH') {
        await handlePatch(route, stand, rows)
        return
      }
      await handleGet(route, stand, options, rows)
    },
  )
  return stand
}
