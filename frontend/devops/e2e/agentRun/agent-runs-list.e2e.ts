import type { Locator, Page, Request } from '@playwright/test'
import { test, expect } from '../fixtures/test'
import { PHONE, expectState, isEnglish, listOf, problem, stubWork } from '../fixtures/work'
import { asPersona } from '../agent-team/support/agentTeam'

// S-F25-L10 Agent runs: the aggregated list of E-F25-10 Agent run, route /agent-runs, for U47 and U48.
// Open > goes to /agent-rights?run=<id> (S-F25-17). GET /v1/agent-runs answers {items, total, facets, totals}.

const SCREEN = 's-f25-l10'
const ROUTE = '/agent-runs'
const API = '/v1/agent-runs'
const MENU_ITEM = 'Agent runs'
const RIGHTS_MENU_ITEM = 'Agent rights'
const PAGE_SIZE = 50
const TOTAL = 120
const COST_TOTAL = '214.00 EUR'
const FACET_FIELD = 'state'
const FACET_VALUE = 'recorded'
const FACET_LABEL = /recorded/i
const COLUMNS = [/Request/i, /State/i, /Cost/i]
const SORTABLE: Array<[string, number]> = [
  ['request', 0],
  ['state', 1],
  ['cost', 2],
]

interface Row {
  id: string
  state: 'recorded'
  readOnly: boolean
  request: number
  cost: number
  workKind: string | null
}

function buildRows(count: number): Row[] {
  return Array.from(
    { length: count },
    (_, index): Row => ({
      id: `run-${index + 1}`,
      state: 'recorded',
      readOnly: false,
      request: 300 + index,
      cost: 1.5 + index / 100,
      workKind: index % 2 === 0 ? 'triage' : null,
    }),
  )
}

function firstPage(): Record<string, unknown> {
  return { ...listOf(buildRows(PAGE_SIZE), { state: { recorded: TOTAL } }, TOTAL), totals: { cost: 214 } }
}

function searchOf(requests: URL[]): URLSearchParams {
  return requests.at(-1)?.searchParams ?? new URLSearchParams()
}

function watch(page: Page): URL[] {
  const requests: URL[] = []
  page.on('request', (request: Request) => {
    const url = new URL(request.url())
    if (url.pathname === API) requests.push(url)
  })
  return requests
}

function rowsOf(page: Page): Locator {
  return page
    .getByTestId(SCREEN)
    .getByRole('row')
    .filter({ has: page.getByTestId('row-open') })
}

async function openFacets(page: Page): Promise<void> {
  if ((page.viewportSize()?.width ?? Number.MAX_SAFE_INTEGER) <= PHONE.width) {
    await page.getByTestId('facet-drawer-button').click()
  }
}

for (const persona of ['U47', 'U48'] as const) {
  test.describe(`S-F25-L10 Agent runs as ${persona}`, () => {
    test.beforeEach(async ({ page }) => {
      await asPersona(page, persona)
    })

    test('is reached from its menu item', async ({ page }) => {
      await stubWork(page, API, { body: firstPage() })
      await page.goto('/')
      await page.getByRole('link', { name: MENU_ITEM }).first().click()
      await expect(page).toHaveURL(new RegExp(`${ROUTE}$`))
      await expectState(page, SCREEN, 'listed')
    })

    test('the menu holds the Agent rights item', async ({ page }) => {
      test.skip(!isEnglish(), 'menu labels are checked in English only')
      await stubWork(page, API, { body: firstPage() })
      await page.goto('/')
      await expect(page.getByRole('link', { name: RIGHTS_MENU_ITEM }).first()).toBeVisible()
    })

    test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
      await stubWork(page, API, { body: firstPage(), delayMs: 1500 })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'loading')
      await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
      await expect(page.getByTestId('kpi-strip')).toBeVisible()
      await expectState(page, SCREEN, 'listed')
      await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
    })

    test('Listed shows 50 rows, the KPI count, the cost total and the amount cells', async ({ page }) => {
      const requests = watch(page)
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
      const strip = page.getByTestId('kpi-strip')
      await expect(strip).toContainText(String(TOTAL))
      await expect(strip).toContainText(COST_TOTAL)
      await expect(page.getByTestId('amount-cell').first()).toHaveText('1.50 EUR')
      await expect(page.getByTestId('list-chart')).toBeVisible()
      await expect(page.getByTestId('state-badge').first()).toHaveAttribute('data-state', 'recorded')
      const first = searchOf(requests)
      expect(first.get('page')).toBe('1')
      expect(first.get('size')).toBe(String(PAGE_SIZE))
    })

    test('Listed shows the columns of the page when the language is English', async ({ page }) => {
      test.skip(!isEnglish(), 'column labels are checked in English only')
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      for (const column of COLUMNS) {
        await expect(page.getByRole('columnheader', { name: column })).toBeVisible()
      }
      await expect(page.getByRole('heading', { name: MENU_ITEM, level: 1 })).toBeVisible()
    })

    test('Filtered sends the facet value and shows the filtered count and cost total', async ({ page }) => {
      const requests = watch(page)
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await stubWork(page, API, {
        body: { ...listOf(buildRows(7), { [FACET_FIELD]: { [FACET_VALUE]: 7 } }, 7), totals: { cost: 12.5 } },
      })
      await openFacets(page)
      await page.getByTestId('facet-panel').getByRole('checkbox', { name: FACET_LABEL }).check()
      await expectState(page, SCREEN, 'filtered')
      expect(searchOf(requests).get(FACET_FIELD)).toBe(FACET_VALUE)
      await expect(page.getByTestId('filter-chip')).toHaveCount(1)
      await expect(page.getByTestId('result-count')).toContainText('7')
      await expect(page.getByTestId('kpi-strip')).toContainText('12.50 EUR')
    })

    test('No result says Nothing matches these filters and Clear filters restores the list', async ({ page }) => {
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await stubWork(page, API, { body: { ...listOf<Row>([], { [FACET_FIELD]: {} }, 0), totals: { cost: 0 } } })
      await openFacets(page)
      await page.getByTestId('facet-panel').getByRole('checkbox', { name: FACET_LABEL }).check()
      await expectState(page, SCREEN, 'no-result')
      if (isEnglish()) await expect(page.getByText('Nothing matches these filters')).toBeVisible()
      await stubWork(page, API, { body: firstPage() })
      await page.getByRole('button', { name: /Clear filters/i }).click()
      await expectState(page, SCREEN, 'listed')
      await expect(page.getByTestId('filter-chip')).toHaveCount(0)
    })

    test('Empty shows no row, no bulk bar and a zero cost total', async ({ page }) => {
      await stubWork(page, API, { body: { ...listOf<Row>([], {}, 0), totals: {} } })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'empty')
      await expect(rowsOf(page)).toHaveCount(0)
      await expect(page.getByTestId('bulk-bar')).toHaveCount(0)
      await expect(page.getByTestId('kpi-strip')).toContainText('0.00 EUR')
    })

    test('Selected shows the bulk bar and goes back to listed when the row is unselected', async ({ page }) => {
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await expect(page.getByTestId('bulk-bar')).toHaveCount(0)
      await page.getByTestId('row-select').first().check()
      await expectState(page, SCREEN, 'selected')
      await expect(page.getByTestId('bulk-bar')).toBeVisible()
      await page.getByTestId('row-select').first().uncheck()
      await expectState(page, SCREEN, 'listed')
    })

    test('Error is retried once, then shows the alert, and Retry loads the list', async ({ page }) => {
      const requests = watch(page)
      await stubWork(page, API, { body: firstPage(), failTimes: 2 })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'error')
      expect(requests.length).toBe(2)
      const alert = page.getByRole('alert')
      await expect(alert).toBeVisible()
      await alert.getByRole('button').click()
      await expectState(page, SCREEN, 'listed')
      await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    })

    test('Error shows the alert for a problem of the API', async ({ page }) => {
      await stubWork(page, API, { status: 500, body: problem(500, 'DEVOPS-LIST-01') })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'error')
      await expect(page.getByRole('alert')).toBeVisible()
    })

    test('The saved view Recently changed sends view=recent', async ({ page }) => {
      test.skip(!isEnglish(), 'view labels are checked in English only')
      const requests = watch(page)
      await stubWork(page, API, { body: firstPage() })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      await page.getByRole('button', { name: /^View/i }).click()
      await page.getByRole('menuitem', { name: /Recently changed/i }).click()
      await expect.poll(() => searchOf(requests).get('view')).toBe('recent')
    })

    for (const [field, position] of SORTABLE) {
      test(`a click on the ${field} header sends sort=${field}, then sort=-${field}`, async ({ page }) => {
        const requests = watch(page)
        await stubWork(page, API, { body: firstPage() })
        await page.goto(ROUTE)
        await expectState(page, SCREEN, 'listed')
        const header = page.getByRole('columnheader').filter({ has: page.getByRole('button') }).nth(position)
        await header.getByRole('button').click()
        await expect.poll(() => searchOf(requests).get('sort')).toBe(field)
        await header.getByRole('button').click()
        await expect.poll(() => searchOf(requests).get('sort')).toBe(`-${field}`)
      })
    }

    test('Open > goes to /agent-rights?run=<id> (S-F25-17 Agent rights)', async ({ page }) => {
      await stubWork(page, API, { body: firstPage() })
      await stubWork(page, '/v1/agent-rights', { body: [] })
      await stubWork(page, '/v1/audit', { body: { entries: [], total: 0, offset: 0, limit: 50 } })
      await page.goto(ROUTE)
      await expectState(page, SCREEN, 'listed')
      const link = rowsOf(page).first().getByTestId('row-open')
      await expect(link).toHaveAttribute('href', '/agent-rights?run=run-1')
      await link.click()
      await expect(page).toHaveURL(/\/agent-rights\?run=run-1$/)
      await expect(page.getByTestId('s-f25-17')).toBeVisible()
    })

    test.describe('on a phone', () => {
      test.use({ viewport: PHONE })

      test('Listed keeps the KPI strip, opens the facets in a drawer and scrolls the table sideways', async ({
        page,
      }) => {
        await stubWork(page, API, { body: firstPage() })
        await page.goto(ROUTE)
        await expectState(page, SCREEN, 'listed')
        await expect(page.getByTestId('kpi-strip')).toContainText(COST_TOTAL)
        await expect(page.getByTestId('facet-panel')).toBeHidden()
        await page.getByTestId('facet-drawer-button').click()
        await expect(page.getByTestId('facet-panel')).toBeVisible()
        await page.keyboard.press('Escape')
        await expect(page.getByTestId('facet-panel')).toBeHidden()
        await expect(page.getByTestId('facet-drawer-button')).toBeFocused()
        const scroller = page.getByTestId(SCREEN).getByRole('table').locator('xpath=..')
        await expect.poll(() => scroller.evaluate((element) => element.scrollWidth > element.clientWidth)).toBe(true)
      })
    })
  })
}
