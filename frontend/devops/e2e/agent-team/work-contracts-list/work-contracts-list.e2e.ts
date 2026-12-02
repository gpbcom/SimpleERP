import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, refuse, serve } from '../support/agentTeam'
import { listTexts, screenTexts, text } from '../support/texts'
import {
  APPROVER,
  BIG_COUNT,
  buildContracts,
  countBy,
  MOCKUP_COUNT,
  newThisMonth,
  NO_GAP,
  ONE_GAP,
  onlyState,
  OWNER,
  pageOf,
  PAGE_SIZE,
  STATES,
} from './work-contracts-list.data'
import type { WorkContract } from './work-contracts-list.data'

// S-F25-L19 Work contracts: the aggregated list of E-F25-19 for U47, route /agent-team/work-contracts.
// GET /v1/agent-team/contracts answers {items, total, page, page_size} and takes page, page_size, sort, view and one
// parameter per facet (ticket, gaps_and_overlaps, state). Texts come from the keys of workContracts.<lang>.json
// (title, columns.*, facets.*, views.*, kpi.*, badges.*, actions.*) and of list.<lang>.json (agentTeam.list.*).

const ROUTE = '/agent-team/work-contracts'
const API_PATH = '/v1/agent-team/contracts'

function own(path: string, values: Record<string, string> = {}): string {
  return text(screenTexts('workContracts'), `agentTeam.workContracts.${path}`, values)
}

function shared(path: string, values: Record<string, string> = {}): string {
  return text(listTexts(), `agentTeam.list.${path}`, values)
}

const COLUMNS: Array<[string, string, (row: WorkContract) => string]> = [
  ['ticket', 'columns.ticket', (row) => String(row.ticket)],
  ['starting_commit', 'columns.startingCommit', (row) => row.starting_commit.slice(0, 7)],
  ['version', 'columns.version', (row) => String(row.version)],
  ['gaps_and_overlaps', 'columns.gapsAndOverlaps', (row) => row.gaps_and_overlaps],
  ['required_checks', 'columns.requiredChecks', (row) => row.required_checks],
  ['state', 'columns.state', (row) => own(`badges.${row.state}`)],
]
const VIEWS: Array<[string, string]> = [
  ['all', 'views.all'],
  ['needs_attention', 'views.needsAttention'],
  ['recently_changed', 'views.recentlyChanged'],
]

function escaped(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function kpiOf(page: Page): Locator {
  return page.getByRole('region', { name: shared('kpiStrip') })
}

function facetsOf(page: Page): Locator {
  return page.getByRole('region', { name: shared('facets') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /results?$/ })
}

function kpiValue(count: number, labelKey: string): RegExp {
  return new RegExp(`${count}\\s+${escaped(own(labelKey))}`)
}

function listRequests(page: Page): URL[] {
  const urls: URL[] = []
  page.on('request', (request) => {
    const url = new URL(request.url())
    if (url.pathname === API_PATH) urls.push(url)
  })
  return urls
}

async function open(page: Page, rows: WorkContract[]): Promise<void> {
  await serve(page, 'contracts', pageOf(rows))
  await serve(page, 'contracts/wc-0001', { item: null, context: {} })
  await page.goto(ROUTE)
  await expect(rowsOf(page).first()).toBeVisible()
}

test.describe('S-F25-L19 Work contracts', () => {
  test.beforeEach(async ({ page }) => {
    await asPersona(page, 'U47')
  })

  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const release = await hold(page, 'contracts')
    await page.goto(ROUTE)
    await expect(kpiOf(page)).toHaveAttribute('aria-busy', 'true')
    await expect(facetsOf(page)).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    await release(pageOf(rows))
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 contracts of the saved view and asks for a page of 50', async ({ page }) => {
    const rows = buildContracts(BIG_COUNT)
    const requests = listRequests(page)
    await open(page, rows)
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    await expect(page.getByRole('heading', { level: 1, name: own('title') })).toBeVisible()
    await expect(kpiOf(page)).toContainText(kpiValue(BIG_COUNT, 'kpi.count'))
    await expect(resultCountOf(page)).toHaveText(shared('resultCount', { count: String(PAGE_SIZE), total: String(BIG_COUNT) }))
    expect(requests[0]?.searchParams.get('page_size')).toBe(String(PAGE_SIZE))
    expect(requests[0]?.searchParams.get('page')).toBe('1')
  })

  test('Listed shows the KPI strip and the facet counts of the visible rows', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    await expect(kpiOf(page)).toContainText(kpiValue(MOCKUP_COUNT, 'kpi.count'))
    await expect(kpiOf(page)).toContainText(kpiValue(onlyState(rows, 'proposed').length, 'kpi.needsAttention'))
    await expect(kpiOf(page)).toContainText(kpiValue(newThisMonth(rows), 'kpi.newThisMonth'))
    for (const [value, count] of Object.entries(countBy(rows, 'state'))) {
      const label = own(`badges.${value}`)
      await expect(facetsOf(page).getByRole('checkbox', { name: new RegExp(`${escaped(label)}.*${count}`) })).toBeVisible()
    }
  })

  test('Filtered shows the chip with its remove button, the result count and sends the filter', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const proposed = onlyState(rows, 'proposed')
    const requests = listRequests(page)
    await open(page, rows)
    await serve(page, 'contracts?state=proposed', pageOf(proposed))
    const label = own('badges.proposed')
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(escaped(label)) }).check()
    await expect(rowsOf(page)).toHaveCount(proposed.length)
    await expect(
      page.getByRole('button', { name: shared('removeFilter', { name: label }) }),
    ).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(
      shared('resultCount', { count: String(proposed.length), total: String(proposed.length) }),
    )
    expect(requests.at(-1)?.searchParams.get('state')).toBe('proposed')
  })

  test('No result says Nothing matches these filters and Clear filters shows the rows again', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    await serve(page, 'contracts?state=closed', pageOf([]))
    const label = own('badges.closed')
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(escaped(label)) }).check()
    await expect(page.getByText(shared('noResult'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await page.getByRole('button', { name: shared('clearFilters') }).click()
    await expect(rowsOf(page)).toHaveCount(rows.length)
    await expect(page.getByText(shared('noResult'))).toHaveCount(0)
  })

  test('Empty says there is no work contract yet and offers the create action', async ({ page }) => {
    await serve(page, 'contracts', pageOf([]))
    await page.goto(ROUTE)
    await expect(page.getByText(own('empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await expect(page.getByRole('button', { name: own('actions.new') })).toBeVisible()
  })

  test('Selected shows the bulk bar with Change state, Tag and Export on a Proposed row', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    const bar = page.getByRole('region', { name: shared('bulkBar') })
    await expect(bar).toBeHidden()
    await rowsOf(page).filter({ hasText: own('badges.proposed') }).first().getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    for (const key of ['actions.changeState', 'actions.tag', 'actions.export']) {
      await expect(bar.getByRole('button', { name: own(key), disabled: false })).toBeVisible()
    }
  })

  test('Selected offers no Change state when a selected contract is Closed, a final state', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    const bar = page.getByRole('region', { name: shared('bulkBar') })
    await rowsOf(page).filter({ hasText: own('badges.proposed') }).first().getByRole('checkbox').check()
    await rowsOf(page).filter({ hasText: own('badges.closed') }).first().getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    await expect(bar.getByRole('button', { name: own('actions.changeState'), disabled: false })).toHaveCount(0)
    await expect(bar.getByRole('button', { name: own('actions.tag'), disabled: false })).toBeVisible()
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await refuse(page, 'contracts', 'DEVOPS-AGENT-TEAM-01', {}, { method: 'GET', status: 503 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await serve(page, 'contracts', pageOf(rows))
    await page.getByRole('button', { name: shared('retry') }).click()
    await expect(rowsOf(page)).toHaveCount(rows.length)
  })

  for (const [field, headerKey, cell] of COLUMNS) {
    test(`the column ${field} is listed with its header and its value`, async ({ page }) => {
      const rows = buildContracts(MOCKUP_COUNT)
      await open(page, rows)
      const header = page.getByRole('columnheader', { name: own(headerKey) })
      await expect(header).toBeVisible()
      const first = rows[0]
      if (first === undefined) throw new Error('No row built')
      await expect(rowsOf(page).first()).toContainText(cell(first))
    })

    test(`sorting the column ${field} sends sort`, async ({ page }) => {
      const requests = listRequests(page)
      await open(page, buildContracts(MOCKUP_COUNT))
      await page.getByRole('columnheader', { name: own(headerKey) }).getByRole('button').click()
      await expect.poll(() => requests.at(-1)?.searchParams.get('sort') ?? '').toContain(field)
    })
  }

  test('the Ticket facet lists each ticket with its count and filters on ticket', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const requests = listRequests(page)
    await open(page, rows)
    const [ticket, count] = Object.entries(countBy(rows, 'ticket'))[0] ?? ['', 0]
    await expect(facetsOf(page)).toContainText(own('facets.ticket'))
    await serve(page, `contracts?ticket=${ticket}`, pageOf(rows.filter((row) => String(row.ticket) === ticket)))
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(`${ticket}.*${count}`) }).check()
    await expect(rowsOf(page)).toHaveCount(count)
    expect(requests.at(-1)?.searchParams.get('ticket')).toBe(ticket)
  })

  test('the Gaps and overlaps facet lists each value with its count and filters on it', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const requests = listRequests(page)
    await open(page, rows)
    const counts = countBy(rows, 'gaps_and_overlaps')
    await expect(facetsOf(page)).toContainText(own('facets.gapsAndOverlaps'))
    await expect(facetsOf(page).getByRole('checkbox', { name: new RegExp(`${escaped(NO_GAP)}.*${counts[NO_GAP]}`) })).toBeVisible()
    await serve(page, `contracts?gaps_and_overlaps=${encodeURIComponent(ONE_GAP)}`, pageOf(rows.filter((row) => row.gaps_and_overlaps === ONE_GAP)))
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(`${escaped(ONE_GAP)}.*${counts[ONE_GAP]}`) }).check()
    await expect(rowsOf(page)).toHaveCount(counts[ONE_GAP] ?? 0)
    expect(requests.at(-1)?.searchParams.get('gaps_and_overlaps')).toBe(ONE_GAP)
  })

  for (const state of STATES) {
    test(`the State facet filters on ${state}`, async ({ page }) => {
      const rows = buildContracts(MOCKUP_COUNT)
      const requests = listRequests(page)
      await open(page, rows)
      const expected = onlyState(rows, state)
      await expect(facetsOf(page)).toContainText(own('facets.state'))
      await serve(page, `contracts?state=${state}`, pageOf(expected))
      const label = own(`badges.${state}`)
      await facetsOf(page).getByRole('checkbox', { name: new RegExp(`${escaped(label)}.*${expected.length}`) }).check()
      await expect(rowsOf(page)).toHaveCount(expected.length)
      expect(requests.at(-1)?.searchParams.get('state')).toBe(state)
    })
  }

  for (const [id, key] of VIEWS) {
    test(`the saved view ${id} sends its view parameter`, async ({ page }) => {
      const requests = listRequests(page)
      await open(page, buildContracts(MOCKUP_COUNT))
      await page.getByRole('button', { name: /^View:/ }).click()
      await page.getByRole('menuitem', { name: own(key) }).click()
      await expect.poll(() => requests.at(-1)?.searchParams.get('view')).toBe(id)
    })
  }

  test('the KPI count is recomputed on the filtered rows', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const refused = onlyState(rows, 'refused')
    await open(page, rows)
    await expect(kpiOf(page)).toContainText(kpiValue(rows.length, 'kpi.count'))
    await serve(page, 'contracts?state=refused', pageOf(refused))
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(escaped(own('badges.refused'))) }).check()
    await expect(kpiOf(page)).toContainText(kpiValue(refused.length, 'kpi.count'))
  })

  test('the KPI needs attention counts the Proposed rows of the filtered rows', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const approved = onlyState(rows, 'approved')
    await open(page, rows)
    await expect(kpiOf(page)).toContainText(kpiValue(onlyState(rows, 'proposed').length, 'kpi.needsAttention'))
    await serve(page, 'contracts?state=approved', pageOf(approved))
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(escaped(own('badges.approved'))) }).check()
    await expect(kpiOf(page)).toContainText(kpiValue(0, 'kpi.needsAttention'))
  })

  test('the KPI new this month is recomputed on the filtered rows', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    const approved = onlyState(rows, 'approved')
    expect(newThisMonth(approved)).not.toBe(newThisMonth(rows))
    await open(page, rows)
    await expect(kpiOf(page)).toContainText(kpiValue(newThisMonth(rows), 'kpi.newThisMonth'))
    await serve(page, 'contracts?state=approved', pageOf(approved))
    await facetsOf(page).getByRole('checkbox', { name: new RegExp(escaped(own('badges.approved'))) }).check()
    await expect(kpiOf(page)).toContainText(kpiValue(newThisMonth(approved), 'kpi.newThisMonth'))
  })

  test('Open > goes to the work contract page of the row', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    const first = rows[0]
    if (first === undefined) throw new Error('No row built')
    const link = rowsOf(page).first().getByRole('link', { name: shared('open') })
    await expect(link).toHaveAttribute('href', `/agent-team/contracts/${first.id}`)
    await link.click()
    await expect(page).toHaveURL(new RegExp(`/agent-team/contracts/${first.id}$`))
  })

  test('no hidden field is a column, a facet or a value on the page', async ({ page }) => {
    const rows = buildContracts(MOCKUP_COUNT)
    await open(page, rows)
    const headers = (await page.getByRole('columnheader').allTextContents()).map((name) => name.trim()).filter(Boolean)
    const openHeader = shared('open')
    expect(headers.filter((name) => name !== openHeader)).toEqual(COLUMNS.map(([, key]) => own(key)))
    for (const hidden of [/owner/i, /approved by/i]) {
      await expect(page.getByRole('columnheader', { name: hidden })).toHaveCount(0)
      await expect(facetsOf(page).getByText(hidden)).toHaveCount(0)
    }
    await expect(page.getByText(OWNER)).toHaveCount(0)
    await expect(page.getByText(APPROVER)).toHaveCount(0)
  })

  test.describe('mock-up of U47 on a desktop', () => {
    test('the page has the header, the KPI strip, the chart, the toolbar, the facets, the table and the footnote', async ({ page }) => {
      const rows = buildContracts(MOCKUP_COUNT)
      await open(page, rows)
      await expect(page.getByRole('heading', { level: 1, name: own('title') })).toBeVisible()
      await expect(page.getByRole('button', { name: own('actions.new') })).toBeVisible()
      await expect(kpiOf(page)).toContainText(kpiValue(MOCKUP_COUNT, 'kpi.count'))
      await expect(kpiOf(page)).toContainText(kpiValue(3, 'kpi.needsAttention'))
      await expect(kpiOf(page)).toContainText(kpiValue(9, 'kpi.newThisMonth'))
      await expect(kpiOf(page)).toContainText(own('kpi.countByState'))
      const toolbar = page.getByRole('toolbar')
      await expect(toolbar.getByRole('button', { name: /^View:/ })).toBeVisible()
      for (const key of ['filter', 'chart', 'export', 'ask']) {
        await expect(toolbar.getByRole('button', { name: shared(key) })).toBeVisible()
      }
      await expect(facetsOf(page)).toBeVisible()
      for (const [, headerKey] of COLUMNS) {
        await expect(page.getByRole('columnheader', { name: own(headerKey) })).toBeVisible()
      }
      await expect(rowsOf(page)).toHaveCount(MOCKUP_COUNT)
      await expect(resultCountOf(page)).toHaveText(shared('resultCount', { count: String(MOCKUP_COUNT), total: String(MOCKUP_COUNT) }))
      await expect(page.getByText(shared('footnote'))).toBeVisible()
    })

    test('the chart counts the contracts by state like the mock-up', async ({ page }) => {
      const rows = buildContracts(MOCKUP_COUNT)
      await open(page, rows)
      const counts = countBy(rows, 'state')
      for (const state of STATES) {
        await expect(kpiOf(page)).toContainText(
          new RegExp(`${escaped(own(`badges.${state}`))}\\s*${counts[state]}|${counts[state]}\\s*${escaped(own(`badges.${state}`))}`),
        )
      }
    })
  })

  test.describe('mock-up of U47 on a phone', () => {
    test.use({ viewport: PHONE })

    test('the KPI strip stays, the table keeps its columns and scrolls sideways', async ({ page }) => {
      const rows = buildContracts(MOCKUP_COUNT)
      await open(page, rows)
      await expect(kpiOf(page)).toBeVisible()
      await expect(kpiOf(page)).toContainText(kpiValue(MOCKUP_COUNT, 'kpi.count'))
      await expect(kpiOf(page)).toContainText(kpiValue(3, 'kpi.needsAttention'))
      for (const [, headerKey] of COLUMNS) {
        await expect(page.getByRole('columnheader', { name: own(headerKey) })).toBeAttached()
      }
      const scrolls = await page.getByRole('table').evaluate((table) => {
        for (let node: Element | null = table; node !== null; node = node.parentElement) {
          const overflow = getComputedStyle(node).overflowX
          if ((overflow === 'auto' || overflow === 'scroll') && node.scrollWidth > node.clientWidth) return true
        }
        return false
      })
      expect(scrolls).toBe(true)
      await expect(page.getByText(shared('footnote'))).toBeVisible()
    })

    test('the facet panel is a drawer that gives the focus back to its button', async ({ page }) => {
      await open(page, buildContracts(MOCKUP_COUNT))
      await expect(page.getByRole('button', { name: /^View:/ })).toBeVisible()
      await expect(facetsOf(page)).toBeHidden()
      const button = page.getByRole('button', { name: shared('facets') })
      await button.click()
      const drawer = page.getByRole('dialog', { name: shared('facets') })
      await expect(drawer).toBeVisible()
      await expect(drawer).toContainText(own('facets.state'))
      await page.keyboard.press('Escape')
      await expect(drawer).toBeHidden()
      await expect(button).toBeFocused()
    })
  })
})
