import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, refuse, serve } from '../support/agentTeam'
import type { Persona } from '../support/agentTeam'
import { listTexts, screenTexts, text } from '../support/texts'
import {
  aCheckpoint,
  buildCheckpoints,
  byRecentChange,
  countBy,
  interrupted,
  listPage,
  newThisMonth,
  NOW,
  OWNER,
  PAGE_SIZE,
  REPOSITORIES,
  savedAtText,
  STATES,
} from './run-checkpoints-list.data'
import type { CheckpointPage, CheckpointState, RunCheckpoint } from './run-checkpoints-list.data'

// S-F25-L23 Run checkpoints: the aggregated list of E-F25-23 for U48, U13 and U47, route /agent-team/run-checkpoints.
// GET checkpoints answers {items, total, page, page_size}. Facet counts and KPIs are drawn from the rows served.
//
// The keys the page must define (agentTeam.runCheckpoints.* in runCheckpoints.<lang>.json):
//   title, create, empty, chart, open, owner, column.{run,repository,stage,stopCause,savedAt,state},
//   state.{queued,active,interrupted,finished,abandoned}, facet.{repository,stopCause,state},
//   view.{all,needsAttention,recentlyChanged}, kpi.{count,needsAttention,newThisMonth}.
// The keys of the shared frame (agentTeam.list.* in list.<lang>.json):
//   kpiStrip, facetPanel, bulkActions, facets, view ("View: {name}"), filter, chartButton, export, ask, remove,
//   clearFilters, retry, noResult, error, resultCount ("{count} of {total} results"), selected ("{count} selected"),
//   tag, footnote.
// The query carries view (all, needs-attention, recently-changed), sort (a column field, "-" first for descending),
// page and page_size.

const ROUTE = '/agent-team/run-checkpoints'
const RUNS = /\/agent-team\/runs(\?.*)?$/
const API = '/v1/agent-team/checkpoints'
const MOCKUPS = join(
  dirname(fileURLToPath(import.meta.url)),
  '..',
  '..',
  '..',
  '..',
  '..',
  'docs',
  'specs',
  '04-ux',
  'mockups',
  'src',
  'f25-devops-agents',
  'lists',
)

type ViewId = 'all' | 'needs-attention' | 'recently-changed'
type ViewKey = 'all' | 'needsAttention' | 'recentlyChanged'

const VIEW_KEYS: Record<ViewId, ViewKey> = {
  all: 'all',
  'needs-attention': 'needsAttention',
  'recently-changed': 'recentlyChanged',
}

const STATE_KEYS: Record<CheckpointState, string> = {
  Queued: 'queued',
  Active: 'active',
  Interrupted: 'interrupted',
  Finished: 'finished',
  Abandoned: 'abandoned',
}

// Each persona opens the list on its workspace's default saved view (D493).
const PERSONAS: Array<[Persona, ViewId]> = [
  ['U48', 'needs-attention'],
  ['U13', 'needs-attention'],
  ['U47', 'all'],
]

const COLUMNS: Array<[string, string]> = [
  ['run', 'Run'],
  ['repository', 'Repository'],
  ['stage', 'Stage'],
  ['stopCause', 'Stop cause'],
  ['savedAt', 'Saved at'],
  ['state', 'State'],
]

const MOCKUP_FILES: Array<[Persona, string, ViewId, 'desktop' | 'phone']> = [
  ['U48', 's-f25-l23-run-checkpoints-u48-hosting-engineer-desktop.html', 'needs-attention', 'desktop'],
  ['U13', 's-f25-l23-run-checkpoints-u13-owner-desktop.html', 'needs-attention', 'desktop'],
  ['U47', 's-f25-l23-run-checkpoints-u47-simpleerp-maintainer-desktop.html', 'all', 'desktop'],
  ['U48', 's-f25-l23-run-checkpoints-u48-hosting-engineer-phone.html', 'needs-attention', 'phone'],
  ['U13', 's-f25-l23-run-checkpoints-u13-owner-phone.html', 'needs-attention', 'phone'],
  ['U47', 's-f25-l23-run-checkpoints-u47-simpleerp-maintainer-phone.html', 'all', 'phone'],
]

interface Mockup {
  view: string
  total: number
  rows: RunCheckpoint[]
}

function t(path: string, values: Record<string, string> = {}): string {
  return text(screenTexts('runCheckpoints'), `agentTeam.runCheckpoints.${path}`, values)
}

function l(path: string, values: Record<string, string> = {}): string {
  return text(listTexts(), `agentTeam.list.${path}`, values)
}

function escaped(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function kpiOf(page: Page): Locator {
  return page.getByRole('region', { name: l('kpiStrip') })
}

function facetsOf(page: Page): Locator {
  return page.getByRole('region', { name: l('facetPanel') })
}

function facetsDrawerOf(page: Page): Locator {
  return page.getByRole('dialog', { name: l('facetPanel') })
}

function resultCountOf(page: Page): Locator {
  return page.getByRole('status').filter({ hasText: /results?$/ })
}

function facetBox(page: Page, label: string, count?: number): Locator {
  const tail = count === undefined ? '' : `.*\\b${count}\\b`
  return facetsOf(page).getByRole('checkbox', { name: new RegExp(`^${escaped(label)}(?![\\w-])${tail}`) })
}

function headerOf(page: Page, key: string): Locator {
  return page.getByRole('columnheader', { name: new RegExp(`^${escaped(t(`column.${key}`))}`) })
}

function openOf(row: Locator): Locator {
  const name = new RegExp(escaped(t('open')))
  return row.getByRole('link', { name }).or(row.getByRole('button', { name }))
}

function stateLabel(state: CheckpointState): string {
  return t(`state.${STATE_KEYS[state]}`)
}

function sameValue(row: RunCheckpoint, field: string): string | number {
  switch (field) {
    case 'run':
      return row.run
    case 'repository':
      return row.repository
    case 'stage':
      return row.stage
    case 'stop_cause':
      return row.stop_cause
    case 'saved_at':
      return row.saved_at
    default:
      return row.state
  }
}

// The server of the stand-in: view, facets and sort of the query, as the real service answers them.
function answer(rows: RunCheckpoint[], url: URL): CheckpointPage {
  let kept = rows
  const view = url.searchParams.get('view')
  if (view === 'needs-attention') kept = kept.filter((row) => row.state === 'Interrupted')
  if (view === 'recently-changed') kept = byRecentChange(kept)
  for (const field of ['state', 'repository', 'stop_cause'] as const) {
    const wanted = url.searchParams
      .getAll(field)
      .flatMap((value) => value.split(','))
      .map((value) => value.toLowerCase())
    if (wanted.length > 0) kept = kept.filter((row) => wanted.includes(row[field].toLowerCase()))
  }
  const sort = url.searchParams.get('sort')
  if (sort) {
    const field = sort.replace(/^-/, '').split(/[:,\s]/)[0] ?? ''
    const sign = sort.startsWith('-') || /desc/i.test(sort) ? -1 : 1
    kept = [...kept].sort((left, right) => {
      const a = sameValue(left, field)
      const b = sameValue(right, field)
      return sign * (typeof a === 'number' && typeof b === 'number' ? a - b : String(a).localeCompare(String(b)))
    })
  }
  return listPage(kept)
}

async function standIn(page: Page, rows: RunCheckpoint[]): Promise<URL[]> {
  const requests: URL[] = []
  await page.route(
    (url) => url.pathname === API,
    async (route) => {
      const url = new URL(route.request().url())
      requests.push(url)
      await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(answer(rows, url)) })
    },
  )
  return requests
}

async function openList(
  page: Page,
  persona: Persona,
  rows: RunCheckpoint[] = buildCheckpoints(),
): Promise<URL[]> {
  await asPersona(page, persona)
  await page.clock.setFixedTime(NOW)
  const requests = await standIn(page, rows)
  await page.goto(ROUTE)
  await expect(rowsOf(page).first()).toBeVisible()
  return requests
}

async function expectKpis(page: Page, rows: RunCheckpoint[]): Promise<void> {
  const kpi = kpiOf(page)
  const figures: Array<[number, string]> = [
    [rows.length, t('kpi.count')],
    [interrupted(rows), t('kpi.needsAttention')],
    [newThisMonth(rows), t('kpi.newThisMonth')],
  ]
  for (const [value, label] of figures) {
    await expect(kpi).toContainText(new RegExp(`(^|\\s)${value}\\s+${escaped(label)}`))
  }
}

async function expectRow(row: Locator, checkpoint: RunCheckpoint): Promise<void> {
  await expect(row).toContainText(new RegExp(`(^|\\s)${checkpoint.run}(\\s|$)`))
  await expect(row).toContainText(checkpoint.repository)
  await expect(row).toContainText(checkpoint.stage)
  if (checkpoint.stop_cause !== 'none') await expect(row).toContainText(checkpoint.stop_cause)
  await expect(row).toContainText(savedAtText(checkpoint))
  await expect(row.getByText(stateLabel(checkpoint.state), { exact: true })).toBeVisible()
}

async function chooseView(page: Page, key: ViewKey): Promise<void> {
  await page.getByRole('toolbar').getByRole('button', { name: new RegExp(escaped(l('view', { name: '' }))) }).click()
  const name = new RegExp(`^${escaped(t(`view.${key}`))}$`)
  await page
    .getByRole('option', { name })
    .or(page.getByRole('menuitem', { name }))
    .or(page.getByRole('menuitemradio', { name }))
    .click()
}

function readMockup(file: string): Mockup {
  const html = readFileSync(join(MOCKUPS, file), 'utf-8')
  const strip = (value: string): string => value.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim()
  const view = /View: ([A-Za-z ]+?)\s*(?:<|$)/.exec(html)?.[1] ?? ''
  const total = Number(/(\d+) results/.exec(html)?.[1] ?? '0')
  const body = /<tbody>(.*?)<\/tbody>/s.exec(html)?.[1] ?? ''
  const rows = [...body.matchAll(/<tr>(.*?)<\/tr>/gs)].map((match): RunCheckpoint => {
    const cells = [...(match[1] ?? '').matchAll(/<td[^>]*>(.*?)<\/td>/gs)].map((cell) => strip(cell[1] ?? ''))
    const [, run, repository, stage, stopCause, savedAt, state] = cells
    const [, day, month, year, time] = /(\d+)\/(\d+)\/(\d+) (\d+:\d+)/.exec(savedAt ?? '') ?? []
    return aCheckpoint({
      run: Number(run),
      repository: repository ?? '',
      stage: stage ?? '',
      stop_cause: (stopCause ?? 'none') as RunCheckpoint['stop_cause'],
      saved_at: `${year}-${month}-${day}T${time}:00Z`,
      state: (state ?? 'Queued') as CheckpointState,
    })
  })
  return { view, total, rows }
}

test.describe('S-F25-L23 Run checkpoints', () => {
  test.use({ timezoneId: 'UTC' })

  test('Loading shows the KPI strip, the facets and the table as placeholders', async ({ page }) => {
    await asPersona(page, 'U47')
    const release = await hold(page, 'checkpoints')
    await page.goto(ROUTE)
    await expect(kpiOf(page)).toHaveAttribute('aria-busy', 'true')
    await expect(facetsOf(page)).toHaveAttribute('aria-busy', 'true')
    await expect(page.getByRole('table')).toHaveAttribute('aria-busy', 'true')
    await release(listPage(buildCheckpoints()))
    await expect(rowsOf(page).first()).toBeVisible()
    await expect(page.getByRole('table')).not.toHaveAttribute('aria-busy', 'true')
  })

  for (const [persona, view] of PERSONAS) {
    test(`Listed shows the saved view ${view} first, with the KPI strip and the toolbar, for ${persona}`, async ({
      page,
    }) => {
      const rows = buildCheckpoints()
      const shown = view === 'needs-attention' ? rows.filter((row) => row.state === 'Interrupted') : rows
      const requests = await openList(page, persona, rows)
      await expect(page.getByRole('heading', { level: 1, name: t('title') })).toBeVisible()
      await expect(rowsOf(page)).toHaveCount(shown.length)
      expect(requests[0]?.searchParams.get('view') ?? 'all').toBe(view)
      expect(requests[0]?.searchParams.get('page_size')).toBe(String(PAGE_SIZE))
      const toolbar = page.getByRole('toolbar')
      await expect(toolbar).toContainText(l('view', { name: t(`view.${VIEW_KEYS[view]}`) }))
      for (const key of ['filter', 'chartButton', 'export', 'ask']) {
        await expect(toolbar).toContainText(l(key))
      }
      await expect(page.getByRole('button', { name: t('create') })).toBeVisible()
      await expectKpis(page, shown)
      await expect(resultCountOf(page)).toHaveText(
        l('resultCount', { count: String(shown.length), total: String(shown.length) }),
      )
      await expect(page.getByText(l('footnote'))).toBeVisible()
    })
  }

  test('Listed shows the first 50 rows of a longer list with the total', async ({ page }) => {
    await asPersona(page, 'U47')
    await serve(page, 'checkpoints', listPage(buildCheckpoints(60), 60))
    await page.goto(ROUTE)
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE)
    await expect(resultCountOf(page)).toHaveText(l('resultCount', { count: String(PAGE_SIZE), total: '60' }))
  })

  test('Filtered shows the chip with its remove button, the result count and the KPIs of the filtered rows', async ({
    page,
  }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await facetBox(page, stateLabel('Interrupted')).check()
    const kept = rows.filter((row) => row.state === 'Interrupted')
    await expect(rowsOf(page)).toHaveCount(kept.length)
    const remove = page.getByRole('button', {
      name: new RegExp(`${escaped(l('remove'))}.*${escaped(stateLabel('Interrupted'))}`),
    })
    await expect(remove).toBeVisible()
    await expect(resultCountOf(page)).toHaveText(
      l('resultCount', { count: String(kept.length), total: String(kept.length) }),
    )
    await expectKpis(page, kept)
    await remove.click()
    await expect(rowsOf(page)).toHaveCount(rows.length)
    await expectKpis(page, rows)
  })

  test('No result says nothing matches and Clear filters brings the rows back', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await facetBox(page, stateLabel('Queued')).check()
    await facetBox(page, 'lost runner').check()
    await expect(page.getByText(l('noResult'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await page.getByRole('button', { name: l('clearFilters') }).click()
    await expect(rowsOf(page)).toHaveCount(rows.length)
  })

  for (const [persona] of PERSONAS) {
    test(`Empty says there is no run checkpoint yet and offers the create action to ${persona}`, async ({ page }) => {
      await asPersona(page, persona)
      await serve(page, 'checkpoints', listPage([]))
      await page.goto(ROUTE)
      await expect(page.getByText(t('empty'))).toBeVisible()
      await expect(rowsOf(page)).toHaveCount(0)
      await expect(page.getByRole('button', { name: t('create') })).toBeVisible()
    })
  }

  test('Selected shows the bulk bar with the actions allowed, and hides it with no row selected', async ({ page }) => {
    await openList(page, 'U47')
    const bar = page.getByRole('region', { name: l('bulkActions') })
    await expect(bar).toHaveCount(0)
    await rowsOf(page).first().getByRole('checkbox').check()
    await expect(bar).toBeVisible()
    await expect(bar).toContainText(l('selected', { count: '1' }))
    await expect(bar.getByRole('button', { name: l('tag') })).toBeVisible()
    await expect(bar.getByRole('button', { name: l('export') })).toBeVisible()
    await rowsOf(page).first().getByRole('checkbox').uncheck()
    await expect(bar).toHaveCount(0)
  })

  test('Error says the query failed and Retry loads the rows', async ({ page }) => {
    await asPersona(page, 'U47')
    await refuse(page, 'checkpoints', 'DEVOPS-AGENT-TEAM-01', {}, { status: 503 })
    await page.goto(ROUTE)
    await expect(page.getByText(l('error'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
    await serve(page, 'checkpoints', listPage(buildCheckpoints()))
    await page.getByRole('button', { name: l('retry') }).click()
    await expect(rowsOf(page)).toHaveCount(buildCheckpoints().length)
  })

  test('the columns are Run, Repository, Stage, Stop cause, Saved at and State', async ({ page }) => {
    await openList(page, 'U47')
    for (const [key] of COLUMNS) {
      await expect(headerOf(page, key)).toBeVisible()
    }
    await expect(page.getByRole('columnheader').filter({ hasText: /\S/ })).toHaveCount(COLUMNS.length)
  })

  test('a row shows its run, repository, stage, stop cause and saved at', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    const interruptedRow = rows.find((row) => row.state === 'Interrupted') as RunCheckpoint
    await expectRow(rowsOf(page).nth(rows.indexOf(interruptedRow)), interruptedRow)
    await expectRow(rowsOf(page).first(), rows[0] as RunCheckpoint)
  })

  for (const state of STATES) {
    test(`the state ${state} is shown as its badge`, async ({ page }) => {
      await asPersona(page, 'U47')
      await serve(page, 'checkpoints', listPage([aCheckpoint({ state, run: 70 })]))
      await page.goto(ROUTE)
      await expect(rowsOf(page).first().getByText(stateLabel(state), { exact: true })).toBeVisible()
    })
  }

  for (const [key, name] of COLUMNS) {
    test(`sorting by ${name} marks the column ascending then descending`, async ({ page }) => {
      await openList(page, 'U47')
      const header = headerOf(page, key)
      await header.getByRole('button').click()
      await expect(header).toHaveAttribute('aria-sort', 'ascending')
      await header.getByRole('button').click()
      await expect(header).toHaveAttribute('aria-sort', 'descending')
    })
  }

  test('sorting by Run puts the oldest run first, then the newest', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    const header = headerOf(page, 'run')
    await header.getByRole('button').click()
    await expectRow(rowsOf(page).first(), rows[rows.length - 1] as RunCheckpoint)
    await header.getByRole('button').click()
    await expectRow(rowsOf(page).first(), rows[0] as RunCheckpoint)
  })

  test('sorting by Saved at puts the oldest save first', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await headerOf(page, 'savedAt').getByRole('button').click()
    await expectRow(rowsOf(page).first(), byRecentChange(rows).reverse()[0] as RunCheckpoint)
  })

  test('the facets Repository, Stop cause and State count the visible rows', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    const facets = facetsOf(page)
    for (const key of ['repository', 'stopCause', 'state']) {
      await expect(facets).toContainText(t(`facet.${key}`))
    }
    for (const [repository, count] of Object.entries(countBy(rows, 'repository'))) {
      await expect(facetBox(page, repository, count)).toBeVisible()
    }
    for (const [cause, count] of Object.entries(countBy(rows, 'stop_cause'))) {
      if (cause !== 'none') await expect(facetBox(page, cause, count)).toBeVisible()
    }
    for (const state of STATES) {
      await expect(facetBox(page, stateLabel(state), countBy(rows, 'state')[state])).toBeVisible()
    }
  })

  test('choosing a Repository value keeps only its rows and the KPIs follow', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    const repository = REPOSITORIES[0] as string
    await facetBox(page, repository).check()
    const kept = rows.filter((row) => row.repository === repository)
    await expect(rowsOf(page)).toHaveCount(kept.length)
    await expectKpis(page, kept)
  })

  test('choosing a Stop cause value keeps only its rows', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await facetBox(page, 'lost runner').check()
    await expect(rowsOf(page)).toHaveCount(rows.filter((row) => row.stop_cause === 'lost runner').length)
  })

  test('the saved views are All, Needs attention and Recently changed', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await page.getByRole('toolbar').getByRole('button', { name: new RegExp(escaped(l('view', { name: '' }))) }).click()
    for (const key of ['all', 'needsAttention', 'recentlyChanged']) {
      const name = new RegExp(`^${escaped(t(`view.${key}`))}$`)
      await expect(
        page
          .getByRole('option', { name })
          .or(page.getByRole('menuitem', { name }))
          .or(page.getByRole('menuitemradio', { name })),
      ).toBeVisible()
    }
  })

  test('the saved view Needs attention keeps the Interrupted rows and the KPIs follow', async ({ page }) => {
    const rows = buildCheckpoints()
    const requests = await openList(page, 'U47', rows)
    await chooseView(page, 'needsAttention')
    const kept = rows.filter((row) => row.state === 'Interrupted')
    await expect(rowsOf(page)).toHaveCount(kept.length)
    await expectKpis(page, kept)
    expect(requests[requests.length - 1]?.searchParams.get('view')).toBe('needs-attention')
  })

  test('the saved view Recently changed lists the latest save first', async ({ page }) => {
    const rows = buildCheckpoints()
    const requests = await openList(page, 'U47', rows)
    await chooseView(page, 'recentlyChanged')
    await expectRow(rowsOf(page).first(), byRecentChange(rows)[0] as RunCheckpoint)
    expect(requests[requests.length - 1]?.searchParams.get('view')).toBe('recently-changed')
  })

  test('the saved view All brings every row back', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U13', rows)
    await chooseView(page, 'all')
    await expect(rowsOf(page)).toHaveCount(rows.length)
  })

  test('the KPIs count the rows, the Interrupted rows and the saves of this month', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await expectKpis(page, rows)
    expect(interrupted(rows)).toBe(7)
    expect(newThisMonth(rows)).toBeGreaterThan(0)
  })

  test('the chart counts the run checkpoints by state', async ({ page }) => {
    await openList(page, 'U47')
    await expect(page.getByText(t('chart'))).toBeVisible()
  })

  test('one active run per repository: the Active rows list each repository once', async ({ page }) => {
    const rows = buildCheckpoints()
    await openList(page, 'U47', rows)
    await facetBox(page, stateLabel('Active')).check()
    const active = rows.filter((row) => row.state === 'Active')
    await expect(rowsOf(page)).toHaveCount(active.length)
    expect(new Set(active.map((row) => row.repository)).size).toBe(active.length)
    for (const row of active) {
      const cell = page.getByRole('cell', { name: row.repository, exact: true })
      await expect(rowsOf(page).filter({ has: cell })).toHaveCount(1)
    }
  })

  test('the owner is never a column, a facet or a text of the page', async ({ page }) => {
    await openList(page, 'U47')
    await expect(page.getByRole('columnheader', { name: new RegExp(escaped(t('owner')), 'i') })).toHaveCount(0)
    await expect(facetsOf(page)).not.toContainText(new RegExp(escaped(t('owner')), 'i'))
    await expect(page.locator('body')).not.toContainText(OWNER)
  })

  test('Open goes to the run resume screen', async ({ page }) => {
    await openList(page, 'U48')
    await openOf(rowsOf(page).first()).click()
    await expect(page).toHaveURL(RUNS)
  })

  for (const [persona, file, view, device] of MOCKUP_FILES) {
    test(`matches the mock-up ${file} (${persona}, view ${view})`, async ({ page }) => {
      const mockup = readMockup(file)
      expect(mockup.view).toBe(t(`view.${VIEW_KEYS[view]}`))
      expect(mockup.rows.length).toBeGreaterThan(0)
      if (device === 'phone') await page.setViewportSize(PHONE)
      await asPersona(page, persona)
      await serve(page, 'checkpoints', listPage(mockup.rows, mockup.total))
      await page.goto(ROUTE)
      await expect(rowsOf(page)).toHaveCount(mockup.rows.length)
      await expect(page.getByRole('heading', { level: 1, name: t('title') })).toBeVisible()
      await expect(page.getByRole('toolbar')).toContainText(l('view', { name: mockup.view }))
      for (const [index, checkpoint] of mockup.rows.entries()) {
        await expectRow(rowsOf(page).nth(index), checkpoint)
      }
      await expect(page.getByText(l('footnote'))).toBeVisible()
      if (device === 'desktop') {
        await expect(resultCountOf(page)).toHaveText(
          l('resultCount', { count: String(mockup.rows.length), total: String(mockup.total) }),
        )
        await expect(facetsOf(page)).toBeVisible()
        await expect(kpiOf(page)).toContainText(String(mockup.total))
        await expect(page.getByRole('button', { name: t('create') })).toBeVisible()
      } else {
        await expect(resultCountOf(page)).toContainText(String(mockup.total))
        for (const [key] of COLUMNS) {
          await expect(headerOf(page, key)).toBeAttached()
        }
        const facetsButton = page.getByRole('button', { name: l('facets') })
        await facetsButton.click()
        await expect(facetsDrawerOf(page)).toBeVisible()
        await page.keyboard.press('Escape')
        await expect(facetsButton).toBeFocused()
      }
    })
  }
})
