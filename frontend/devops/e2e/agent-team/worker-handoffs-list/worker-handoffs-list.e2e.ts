import { readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import type { Locator, Page, Request } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { PHONE, asPersona, hold, refuse, serve } from '../support/agentTeam'
import type { Texts } from '../support/texts'
import { listTexts, screenTexts, text } from '../support/texts'
import {
  HANDOFF_NOW,
  HANDOFF_OWNER,
  HANDOFF_PAGE_SIZE,
  buildHandoffs,
  countBy,
  pageOf,
  shortCommit,
} from './worker-handoffs-list.data'
import type { HandoffState, WorkerHandoff } from './worker-handoffs-list.data'

// S-F25-L21 Worker handoffs: the aggregated list of E-F25-21 for U47, route /agent-team/worker-handoffs,
// Open > goes to /agent-team/handoffs/<id> (S-F25-32). The devops service is stood in with page.route
// (support/agentTeam.ts): GET handoffs answers {items, total, page, page_size}.

const ROUTE = '/agent-team/worker-handoffs'
const LIST_API = 'handoffs'
const MOCKUPS = 'docs/specs/04-ux/mockups/src/f25-devops-agents/lists'
const MOCKUP = 's-f25-l21-worker-handoffs-u47-simpleerp-maintainer'
const STATES: HandoffState[] = ['submitted', 'accepted', 'refused', 'blocked', 'integrated', 'abandoned']
const COLUMNS: Array<[string, string]> = [
  ['role', 'columns.role'],
  ['branch', 'columns.branch'],
  ['starting_commit', 'columns.startingCommit'],
  ['commits', 'columns.commits'],
  ['blockers', 'columns.blockers'],
  ['state', 'columns.state'],
]
const VIEWS: Array<[RegExp, string]> = [
  [/^all$/, 'views.all'],
  [/needs[-_]?attention/, 'views.needsAttention'],
  [/recently[-_]?changed/, 'views.recentlyChanged'],
]

function listText(texts: Texts, path: string, values: Record<string, string> = {}): string {
  return text(texts, `agentTeam.list.${path}`, values)
}

function handoffText(texts: Texts, path: string, values: Record<string, string> = {}): string {
  return text(texts, `agentTeam.workerHandoffs.${path}`, values)
}

function escapeRegExp(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /results?$/ })
}

function listRequest(page: Page, accept: (url: URL) => boolean = () => true): Promise<Request> {
  return page.waitForRequest((request) => {
    const url = new URL(request.url())
    return url.pathname.endsWith(`/v1/agent-team/${LIST_API}`) && accept(url)
  })
}

async function openList(page: Page, rows: WorkerHandoff[] = buildHandoffs()): Promise<void> {
  await page.clock.setFixedTime(HANDOFF_NOW)
  await asPersona(page, 'U47')
  await serve(page, LIST_API, pageOf(rows))
  await page.goto(ROUTE)
  await expect(rowsOf(page).first()).toBeVisible()
}

function badgeOf(state: string): string {
  return `badges.${state}`
}

test.describe('S-F25-L21 Worker handoffs', () => {
  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    const l = listTexts()
    await page.clock.setFixedTime(HANDOFF_NOW)
    await asPersona(page, 'U47')
    const release = await hold(page, LIST_API)
    await page.goto(ROUTE)
    await expect(page.getByRole('region', { name: listText(l, 'kpiStrip') })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('region', { name: listText(l, 'facets') })).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    await release(pageOf(buildHandoffs()))
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  test('Listed shows the first 50 handoffs, the KPI strip, the facet counts and the result count', async ({ page }) => {
    const l = listTexts()
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    const request = listRequest(page)
    await openList(page, rows)
    await expect(rowsOf(page)).toHaveCount(HANDOFF_PAGE_SIZE)
    await expect(page.getByRole('heading', { level: 1, name: handoffText(w, 'title') })).toBeVisible()
    await expect(page.getByRole('region', { name: listText(l, 'kpiStrip') })).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(listText(l, 'resultCount', { count: String(HANDOFF_PAGE_SIZE), total: String(rows.length) }))
    expect(new URL((await request).url()).searchParams.get('page_size')).toBe(String(HANDOFF_PAGE_SIZE))
    await expect(page.getByText(listText(l, 'footnote'))).toBeVisible()
  })

  test('Filtered shows the chip with its remove button, the result count and sends the filter', async ({ page }) => {
    const l = listTexts()
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const blocked = rows.filter((row) => row.state === 'blocked')
    await serve(page, `${LIST_API}?state=blocked`, pageOf(blocked))
    const label = handoffText(w, badgeOf('blocked'))
    const request = listRequest(page, (url) => url.searchParams.get('state') === 'blocked')
    await page.getByRole('checkbox', { name: new RegExp(escapeRegExp(label)) }).check()
    await request
    await expect(page.getByRole('button', { name: listText(l, 'removeFilter', { name: label }) })).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(listText(l, 'resultCount', { count: String(blocked.length), total: String(blocked.length) }))
    await expect(rowsOf(page)).toHaveCount(blocked.length)
  })

  test('No result says Nothing matches these filters and Clear filters clears the chips', async ({ page }) => {
    const l = listTexts()
    const w = screenTexts('workerHandoffs')
    await openList(page)
    await serve(page, `${LIST_API}?state=blocked`, pageOf([]))
    const label = handoffText(w, badgeOf('blocked'))
    await page.getByRole('checkbox', { name: new RegExp(escapeRegExp(label)) }).check()
    await expect(page.getByText(listText(l, 'noResult'))).toBeVisible()
    await page.getByRole('button', { name: listText(l, 'clearFilters') }).click()
    await expect(page.getByRole('button', { name: listText(l, 'removeFilter', { name: label }) })).toHaveCount(0)
    await expect(rowsOf(page).first()).toBeVisible()
  })

  test('Empty says there is no worker handoff yet and offers the create action to the maintainer', async ({ page }) => {
    const l = listTexts()
    const w = screenTexts('workerHandoffs')
    await page.clock.setFixedTime(HANDOFF_NOW)
    await asPersona(page, 'U47')
    await serve(page, LIST_API, pageOf([]))
    await page.goto(ROUTE)
    await expect(page.getByText(listText(l, 'empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await expect(page.getByRole('button', { name: handoffText(w, 'actions.new') }).first()).toBeVisible()
  })

  test('Selected shows the bulk bar with the actions allowed on every selected row only', async ({ page }) => {
    const l = listTexts()
    const rows = buildHandoffs()
    await openList(page, rows)
    const bar = page.getByRole('region', { name: listText(l, 'bulkBar') })
    await expect(bar).toBeHidden()
    const submitted = rows.findIndex((row) => row.state === 'submitted')
    const abandoned = rows.findIndex((row) => row.state === 'abandoned')
    await rowsOf(page).nth(submitted).getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    await expect(bar.getByRole('button', { name: listText(l, 'actions.changeState') })).toBeVisible()
    await expect(bar.getByRole('button', { name: listText(l, 'actions.tag') })).toBeVisible()
    await expect(bar.getByRole('button', { name: listText(l, 'actions.export') })).toBeVisible()
    await rowsOf(page).nth(abandoned).getByRole('checkbox').check()
    await expect(bar.getByRole('button', { name: listText(l, 'actions.changeState') })).toHaveCount(0)
    await expect(bar.getByRole('button', { name: listText(l, 'actions.tag') })).toBeVisible()
  })

  test('Error says the query failed and Retry asks again', async ({ page }) => {
    const l = listTexts()
    await page.clock.setFixedTime(HANDOFF_NOW)
    await asPersona(page, 'U47')
    await refuse(page, LIST_API, 'query_failed', {}, { status: 500 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toBeVisible()
    await serve(page, LIST_API, pageOf(buildHandoffs()))
    await page.getByRole('button', { name: listText(l, 'retry') }).click()
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('alert')).toHaveCount(0)
  })

  for (const [field, key] of COLUMNS) {
    test(`the column ${field} is shown and sorting it sends the sort parameter`, async ({ page }) => {
      const w = screenTexts('workerHandoffs')
      await openList(page)
      const header = page.getByRole('columnheader', { name: handoffText(w, key) })
      await expect(header).toBeVisible()
      const request = listRequest(page, (url) => (url.searchParams.get('sort') ?? '').includes(field))
      await header.getByRole('button').click()
      await request
    })
  }

  test('the cells of a row show its role, branch, short commits, blockers and state badge', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const first = rows[0]
    const row = rowsOf(page).first()
    await expect(row).toContainText(first.role)
    await expect(row).toContainText(first.branch)
    await expect(row).toContainText(shortCommit(first.starting_commit))
    await expect(row).toContainText(first.commits.map(shortCommit).join(', '))
    await expect(row).toContainText(first.blockers[0])
    await expect(row.getByText(handoffText(w, badgeOf(first.state)), { exact: true })).toBeVisible()
  })

  for (const state of STATES) {
    test(`the state ${state} is written as a badge in its own words`, async ({ page }) => {
      const w = screenTexts('workerHandoffs')
      const rows = buildHandoffs()
      await openList(page, rows)
      const index = rows.findIndex((row) => row.state === state)
      test.skip(index >= HANDOFF_PAGE_SIZE, 'the state is not on the first page')
      await expect(rowsOf(page).nth(index).getByText(handoffText(w, badgeOf(state)), { exact: true })).toBeVisible()
    })
  }

  test('the Role, Contract and State facets count the visible rows', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const visible = pageOf(rows).items
    const facets = page.getByRole('region', { name: listText(listTexts(), 'facets') })
    for (const key of ['role', 'contract', 'state']) {
      await expect(facets.getByText(handoffText(w, `facets.${key}`), { exact: true })).toBeVisible()
    }
    for (const [role, count] of Object.entries(countBy(visible, 'role'))) {
      await expect(facets.getByRole('checkbox', { name: new RegExp(`${escapeRegExp(role)}.*${count}`) })).toBeVisible()
    }
    for (const [contract, count] of Object.entries(countBy(visible, 'contract'))) {
      await expect(facets.getByRole('checkbox', { name: new RegExp(`${escapeRegExp(contract)}.*${count}`) })).toBeVisible()
    }
    for (const [state, count] of Object.entries(countBy(visible, 'state'))) {
      const label = handoffText(w, badgeOf(state))
      await expect(facets.getByRole('checkbox', { name: new RegExp(`${escapeRegExp(label)}.*${count}`) })).toBeVisible()
    }
  })

  for (const facet of ['role', 'contract'] as const) {
    test(`choosing a ${facet} sends it as a filter parameter and shows its chip`, async ({ page }) => {
      const l = listTexts()
      const rows = buildHandoffs()
      await openList(page, rows)
      const value = rows[0][facet]
      const request = listRequest(page, (url) => url.searchParams.get(facet) !== null)
      await page.getByRole('checkbox', { name: new RegExp(`${escapeRegExp(value)}.*\\d+`) }).check()
      await request
      await expect(page.getByRole('button', { name: listText(l, 'removeFilter', { name: value }) })).toBeVisible()
    })
  }

  for (const [pattern, key] of VIEWS) {
    test(`the saved view ${key} sends its view parameter`, async ({ page }) => {
      const l = listTexts()
      const w = screenTexts('workerHandoffs')
      await openList(page)
      await page.getByRole('button', { name: listText(l, 'view', { name: handoffText(w, 'views.all') }) }).click()
      const request = listRequest(page, (url) => pattern.test(url.searchParams.get('view') ?? ''))
      await page.getByRole('menuitem', { name: handoffText(w, key) }).click()
      await request
    })
  }

  test('the KPI strip counts the visible handoffs, the Blocked ones that need attention and the new ones this month', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const kpi = page.getByRole('region', { name: listText(listTexts(), 'kpiStrip') })
    const month = rows.filter((row) => row.handed_over_at.startsWith('2026-11')).length
    const blocked = rows.filter((row) => row.state === 'blocked').length
    for (const [key, value] of [
      ['kpi.count', rows.length],
      ['kpi.needsAttention', blocked],
      ['kpi.newThisMonth', month],
    ] as const) {
      await expect(kpi).toContainText(new RegExp(`${value}\\s*${escapeRegExp(handoffText(w, key))}`))
    }
  })

  test('a Refused handoff is not counted as needing attention, only a Blocked one is', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const kpi = page.getByRole('region', { name: listText(listTexts(), 'kpiStrip') })
    const refused = rows.filter((row) => row.state === 'refused').length
    const blocked = rows.filter((row) => row.state === 'blocked').length
    expect(refused).not.toBe(blocked)
    await expect(kpi).toContainText(new RegExp(`${blocked}\\s*${escapeRegExp(handoffText(w, 'kpi.needsAttention'))}`))
    await expect(kpi).not.toContainText(new RegExp(`${refused}\\s*${escapeRegExp(handoffText(w, 'kpi.needsAttention'))}`))
  })

  test('the KPI strip is recomputed on the filtered rows', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const blocked = rows.filter((row) => row.state === 'blocked')
    await serve(page, `${LIST_API}?state=blocked`, pageOf(blocked))
    await page.getByRole('checkbox', { name: new RegExp(escapeRegExp(handoffText(w, badgeOf('blocked')))) }).check()
    const kpi = page.getByRole('region', { name: listText(listTexts(), 'kpiStrip') })
    const month = blocked.filter((row) => row.handed_over_at.startsWith('2026-11')).length
    await expect(kpi).toContainText(new RegExp(`${blocked.length}\\s*${escapeRegExp(handoffText(w, 'kpi.count'))}`))
    await expect(kpi).toContainText(new RegExp(`${blocked.length}\\s*${escapeRegExp(handoffText(w, 'kpi.needsAttention'))}`))
    await expect(kpi).toContainText(new RegExp(`${month}\\s*${escapeRegExp(handoffText(w, 'kpi.newThisMonth'))}`))
  })

  test('the default chart counts the handoffs by state', async ({ page }) => {
    const l = listTexts()
    const w = screenTexts('workerHandoffs')
    const rows = buildHandoffs()
    await openList(page, rows)
    const chart = page.getByRole('img', { name: handoffText(w, 'chart.byState') })
    await expect(chart).toBeVisible()
    await expect(page.getByRole('button', { name: listText(l, 'chart') })).toBeVisible()
  })

  test('Open goes to the worker handoff page of the row', async ({ page }) => {
    const l = listTexts()
    const rows = buildHandoffs()
    await openList(page, rows)
    await rowsOf(page).first().getByRole('button', { name: listText(l, 'open') }).click()
    await expect(page).toHaveURL(new RegExp(`/agent-team/handoffs/${escapeRegExp(rows[0].id)}$`))
  })

  test('the hidden field owner is never a column, a facet or a text of the list', async ({ page }) => {
    const w = screenTexts('workerHandoffs')
    await openList(page)
    const headers = await page.getByRole('columnheader').allTextContents()
    for (const [, key] of COLUMNS) {
      expect(headers.map((header) => header.trim())).toContain(handoffText(w, key))
    }
    expect(headers.map((header) => header.trim().toLowerCase())).not.toContain('owner')
    const facets = page.getByRole('region', { name: listText(listTexts(), 'facets') })
    await expect(facets.getByText(/owner/i)).toHaveCount(0)
    await expect(page.getByText(HANDOFF_OWNER)).toHaveCount(0)
  })

  test('the toolbar and the facets are named landmarks', async ({ page }) => {
    const l = listTexts()
    await openList(page)
    await expect(page.getByRole('region', { name: listText(l, 'kpiStrip') })).toBeVisible()
    await expect(page.getByRole('region', { name: listText(l, 'facets') })).toBeVisible()
    await expect(page.getByRole('toolbar', { name: listText(l, 'landmarks.toolbar') })).toBeVisible()
    await expect(page.getByRole('table')).toBeVisible()
  })

  for (const device of ['desktop', 'phone'] as const) {
    test(`the ${device} mock-up shows the same columns, KPI strip and first row`, async ({ page }, info) => {
      const l = listTexts()
      const w = screenTexts('workerHandoffs')
      const root = resolve(dirname(info.file), '../../../../..')
      const html = readFileSync(resolve(root, MOCKUPS, `${MOCKUP}-${device}.html`), 'utf-8')
      const cells = (source: string, tag: string): string[] =>
        [...source.matchAll(new RegExp(`<${tag}[^>]*>(.*?)</${tag}>`, 'gs'))]
          .map((match) => match[1].replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim())
      const headings = cells(html, 'th').filter((heading) => heading !== '')
      const firstRow = cells(html.slice(html.indexOf('<tbody>')), 'td').slice(0, 8).filter((cell) => cell !== '' && !/^Open/.test(cell))
      if (device === 'phone') await page.setViewportSize(PHONE)
      await openList(page)
      const appHeadings = (await page.getByRole('columnheader').allTextContents()).map((heading) => heading.trim()).filter((heading) => heading !== '')
      expect(appHeadings).toEqual(headings)
      const row = rowsOf(page).first()
      for (const value of firstRow) await expect(row).toContainText(value)
      await expect(page.getByRole('region', { name: listText(l, 'kpiStrip') })).toBeVisible()
      await expect(page.getByText(listText(l, 'footnote'))).toBeVisible()
      await expect(page.getByRole('heading', { level: 1, name: handoffText(w, 'title') })).toBeVisible()
    })
  }

  test('on a phone the table scrolls sideways, the facets are a drawer and the KPI strip stays', async ({ page }) => {
    const l = listTexts()
    await page.setViewportSize(PHONE)
    await openList(page)
    const table = page.getByRole('table')
    const scroller = table.locator('xpath=ancestor-or-self::*[contains(@class,"scroll") or @tabindex="0"][1]')
    await expect(scroller.first()).toBeAttached()
    await expect(page.getByRole('columnheader', { name: handoffText(screenTexts('workerHandoffs'), 'columns.state') })).toBeAttached()
    await expect(page.getByRole('region', { name: listText(l, 'kpiStrip') })).toBeVisible()
    const opener = page.getByRole('button', { name: listText(l, 'facets') })
    await expect(page.getByRole('region', { name: listText(l, 'facets') })).toBeHidden()
    await opener.click()
    await expect(page.getByRole('dialog', { name: listText(l, 'facets') })).toBeVisible()
    await page.keyboard.press('Escape')
    await expect(opener).toBeFocused()
  })
})
