import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-08 Reproduce: route /reproductions/:id, reads GET /v1/reproductions/:id (U47 and U48, desktop and phone).

const ID = '309'
const ROUTE = `/reproductions/${ID}`
const API = `/v1/reproductions/${ID}`
const ROOT = '[data-testid="s-f25-08"]'

type Log = { text: string; masked: boolean }

function reproduction(over: Record<string, unknown> = {}): Record<string, unknown> {
  const logs: Log[] = [
    { text: 'SMTP relay refused (quota)', masked: false },
    { text: 'client=a1b2c3d4-secret-reference', masked: true },
  ]
  return {
    id: ID,
    state: 'active',
    readOnly: true,
    request: 'Mail service events fail for Acme',
    steps: ['Open the mail service events', 'Replay the failing send on a copy of Acme'],
    evidence: ['Same error, reproduced'],
    logs,
    healthDataExcluded: false,
    reproduced: true,
    ...over,
  }
}

async function open(page: Page, body: Record<string, unknown> = reproduction()): Promise<void> {
  await stubWork(page, API, { body })
  await page.goto(ROUTE)
}

test.describe('S-F25-08 Reproduce', () => {
  for (const persona of ['U47', 'U48']) {
    for (const device of ['desktop', 'phone']) {
      test(`Normal shows the logs, the state read and the steps for ${persona} on ${device}`, async ({ page }) => {
        if (device === 'phone') await page.setViewportSize(PHONE)
        await open(page)
        await expectState(page, 's-f25-08', 'read-only')
        await expect(page.getByText('Mail service events fail for Acme')).toBeVisible()
        await expect(page.getByText('SMTP relay refused (quota)')).toBeVisible()
        await expect(page.getByText('Replay the failing send on a copy of Acme')).toBeVisible()
        await expect(page.getByText('Same error, reproduced')).toBeVisible()
      })
    }
  }

  test('Every log value flagged masked shows with data-masked true and the others do not', async ({ page }) => {
    await open(page, reproduction({ readOnly: false }))
    await expectState(page, 's-f25-08', 'normal')
    const masked = page.locator(`${ROOT} [data-masked="true"]`)
    await expect(masked).toHaveCount(1)
    await expect(masked).toContainText('client=a1b2c3d4-secret-reference')
    await expect(page.getByText('SMTP relay refused (quota)')).not.toHaveAttribute('data-masked', 'true')
  })

  test('A reproduced bug shows its steps', async ({ page }) => {
    await open(page, reproduction({ readOnly: false }))
    await expect(page.getByText('Open the mail service events')).toBeVisible()
    await expect(page.getByText('Replay the failing send on a copy of Acme')).toBeVisible()
  })

  test('Excluded health data shows its note and no health value', async ({ page }) => {
    await open(
      page,
      reproduction({
        readOnly: false,
        healthDataExcluded: true,
        logs: [{ text: 'SMTP relay refused (quota)', masked: false }],
      }),
    )
    await expectState(page, 's-f25-08', 'normal')
    if (isEnglish()) await expect(page.getByText(/health data.*excluded/i)).toBeVisible()
    await expect(page.locator(ROOT)).not.toContainText(/diagnosis|blood|patient/i)
  })

  test('A bug that could not be reproduced shows the cannot reproduce message and no steps', async ({ page }) => {
    await open(page, reproduction({ readOnly: false, reproduced: false, steps: [], evidence: [] }))
    if (isEnglish()) {
      await expect(page.getByText('The bug could not be reproduced')).toBeVisible()
    }
    await expect(page.getByText('Replay the failing send on a copy of Acme')).toHaveCount(0)
  })

  test('The page has no enabled textbox and no button that writes', async ({ page }) => {
    await open(page)
    await expectState(page, 's-f25-08', 'read-only')
    for (const textbox of await page.getByRole('textbox').all()) await expect(textbox).toBeDisabled()
    await expect(
      page.getByRole('button', { name: /save|create|delete|update|send|submit|approve|run|start/i }),
    ).toHaveCount(0)
  })

  test('The Active badge shows the state of the reproduction', async ({ page }) => {
    await open(page, reproduction({ readOnly: false }))
    const badge = page.getByTestId('state-badge')
    await expect(badge).toHaveAttribute('data-state', 'active')
    if (isEnglish()) await expect(badge).toHaveText('Active')
  })

  test('Empty says that no reproduction is running when the API answers 404', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'not_found') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-08', 'empty')
    if (isEnglish()) await expect(page.getByText('No reproduction running')).toBeVisible()
  })

  test('Loading shows placeholder rows at once and a progress line when it lasts', async ({ page }) => {
    await stubWork(page, API, { body: reproduction({ readOnly: false }), delayMs: 1500 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-08', 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByTestId('loading-progress')).toBeVisible()
    await expectState(page, 's-f25-08', 'normal')
    await expect(page.getByText('Mail service events fail for Acme')).toBeVisible()
  })

  test('Error shows the alert with Retry after one retry, and Retry loads the data', async ({ page }) => {
    await stubWork(page, API, {
      body: reproduction({ readOnly: false }),
      failTimes: 2,
    })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-08', 'error')
    await expect(page.getByRole('alert')).toBeVisible()
    await page.getByRole('button', { name: /retry/i }).click()
    await expectState(page, 's-f25-08', 'normal')
  })

  test('Read-only shows the masked, read-only banner', async ({ page }) => {
    await open(page, reproduction({ readOnly: true }))
    await expectState(page, 's-f25-08', 'read-only')
    const banner = page.getByTestId('read-only-banner')
    await expect(banner).toBeVisible()
    if (isEnglish()) await expect(banner).toContainText(/masked, read-only/i)
    await expect(page.locator(`${ROOT} [data-masked="true"]`)).toHaveCount(1)
  })

  test('Offline on a phone shows the banner, keeps what is on screen and disables the actions', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, reproduction({ readOnly: false }))
    await expectState(page, 's-f25-08', 'normal')
    await goOffline(page)
    await expectState(page, 's-f25-08', 'offline')
    await expect(page.getByTestId('offline-banner')).toBeVisible()
    await expect(page.getByText('Mail service events fail for Acme')).toBeVisible()
    for (const button of await page.locator(ROOT).getByRole('button').all()) await expect(button).toBeDisabled()
  })
})
