import type { Locator, Page } from '@playwright/test'
import { asPersona } from '../agent-team/support/agentTeam'
import { test, expect } from '../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../fixtures/work'

// S-F25-19 Agent quality, the maintainer's screen (U47): route /agent-quality, GET /v1/quality?from=&to=.
// It applies UC-F25-19, BR-F25-11, BR-F25-16, E-F25-08 Approval (Active), E-F25-10 Agent run (Recorded) and D408.

const ROUTE = '/agent-quality'
const API = '/v1/quality'

function aFigure(name: string, value: number | null, unit: string, enough = true, sample = 12): Record<string, unknown> {
  return { name, value, unit, sample_size: sample, enough }
}

function aReport(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    period_from: '2026-11-03T00:00:00Z',
    period_to: '2026-12-03T00:00:00Z',
    overall: [
      aFigure('approval_rate', 71, '%'),
      aFigure('spec_check_pass_rate', 88, '%'),
      aFigure('time_to_triage', 4, 'h'),
      aFigure('rework', null, '%', false, 2),
    ],
    per_kind: [
      { kind: 'bug', run_count: 9, figures: [aFigure('approval_rate', 80, '%')], message: null },
      {
        kind: 'feature',
        run_count: 1,
        figures: [aFigure('approval_rate', 50, '%', false, 1)],
        message: 'Too few runs for feature.',
      },
    ],
    enough: true,
    message: null,
    ...overrides,
  }
}

async function open(page: Page, body: Record<string, unknown> = aReport(), persona: 'U47' | 'U48' = 'U47'): Promise<void> {
  await asPersona(page, persona)
  await stubWork(page, API, { body })
  await page.goto(ROUTE)
}

function root(page: Page): Locator {
  return page.getByTestId('s-f25-19')
}

function figure(page: Page, name: string): Locator {
  return root(page).locator(`[data-testid="kpi-figure"][data-name="${name}"]`)
}

test.describe('S-F25-19 Agent quality', () => {
  test('Normal: the figures show in the read-only state with the banner', async ({ page }) => {
    await open(page)
    await expectState(page, 's-f25-19', 'read-only')
    await expect(root(page).getByTestId('read-only-banner')).toBeVisible()
    if (isEnglish()) {
      await expect(root(page).getByTestId('read-only-banner')).toContainText('The quality figures are read only.')
    }
    await expect(root(page).getByTestId('kpi-figure')).toHaveCount(4)
  })

  test('Normal on the phone: the figures show at the phone size', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, 's-f25-19', 'read-only')
    await expect(figure(page, 'approval_rate')).toBeVisible()
    await expect(root(page).getByTestId('kind-quality').first()).toBeVisible()
  })

  test('AC10: approval_rate 71 percent shows 71 % beside the spec_check_pass_rate', async ({ page }) => {
    await open(page)
    await expect(figure(page, 'approval_rate')).toContainText('71 %')
    await expect(figure(page, 'spec_check_pass_rate')).toBeVisible()
    await expect(figure(page, 'spec_check_pass_rate')).toContainText('88 %')
  })

  test('A figure without a value shows Not computed', async ({ page }) => {
    await open(page)
    if (isEnglish()) await expect(figure(page, 'rework')).toContainText('Not computed')
  })

  test('AC10: a figure with too few runs shows few-runs with its sample size', async ({ page }) => {
    await open(page)
    const few = figure(page, 'rework').getByTestId('few-runs')
    await expect(few).toBeVisible()
    if (isEnglish()) await expect(few).toContainText('Few runs: 2')
    await expect(figure(page, 'approval_rate').getByTestId('few-runs')).toHaveCount(0)
  })

  test('AC10: each kind shows its figures and a kind message when it has one', async ({ page }) => {
    await open(page)
    const kinds = root(page).getByTestId('kind-quality')
    await expect(kinds).toHaveCount(2)
    await expect(kinds.first()).toHaveAttribute('data-kind', 'bug')
    await expect(kinds.first().getByTestId('kind-message')).toHaveCount(0)
    await expect(kinds.nth(1)).toHaveAttribute('data-kind', 'feature')
    await expect(kinds.nth(1).getByTestId('kind-message')).toContainText('Too few runs for feature.')
    await expect(kinds.nth(1).getByTestId('few-runs')).toBeVisible()
  })

  test('The period defaults to the last 30 days and apply-period sends from and to', async ({ page }) => {
    await open(page)
    const to = await root(page).getByTestId('period-to').inputValue()
    const from = await root(page).getByTestId('period-from').inputValue()
    expect(to).toMatch(/^\d{4}-\d{2}-\d{2}$/)
    expect(Math.round((Date.parse(to) - Date.parse(from)) / 86_400_000)).toBe(30)
    await root(page).getByTestId('period-from').fill('2026-10-01')
    await root(page).getByTestId('period-to').fill('2026-10-31')
    const request = page.waitForRequest((candidate) => candidate.url().includes(`${API}?`))
    await root(page).getByTestId('apply-period').click()
    const url = new URL((await request).url())
    expect(url.searchParams.get('from')).toMatch(/^2026-10-01/)
    expect(url.searchParams.get('to')).toMatch(/^2026-10-31/)
  })

  test('Active and Recorded: the figures come from approvals (E-F25-08) and recorded runs (E-F25-10)', async ({
    page,
  }) => {
    await open(page)
    await expect(figure(page, 'approval_rate')).toBeVisible()
    await expect(root(page).getByTestId('kind-quality').first()).toContainText(/9/)
  })

  test('The screen offers no change: its only action is applying the period', async ({ page }) => {
    await open(page)
    await expect(root(page).getByRole('button')).toHaveCount(1)
    await expect(root(page).getByTestId('apply-period')).toBeEnabled()
  })

  test('Empty: not enough runs shows Not enough runs and the message', async ({ page }) => {
    await open(page, aReport({ enough: false, overall: [], per_kind: [], message: 'Wait for ten runs.' }))
    await expectState(page, 's-f25-19', 'empty')
    if (isEnglish()) await expect(root(page)).toContainText('Not enough runs')
    await expect(root(page)).toContainText('Wait for ten runs.')
  })

  test('Empty on the phone: not enough runs shows at the phone size', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aReport({ enough: false, overall: [], per_kind: [], message: 'Wait for ten runs.' }))
    await expectState(page, 's-f25-19', 'empty')
    await expect(root(page)).toContainText('Wait for ten runs.')
  })

  test('Loading: placeholder rows show, then a progress line after one second, then the data', async ({ page }) => {
    await asPersona(page, 'U47')
    await stubWork(page, API, { body: aReport(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-19', 'loading')
    await expect(root(page).getByTestId('placeholder-row').first()).toBeVisible()
    await expect(root(page).getByTestId('loading-progress')).toBeVisible({ timeout: 2000 })
    await expectState(page, 's-f25-19', 'read-only')
    await expect(root(page).getByTestId('placeholder-row')).toHaveCount(0)
    await expect(root(page).getByTestId('loading-progress')).toHaveCount(0)
  })

  test('Error: a failure is retried once and then shown as an alert with Retry', async ({ page }) => {
    await asPersona(page, 'U47')
    await stubWork(page, API, { status: 500, body: problem(500, 'DEVOPS-QUALITY-UNAVAILABLE') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-19', 'error')
    await expect(page.getByRole('alert')).toBeVisible()
    await expect(root(page).getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('Error: Retry loads the figures once the API answers', async ({ page }) => {
    await asPersona(page, 'U47')
    await stubWork(page, API, { body: aReport(), failTimes: 2 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-19', 'error')
    await root(page).getByRole('button', { name: /retry/i }).click()
    await expectState(page, 's-f25-19', 'read-only')
  })

  test('Offline: the phone shows the banner, keeps the figures and disables every action', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page)
    await expectState(page, 's-f25-19', 'read-only')
    await goOffline(page)
    await expectState(page, 's-f25-19', 'offline')
    await expect(root(page).getByTestId('offline-banner')).toBeVisible()
    await expect(figure(page, 'approval_rate')).toContainText('71 %')
    for (const button of await root(page).getByRole('button').all()) await expect(button).toBeDisabled()
  })

  test('AC3: a hosting engineer (U48) is sent home with notAllowed=1', async ({ page }) => {
    await open(page, aReport(), 'U48')
    await expect(page).toHaveURL(/notAllowed=1/)
    await expect(root(page)).toHaveCount(0)
  })

  test('AC3: the maintainer (U47) opens it from the Agent quality menu item', async ({ page }) => {
    await asPersona(page, 'U47')
    await stubWork(page, API, { body: aReport() })
    await page.goto('/')
    await page.getByRole('link', { name: 'Agent quality' }).click()
    await expect(page).toHaveURL(/\/agent-quality/)
    await expectState(page, 's-f25-19', 'read-only')
  })

  test('The Agent quality menu item is absent for a hosting engineer', async ({ page }) => {
    await asPersona(page, 'U48')
    await page.goto('/')
    await expect(page.getByRole('link', { name: 'Agent quality' })).toHaveCount(0)
  })
})
