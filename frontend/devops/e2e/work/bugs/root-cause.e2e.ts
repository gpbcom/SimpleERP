import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-09 Root cause: route /reproductions/:id/root-cause, reads GET /v1/reproductions/:id/root-cause (U47).

const ID = '309'
const ROUTE = `/reproductions/${ID}/root-cause`
const API = `/v1/reproductions/${ID}/root-cause`
const CAUSE = "Retries ignore the relay's 'quota reached' answer and loop."
const PATH = 'backend/mail/src/erp_mail/service/sender.py'
const URL = `https://github.com/gpbcom/SimpleERP/blob/develop/${PATH}#L42`

function rootCause(over: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    readOnly: true,
    trace: ['Mail service, sending', 'Retry loop after the relay refusal'],
    cause: CAUSE,
    location: { path: PATH, line: 42, url: URL },
    ...over,
  }
}

async function open(page: Page, body: Record<string, unknown> = rootCause()): Promise<void> {
  await stubWork(page, API, { body })
  await page.goto(ROUTE)
}

test.describe('S-F25-09 Root cause', () => {
  test('Normal shows the trace and the cause', async ({ page }) => {
    await open(page)
    await expect(page.getByText('Mail service, sending')).toBeVisible()
    await expect(page.getByText('Retry loop after the relay refusal')).toBeVisible()
    await expect(page.getByText(CAUSE)).toBeVisible()
  })

  test('Normal on a phone shows the trace and the cause', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expect(page.getByText(CAUSE)).toBeVisible()
  })

  test('A null cause tells the maintainer that the cause is unknown', async ({ page }) => {
    await open(page, rootCause({ cause: null, location: null }))
    await expect(page.getByTestId('s-f25-09')).toBeVisible()
    if (isEnglish()) await expect(page.getByText(/cause is unknown|unknown cause|not known/i)).toBeVisible()
    await expect(page.getByText(CAUSE)).toHaveCount(0)
  })

  test('A location shows as a link path and line to its url', async ({ page }) => {
    await open(page)
    const link = page.getByRole('link', { name: `${PATH}:42` })
    await expect(link).toBeVisible()
    await expect(link).toHaveAttribute('href', URL)
  })

  test('Empty says that there is no cause yet when the API answers 404', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'not-found') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-09', 'empty')
    if (isEnglish()) await expect(page.getByText('No cause yet')).toBeVisible()
  })

  test('Loading shows placeholder rows at once and a progress line when it lasts', async ({ page }) => {
    await stubWork(page, API, { body: rootCause(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-09', 'loading')
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByTestId('loading-progress')).toBeVisible()
    await expectState(page, 's-f25-09', 'read-only')
    await expect(page.getByText(CAUSE)).toBeVisible()
  })

  test('Error shows the alert with Retry after one retry, and Retry loads the data', async ({ page }) => {
    await stubWork(page, API, { body: rootCause(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-09', 'error')
    await expect(page.getByRole('alert')).toBeVisible()
    await page.getByRole('button', { name: /retry/i }).click()
    await expect(page.getByText(CAUSE)).toBeVisible()
  })

  test('Read-only is always shown and the page has no write control', async ({ page }) => {
    await open(page)
    await expectState(page, 's-f25-09', 'read-only')
    await expect(page.getByTestId('read-only-banner')).toBeVisible()
    await expect(page.getByRole('textbox')).toHaveCount(0)
    await expect(
      page.getByRole('button', { name: /save|create|delete|update|send|submit|approve|run|start/i }),
    ).toHaveCount(0)
  })

  test('Offline on a phone shows the banner and keeps the cause on screen', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await goOffline(page)
    await expectState(page, 's-f25-09', 'offline')
    await expect(page.getByTestId('offline-banner')).toBeVisible()
    await expect(page.getByText(CAUSE)).toBeVisible()
  })
})
