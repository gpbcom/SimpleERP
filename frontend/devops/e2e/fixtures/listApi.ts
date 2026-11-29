import type { Locator, Page, Route } from '@playwright/test'

// The read API of the intake service for the three aggregated lists, stood in with page.route.
// Contract fixed by the plan of T1.09 (no specification page defines it): read only, JSON, under /v1/intake.
// Lists take cursor, limit (1 to 50, default 50), view and one parameter per filter, named after the entity field.
// They answer { items, next_cursor, total, facets }, and an error with the problem body of problem_handler.py.

export type ListKind = 'requests' | 'user-features' | 'user-tickets'

export type FieldValue = string | number | boolean | null

export type ListRow = Record<string, FieldValue>

export interface ListSpec {
  kind: ListKind
  title: string
  route: string
  api: string
  filters: string[]
  views: string[]
  opensTo: string
}

export const LIST_SPECS: Record<ListKind, ListSpec> = {
  requests: {
    kind: 'requests',
    title: 'Bug or feature requests',
    route: '/requests',
    api: '/v1/intake/requests',
    filters: ['state', 'company', 'kind'],
    views: ['all', 'recently-changed'],
    opensTo: '/request-a-feature/',
  },
  'user-features': {
    kind: 'user-features',
    title: 'USER features',
    route: '/user-features',
    api: '/v1/intake/user-features',
    filters: ['state'],
    views: ['all', 'recently-changed'],
    opensTo: '/user-ticket/',
  },
  'user-tickets': {
    kind: 'user-tickets',
    title: 'USER tickets',
    route: '/user-tickets',
    api: '/v1/intake/user-tickets',
    filters: ['state'],
    views: ['all', 'needs-attention', 'recently-changed'],
    opensTo: '/user-ticket/',
  },
}

export const PAGE_SIZE = 50

const COMPANIES = ['Acme Bâtiment', 'Durand SA', 'Garage Bernard', 'Atelier Roux', 'Martin et fils']
const TICKET_STATES = ['Open', 'Late', 'Flagged']
const FIRST_ISSUE = 1000

export function buildRows(kind: ListKind, count: number): ListRow[] {
  return Array.from({ length: count }, (_, index): ListRow => {
    const issue = FIRST_ISSUE + count - index
    switch (kind) {
      case 'requests':
        return {
          reference: `REQ-${String(index + 1).padStart(4, '0')}`,
          company: COMPANIES[index % COMPANIES.length] ?? null,
          reporter: 'owner',
          kind: index % 2 === 0 ? 'bug' : 'feature',
          status: 'received',
          state: 'Active',
          private: false,
          text: `Invoices fail, case ${index + 1}`,
        }
      case 'user-features':
        return { issue, state: 'Active' }
      case 'user-tickets':
        return { issue, state: TICKET_STATES[index % TICKET_STATES.length] ?? null }
    }
  })
}

export function countBy(rows: ListRow[], field: string): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    const value = String(row[field])
    counts[value] = (counts[value] ?? 0) + 1
  }
  return counts
}

export interface ListOptions {
  rows?: ListRow[]
  gate?: Promise<void>
  failures?: number
  noMatchWhenFiltered?: boolean
}

export interface ListStandIn {
  requests: URL[]
}

function problem(status: number, code: string, title: string): string {
  return JSON.stringify({
    type: 'about:blank',
    title,
    status,
    detail: 'The list could not be read.',
    code,
    action: 'Try again in a moment.',
    reference: code,
  })
}

function fulfillProblem(route: Route, status: number, code: string, title: string): Promise<void> {
  return route.fulfill({ status, contentType: 'application/problem+json', body: problem(status, code, title) })
}

function viewRows(rows: ListRow[], view: string | null): ListRow[] {
  switch (view) {
    case 'recently-changed':
      return [...rows].reverse()
    case 'needs-attention':
      return rows.filter((row) => row['state'] === 'Open')
    default:
      return rows
  }
}

function filterRows(spec: ListSpec, rows: ListRow[], url: URL, noMatch: boolean): ListRow[] {
  let kept = rows
  for (const field of spec.filters) {
    const value = url.searchParams.get(field)
    if (value !== null) {
      kept = noMatch ? [] : kept.filter((row) => String(row[field]) === value)
    }
  }
  return kept
}

export async function standInList(page: Page, kind: ListKind, options: ListOptions = {}): Promise<ListStandIn> {
  const spec = LIST_SPECS[kind]
  const rows = options.rows ?? buildRows(kind, 120)
  const standIn: ListStandIn = { requests: [] }
  let failures = options.failures ?? 0

  await page.route(
    (url) => url.pathname === spec.api,
    async (route) => {
      const url = new URL(route.request().url())
      standIn.requests.push(url)
      if (options.gate) {
        await options.gate
      }
      if (failures > 0) {
        failures -= 1
        await fulfillProblem(route, 503, 'DEVOPS-INTAKE-01', 'The list cannot be loaded')
        return
      }
      const limit = Number(url.searchParams.get('limit') ?? PAGE_SIZE)
      const offset = Number(url.searchParams.get('cursor') ?? 0)
      if (!Number.isInteger(limit) || limit < 1 || limit > PAGE_SIZE || !Number.isInteger(offset) || offset < 0) {
        await fulfillProblem(route, 422, 'DEVOPS-REQUEST-01', 'The request is invalid')
        return
      }
      const view = viewRows(rows, url.searchParams.get('view'))
      const visible = filterRows(spec, view, url, options.noMatchWhenFiltered ?? false)
      const next = offset + limit
      const body = {
        items: visible.slice(offset, next),
        next_cursor: next < visible.length ? String(next) : null,
        total: visible.length,
        facets: Object.fromEntries(spec.filters.map((field) => [field, countBy(visible, field)])),
      }
      await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) })
    },
  )
  return standIn
}

// The named landmarks of a list page (the accessibility section of the list pages).
export interface ListLocators {
  kpi: Locator
  facets: Locator
  toolbar: Locator
  table: Locator
  rows: Locator
  resultCount: Locator
  bulkBar: Locator
}

export function listLocators(page: Page): ListLocators {
  const table = page.getByRole('table')
  return {
    kpi: page.getByRole('region', { name: 'KPI strip' }),
    facets: page.getByRole('region', { name: 'Facets' }),
    toolbar: page.getByRole('toolbar'),
    table,
    rows: table.getByRole('row').filter({ has: page.getByRole('cell') }),
    resultCount: page.getByRole('status').filter({ hasText: /results?$/ }),
    bulkBar: page.getByRole('region', { name: 'Bulk actions' }),
  }
}
