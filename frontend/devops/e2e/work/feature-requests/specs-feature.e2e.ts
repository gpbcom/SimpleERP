import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-07 SPECS feature, the maintainer's screen (U47): route /specs-features/<id>, GET /v1/specs-features/<id>.

const FEATURE = 31
const ROUTE = `/specs-features/${FEATURE}`
const API = `/v1/specs-features/${FEATURE}`

type BoardStatus = 'Backlog' | 'Ready'

function aTicket(id: number, approvalLabel: boolean, boardStatus: BoardStatus): Record<string, unknown> {
  return {
    id,
    state: 'active',
    readOnly: false,
    issue: 400 + id,
    title: `Ticket ${id} of the specs feature`,
    family: 'SPECS',
    approvalLabel,
    boardStatus,
    links: [{ label: 'Issue', url: `https://github.com/gpbcom/SimpleERP/issues/${400 + id}` }],
    triage: { severity: 'minor', priority: 'normal', targets: ['docs/specs'] },
  }
}

function aFeature(
  overrides: Record<string, unknown> = {},
  approvalLabel = true,
  boardStatus: BoardStatus = 'Backlog',
): Record<string, unknown> {
  return {
    id: FEATURE,
    state: 'active',
    readOnly: false,
    title: 'Specify the quote approval',
    issue: 512,
    family: 'SPECS',
    specPullRequest: { id: 77, number: 614 },
    tickets: [aTicket(1, approvalLabel, boardStatus), aTicket(2, approvalLabel, boardStatus)],
    approvalLabel,
    boardStatus,
    ...overrides,
  }
}

async function open(page: Page, body: Record<string, unknown>): Promise<void> {
  await stubWork(page, API, { body })
  await page.goto(ROUTE)
}

function root(page: Page): Locator {
  return page.getByTestId('s-f25-07')
}

test.describe('S-F25-07 SPECS feature', () => {
  test('Normal: the feature shows its title, issue, spec pull request and each ticket with label and board status', async ({
    page,
  }) => {
    await open(page, aFeature())
    await expectState(page, 's-f25-07', 'normal')
    await expect(root(page)).toContainText('Specify the quote approval')
    await expect(root(page)).toContainText('512')
    await expect(root(page).getByRole('link', { name: /614/ })).toBeVisible()
    await expect(root(page).getByText('Ticket 1 of the specs feature')).toBeVisible()
    await expect(root(page).getByText('Ticket 2 of the specs feature')).toBeVisible()
    await expect(root(page).getByTestId('approval-label')).toHaveCount(3)
    await expect(root(page).getByTestId('board-status')).toHaveCount(3)
  })

  test('Normal on the phone: the feature and its tickets show at the phone size', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aFeature())
    await expectState(page, 's-f25-07', 'normal')
    await expect(root(page)).toContainText('Specify the quote approval')
    await expect(root(page).getByRole('link', { name: /614/ })).toBeVisible()
    await expect(root(page).getByText('Ticket 2 of the specs feature')).toBeVisible()
  })

  test('Active: the feature and a ticket each show the Active badge', async ({ page }) => {
    await open(page, aFeature())
    const badges = root(page).getByTestId('state-badge')
    await expect(badges).toHaveCount(3)
    for (const badge of await badges.all()) await expect(badge).toHaveAttribute('data-state', 'active')
    if (isEnglish()) await expect(badges.first()).toHaveText('Active')
  })

  test('A created feature carries the approval label', async ({ page }) => {
    await open(page, aFeature())
    const labels = root(page).getByTestId('approval-label')
    await expect(labels).toHaveCount(3)
    for (const label of await labels.all()) await expect(label).toHaveAttribute('data-on', 'true')
  })

  test('With the label on, the board status shows Backlog even when the API says Ready', async ({ page }) => {
    await open(page, aFeature({}, true, 'Ready'))
    const statuses = root(page).getByTestId('board-status')
    await expect(statuses).toHaveCount(3)
    for (const status of await statuses.all()) await expect(status).toHaveAttribute('data-status', 'Backlog')
  })

  test('With the label removed, the board status shows Ready', async ({ page }) => {
    await open(page, aFeature({}, false, 'Ready'))
    for (const label of await root(page).getByTestId('approval-label').all()) {
      await expect(label).toHaveAttribute('data-on', 'false')
    }
    const statuses = root(page).getByTestId('board-status')
    await expect(statuses).toHaveCount(3)
    for (const status of await statuses.all()) await expect(status).toHaveAttribute('data-status', 'Ready')
  })

  test('No control of the console removes the label, it is removed on GitHub through the issue link', async ({
    page,
  }) => {
    await open(page, aFeature())
    await expectState(page, 's-f25-07', 'normal')
    await expect(root(page).getByRole('button', { name: /label|remove|approve/i })).toHaveCount(0)
    await expect(root(page).getByRole('checkbox')).toHaveCount(0)
    await expect(root(page).getByRole('link', { name: /512/ }).first()).toHaveAttribute('href', /github\.com/)
  })

  test('Empty: a missing feature shows No feature', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'DEVOPS-SPECS-FEATURE-NOT-FOUND') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-07', 'empty')
    if (isEnglish()) await expect(root(page)).toContainText('No feature')
  })

  test('Loading: placeholder rows show, then a progress line after one second, then the data', async ({ page }) => {
    await stubWork(page, API, { body: aFeature(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-07', 'loading')
    await expect(root(page).getByTestId('placeholder-row').first()).toBeVisible()
    await expect(root(page).getByTestId('loading-progress')).toBeVisible({ timeout: 2000 })
    await expectState(page, 's-f25-07', 'normal')
    await expect(root(page).getByTestId('placeholder-row')).toHaveCount(0)
    await expect(root(page).getByTestId('loading-progress')).toHaveCount(0)
  })

  test('Error: a failure is retried once and then shown as an alert with Retry', async ({ page }) => {
    await stubWork(page, API, { status: 500, body: problem(500, 'DEVOPS-SPECS-FEATURE-UNAVAILABLE') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-07', 'error')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(root(page).getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('Error: Retry loads the feature once the API answers', async ({ page }) => {
    await stubWork(page, API, { body: aFeature(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-07', 'error')
    await root(page).getByRole('button', { name: /retry/i }).click()
    await expectState(page, 's-f25-07', 'normal')
  })

  test('Read-only: maintainers remove the label, and the screen offers no change', async ({ page }) => {
    await open(page, aFeature({ readOnly: true }))
    await expectState(page, 's-f25-07', 'read-only')
    await expect(root(page).getByTestId('read-only-banner')).toBeVisible()
    if (isEnglish()) {
      await expect(root(page).getByTestId('read-only-banner')).toContainText(/maintainers remove the label/i)
    }
  })

  test('Offline: the phone shows the banner and every action is disabled', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aFeature())
    await goOffline(page)
    await expectState(page, 's-f25-07', 'offline')
    await expect(root(page).getByTestId('offline-banner')).toBeVisible()
    await expect(root(page)).toContainText('Specify the quote approval')
    for (const button of await root(page).getByRole('button').all()) await expect(button).toBeDisabled()
  })
})
