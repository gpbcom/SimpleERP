import type { Locator, Page, Route } from '@playwright/test'
import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// S-F25-L14 Votes: the aggregated list of E-F25-14, route /votes, Open > goes to S-F25-12 Approvals.
// Read API stood in with page.route: GET /v1/request-votes (T1.26), paged on the server.
// Contract of the aggregated lists (fixtures/listApi.ts): cursor, limit (1 to 50), view and one parameter per filter,
// answers { items, next_cursor, total, facets, new_this_month }, and an error with a problem body.
// Texts come from the catalogues; K10 writes these keys: votes.{kpi.count, kpi.newThisMonth, empty, column.request,
// column.state, column.company, column.date, facet.state, facet.request, facet.company, state.<counted|withdrawn>,
// view.openCounted} and lists.* (shared).

const ROUTE = '/votes'
const API = '/v1/request-votes'
const PAGE_SIZE = 50
const ROW_COUNT = 120
const STATES = ['counted', 'withdrawn']
const COMPANIES = ['Acme Bâtiment', 'Durand SA', 'Garage Bernard']
const FACETS: Array<[string, string]> = [
  ['state', 'votes.facet.state'],
  ['request', 'votes.facet.request'],
  ['company', 'votes.facet.company'],
]
const COLUMNS: Array<[string, string]> = [
  ['request', 'votes.column.request'],
  ['state', 'votes.column.state'],
  ['company', 'votes.column.company'],
  ['date', 'votes.column.date'],
]
const VIEWS: Array<[string, string]> = [
  ['all', 'lists.view.all'],
  ['open-counted', 'votes.view.openCounted'],
  ['recently-changed', 'lists.view.recently-changed'],
]
const OPEN_PATTERN = /\/approvals(\/.*)?$/
const THIS_MONTH = '2026-12'

type Row = Record<string, string | number>

interface Options {
  rows?: Row[]
  gate?: Promise<void>
  failures?: number
  noMatchWhenFiltered?: boolean
}

interface StandIn {
  requests: URL[]
}

function build(count: number): Row[] {
  return Array.from({ length: count }, (_, index): Row => {
    const day = String((index % 27) + 1).padStart(2, '0')
    const month = index % 3 === 0 ? THIS_MONTH : '2026-11'
    return {
      request: 1000 + (index % 10),
      state: STATES[index % STATES.length] ?? 'counted',
      company: COMPANIES[index % COMPANIES.length] ?? '',
      date: `${month}-${day}`,
    }
  })
}

function countBy(rows: Row[], field: string): Record<string, number> {
  const counts: Record<string, number> = {}
  for (const row of rows) {
    const value = String(row[field])
    counts[value] = (counts[value] ?? 0) + 1
  }
  return counts
}

function problem(status: number): string {
  return JSON.stringify({
    type: 'about:blank',
    title: 'The list cannot be loaded',
    status,
    detail: 'The list could not be read.',
    code: 'DEVOPS-REQUEST-01',
    action: 'Try again in a moment.',
    reference: 'DEVOPS-REQUEST-01',
  })
}

function viewOf(rows: Row[], view: string | null): Row[] {
  switch (view) {
    case 'open-counted':
      return rows.filter((row) => row['state'] === 'counted')
    case 'recently-changed':
      return [...rows].reverse()
    default:
      return rows
  }
}

async function standIn(page: Page, options: Options = {}): Promise<StandIn> {
  const rows = options.rows ?? build(ROW_COUNT)
  const stand: StandIn = { requests: [] }
  let failures = options.failures ?? 0
  await page.route(
    (url) => url.pathname === API,
    async (route: Route) => {
      const url = new URL(route.request().url())
      stand.requests.push(url)
      if (options.gate) await options.gate
      if (failures > 0) {
        failures -= 1
        await route.fulfill({ status: 503, contentType: 'application/problem+json', body: problem(503) })
        return
      }
      const limit = Number(url.searchParams.get('limit') ?? PAGE_SIZE)
      const offset = Number(url.searchParams.get('cursor') ?? 0)
      let visible = viewOf(rows, url.searchParams.get('view'))
      for (const [field] of FACETS) {
        const value = url.searchParams.get(field)
        if (value !== null) {
          visible = options.noMatchWhenFiltered ? [] : visible.filter((row) => String(row[field]) === value)
        }
      }
      const next = offset + limit
      const body = {
        items: visible.slice(offset, next),
        next_cursor: next < visible.length ? String(next) : null,
        total: visible.length,
        new_this_month: visible.filter((row) => String(row['date']).startsWith(THIS_MONTH)).length,
        facets: Object.fromEntries(FACETS.map(([field]) => [field, countBy(visible, field)])),
      }
      await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) })
    },
  )
  return stand
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /results?$/ })
}

function facetOf(page: Page, name: RegExp): Locator {
  return page.getByRole('region', { name: 'Facets' }).getByRole('checkbox', { name })
}

test.describe('S-F25-L14 Votes', () => {
  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    let release: () => void = () => undefined
    const gate = new Promise<void>((resolve) => {
      release = resolve
    })
    await standIn(page, { gate })
    await page.goto(ROUTE)
    await expect(page.getByRole('region', { name: 'KPI strip' })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('region', { name: 'Facets' })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    release()
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 rows of the view All, the columns, the KPI strip and the facet counts', async ({ page }) => {
    const rows = build(ROW_COUNT)
    const stand = await standIn(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    for (const [, key] of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: textOf(key) })).toBeVisible()
    }
    const kpi = page.getByRole('region', { name: 'KPI strip' })
    await expect(kpi).toContainText(String(ROW_COUNT))
    await expect(kpi).toContainText(textOf('votes.kpi.count'))
    await expect(kpi).toContainText(textOf('votes.kpi.newThisMonth'))
    await expect(kpi).toContainText(String(rows.filter((row) => String(row['date']).startsWith(THIS_MONTH)).length))
    await expect(resultCountOf(page)).toHaveText(textOf('lists.resultCount', { shown: PAGE_SIZE, total: ROW_COUNT }))
    const states = countBy(rows, 'state')
    for (const state of STATES) {
      await expect(facetOf(page, new RegExp(`${textOf(`votes.state.${state}`)}.*${states[state]}`))).toBeVisible()
    }
    const companies = countBy(rows, 'company')
    for (const company of COMPANIES) {
      await expect(facetOf(page, new RegExp(`${company}.*${companies[company]}`))).toBeVisible()
    }
    for (const [, key] of FACETS) {
      await expect(page.getByRole('region', { name: 'Facets' })).toContainText(textOf(key))
    }
    expect(stand.requests[0]?.searchParams.get('limit')).toBe(String(PAGE_SIZE))
    expect(stand.requests[0]?.searchParams.get('cursor')).toBeNull()
  })

  test('Filtered shows the chip of the filter, the result count and sends the filter', async ({ page }) => {
    const rows = build(ROW_COUNT)
    const stand = await standIn(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    const label = textOf('votes.state.withdrawn')
    await facetOf(page, new RegExp(label)).check()
    const expected = rows.filter((row) => row['state'] === 'withdrawn').length
    await expect(page.getByRole('button', { name: new RegExp(`Remove.*${label}`) })).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(
      textOf('lists.resultCount', { shown: Math.min(PAGE_SIZE, expected), total: expected }),
    )
    expect(stand.requests.at(-1)?.searchParams.get('state')).toBe('withdrawn')
  })

  test('No result says Nothing matches these filters and Clear filters brings the rows back', async ({ page }) => {
    await standIn(page, { noMatchWhenFiltered: true })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    await facetOf(page, new RegExp(textOf('votes.state.withdrawn'))).check()
    await expect(page.getByText(textOf('lists.noResult'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await page.getByRole('button', { name: textOf('lists.clearFilters') }).click()
    await expect(rowsOf(page).first()).toBeVisible()
  })

  test('Empty says there is no vote yet', async ({ page }) => {
    await standIn(page, { rows: [] })
    await page.goto(ROUTE)
    await expect(page.getByText(textOf('votes.empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
  })

  test('Selected shows the bulk bar with the number of selected rows', async ({ page }) => {
    await standIn(page)
    await page.goto(ROUTE)
    const bar = page.getByRole('region', { name: 'Bulk actions' })
    await expect(bar).toBeHidden()
    await rowsOf(page).nth(0).getByRole('checkbox').check()
    await rowsOf(page).nth(1).getByRole('checkbox').check()
    await expect(bar).toContainText(textOf('lists.selected', { count: 2 }))
    await bar.getByRole('button', { name: textOf('lists.clearSelection') }).click()
    await expect(bar).toBeHidden()
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    const stand = await standIn(page, { failures: 2 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await page.getByRole('button', { name: textOf('lists.retry') }).click()
    await expect(rowsOf(page).first()).toBeVisible()
    expect(stand.requests.length).toBeGreaterThanOrEqual(2)
  })

  for (const [id, key] of VIEWS) {
    test(`the saved view ${id} sends its view parameter`, async ({ page }) => {
      const stand = await standIn(page)
      await page.goto(ROUTE)
      await expect(rowsOf(page).first()).toBeVisible()
      await page.getByRole('button', { name: /^View:/ }).click()
      await page.getByRole('menuitem', { name: textOf(key) }).click()
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('view')).toBe(id)
    })
  }

  test('the view Open: Counted lists only the counted votes', async ({ page }) => {
    await standIn(page, { rows: build(12) })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    await page.getByRole('button', { name: /^View:/ }).click()
    await page.getByRole('menuitem', { name: textOf('votes.view.openCounted') }).click()
    await expect(rowsOf(page).filter({ hasText: textOf('votes.state.withdrawn') })).toHaveCount(0)
    await expect(rowsOf(page).first()).toContainText(textOf('votes.state.counted'))
  })

  test('U47 sees only their own records, as the server returns them', async ({ page }) => {
    const own = build(3).map((row) => ({ ...row, company: COMPANIES[0] ?? '' }))
    const stand = await standIn(page, { rows: own })
    await page.goto(ROUTE)
    await expect(rowsOf(page)).toHaveCount(own.length)
    await expect(rowsOf(page).filter({ hasText: COMPANIES[1] ?? '' })).toHaveCount(0)
    expect(stand.requests[0]?.searchParams.get('company')).toBeNull()
  })

  test('Open leads each row to S-F25-12 Approvals', async ({ page }) => {
    await standIn(page, { rows: build(3) })
    await page.goto(ROUTE)
    const link = rowsOf(page).first().getByRole('link', { name: new RegExp(`^${textOf('lists.open')}`) })
    await expect(link).toHaveAttribute('href', OPEN_PATTERN)
    await link.click()
    await expect(page).toHaveURL(OPEN_PATTERN)
  })

  test.describe('on a phone', () => {
    test.use({ viewport: { width: 390, height: 844 } })

    test('the table scrolls sideways with its columns, the KPI strip stays and the facets are a drawer', async ({ page }) => {
      await standIn(page)
      await page.goto(ROUTE)
      await expect(rowsOf(page).first()).toBeVisible()
      await expect(page.getByRole('region', { name: 'KPI strip' })).toBeVisible()
      await expect(page.getByText(textOf('lists.scrollHint'))).toBeVisible()
      for (const [, key] of COLUMNS) {
        await expect(page.getByRole('columnheader', { name: textOf(key) })).toBeAttached()
      }
      await expect(page.getByRole('region', { name: 'Facets' })).toBeHidden()
      const button = page.getByRole('button', { name: 'Facets' })
      await button.click()
      const drawer = page.getByRole('dialog', { name: 'Facets' })
      await expect(drawer).toBeVisible()
      await page.keyboard.press('Escape')
      await expect(drawer).toBeHidden()
      await expect(button).toBeFocused()
    })
  })

  test('the first row shows within 1000 ms of page.goto when the stand-in answers at once', async ({ page }) => {
    await standIn(page)
    const started = Date.now()
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible({ timeout: 1000 })
    expect(Date.now() - started).toBeLessThanOrEqual(1000)
  })
})
