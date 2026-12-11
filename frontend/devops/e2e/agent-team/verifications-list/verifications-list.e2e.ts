import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, refuse, serve } from '../support/agentTeam'
import { listTexts, screenTexts, text } from '../support/texts'
import {
  buildRows,
  countBy,
  NEW_COMMIT,
  OLD_COMMIT,
  OWNER,
  PAGE_SIZE,
  pageOf,
  supersededPair,
  TOTAL,
  VERIFICATION_STATES,
} from './verifications-list.data'
import type { VerificationRow, VerificationsPage } from './verifications-list.data'

// S-F25-L22 Verifications: the aggregated list of E-F25-22 for U47, route /agent-team/verifications.
// GET verifications is stood in with page.route as {items, total, page, page_size}.
// Texts are read from agentTeam.verifications.* (screenTexts) and agentTeam.list.* (listTexts), never written here.

const ROUTE = '/agent-team/verifications'
const API = '**/v1/agent-team/verifications**'
const COLUMNS = ['ticket', 'candidateCommit', 'cycle', 'verdict', 'startedAt', 'state'] as const
const SORTS: Array<[string, string]> = [
  ['ticket', 'ticket'],
  ['candidateCommit', 'candidate_commit'],
  ['cycle', 'cycle'],
  ['verdict', 'verdict'],
  ['startedAt', 'started_at'],
  ['state', 'state'],
]
const FACETS = ['ticket', 'verdict', 'state'] as const
const VIEWS: Array<[string, RegExp]> = [
  ['all', /^all$/],
  ['needsAttention', /needs.?attention/],
  ['recentlyChanged', /recently.?changed/],
]

function v(path: string, values?: Record<string, string>): string {
  return text(screenTexts('verifications'), `agentTeam.verifications.${path}`, values)
}

function l(path: string, values?: Record<string, string>): string {
  return text(listTexts(), `agentTeam.list.${path}`, values)
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function resultCountOf(page: Page, count: number, total: number): Locator {
  return page.getByRole('status').filter({ hasText: l('resultCount', { count: String(count), total: String(total) }) })
}

function stateLabel(state: string): string {
  return v(`badges.${state.charAt(0).toLowerCase()}${state.slice(1)}`)
}

function pickFacet(rows: VerificationRow[], facet: (typeof FACETS)[number]): string {
  return String(rows.find((row) => row[facet] !== null)?.[facet])
}

function facetLabel(facet: (typeof FACETS)[number], value: string): string {
  return facet === 'state' ? stateLabel(value) : value
}

// Answers GET verifications as the server would: the facet and view parameters filter the rows.
async function standIn(page: Page, rows: VerificationRow[]): Promise<URL[]> {
  const requests: URL[] = []
  await page.route(API, async (route) => {
    if (route.request().method() !== 'GET') return route.fallback()
    const url = new URL(route.request().url())
    if (url.pathname.endsWith('/verifications') === false) return route.fallback()
    requests.push(url)
    let items = rows
    for (const facet of FACETS) {
      const wanted = url.searchParams.get(facet)
      if (wanted) items = items.filter((row) => String(row[facet]) === wanted)
    }
    const view = url.searchParams.get('view') ?? ''
    if (/needs.?attention/.test(view)) items = items.filter((row) => row.state === 'Blocked')
    const body: VerificationsPage = pageOf(items)
    return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) })
  })
  return requests
}

async function open(page: Page, rows: VerificationRow[] = buildRows()): Promise<URL[]> {
  await asPersona(page, 'U47')
  const requests = await standIn(page, rows)
  await page.goto(ROUTE)
  await expect(rowsOf(page).first()).toBeVisible()
  return requests
}

test.describe('S-F25-L22 Verifications', () => {
  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    await asPersona(page, 'U47')
    const release = await hold(page, 'verifications')
    await page.goto(ROUTE)
    await expect(page.getByRole('region', { name: l('landmarks.kpi') })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('region', { name: l('landmarks.facets') })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    await release(pageOf(buildRows(), TOTAL))
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 verifications, the KPI strip and the result count', async ({ page }) => {
    const rows = buildRows()
    await asPersona(page, 'U47')
    await serve(page, 'verifications', pageOf(rows, TOTAL))
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: v('title') })).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    await expect(page.getByRole('region', { name: l('landmarks.kpi') })).toContainText(String(TOTAL))
    await expect(page.getByRole('region', { name: l('landmarks.facets') })).toBeVisible()
    await expect(page.getByText(l('permissionNote'))).toBeVisible()
    await expect(resultCountOf(page, PAGE_SIZE, TOTAL)).toBeVisible()
  })

  test('Filtered shows the chip with its remove button and the result count', async ({ page }) => {
    const rows = buildRows()
    const requests = await open(page, rows)
    const label = stateLabel('Blocked')
    await page.getByRole('checkbox', { name: new RegExp(label) }).check()
    const expected = rows.filter((row) => row.state === 'Blocked').length
    await expect(rowsOf(page)).toHaveCount(expected)
    await expect(page.getByRole('button', { name: l('removeFilter', { name: label }) })).toBeVisible()
    await expect(resultCountOf(page, expected, expected)).toBeVisible()
    expect(requests.at(-1)?.searchParams.get('state')).toBe('Blocked')
  })

  test('No result says nothing matches and Clear filters brings the rows back', async ({ page }) => {
    await open(page)
    await serve(page, 'verifications?state=Blocked', pageOf([]))
    await page.getByRole('checkbox', { name: new RegExp(stateLabel('Blocked')) }).check()
    await expect(page.getByText(l('noResult'))).toBeVisible()
    await page.getByRole('button', { name: l('clearFilters') }).click()
    await expect(page.getByText(l('noResult'))).toHaveCount(0)
  })

  test('Empty says there is no verification yet and offers New verification', async ({ page }) => {
    await asPersona(page, 'U47')
    await serve(page, 'verifications', pageOf([]))
    await page.goto(ROUTE)
    await expect(page.getByText(v('states.empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await expect(page.getByRole('button', { name: v('actions.new') })).toBeVisible()
  })

  test('Selected shows the bulk bar with the actions allowed on every selected row', async ({ page }) => {
    await open(page, buildRows(8))
    const bar = page.getByRole('region', { name: l('landmarks.bulkBar') })
    await expect(bar).toBeHidden()
    await rowsOf(page).nth(0).getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    for (const action of ['changeState', 'tag', 'export', 'delete']) {
      await expect(bar.getByRole('button', { name: l(`bulk.${action}`) })).toBeVisible()
    }
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    await asPersona(page, 'U47')
    await refuse(page, 'verifications', 'query-failed', {}, { method: 'GET', status: 500 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await serve(page, 'verifications', pageOf(buildRows(3)))
    await page.getByRole('button', { name: l('retry') }).click()
    await expect(rowsOf(page)).toHaveCount(3)
  })

  test('the table lists exactly the six columns of the page', async ({ page }) => {
    await open(page)
    for (const column of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: v(`columns.${column}`) })).toBeVisible()
    }
  })

  for (const [column, field] of SORTS) {
    test(`sorting the column ${column} sends sort ${field}`, async ({ page }) => {
      const requests = await open(page)
      await page.getByRole('columnheader', { name: v(`columns.${column}`) }).getByRole('button').click()
      await expect.poll(() => requests.at(-1)?.searchParams.get('sort') ?? '').toContain(field)
    })
  }

  test('each row shows its ticket, its commit shortened, its cycle, its verdict, its date and its state badge', async ({
    page,
  }) => {
    const rows = buildRows(6)
    await open(page, rows)
    const first = rowsOf(page).first()
    await expect(first).toContainText(rows[0].ticket)
    await expect(first).toContainText(rows[0].candidate_commit.slice(0, 7))
    await expect(first).toContainText(String(rows[0].cycle))
    await expect(first).toContainText(stateLabel(rows[0].state))
    const passed = rowsOf(page).filter({ hasText: stateLabel('Passed') }).first()
    await expect(passed).toContainText('PASS')
  })

  for (const facet of FACETS) {
    test(`the facet ${facet} lists each value with its count and filters on it`, async ({ page }) => {
      const rows = buildRows(12)
      const requests = await open(page, rows)
      const facets = page.getByRole('region', { name: l('landmarks.facets') })
      await expect(facets).toContainText(v(`facets.${facet}`))
      const counts = countBy(rows, facet)
      for (const [value, count] of Object.entries(counts)) {
        if (value === 'null') continue
        await expect(
          facets.getByRole('checkbox', { name: new RegExp(`${facetLabel(facet, value)}.*${count}`) }),
        ).toBeVisible()
      }
      const value = pickFacet(rows, facet)
      await facets.getByRole('checkbox', { name: new RegExp(facetLabel(facet, value)) }).first().check()
      await expect.poll(() => requests.at(-1)?.searchParams.get(facet)).toBe(value)
    })
  }

  test('the state facet lists the six states', async ({ page }) => {
    await open(page, buildRows(12))
    const facets = page.getByRole('region', { name: l('landmarks.facets') })
    for (const state of VERIFICATION_STATES) {
      await expect(facets.getByRole('checkbox', { name: new RegExp(stateLabel(state)) })).toBeVisible()
    }
  })

  for (const [view, pattern] of VIEWS) {
    test(`the saved view ${view} sends its view parameter`, async ({ page }) => {
      const requests = await open(page)
      await page.getByRole('button', { name: /^View:/ }).click()
      await page.getByRole('menuitem', { name: v(`views.${view}`) }).click()
      await expect.poll(() => (requests.at(-1)?.searchParams.get('view') ?? '').toLowerCase()).toMatch(pattern)
    })
  }

  test('the KPI strip counts the rows, the Blocked ones and those started this month', async ({ page }) => {
    const rows = buildRows(12)
    await open(page, rows)
    const kpi = page.getByRole('region', { name: l('landmarks.kpi') })
    const month = new Date().getUTCMonth()
    const thisMonth = rows.filter((row) => new Date(row.started_at).getUTCMonth() === month).length
    await expect(kpi).toContainText(v('kpi.count'))
    await expect(kpi).toContainText(String(rows.length))
    await expect(kpi).toContainText(v('kpi.needsAttention'))
    await expect(kpi).toContainText(String(countBy(rows, 'state')['Blocked']))
    await expect(kpi).toContainText(v('kpi.newThisMonth'))
    await expect(kpi).toContainText(String(thisMonth))
  })

  test('the KPI strip is recomputed on the filtered rows', async ({ page }) => {
    const rows = buildRows(12)
    await open(page, rows)
    await page.getByRole('checkbox', { name: new RegExp(stateLabel('Blocked')) }).check()
    const blocked = rows.filter((row) => row.state === 'Blocked').length
    const kpi = page.getByRole('region', { name: l('landmarks.kpi') })
    await expect(rowsOf(page)).toHaveCount(blocked)
    await expect(kpi).toContainText(String(blocked))
  })

  test('a Passed verification of one commit is Superseded beside the Running one of the new commit', async ({
    page,
  }) => {
    await open(page, supersededPair())
    const old = rowsOf(page).filter({ hasText: OLD_COMMIT.slice(0, 7) })
    const fresh = rowsOf(page).filter({ hasText: NEW_COMMIT.slice(0, 7) })
    await expect(old).toHaveCount(1)
    await expect(fresh).toHaveCount(1)
    await expect(old).toContainText(stateLabel('Superseded'))
    await expect(old).not.toContainText(stateLabel('Passed'))
    await expect(fresh).toContainText(stateLabel('Running'))
    await expect(old).toContainText('#314')
    await expect(fresh).toContainText('#314')
  })

  test('Open goes to the candidate verification of the row', async ({ page }) => {
    await open(page, supersededPair())
    await serve(page, 'verifications/v-new', { item: null, context: {} })
    const link = rowsOf(page)
      .filter({ hasText: NEW_COMMIT.slice(0, 7) })
      .getByRole('link', { name: new RegExp(`^${v('actions.open')}`) })
    await expect(link).toHaveAttribute('href', `${ROUTE}/v-new`)
    await link.click()
    await expect(page).toHaveURL(new RegExp(`${ROUTE}/v-new$`))
  })

  test('the owner, a hidden field, is neither a column, a facet nor shown in a row', async ({ page }) => {
    await open(page, buildRows(12))
    await expect(page.getByRole('columnheader', { name: /owner/i })).toHaveCount(0)
    await expect(page.getByRole('region', { name: l('landmarks.facets') })).not.toContainText(/owner/i)
    await expect(page.getByRole('table')).not.toContainText(OWNER)
    const headers = (await page.getByRole('columnheader').allTextContents()).map((header) => header.toLowerCase())
    const named = headers.map((header) => header.trim()).filter((header) => header !== '')
    for (const column of COLUMNS) expect(named.some((header) => header.includes(v(`columns.${column}`).toLowerCase()))).toBe(true)
  })

  test('the desktop mock-up: title, KPI strip, toolbar, facets, the six columns and the permission note', async ({
    page,
  }) => {
    await open(page, buildRows(12))
    await expect(page.getByRole('heading', { name: v('title') })).toBeVisible()
    await expect(page.getByRole('button', { name: v('actions.new') })).toBeVisible()
    await expect(page.getByRole('region', { name: l('landmarks.kpi') })).toBeVisible()
    const toolbar = page.getByRole('toolbar', { name: l('landmarks.toolbar') })
    for (const control of ['filter', 'chart', 'export', 'askAboutThisList']) {
      await expect(toolbar.getByRole('button', { name: l(`toolbarControls.${control}`) })).toBeVisible()
    }
    await expect(page.getByRole('button', { name: /^View:/ })).toBeVisible()
    await expect(page.getByRole('region', { name: l('landmarks.facets') })).toBeVisible()
    for (const column of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: v(`columns.${column}`) })).toBeVisible()
    }
    await expect(page.getByText(l('permissionNote'))).toBeVisible()
  })

  test.describe('on a phone', () => {
    test.use({ viewport: PHONE })

    test('the phone mock-up: the table scrolls sideways, the KPI strip stays, the facets are a drawer', async ({
      page,
    }) => {
      await open(page, buildRows(12))
      await expect(page.getByRole('region', { name: l('landmarks.kpi') })).toBeVisible()
      await expect(page.getByRole('region', { name: l('landmarks.facets') })).toBeHidden()
      for (const column of COLUMNS) {
        await expect(page.getByRole('columnheader', { name: v(`columns.${column}`) })).toBeAttached()
      }
      const scrolls = await page
        .getByRole('table')
        .evaluate((table) => (table.parentElement?.scrollWidth ?? 0) > (table.parentElement?.clientWidth ?? 0))
      expect(scrolls).toBe(true)
      const button = page.getByRole('button', { name: `${l('filters')} (${l('facets')})` })
      await button.click()
      const drawer = page.getByRole('dialog', { name: l('facets') })
      await expect(drawer).toBeVisible()
      await page.keyboard.press('Escape')
      await expect(drawer).toBeHidden()
      await expect(button).toBeFocused()
    })
  })
})
