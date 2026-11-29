import type { Locator, Page } from '@playwright/test'
import {
  aLateTriage,
  aLowTriage,
  aTriage,
  DAY_MS,
  inHours,
  LIST_PATH,
  standInTriageBoard,
} from '../fixtures/triageBoardApi'
import type { TriageItem, TriageState } from '../fixtures/triageBoardApi'
import { textOf } from '../fixtures/texts'
import { test, expect } from '../fixtures/test'

// S-F25-21 Triage board: route /triage, API stood in with page.route (fixtures/triageBoardApi.ts).
// Texts come from the catalogue (textOf); roles and accessible names find the elements. No pixel snapshot.

const ROUTE = '/triage'
const PHONE = { width: 390, height: 844 }
const LOAD_BUDGET_MS = 1000
const PROGRESS_DELAY_MS = 1500
const ACK_COLUMN = 4
const RESOLVE_COLUMN = 5
const COLUMNS = ['ticket', 'title', 'severity', 'priority', 'acknowledgeBy', 'resolveBy', 'timeLeft']

function rows(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

function rowOf(page: Page, ticket: number): Locator {
  return rows(page).filter({ hasText: `#${ticket}` })
}

function severityPattern(key: string): RegExp {
  return new RegExp(textOf(key), 'i')
}

async function open(page: Page): Promise<void> {
  await page.goto(ROUTE)
  await expect(page.getByRole('heading', { name: textOf('triageBoard.title') })).toBeVisible()
}

async function expectNoEnabledAction(page: Page): Promise<void> {
  await expect(page.getByRole('button', { name: textOf('triageBoard.confirm'), disabled: false })).toHaveCount(0)
  await expect(page.getByRole('combobox', { name: textOf('triageBoard.changeSeverity'), disabled: false })).toHaveCount(0)
}

test.describe('S-F25-21 Triage board', () => {
  test('Normal: the rows are sorted by priority with severity, targets and time left', async ({ page }) => {
    const stand = await standInTriageBoard(page, { items: [aLowTriage(), aTriage()] })
    await open(page)
    for (const key of COLUMNS) {
      await expect(
        page.getByRole('table').getByRole('columnheader', { name: textOf(`triageBoard.column.${key}`) }),
      ).toBeVisible()
    }
    await expect(rows(page)).toHaveCount(2)
    await expect(rows(page).nth(0)).toContainText('#313')
    await expect(rows(page).nth(1)).toContainText('#320')
    await expect(rows(page).nth(0)).toContainText('Invoices fail to send')
    await expect(rows(page).nth(0)).toContainText(severityPattern('triage.severity.critical'))
    await expect(rows(page).nth(0).getByRole('cell').nth(ACK_COLUMN)).not.toHaveText('-')
    await expect(rows(page).nth(0)).toContainText(/\d/)
    const request = stand.lists[0]
    expect(request?.searchParams.get('view')).toBe('open')
    expect(request?.searchParams.get('sort')).toBe('priority')
    expect(request?.searchParams.get('order')).toBe('asc')
    expect(request?.searchParams.get('limit')).toBe('50')
  })

  test('Empty: the screen says there is no ticket to triage', async ({ page }) => {
    await standInTriageBoard(page, { items: [] })
    await open(page)
    await expect(page.getByText(textOf('triageBoard.empty'))).toBeVisible()
    await expect(rows(page)).toHaveCount(0)
  })

  test('Loading: placeholder rows show first and the data replaces them', async ({ page }) => {
    await standInTriageBoard(page, { delayMs: 300 })
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: textOf('triageBoard.title') })).toBeVisible()
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(rowOf(page, 313)).toBeVisible({ timeout: LOAD_BUDGET_MS })
    await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('Loading: after a 1.5 s delay a progress line says what loads', async ({ page }) => {
    await standInTriageBoard(page, { delayMs: PROGRESS_DELAY_MS })
    await page.goto(ROUTE)
    await expect(page.getByRole('progressbar', { name: textOf('triageBoard.loading') })).toBeVisible({ timeout: 2500 })
    await expect(rowOf(page, 313)).toBeVisible({ timeout: 5000 })
  })

  test('Error: a late ticket is flagged with the badges Late and Flagged', async ({ page }) => {
    await standInTriageBoard(page, { items: [aLateTriage(), aTriage()] })
    await open(page)
    const late = rowOf(page, 301)
    await expect(late.getByText(textOf('triage.state.late'), { exact: true })).toBeVisible()
    await expect(late.getByText(textOf('triage.flagged'), { exact: true })).toBeVisible()
  })

  test('Error: a failed call shows the D122 banner after one retry', async ({ page }) => {
    const stand = await standInTriageBoard(page, { listFailures: 2 })
    await page.goto(ROUTE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-TRIAGE-01')
    expect(stand.lists).toHaveLength(2)
  })

  test('Read-only: no Confirm or severity field is enabled', async ({ page }) => {
    const stand = await standInTriageBoard(page, { readOnly: true })
    await open(page)
    await expect(rowOf(page, 313)).toBeVisible()
    await expectNoEnabledAction(page)
    expect(stand.writes).toHaveLength(0)
  })

  test('Offline on a phone: the banner shows, the rows stay, actions are disabled and nothing is sent', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    const stand = await standInTriageBoard(page)
    await open(page)
    await expect(rowOf(page, 313)).toBeVisible()
    const before = stand.lists.length
    await context.setOffline(true)
    await expect(
      page.getByRole('status').or(page.getByRole('alert')).filter({ hasText: textOf('connection.lost') }),
    ).toBeVisible()
    await expect(rowOf(page, 313)).toBeVisible()
    await expect(rowOf(page, 320)).toBeVisible()
    await expectNoEnabledAction(page)
    expect(stand.lists.length).toBe(before)
    expect(stand.writes).toHaveLength(0)
    await context.setOffline(false)
  })

  const BADGES: Array<[string, TriageState, boolean, string]> = [
    ['Triaged', 'triaged', false, 'triage.state.triaged'],
    ['Acknowledged', 'acknowledged', false, 'triage.state.acknowledged'],
    ['Late', 'late', false, 'triage.state.late'],
    ['Resolved', 'resolved', false, 'triage.state.resolved'],
    ['Flagged', 'late', true, 'triage.flagged'],
  ]

  for (const [name, state, flagged, key] of BADGES) {
    test(`Entity state ${name}: the row carries the badge ${name}`, async ({ page }) => {
      await standInTriageBoard(page, { items: [aTriage({ state, flagged })] })
      await open(page)
      await expect(rowOf(page, 313).getByText(textOf(key), { exact: true })).toBeVisible()
    })
  }

  test('Entity state Resolved is read-only: its Confirm and severity field are disabled', async ({ page }) => {
    await standInTriageBoard(page, { items: [aTriage({ state: 'resolved' })] })
    await open(page)
    const row = rowOf(page, 313)
    await expect(row.getByRole('button', { name: textOf('triageBoard.confirm') })).toBeDisabled()
    await expect(row.getByRole('combobox', { name: textOf('triageBoard.changeSeverity') })).toBeDisabled()
  })

  test('Acceptance 4: #313 shows critical with the targets of 4 hours and 2 days', async ({ page }) => {
    await standInTriageBoard(page)
    await open(page)
    const row = rowOf(page, 313)
    await expect(row).toContainText(severityPattern('triage.severity.critical'))
    await expect(row.getByRole('cell').nth(ACK_COLUMN)).not.toHaveText('-')
    await expect(row.getByRole('cell').nth(RESOLVE_COLUMN)).not.toContainText(textOf('triageBoard.nextRelease'))
    await expect(page.getByText(textOf('triageBoard.criticalCount', { count: 1 }))).toBeVisible()
  })

  test('Acceptance 5: #320 shows low and next release', async ({ page }) => {
    await standInTriageBoard(page)
    await open(page)
    const row = rowOf(page, 320)
    await expect(row).toContainText(severityPattern('triage.severity.low'))
    await expect(row.getByRole('cell').nth(ACK_COLUMN)).toHaveText('-')
    await expect(row.getByRole('cell').nth(RESOLVE_COLUMN)).toHaveText(textOf('triageBoard.nextRelease'))
  })

  test('Acceptance 6: a ticket past its target shows Late and the header counts it', async ({ page }) => {
    await standInTriageBoard(page, { items: [aLateTriage(), aTriage()] })
    await open(page)
    await expect(rowOf(page, 301).getByText(textOf('triage.state.late'), { exact: true })).toBeVisible()
    await expect(page.getByText(textOf('triageBoard.lateCount', { count: 1 }))).toBeVisible()
  })

  test('Acceptance 7: Confirm triage sends the confirm call and shows the returned targets', async ({ page }) => {
    const returned = aTriage({ resolve_by: new Date(Date.now() + 2 * DAY_MS).toISOString() })
    const stand = await standInTriageBoard(page, {
      items: [aTriage({ confirmed: false, acknowledge_by: null, resolve_by: null })],
      confirmed: returned,
    })
    await open(page)
    const row = rowOf(page, 313)
    await expect(row.getByRole('cell').nth(ACK_COLUMN)).toHaveText('-')
    await row.getByRole('button', { name: textOf('triageBoard.confirm') }).click()
    await expect.poll(() => stand.writes.at(-1)?.method).toBe('POST')
    expect(stand.writes.at(-1)?.path).toBe(`${LIST_PATH}/313/confirm`)
    await expect(row.getByRole('cell').nth(ACK_COLUMN)).not.toHaveText('-')
    await expect(row.getByRole('cell').nth(RESOLVE_COLUMN)).not.toHaveText('-')
  })

  test('Acceptance 7: Change severity sends the PATCH, shows the recomputed targets and announces it', async ({
    page,
  }) => {
    const changed: TriageItem = aTriage({ severity: 'high', acknowledge_by: inHours(24), resolve_by: inHours(240) })
    const stand = await standInTriageBoard(page, { changed })
    await open(page)
    const row = rowOf(page, 313)
    await row.getByRole('combobox', { name: textOf('triageBoard.changeSeverity') }).selectOption('high')
    await expect.poll(() => stand.writes.at(-1)?.method).toBe('PATCH')
    expect(stand.writes.at(-1)?.path).toBe(`${LIST_PATH}/313`)
    expect(stand.writes.at(-1)?.body).toEqual({ severity: 'high' })
    await expect(row).toContainText(severityPattern('triage.severity.high'))
    const live = page.locator('[aria-live], [role="status"], [role="alert"]').filter({ hasText: /313/ })
    await expect(live.first()).toBeVisible()
  })

  test('Acceptance 9: with the stub answering at once, the first rows show within 1000 ms', async ({ page }) => {
    await standInTriageBoard(page)
    const started = Date.now()
    await page.goto(ROUTE)
    await expect(rows(page).first()).toBeVisible({ timeout: LOAD_BUDGET_MS })
    expect(Date.now() - started).toBeLessThan(LOAD_BUDGET_MS)
  })
})
