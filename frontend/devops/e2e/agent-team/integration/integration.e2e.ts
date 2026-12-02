import type { Page } from '@playwright/test'

import { test, expect } from '../../fixtures/test'
import { PHONE, asPersona, hold, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, sharedTexts, text } from '../support/texts'
import {
  BRANCH_URL,
  READ_PATH,
  ROLES_WAITING,
  ROUTE,
  RUN,
  STOP_PATH,
  VERIFICATION_ID,
  aConflictingIntegration,
  aDetail,
  aVerifiedIntegration,
  anEmptyDetail,
} from './integration.data'
import type { IntegrationDetail } from './integration.data'

const SCREEN = 'integration'
const DESKTOP = { width: 1280, height: 800 }
const ERROR_CODE = 'AGENT-TEAM-INTEGRATION-01'
const FIX_NAME = /resolve|edit|fix|merge|retry|force/i
const A_PICK = 'Add the export line shape'

async function openIntegration(page: Page, detail: IntegrationDetail = aDetail(aConflictingIntegration())): Promise<void> {
  await asPersona(page, 'U47')
  await serve(page, READ_PATH, detail)
  await page.goto(ROUTE)
}

test.describe('S-F25-33 Integration', () => {
  test.use({ timezoneId: 'UTC' })

  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP)
  })

  test('Normal: the picks show in dependency order with their role, commit, message and result', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    for (const column of ['order', 'role', 'commit', 'message', 'result']) {
      await expect(page.getByRole('columnheader', { name: text(texts, `agentTeam.integration.columns.${column}`) })).toBeVisible()
    }
    const rows = page.getByRole('row')
    await expect(rows.filter({ hasText: 'Test Engineer' })).toContainText('5be2d10')
    await expect(rows.filter({ hasText: A_PICK })).toContainText(text(texts, 'agentTeam.integration.results.applied'))
    await expect(rows.filter({ hasText: 'Document the export' })).toContainText(text(texts, 'agentTeam.integration.results.waiting'))
    await expect(page.getByText('team/314/integration').first()).toBeVisible()
    await expect(page.getByText('a3f9c21').first()).toBeVisible()
  })

  test('Normal: the candidate commit and the checks with their exit codes show once recorded', async ({ page }) => {
    await openIntegration(page, aDetail(aVerifiedIntegration()))
    await expect(page.getByText('7c2d9e1').first()).toBeVisible()
    const passed = page.getByText('uv run ruff check')
    const failed = page.getByText('pnpm run typecheck')
    await expect(passed).toBeVisible()
    await expect(failed).toBeVisible()
    await expect(passed.locator('xpath=ancestor::*[self::li or self::tr][1]')).toContainText('0')
    await expect(failed.locator('xpath=ancestor::*[self::li or self::tr][1]')).toContainText('1')
  })

  test('Empty: the screen waits for handoffs and names the roles whose handoff is not accepted', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page, anEmptyDetail())
    await expect(page.getByText(text(texts, 'agentTeam.integration.states.empty'))).toBeVisible()
    for (const role of ROLES_WAITING) {
      await expect(page.getByText(role).first()).toBeVisible()
    }
    await expect(page.getByRole('row')).toHaveCount(0)
  })

  test('Loading: placeholders show until the integration is released', async ({ page }) => {
    const shared = sharedTexts()
    await asPersona(page, 'U47')
    const release = await hold(page, READ_PATH)
    await page.goto(ROUTE)
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await expect(page.getByText(text(shared, 'agentTeam.shared.loading')).first()).toBeVisible()
    await expect(page.getByText(A_PICK)).toHaveCount(0)
    await release(aDetail(aConflictingIntegration()))
    await expect(page.getByText(A_PICK)).toBeVisible()
    await expect(page.locator('[aria-busy="true"]')).toHaveCount(0)
  })

  test('Error: a refused read shows the error alert and no pick', async ({ page }) => {
    await asPersona(page, 'U47')
    await refuse(page, READ_PATH, ERROR_CODE, { run: String(RUN) })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert').first()).toBeVisible()
    await expect(page.getByText(A_PICK)).toHaveCount(0)
  })

  test('Read-only: a finished run shows its values and offers no action', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page, aDetail(aVerifiedIntegration('finished')))
    await expect(page.getByText(A_PICK)).toBeVisible()
    for (const action of ['openTheContract', 'openTheBranch', 'stopTheRun', 'openTheVerification']) {
      const name = text(texts, `agentTeam.integration.actions.${action}`)
      await expect(page.getByRole('button', { name })).toHaveCount(0)
      await expect(page.getByRole('link', { name })).toHaveCount(0)
    }
  })

  test('Offline: a phone says the screen is not available offline and reloads when the network is back', async ({
    page,
  }) => {
    const shared = sharedTexts()
    await page.setViewportSize(PHONE)
    await openIntegration(page)
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await page.context().setOffline(true)
    await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeVisible()
    await page.context().setOffline(false)
    await page.evaluate(() => window.dispatchEvent(new Event('online')))
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline'))).toHaveCount(0)
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly'))).toBeVisible()
  })

  test('Phone: the screen asks to continue on a larger screen', async ({ page }) => {
    const shared = sharedTexts()
    await page.setViewportSize(PHONE)
    await openIntegration(page)
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await expect(page.getByText(A_PICK)).toHaveCount(0)
  })

  test('Criterion 8: a conflict shows its files, roles, commits, time and contract version, and offers no fix', async ({
    page,
  }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    const pick = page.getByRole('row').filter({ hasText: 'Export button on the payslip list' })
    await expect(pick).toContainText(text(texts, 'agentTeam.integration.results.conflictAborted'))
    const conflict = page
      .getByText('services/payroll/routes')
      .locator('xpath=ancestor::*[self::section or self::div][1]')
    await expect(conflict).toContainText('Backend Engineer')
    await expect(conflict).toContainText('Frontend Engineer')
    await expect(conflict).toContainText('9d07a1e')
    await expect(conflict).toContainText('e88f3c4')
    await expect(conflict).toContainText('14:22')
    await expect(conflict).toContainText('3')
    await expect(page.getByRole('button', { name: FIX_NAME })).toHaveCount(0)
    await expect(page.getByRole('link', { name: FIX_NAME })).toHaveCount(0)
  })

  test('Open the contract goes to the approvals', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    await page.getByRole('link', { name: text(texts, 'agentTeam.integration.actions.openTheContract') }).click()
    await expect(page).toHaveURL(/\/agent-team\/approvals$/)
  })

  test('Open the branch opens the integration branch in GitHub', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    await expect(page.getByRole('link', { name: text(texts, 'agentTeam.integration.actions.openTheBranch') })).toHaveAttribute(
      'href',
      BRANCH_URL,
    )
  })

  test('Open the verification is absent until a verification is recorded', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    await expect(page.getByText(A_PICK)).toBeVisible()
    await expect(page.getByRole('link', { name: text(texts, 'agentTeam.integration.actions.openTheVerification') })).toHaveCount(0)
  })

  test('Open the verification goes to the recorded verification', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page, aDetail(aVerifiedIntegration()))
    await page.getByRole('link', { name: text(texts, 'agentTeam.integration.actions.openTheVerification') }).click()
    await expect(page).toHaveURL(new RegExp(`/agent-team/verifications/${VERIFICATION_ID}$`))
  })

  test('Stop the run posts the stop of its run', async ({ page }) => {
    const texts = screenTexts(SCREEN)
    await openIntegration(page)
    await serve(page, STOP_PATH, aDetail(aConflictingIntegration('stopped')), { method: 'POST' })
    const posts = await record(page, STOP_PATH)
    await page.getByRole('button', { name: text(texts, 'agentTeam.integration.actions.stopTheRun') }).click()
    await expect.poll(() => posts.length).toBe(1)
  })
})
