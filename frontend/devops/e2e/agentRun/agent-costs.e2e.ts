import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../fixtures/test'
import { PHONE, expectState, goOffline, problem } from '../fixtures/work'
import { asPersona } from '../agent-team/support/agentTeam'

// S-F25-18 Agent costs (UC-F25-18, BR-F25-11, E-F25-10), route /agent-costs, for U48, U47 and the owner U13.
// API stood in with page.route: GET /v1/costs/requests, GET /v1/budget-notices, GET and PUT /v1/requests/<id>/budget.

const SCREEN = 's-f25-18'
const ROUTE = '/agent-costs'
const MENU = 'Agent costs'
const REQUEST = 42

type BudgetState = 'within' | 'warned' | 'reached'
type Persona = 'U47' | 'U48' | 'U13'

interface Budget {
  request_id: number
  amount_eur: string | null
  spent_eur: string
  share_pct: string
  state: BudgetState
  thresholds_reached: number[]
}

interface Notice {
  request_id: number
  kind: 'warning' | 'reached'
  threshold_pct: number
  spent_eur: string
  amount_eur: string
  raised_at: string
  recipients: string
}

interface Stand {
  costs?: unknown
  budget?: Budget
  notices?: Notice[]
  costsStatus?: number
  costsDelayMs?: number
}

interface Recorded {
  puts: unknown[]
}

function costsOf(requests: number[]): unknown {
  const items = requests.map((request) => ({
    request,
    total_eur: '214.00',
    kinds: [
      { work_kind: 'BUG_FIX', runs: 3, cost_eur: '150.00' },
      { work_kind: 'FEATURE_SPEC', runs: 2, cost_eur: '64.00' },
    ],
    runs: [
      { run_id: `run-${request}-1`, request, work_kind: 'BUG_FIX', cost_eur: '150.00', turns: 40 },
      { run_id: `run-${request}-2`, request, work_kind: 'FEATURE_SPEC', cost_eur: '64.00', turns: 22 },
    ],
  }))
  return { items, page: 1, size: 50, total: items.length }
}

function budgetOf(state: BudgetState): Budget {
  const share = { within: '40', warned: '85', reached: '100' }[state]
  const thresholds = { within: [], warned: [80], reached: [80, 100] }[state]
  return {
    request_id: REQUEST,
    amount_eur: state === 'within' ? '500.00' : '250.00',
    spent_eur: '214.00',
    share_pct: share,
    state,
    thresholds_reached: thresholds,
  }
}

function noticeOf(kind: 'warning' | 'reached'): Notice {
  return {
    request_id: REQUEST,
    kind,
    threshold_pct: kind === 'warning' ? 80 : 100,
    spent_eur: '214.00',
    amount_eur: '250.00',
    raised_at: '2026-12-01T09:00:00Z',
    recipients: 'owner, maintainer',
  }
}

async function standIn(page: Page, stand: Stand = {}): Promise<Recorded> {
  const recorded: Recorded = { puts: [] }
  let budget = stand.budget ?? budgetOf('within')
  await page.route(
    (url) => url.pathname === '/v1/costs/requests',
    async (route) => {
      if (stand.costsDelayMs) await new Promise((resolve) => setTimeout(resolve, stand.costsDelayMs))
      if (stand.costsStatus) {
        await route.fulfill({
          status: stand.costsStatus,
          contentType: 'application/problem+json',
          body: JSON.stringify(problem(stand.costsStatus, 'COSTS-UNAVAILABLE-01')),
        })
        return
      }
      await route.fulfill({ status: 200, contentType: 'application/json', json: stand.costs ?? costsOf([REQUEST]) })
    },
  )
  await page.route(
    (url) => url.pathname === '/v1/budget-notices',
    async (route) => {
      const items = stand.notices ?? []
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        json: { items, page: 1, size: 50, total: items.length },
      })
    },
  )
  await page.route(
    (url) => /^\/v1\/requests\/\d+\/budget$/.test(url.pathname),
    async (route) => {
      if (route.request().method() === 'PUT') {
        const body = route.request().postDataJSON() as { amount_eur: string }
        recorded.puts.push(body)
        budget = { ...budget, amount_eur: body.amount_eur }
      }
      await route.fulfill({ status: 200, contentType: 'application/json', json: budget })
    },
  )
  return recorded
}

async function open(page: Page, persona: Persona, stand: Stand = {}): Promise<Recorded> {
  await asPersona(page, persona)
  const recorded = await standIn(page, stand)
  await page.goto(ROUTE)
  return recorded
}

function requestOf(page: Page): Locator {
  return page.locator(`[data-testid="request-costs"][data-request="${REQUEST}"]`)
}

function suite(name: string, viewport?: { width: number; height: number }): void {
  test.describe(name, () => {
    if (viewport) test.use({ viewport })

    for (const persona of ['U48', 'U47'] as const) {
      test(`The costs of a request and its budget show as ${persona}`, async ({ page }) => {
        await open(page, persona)
        await expectState(page, SCREEN, 'normal')
        const request = requestOf(page)
        await expect(request.getByTestId('request-total')).toHaveText('214.00 EUR')
        await expect(request.getByTestId('kind-cost')).toHaveCount(2)
        await expect(request.getByTestId('kind-cost').first()).toContainText('150.00')
        await expect(request.getByTestId('budget-state')).toHaveAttribute('data-state', 'within')
        await expect(request.getByTestId('budget-state')).toContainText('Within budget')
        await expect(request.getByTestId('budget-input')).toBeVisible()
        await expect(request.getByTestId('set-budget')).toBeVisible()
        await expect(page.getByTestId('read-only-banner')).toHaveCount(0)
      })
    }

    test('Setting a budget sends the amount in euros', async ({ page }) => {
      const recorded = await open(page, 'U47')
      const request = requestOf(page)
      await request.getByLabel('Budget in euros').fill('300.00')
      await request.getByTestId('set-budget').click()
      await expect.poll(() => recorded.puts).toEqual([{ amount_eur: '300.00' }])
    })

    test('A warned budget shows its share and the warning notice', async ({ page }) => {
      await open(page, 'U48', { budget: budgetOf('warned'), notices: [noticeOf('warning')] })
      const state = requestOf(page).getByTestId('budget-state')
      await expect(state).toHaveAttribute('data-state', 'warned')
      await expect(state).toContainText('Warning: 85 % spent')
      await expect(page.getByTestId('budget-notice')).toHaveCount(1)
      await expect(page.getByTestId('budget-notice').first()).toHaveAttribute('data-kind', 'warning')
    })

    test('A reached budget shows that the agents are stopped', async ({ page }) => {
      await open(page, 'U48', { budget: budgetOf('reached'), notices: [noticeOf('warning'), noticeOf('reached')] })
      const state = requestOf(page).getByTestId('budget-state')
      await expect(state).toHaveAttribute('data-state', 'reached')
      await expect(state).toContainText('Stopped: budget reached')
      await expect(page.getByTestId('budget-notice')).toHaveCount(2)
    })

    test('A list without runs shows the empty state', async ({ page }) => {
      await open(page, 'U48', { costs: { items: [], page: 1, size: 50, total: 0 } })
      await expectState(page, SCREEN, 'empty')
      await expect(page.getByTestId(SCREEN)).toContainText('No run yet')
      await expect(page.getByTestId('request-costs')).toHaveCount(0)
    })

    test('The loading state shows placeholder rows while the costs come', async ({ page }) => {
      await open(page, 'U48', { costsDelayMs: 1500 })
      await expectState(page, SCREEN, 'loading')
      await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
      await expectState(page, SCREEN, 'normal')
    })

    test('A failing service shows the error state with Retry', async ({ page }) => {
      await open(page, 'U48', { costsStatus: 400 })
      await expectState(page, SCREEN, 'error')
      await expect(page.getByRole('alert')).toBeVisible()
      await expect(page.getByRole('button', { name: 'Retry' })).toBeVisible()
    })

    test('An owner reads the costs with no way to set a budget (U13)', async ({ page }) => {
      await open(page, 'U13', { budget: budgetOf('warned') })
      await expectState(page, SCREEN, 'read-only')
      await expect(page.getByTestId('read-only-banner')).toContainText('Owners read the costs.')
      await expect(requestOf(page).getByTestId('request-total')).toHaveText('214.00 EUR')
      await expect(page.getByTestId('budget-input')).toHaveCount(0)
      await expect(page.getByTestId('set-budget')).toHaveCount(0)
    })

    test('The offline state shows its banner and disables setting a budget', async ({ page }) => {
      await open(page, 'U47')
      await expectState(page, SCREEN, 'normal')
      await goOffline(page)
      await expectState(page, SCREEN, 'offline')
      await expect(page.getByTestId('offline-banner')).toBeVisible()
      await expect(page.getByTestId('set-budget').first()).toBeDisabled()
    })

    test('The screen is reached from the Agent costs menu item', async ({ page }) => {
      await asPersona(page, 'U47')
      await standIn(page)
      await page.goto('/')
      await page.getByRole('link', { name: MENU, exact: true }).click()
      await expect(page).toHaveURL(new RegExp(`${ROUTE}$`))
      await expectState(page, SCREEN, 'normal')
    })
  })
}

suite('desktop')
suite('phone', PHONE)
