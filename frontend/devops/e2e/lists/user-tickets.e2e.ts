import { buildRows, countBy, listLocators, PAGE_SIZE, standInList } from '../fixtures/listApi'
import { test, expect } from '../fixtures/test'

// S-F25-L03 USER tickets: the aggregated list of E-F25-03, route /user-tickets.
// Read API stood in with page.route (fixtures/listApi.ts): GET /v1/intake/user-tickets, paged on the server.

const KIND = 'user-tickets'
const ROUTE = '/user-tickets'
const HEADERS = ['Issue', 'State']
const EMPTY_TEXT = /No user tickets? yet/i
const FILTER_FIELD = 'state'
const FILTER_VALUE = 'Late'
const FILTER_LABEL = 'Late'
const OPEN_PATTERN = /\/user-ticket\/\d+$/
const VIEWS: Array<[string, string]> = [
  ['all', 'All'],
  ['needs-attention', 'Needs attention'],
  ['recently-changed', 'Recently changed'],
]

test.describe('S-F25-L03 USER tickets', () => {
  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    let release: () => void = () => undefined
    const gate = new Promise<void>((resolve) => {
      release = resolve
    })
    await standInList(page, KIND, { gate })
    await page.goto(ROUTE)
    const view = listLocators(page)
    await expect(view.kpi).toHaveAttribute('aria-busy', 'true')
    await expect(view.facets).toHaveAttribute('aria-busy', 'true')
    await expect(view.table).toHaveAttribute('aria-busy', 'true')
    release()
    await expect(view.rows.first()).toBeVisible()
    await expect(view.table).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 rows of the view All, the KPI strip and the facet counts', async ({ page }) => {
    const rows = buildRows(KIND, 120)
    await standInList(page, KIND, { rows })
    await page.goto(ROUTE)
    const view = listLocators(page)
    await expect(view.rows).toHaveCount(PAGE_SIZE)
    for (const header of HEADERS) {
      await expect(view.table.getByRole('columnheader', { name: header })).toBeVisible()
    }
    await expect(view.kpi).toContainText(String(rows.length))
    await expect(view.kpi).toContainText('user tickets')
    await expect(view.kpi).toContainText(`${countBy(rows, 'state')['Open']} need attention (open)`)
    await expect(view.resultCount).toHaveText(`${PAGE_SIZE} of ${rows.length} results`)
    const counts = countBy(rows, FILTER_FIELD)
    const facet = view.facets.getByRole('checkbox', { name: new RegExp(`${FILTER_LABEL}.*${counts[FILTER_VALUE]}`) })
    await expect(facet).toBeVisible()
    await expect(view.rows.first().getByText('Open', { exact: true })).toBeVisible()
  })

  test('Open leads each row to its own page', async ({ page }) => {
    await standInList(page, KIND, { rows: buildRows(KIND, 3) })
    await page.goto(ROUTE)
    const link = listLocators(page).rows.first().getByRole('link', { name: /^Open/ })
    await expect(link).toHaveAttribute('href', OPEN_PATTERN)
    await link.click()
    await expect(page).toHaveURL(OPEN_PATTERN)
  })

  test('Saved views are All, Needs attention and Recently changed and each asks the server for its own view', async ({ page }) => {
    const stand = await standInList(page, KIND)
    await page.goto(ROUTE)
    await expect(listLocators(page).rows.first()).toBeVisible()
    for (const [id, name] of VIEWS) {
      await page.getByRole('button', { name: /^View:/ }).click()
      await page.getByRole('menuitem', { name }).click()
      await expect(page.getByRole('button', { name: `View: ${name}` })).toBeVisible()
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('view')).toBe(id)
    }
  })

  test('Filtered shows the chip of the filter and the result count', async ({ page }) => {
    const rows = buildRows(KIND, 120)
    const stand = await standInList(page, KIND, { rows })
    await page.goto(ROUTE)
    const view = listLocators(page)
    await expect(view.rows.first()).toBeVisible()
    await view.facets.getByRole('checkbox', { name: new RegExp(FILTER_LABEL) }).check()
    const expected = rows.filter((row) => String(row[FILTER_FIELD]) === FILTER_VALUE).length
    await expect(page.getByRole('button', { name: new RegExp(`Remove.*${FILTER_LABEL}`) })).toBeVisible()
    await expect(view.resultCount).toHaveText(`${Math.min(PAGE_SIZE, expected)} of ${expected} results`)
    expect(stand.requests.at(-1)?.searchParams.get(FILTER_FIELD)).toBe(FILTER_VALUE)
  })

  test('No result says Nothing matches these filters and Clear filters brings the rows back', async ({ page }) => {
    await standInList(page, KIND, { noMatchWhenFiltered: true })
    await page.goto(ROUTE)
    const view = listLocators(page)
    await expect(view.rows.first()).toBeVisible()
    await view.facets.getByRole('checkbox', { name: new RegExp(FILTER_LABEL) }).check()
    await expect(page.getByText('Nothing matches these filters')).toBeVisible()
    await expect(view.rows).toHaveCount(0)
    await page.getByRole('button', { name: 'Clear filters' }).click()
    await expect(view.rows.first()).toBeVisible()
  })

  test('Empty says there is nothing yet', async ({ page }) => {
    await standInList(page, KIND, { rows: [] })
    await page.goto(ROUTE)
    await expect(page.getByText(EMPTY_TEXT)).toBeVisible()
    await expect(listLocators(page).rows).toHaveCount(0)
  })

  test('Selected shows the bulk bar with the number of selected rows', async ({ page }) => {
    await standInList(page, KIND)
    await page.goto(ROUTE)
    const view = listLocators(page)
    await expect(view.bulkBar).toBeHidden()
    await view.rows.nth(0).getByRole('checkbox').check()
    await view.rows.nth(1).getByRole('checkbox').check()
    await expect(view.bulkBar).toContainText('2 selected')
    await view.bulkBar.getByRole('button', { name: 'Clear selection' }).click()
    await expect(view.bulkBar).toBeHidden()
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    const stand = await standInList(page, KIND, { failures: 1 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await page.getByRole('button', { name: 'Retry' }).click()
    await expect(listLocators(page).rows.first()).toBeVisible()
    expect(stand.requests.length).toBeGreaterThanOrEqual(2)
  })

  test.describe('on a phone', () => {
    test.use({ viewport: { width: 390, height: 844 } })

    test('the table scrolls sideways with its columns, the KPI strip stays and the facets are a drawer', async ({ page }) => {
      await standInList(page, KIND)
      await page.goto(ROUTE)
      const view = listLocators(page)
      await expect(view.rows.first()).toBeVisible()
      await expect(view.kpi).toBeVisible()
      await expect(page.getByText('Scroll sideways')).toBeVisible()
      for (const header of HEADERS) {
        await expect(view.table.getByRole('columnheader', { name: header })).toBeAttached()
      }
      await expect(view.facets).toBeHidden()
      const button = page.getByRole('button', { name: 'Facets' })
      await button.click()
      const drawer = page.getByRole('dialog', { name: 'Facets' })
      await expect(drawer).toBeVisible()
      await page.keyboard.press('Escape')
      await expect(drawer).toBeHidden()
      await expect(button).toBeFocused()
    })
  })

  test('the first page asks the server for a page of 50', async ({ page }) => {
    const stand = await standInList(page, KIND, { rows: buildRows(KIND, 120) })
    await page.goto(ROUTE)
    await expect(listLocators(page).rows).toHaveCount(PAGE_SIZE)
    expect(stand.requests).toHaveLength(1)
    expect(stand.requests[0]?.searchParams.get('limit')).toBe(String(PAGE_SIZE))
    expect(stand.requests[0]?.searchParams.get('cursor')).toBeNull()
  })

  test('the first row shows within 1000 ms of page.goto when the stand-in answers at once', async ({ page }) => {
    await standInList(page, KIND)
    const started = Date.now()
    await page.goto(ROUTE)
    await expect(listLocators(page).rows.first()).toBeVisible({ timeout: 1000 })
    expect(Date.now() - started).toBeLessThanOrEqual(1000)
  })
})
