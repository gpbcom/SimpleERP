import type { Locator, Page, Route } from '@playwright/test'
import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// S-F25-L09 Request status: the aggregated list of E-F25-09, route /request-status, Open > goes to S-F25-14 My requests.
// Read API stood in with page.route: GET /v1/request-statuses (T1.26), paged on the server.
// Contract of the aggregated lists (fixtures/listApi.ts): cursor, limit (1 to 50), view and one parameter per filter,
// answers { items, next_cursor, total, facets }, and an error with a problem body.
// Texts come from the catalogues; K10 writes these keys: requestStatus.{kpi.count, empty, column.request,
// column.status, facet.state, facet.status, status.<planned|received|shipped|declined>} and lists.* (shared).

const ROUTE = '/request-status'
const API = '/v1/request-statuses'
const PAGE_SIZE = 50
const ROW_COUNT = 120
const STATUSES = ['planned', 'received', 'shipped', 'declined']
const FACETS: Array<[string, string]> = [
  ['state', 'requestStatus.facet.state'],
  ['status', 'requestStatus.facet.status'],
]
const COLUMNS: Array<[string, string]> = [
  ['request', 'requestStatus.column.request'],
  ['status', 'requestStatus.column.status'],
]
const VIEWS: Array<[string, string]> = [
  ['all', 'lists.view.all'],
  ['recently-changed', 'lists.view.recently-changed'],
]
const OPEN_PATTERN = /\/my-requests(\/.*)?$/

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
    const status = STATUSES[index % STATUSES.length] ?? 'received'
    return { reference: `REQ-${String(index + 1).padStart(4, '0')}`, request: 1000 + count - index, state: status, status }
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
      let visible = url.searchParams.get('view') === 'recently-changed' ? [...rows].reverse() : rows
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

test.describe('S-F25-L09 Request status', () => {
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

  test('Listed shows the first 50 rows of the view All, the columns, the KPI count and the facet counts', async ({ page }) => {
    const rows = build(ROW_COUNT)
    const stand = await standIn(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    for (const [, key] of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: textOf(key) })).toBeVisible()
    }
    const kpi = page.getByRole('region', { name: 'KPI strip' })
    await expect(kpi).toContainText(String(ROW_COUNT))
    await expect(kpi).toContainText(textOf('requestStatus.kpi.count'))
    await expect(resultCountOf(page)).toHaveText(textOf('lists.resultCount', { shown: PAGE_SIZE, total: ROW_COUNT }))
    for (const [field, key] of FACETS) {
      const counts = countBy(rows, field)
      const group = page.getByRole('region', { name: 'Facets' }).getByRole('group', { name: textOf(key), exact: true })
      for (const status of STATUSES) {
        const label = textOf(`requestStatus.status.${status}`)
        await expect(group.getByRole('checkbox', { name: new RegExp(`${label}.*${counts[status]}`) })).toBeVisible()
      }
      await expect(page.getByRole('region', { name: 'Facets' })).toContainText(textOf(key))
    }
    expect(stand.requests[0]?.searchParams.get('limit')).toBe(String(PAGE_SIZE))
    expect(stand.requests[0]?.searchParams.get('cursor')).toBeNull()
  })

  test('Each status shows as a badge in plain words (BR-F25-09)', async ({ page }) => {
    await standIn(page, { rows: build(8) })
    await page.goto(ROUTE)
    for (const status of STATUSES) {
      const row = rowsOf(page).filter({ hasText: textOf(`requestStatus.status.${status}`) }).first()
      await expect(row).toBeVisible()
      await expect(row.getByText(textOf(`requestStatus.status.${status}`), { exact: true })).toBeVisible()
    }
  })

  test('Filtered shows the chip of the filter, the result count and sends the filter', async ({ page }) => {
    const rows = build(ROW_COUNT)
    const stand = await standIn(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    const label = textOf('requestStatus.status.shipped')
    await facetOf(page, new RegExp(label)).first().check()
    const expected = rows.filter((row) => row['state'] === 'shipped').length
    await expect(page.getByRole('button', { name: new RegExp(`Remove.*${label}`) })).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(
      textOf('lists.resultCount', { shown: Math.min(PAGE_SIZE, expected), total: expected }),
    )
    expect(stand.requests.at(-1)?.searchParams.get('state')).toBe('shipped')
  })

  test('No result says Nothing matches these filters and Clear filters brings the rows back', async ({ page }) => {
    await standIn(page, { noMatchWhenFiltered: true })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    await facetOf(page, new RegExp(textOf('requestStatus.status.shipped'))).first().check()
    await expect(page.getByText(textOf('lists.noResult'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await page.getByRole('button', { name: textOf('lists.clearFilters') }).click()
    await expect(rowsOf(page).first()).toBeVisible()
  })

  test('Empty says there is no request status yet', async ({ page }) => {
    await standIn(page, { rows: [] })
    await page.goto(ROUTE)
    await expect(page.getByText(textOf('requestStatus.empty'))).toBeVisible()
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

  test('Open leads each row to S-F25-14 My requests', async ({ page }) => {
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
