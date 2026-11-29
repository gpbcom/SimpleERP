import type { Locator, Page } from '@playwright/test'
import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'
import {
  buildTriages,
  countTriages,
  standInTriages,
  TRIAGE_PAGE_SIZE,
  TRIAGE_ROW_COUNT,
} from '../fixtures/triageListApi'

// S-F25-L11 Triages: the aggregated list of E-F25-11, route /triages, Open > goes to /triage (S-F25-21).
// Triage API stood in with page.route (fixtures/triageListApi.ts): GET /v1/triages, paged on the server.

const ROUTE = '/triages'
const BOARD = /\/triage(\/.*)?$/
const VIEWS: Array<[string, string]> = [
  ['all', 'triages.view.all'],
  ['open', 'triages.view.open'],
  ['needs-attention', 'triages.view.needsAttention'],
  ['recently-changed', 'triages.view.recentlyChanged'],
]
const COLUMNS: Array<[string, string]> = [
  ['ticket', 'triages.column.ticket'],
  ['state', 'triages.column.state'],
  ['severity', 'triages.column.severity'],
  ['priority', 'triages.column.priority'],
]

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /results?$/ })
}

test.describe('S-F25-L11 Triages', () => {
  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    let release: () => void = () => undefined
    const gate = new Promise<void>((resolve) => {
      release = resolve
    })
    await standInTriages(page, { gate })
    await page.goto(ROUTE)
    await expect(page.getByRole('region', { name: 'KPI strip' })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('region', { name: 'Facets' })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    release()
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 rows, the KPI strip, the facet counts and asks for a page of 50', async ({ page }) => {
    const rows = buildTriages()
    const stand = await standInTriages(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page)).toHaveCount(TRIAGE_PAGE_SIZE)
    for (const [, key] of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: textOf(key) })).toBeVisible()
    }
    const kpi = page.getByRole('region', { name: 'KPI strip' })
    await expect(kpi).toContainText(String(TRIAGE_ROW_COUNT))
    await expect(kpi).toContainText(textOf('triages.kpi.needsAttention'))
    await expect(kpi).toContainText(String(countTriages(rows, 'state')['late']))
    const critical = countTriages(rows, 'severity')['critical']
    await expect(
      page.getByRole('checkbox', { name: new RegExp(`${textOf('triage.severity.critical')}.*${critical}`) }),
    ).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(
      textOf('triages.resultCount', { count: TRIAGE_PAGE_SIZE, total: TRIAGE_ROW_COUNT }),
    )
    expect(stand.requests[0]?.searchParams.get('limit')).toBe(String(TRIAGE_PAGE_SIZE))
  })

  test('Filtered shows the chip with its remove button, the result count and sends the filter', async ({ page }) => {
    const rows = buildTriages()
    const stand = await standInTriages(page, { rows })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    const label = textOf('triage.severity.critical')
    await page.getByRole('checkbox', { name: new RegExp(label) }).check()
    const expected = rows.filter((row) => row.severity === 'critical').length
    await expect(page.getByRole('button', { name: new RegExp(`Remove.*${label}`) })).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(textOf('triages.resultCount', { count: expected, total: expected }))
    expect(stand.requests.at(-1)?.searchParams.get('severity')).toBe('critical')
  })

  test('No result says Nothing matches these filters and Clear filters clears the chips', async ({ page }) => {
    await standInTriages(page, { noMatchWhenFiltered: true })
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible()
    const label = textOf('triage.severity.critical')
    await page.getByRole('checkbox', { name: new RegExp(label) }).check()
    await expect(page.getByText(textOf('triages.noResult'))).toBeVisible()
    await page.getByRole('button', { name: textOf('triages.clearFilters') }).click()
    await expect(page.getByRole('button', { name: new RegExp(`Remove.*${label}`) })).toHaveCount(0)
    await expect(rowsOf(page).first()).toBeVisible()
  })

  test('Empty says there is nothing yet', async ({ page }) => {
    await standInTriages(page, { rows: [] })
    await page.goto(ROUTE)
    await expect(page.getByText(textOf('triages.empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
  })

  test('Selected shows the bulk bar and Change state offers only the allowed transitions', async ({ page }) => {
    await standInTriages(page, { rows: buildTriages(8) })
    await page.goto(ROUTE)
    const bar = page.getByRole('region', { name: 'Bulk actions' })
    await expect(bar).toBeHidden()
    await rowsOf(page).nth(0).getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    await bar.getByRole('button', { name: textOf('triages.bulk.changeState') }).click()
    await expect(page.getByRole('menuitem', { name: textOf('triage.state.acknowledged') })).toBeVisible()
    await expect(page.getByRole('menuitem', { name: textOf('triage.state.triaged') })).toHaveCount(0)
    await expect(page.getByRole('menuitem', { name: textOf('triage.state.resolved') })).toHaveCount(0)
    await page.keyboard.press('Escape')
    await expect(page.getByRole('menu')).toHaveCount(0)
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    const stand = await standInTriages(page, { failures: 2 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await page.getByRole('button', { name: textOf('triages.retry') }).click()
    await expect(rowsOf(page).first()).toBeVisible()
    expect(stand.requests.length).toBeGreaterThanOrEqual(2)
  })

  for (const [id, key] of VIEWS) {
    test(`the saved view ${id} sends its view parameter`, async ({ page }) => {
      const stand = await standInTriages(page)
      await page.goto(ROUTE)
      await expect(rowsOf(page).first()).toBeVisible()
      await page.getByRole('button', { name: /^View:/ }).click()
      await page.getByRole('menuitem', { name: textOf(key) }).click()
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('view')).toBe(id)
    })
  }

  for (const [id, key] of COLUMNS) {
    test(`sorting the column ${id} sends sort and order`, async ({ page }) => {
      const stand = await standInTriages(page)
      await page.goto(ROUTE)
      await expect(rowsOf(page).first()).toBeVisible()
      const header = page.getByRole('columnheader', { name: textOf(key) })
      await header.getByRole('button').click()
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('sort')).toBe(id)
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('order')).toBe('asc')
      await header.getByRole('button').click()
      await expect.poll(() => stand.requests.at(-1)?.searchParams.get('order')).toBe('desc')
    })
  }

  test('inline edit of the severity sends the PATCH and a Resolved row is not editable', async ({ page }) => {
    const stand = await standInTriages(page)
    await page.goto(ROUTE)
    const first = rowsOf(page).first()
    await first.getByRole('combobox', { name: textOf('triages.column.severity') }).selectOption('low')
    await expect.poll(() => stand.patches.length).toBe(1)
    expect(stand.patches[0]).toEqual({ ticket: 'T100', body: { severity: 'low' } })
    const resolved = rowsOf(page).filter({ hasText: textOf('triage.state.resolved') }).first()
    await expect(resolved).toBeVisible()
    await expect(resolved.getByRole('combobox')).toHaveCount(0)
    await expect(resolved.getByRole('spinbutton')).toHaveCount(0)
  })

  test('Open > goes to the triage board', async ({ page }) => {
    await standInTriages(page, { rows: buildTriages(3) })
    await page.goto(ROUTE)
    const link = rowsOf(page).first().getByRole('link', { name: new RegExp(`^${textOf('triages.open')}`) })
    await expect(link).toHaveAttribute('href', BOARD)
    await link.click()
    await expect(page).toHaveURL(BOARD)
  })

  test.describe('on a phone', () => {
    test.use({ viewport: { width: 390, height: 844 } })

    test('the facet panel opens as a drawer and gives the focus back to its button', async ({ page }) => {
      await standInTriages(page)
      await page.goto(ROUTE)
      await expect(rowsOf(page).first()).toBeVisible()
      await expect(page.getByRole('region', { name: 'Facets' })).toBeHidden()
      const button = page.getByRole('button', { name: textOf('triages.filters') })
      await button.click()
      const drawer = page.getByRole('dialog', { name: textOf('triages.filters') })
      await expect(drawer).toBeVisible()
      await page.keyboard.press('Escape')
      await expect(drawer).toBeHidden()
      await expect(button).toBeFocused()
    })
  })

  test('the first row shows within 1000 ms of page.goto when the stand-in answers at once', async ({ page }) => {
    await standInTriages(page)
    const started = Date.now()
    await page.goto(ROUTE)
    await expect(rowsOf(page).first()).toBeVisible({ timeout: 1000 })
    expect(Date.now() - started).toBeLessThanOrEqual(1000)
  })
})
