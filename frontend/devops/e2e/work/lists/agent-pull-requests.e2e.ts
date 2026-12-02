import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { PHONE, expectState, isEnglish, listOf, stubWork } from '../../fixtures/work'

// S-F25-L05 Agent pull requests: the aggregated list of E-F25-05 Agent pull request, route /agent-pull-requests, Open > goes to /agent-pull-requests/<id>.
// API stood in with fixtures/work.ts: GET /v1/agent-pull-requests?page=<n>&size=50 and the optional view, sort and facet parameters.

const SCREEN = 's-f25-l05'
const ROUTE = '/agent-pull-requests'
const API = '/v1/agent-pull-requests'
const MENU = 'Agent pull requests'
const PAGE_SIZE = 50
const TOTAL = 120
const STATES: Array<[string, string]> = [
  ['in-review', 'In review'],
  ['proposed', 'Proposed'],
  ['checked', 'Checked'],
  ['open', 'Open'],
  ['waiting', 'Waiting'],
  ['declined', 'Declined'],
]
const COLUMNS: Array<[string, string]> = [
  ['repository', 'Repository'],
  ['state', 'State'],
  ['kind', 'Kind'],
]
const FACETS = ['kind', 'state']

interface Row {
  id: string
  state: string
  readOnly: boolean
  [field: string]: string | number | boolean
}

function rowOf(index: number, state: string): Row {
  return {
    id: `pr-${index}`,
    state,
    readOnly: false,
    number: 300 + index,
    repository: index % 2 === 0 ? 'SimpleERP' : 'SimpleERP-docs',
    kind: index % 3 === 0 ? 'fix' : 'feature',
  }
}

function rowsOf(count: number): Row[] {
  return Array.from({ length: count }, (_, index) => rowOf(index + 1, (STATES[index % STATES.length] as [string, string])[0]))
}

function facetsOf(rows: Row[]): Record<string, Record<string, number>> {
  const facets: Record<string, Record<string, number>> = {}
  for (const field of FACETS) {
    const counts: Record<string, number> = {}
    for (const row of rows) {
      const value = String(row[field])
      counts[value] = (counts[value] ?? 0) + 1
    }
    facets[field] = counts
  }
  return facets
}

async function standIn(page: Page, rows: Row[] = rowsOf(PAGE_SIZE), total: number = TOTAL): Promise<void> {
  await stubWork(page, API, { body: listOf(rows, facetsOf(rows), total) })
}

function asked(page: Page, matches: (query: URLSearchParams) => boolean = () => true): Promise<URLSearchParams> {
  return page
    .waitForRequest((request) => {
      const url = new URL(request.url())
      return url.pathname === API && matches(url.searchParams)
    })
    .then((request) => new URL(request.url()).searchParams)
}

function screenOf(page: Page): Locator {
  return page.getByTestId(SCREEN)
}

function tableRows(page: Page): Locator {
  return screenOf(page).getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

async function openFacets(page: Page, device: string): Promise<void> {
  if (device === 'phone') {
    await page.getByTestId('facet-drawer-button').click()
  }
}

function suite(device: 'desktop' | 'phone'): void {
  test.describe(`S-F25-L05 Agent pull requests on a ${device}`, () => {
    if (device === 'phone') {
      test.use({ viewport: PHONE })
    }

    test('Loading shows placeholders for the KPI strip, the facets and the table', async ({ page }) => {
      const rows = rowsOf(PAGE_SIZE)
      await stubWork(page, API, { body: listOf(rows, facetsOf(rows), TOTAL), delayMs: 1500 })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'loading')
      await expect(screenOf(page).getByTestId('placeholder-row').first()).toBeVisible()
      await expect(screenOf(page).getByTestId('kpi-strip')).toBeVisible()
      await expectState(page, SCREEN, 'listed')
    })

    test('Listed asks for the first page of 50 and shows the rows, the KPI count, the facet counts and the chart', async ({
      page,
    }) => {
      const rows = rowsOf(PAGE_SIZE)
      await standIn(page, rows)
      const query = asked(page)
      await page.goto(ROUTE)
      const first = await query
      expect(first.get('page')).toBe('1')
      expect(first.get('size')).toBe(String(PAGE_SIZE))
      await expectState(page, SCREEN, 'listed')
      await expect(tableRows(page)).toHaveCount(PAGE_SIZE)
      await expect(screenOf(page).getByTestId('state-badge').first()).toHaveAttribute('data-state', /.+/)
      await expect(screenOf(page).getByTestId('kpi-strip')).toContainText(String(TOTAL))
      await expect(screenOf(page).getByTestId('list-chart')).toBeVisible()
      await openFacets(page, device)
      const [value, label] = STATES[0] as [string, string]
      const count = facetsOf(rows)['state']?.[value] ?? 0
      await expect(screenOf(page).getByTestId('facet-panel')).toContainText(String(count))
      if (await isEnglish()) {
        await expect(screenOf(page).getByTestId('facet-panel')).toContainText(label)
      }
      const open = facetsOf(rows)['state']?.['open'] ?? 0
      if (await isEnglish()) {
        await expect(screenOf(page).getByTestId('kpi-strip')).toContainText('need attention')
      }
      await expect(screenOf(page).getByTestId('kpi-strip')).toContainText(String(open))
      if (device === 'phone') {
        await expect(screenOf(page).getByTestId('facet-drawer-button')).toBeVisible()
        await expect(screenOf(page).getByTestId('kpi-strip')).toBeVisible()
        await expect(screenOf(page).getByRole('table')).toBeVisible()
      }
    })

    test('Filtered sends the ticked facet value, shows its chip and the result count, and removing the chip clears it', async ({
      page,
    }) => {
      const rows = rowsOf(PAGE_SIZE)
      await standIn(page, rows)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      const [value, label] = STATES[0] as [string, string]
      const subset = rows.filter((row) => row.state === value)
      await standIn(page, subset, subset.length)
      await openFacets(page, device)
      const query = asked(page, (params) => params.get('state') === value)
      await screenOf(page).getByTestId('facet-panel').getByRole('checkbox', { name: new RegExp(label) }).check()
      await query
      await expectState(page, SCREEN, 'filtered')
      await expect(screenOf(page).getByTestId('filter-chip')).toHaveCount(1)
      await expect(screenOf(page).getByTestId('result-count')).toHaveAttribute('aria-live', 'polite')
      await expect(screenOf(page).getByTestId('result-count')).toContainText(String(subset.length))
      await standIn(page, rows)
      await screenOf(page).getByTestId('filter-chip').getByRole('button').click()
      await expect(screenOf(page).getByTestId('filter-chip')).toHaveCount(0)
      await expectState(page, SCREEN, 'listed')
    })

    test('No result says nothing matches and Clear filters removes every chip', async ({ page }) => {
      await standIn(page)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await stubWork(page, API, { body: listOf([], {}, 0) })
      await openFacets(page, device)
      const [, label] = STATES[0] as [string, string]
      await screenOf(page).getByTestId('facet-panel').getByRole('checkbox', { name: new RegExp(label) }).check()
      await expectState(page, SCREEN, 'no-result')
      if (await isEnglish()) {
        await expect(screenOf(page)).toContainText('Nothing matches these filters')
      }
      await standIn(page)
      await screenOf(page).getByRole('button', { name: /clear filters/i }).click()
      await expect(screenOf(page).getByTestId('filter-chip')).toHaveCount(0)
      await expectState(page, SCREEN, 'listed')
    })

    test('Empty shows no row and a total of 0', async ({ page }) => {
      await stubWork(page, API, { body: listOf([], undefined, 0) })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'empty')
      await expect(tableRows(page)).toHaveCount(0)
      await expect(screenOf(page).getByTestId('kpi-strip')).toContainText('0')
    })

    test('Selected shows the bulk bar once rows are ticked', async ({ page }) => {
      await standIn(page)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await expect(screenOf(page).getByTestId('bulk-bar')).toBeHidden()
      await screenOf(page).getByTestId('row-select').nth(0).check()
      await screenOf(page).getByTestId('row-select').nth(1).check()
      await expectState(page, SCREEN, 'selected')
      await expect(screenOf(page).getByTestId('bulk-bar')).toBeVisible()
    })

    test('Error shows the alert after the retry fails and Retry reloads the list', async ({ page }) => {
      const rows = rowsOf(PAGE_SIZE)
      await stubWork(page, API, { body: listOf(rows, facetsOf(rows), TOTAL), failTimes: 2 })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'error')
      const alert = screenOf(page).getByRole('alert')
      await expect(alert).toBeVisible()
      await alert.getByRole('button', { name: /retry/i }).click()
      await expectState(page, SCREEN, 'listed')
      await expect(tableRows(page)).toHaveCount(PAGE_SIZE)
    })

    test('The saved view Recently changed sends view=recent', async ({ page }) => {
      await standIn(page)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      const query = asked(page, (params) => params.get('view') === 'recent')
      await screenOf(page).getByRole('button', { name: /^View/ }).click()
      await page.getByRole('menuitem', { name: /recently changed/i }).click()
      expect((await query).get('view')).toBe('recent')
    })

    for (const [field, header] of COLUMNS) {
      test(`A click on the ${field} column header sends sort=${field}`, async ({ page }) => {
        await standIn(page)
        await page.goto(ROUTE)
        await expectState(page, SCREEN, 'listed')
        const query = asked(page, (params) => params.get('sort') === field)
        await screenOf(page).getByRole('columnheader', { name: new RegExp(header) }).click()
        expect((await query).get('sort')).toBe(field)
      })
    }

    test('Open > opens the route of the record', async ({ page }) => {
      const rows = rowsOf(PAGE_SIZE)
      await standIn(page, rows)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      const id = (rows[0] as Row).id
      const link = screenOf(page).getByTestId('row-open').first()
      await expect(link).toHaveAttribute('href', `${ROUTE}/${id}`)
      await link.click()
      await expect(page).toHaveURL(new RegExp(`${ROUTE}/${id}$`))
    })

    test('The actions with no endpoint in P1 are shown and disabled', async ({ page }) => {
      await standIn(page)
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      const screen = screenOf(page)
      await expect(screen.getByRole('button', { name: /^(\+ )?New/ })).toBeDisabled()
      await expect(screen.getByRole('button', { name: /^Export/ }).first()).toBeDisabled()
      await expect(screen.getByRole('button', { name: /ask about this list/i })).toBeDisabled()
      await expect(screen.getByRole('button', { name: /^Chart/ })).toBeDisabled()
      await expect(screen.getByRole('textbox', { name: /describe what you want to see/i })).toBeDisabled()
      await screen.getByTestId('row-select').first().check()
      await expect(screen.getByTestId('bulk-bar').getByRole('button', { name: /^Tag/ })).toBeDisabled()
      await expect(screen.getByTestId('bulk-bar').getByRole('button', { name: /^Delete/ })).toBeDisabled()
    })

    test('The list is reached from its menu item of the DevOps agents menu', async ({ page }) => {
      await standIn(page)
      await page.goto('/')
      await page.getByRole('link', { name: MENU, exact: true }).click()
      await expect(page).toHaveURL(new RegExp(`${ROUTE}$`))
      await expectState(page, SCREEN, 'listed')
    })
  })
}

suite('desktop')
suite('phone')
