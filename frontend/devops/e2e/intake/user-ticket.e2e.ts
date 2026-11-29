import type { Page } from '@playwright/test'

import { test, expect } from '../fixtures/test'
import { aFeature, aProblem, aTicket, aTriage, standInUserTicketApi } from '../fixtures/userTicketApi'
import type { TicketState, TriageState, UserTicketApi } from '../fixtures/userTicketApi'

const DRAFT_ROUTE = '/user-ticket'
const FILED_ROUTE = '/user-ticket/313'
const FEATURE_TITLE = '#312 Split an invoice across customers'
const TICKET_TITLE = '#313 [USER-FEATURE-REQUEST] Split an invoice across customers'
const PHONE = { width: 390, height: 844 }
const DESKTOP = { width: 1280, height: 800 }
const LOAD_BUDGET_MS = 1000

async function open(page: Page, route: string): Promise<void> {
  await page.goto(route)
}

async function expectEveryButtonDisabled(page: Page): Promise<void> {
  const buttons = page.getByRole('button')
  const count = await buttons.count()
  for (let index = 0; index < count; index += 1) {
    await expect(buttons.nth(index)).toBeDisabled()
  }
}

test.describe('S-F25-03 USER ticket', () => {
  let api: UserTicketApi

  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP)
    api = await standInUserTicketApi(page)
  })

  test('Normal: the draft shows the USER feature, the ticket, their labels and the reporter link', async ({ page }) => {
    api.respondWith(aTicket())
    await open(page, DRAFT_ROUTE)
    await expect(page.getByRole('heading', { name: 'USER feature' })).toBeVisible()
    await expect(page.getByText(FEATURE_TITLE)).toBeVisible()
    await expect(page.getByText(TICKET_TITLE)).toBeVisible()
    await expect(page.getByText('USER-FEATURE-REQUEST', { exact: true })).toBeVisible()
    await expect(page.getByRole('link', { name: /reporter/i })).toHaveAttribute('href', /issues\/313/)
  })

  test('Normal on a phone: the same draft stacks the feature and the ticket', async ({ page }) => {
    await page.setViewportSize(PHONE)
    api.respondWith(aTicket())
    await open(page, DRAFT_ROUTE)
    await expect(page.getByText(FEATURE_TITLE)).toBeVisible()
    await expect(page.getByText(TICKET_TITLE)).toBeVisible()
    await expect(page.getByText('Labels')).toHaveCount(2)
  })

  test('Empty: the screen says No request waiting when the draft is missing', async ({ page }) => {
    api.respondEmpty()
    await open(page, DRAFT_ROUTE)
    await expect(page.getByText('No request waiting')).toBeVisible()
  })

  test('Loading: placeholder rows show at once and the data replaces them within one second', async ({ page }) => {
    api.respondLate(aTicket(), 300)
    await open(page, DRAFT_ROUTE)
    await expect(page.getByRole('heading', { name: 'USER feature' })).toBeVisible()
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByText(TICKET_TITLE)).toBeVisible({ timeout: LOAD_BUDGET_MS })
    await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('Loading: a late answer shows a progress line saying what loads', async ({ page }) => {
    api.respondLate(aTicket(), 2500)
    await open(page, DRAFT_ROUTE)
    await expect(page.getByRole('progressbar', { name: /user ticket/i })).toBeVisible({ timeout: 2000 })
    await expect(page.getByText(TICKET_TITLE)).toBeVisible({ timeout: 5000 })
  })

  test('Error: a refused call shows the D122 pattern with its action and reference', async ({ page }) => {
    api.respondProblem(aProblem(), 422)
    await open(page, DRAFT_ROUTE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-REQUEST-01')
    await expect(alert.getByRole('button', { name: /retry|try again/i })).toBeVisible()
  })

  test('Read-only: a filed ticket shows its fields and offers no edit', async ({ page }) => {
    api.respondWith(aTicket())
    await open(page, FILED_ROUTE)
    await expect(page.getByText('Read only: Filed tickets read-only here')).toBeVisible()
    await expect(page.getByText(FEATURE_TITLE)).toBeVisible()
    await expect(page.getByText(TICKET_TITLE)).toBeVisible()
    await expect(page.getByRole('textbox')).toHaveCount(0)
    await expectEveryButtonDisabled(page)
    expect(api.calls.every((call) => call.startsWith('GET '))).toBe(true)
  })

  test('Offline: the banner shows, the screen stays, every action is disabled and nothing is sent', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    api.respondWith(aTicket())
    await open(page, DRAFT_ROUTE)
    await expect(page.getByText(TICKET_TITLE)).toBeVisible()
    const before = api.calls.length
    await context.setOffline(true)
    await expect(page.getByRole('status').or(page.getByRole('alert')).filter({ hasText: /connection/i })).toBeVisible()
    await expect(page.getByText(TICKET_TITLE)).toBeVisible()
    await expectEveryButtonDisabled(page)
    expect(api.calls.length).toBe(before)
    await context.setOffline(false)
  })

  test('USER feature Active: the badge reads Active and no other state follows', async ({ page }) => {
    api.respondWith(aTicket({ feature: aFeature({ state: 'active' }) }))
    await open(page, DRAFT_ROUTE)
    const feature = page.getByRole('region', { name: 'USER feature' })
    await expect(feature.getByText('Active', { exact: true })).toBeVisible()
    await expect(feature.getByText('No other state')).toBeVisible()
  })

  test('USER feature Active on a phone: the badge stays visible', async ({ page }) => {
    await page.setViewportSize(PHONE)
    api.respondWith(aTicket())
    await open(page, DRAFT_ROUTE)
    const feature = page.getByRole('region', { name: 'USER feature' })
    await expect(feature.getByText('Active', { exact: true })).toBeVisible()
  })

  for (const [state, badge, next] of [
    ['open', 'Open', ['Late', 'Flagged']],
    ['late', 'Late', ['Open']],
    ['flagged', 'Flagged', ['Open']],
  ] as Array<[TicketState, string, string[]]>) {
    test(`USER ticket ${badge}: the badge reads ${badge} and the next states are ${next.join(' and ')}`, async ({
      page,
    }) => {
      api.respondWith(aTicket({ state }))
      await open(page, DRAFT_ROUTE)
      const ticket = page.getByRole('region', { name: 'USER ticket' })
      await expect(ticket.getByText(badge, { exact: true }).first()).toBeVisible()
      for (const name of next) {
        await expect(ticket.getByText(name, { exact: true }).first()).toBeVisible()
      }
    })
  }

  for (const [state, badge, next] of [
    ['acknowledged', 'Acknowledged', ['Resolved', 'Late']],
    ['late', 'Late', ['Resolved']],
  ] as Array<[TriageState, string, string[]]>) {
    test(`Triage ${badge}: the badge reads ${badge} and the next states are ${next.join(' and ')}`, async ({
      page,
    }) => {
      api.respondWith(aTicket({ triage: aTriage({ state }) }))
      await open(page, DRAFT_ROUTE)
      const triage = page.getByRole('region', { name: 'Triage' })
      await expect(triage.getByText(badge, { exact: true })).toBeVisible()
      for (const name of next) {
        await expect(triage.getByText(name, { exact: true })).toBeVisible()
      }
    })
  }

  test('Triage Resolved: a final state, read only, with the history', async ({ page }) => {
    api.respondWith(aTicket({ triage: aTriage({ state: 'resolved' }) }))
    await open(page, FILED_ROUTE)
    const triage = page.getByRole('region', { name: 'Triage' })
    await expect(triage.getByText('Resolved', { exact: true })).toBeVisible()
    await expect(page.getByText(/Read only: this triage is Resolved, a final state/)).toBeVisible()
    await expect(triage.getByRole('textbox')).toHaveCount(0)
  })

  test('Criterion 6: a filed bug shows exactly one USER feature, one ticket and one of the two labels', async ({
    page,
  }) => {
    api.respondWith(
      aTicket({
        label: 'USER-REPORTED-BUG',
        title: '[USER-REPORTED-BUG] Split an invoice across customers',
      }),
    )
    await open(page, FILED_ROUTE)
    await expect(page.getByRole('region', { name: 'USER feature' })).toHaveCount(1)
    await expect(page.getByRole('region', { name: 'USER ticket' })).toHaveCount(1)
    await expect(page.getByText('USER-REPORTED-BUG', { exact: true })).toHaveCount(1)
    await expect(page.getByText('USER-FEATURE-REQUEST', { exact: true })).toHaveCount(0)
  })
})
