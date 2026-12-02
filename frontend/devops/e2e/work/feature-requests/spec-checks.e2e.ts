import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { expectState, goOffline, isEnglish, PHONE, problem, stubWork } from '../../fixtures/work'

// S-F25-23 Spec checks, the maintainer's screen (U47): route /spec-check-reports/<id>, GET /v1/spec-check-reports/<id>.

const REPORT = 9
const ROUTE = `/spec-check-reports/${REPORT}`
const API = `/v1/spec-check-reports/${REPORT}`

type ToolName = 'links' | 'templates' | 'prose' | 'coverage'
type Tool = { name: ToolName; passed: boolean; findings: string[] }

const TOOLS: ToolName[] = ['links', 'templates', 'prose', 'coverage']
const PULL_REQUEST_STATES = ['in-review', 'proposed', 'checked', 'declined']

function tools(failing: Partial<Record<ToolName, string[]>> = {}): Tool[] {
  return TOOLS.map((name) => {
    const findings = failing[name] ?? []
    return { name, passed: findings.length === 0, findings }
  })
}

function aReport(overrides: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    id: REPORT,
    state: 'failed',
    readOnly: false,
    pullRequest: { id: 77, number: 614, state: 'in-review' },
    unsourced: ['Quotes expire after 48 hours'],
    contradictions: ['The expiry contradicts D443'],
    toolChecks: tools({ links: ['docs/specs/02-functional/f01-quotes/missing.md is a broken link'] }),
    result: 'back-to-agent',
    ...overrides,
  }
}

function aCleanReport(): Record<string, unknown> {
  return aReport({ state: 'passed', unsourced: [], contradictions: [], toolChecks: tools(), result: 'passed' })
}

async function open(page: Page, body: Record<string, unknown>): Promise<void> {
  await stubWork(page, API, { body })
  await page.goto(ROUTE)
}

function root(page: Page): Locator {
  return page.getByTestId('s-f25-23')
}

test.describe('S-F25-23 Spec checks', () => {
  test('Normal: each finding and the result show', async ({ page }) => {
    await open(page, aReport())
    await expectState(page, 's-f25-23', 'normal')
    await expect(root(page)).toContainText('Quotes expire after 48 hours')
    await expect(root(page)).toContainText('D443')
    await expect(root(page)).toContainText('broken link')
    for (const name of TOOLS) await expect(root(page)).toContainText(new RegExp(name, 'i'))
  })

  test('An unsourced statement, a contradiction and a broken link are each listed, and the result goes back to the agent', async ({
    page,
  }) => {
    await open(page, aReport())
    await expect(root(page).getByText('48 hours')).toBeVisible()
    await expect(root(page).getByText(/contradicts D443/)).toBeVisible()
    await expect(root(page).getByText(/missing\.md is a broken link/)).toBeVisible()
    if (isEnglish()) await expect(root(page)).toContainText(/back to the agent/i)
  })

  test('A report with no finding and the result passed shows All checks passed and asks the maintainer to review', async ({
    page,
  }) => {
    await open(page, aCleanReport())
    await expectState(page, 's-f25-23', 'empty')
    if (isEnglish()) {
      await expect(root(page)).toContainText('All checks passed')
      await expect(root(page)).toContainText(/review/i)
    }
  })

  for (const prState of PULL_REQUEST_STATES) {
    test(`Badge: a pull request ${prState} shows its badge`, async ({ page }) => {
      await open(page, aReport({ pullRequest: { id: 77, number: 614, state: prState } }))
      await expect(root(page).getByTestId('state-badge').first()).toHaveAttribute('data-state', prState)
    })
  }

  test('Loading: placeholder rows show, then a progress line after one second, then the report', async ({ page }) => {
    await stubWork(page, API, { body: aReport(), delayMs: 1500 })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-23', 'loading')
    await expect(root(page).getByTestId('placeholder-row').first()).toBeVisible()
    await expect(root(page).getByTestId('loading-progress')).toBeVisible({ timeout: 2000 })
    await expectState(page, 's-f25-23', 'normal')
    await expect(root(page).getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('Error: a failure is retried once and then shown as an alert with Retry', async ({ page }) => {
    await stubWork(page, API, { status: 500, body: problem(500, 'DEVOPS-SPEC-CHECK-UNAVAILABLE') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-23', 'error')
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(root(page).getByRole('button', { name: /retry/i })).toBeVisible()
  })

  test('Empty: an unknown report shows the Empty state', async ({ page }) => {
    await stubWork(page, API, { status: 404, body: problem(404, 'DEVOPS-SPEC-CHECK-NOT-FOUND') })
    await page.goto(ROUTE)
    await expectState(page, 's-f25-23', 'empty')
  })

  test('Read-only: the screen is always read-only', async ({ page }) => {
    await open(page, aReport({ readOnly: true }))
    await expectState(page, 's-f25-23', 'read-only')
    await expect(root(page).getByTestId('read-only-banner')).toBeVisible()
  })

  test('Offline: the phone shows the banner and every action is disabled', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, aReport())
    await goOffline(page)
    await expectState(page, 's-f25-23', 'offline')
    await expect(root(page).getByTestId('offline-banner')).toBeVisible()
    await expect(root(page)).toContainText('Quotes expire after 48 hours')
    for (const button of await root(page).getByRole('button').all()) await expect(button).toBeDisabled()
  })
})
