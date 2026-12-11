import type { Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import { screenTexts, sharedTexts, text } from '../support/texts'
import {
  aContract,
  APPROVALS_ROUTE,
  CONTRACT_ID,
  CONTRACT_PATH,
  CONTRACT_ROUTE,
  CONTRACT_STATES,
  FINAL_STATES,
  OVERLAP_PATH,
  OVERLAP_ROLES,
  served,
  servedEmpty,
  UNCHECKED_CRITERION,
} from './work-contract.data'
import type { ContractState } from './work-contract.data'

// S-F25-29 Work contract for U47, route /agent-team/contracts/:contractId, data stood in with page.route.

const MUTATING = ['askForARevision', 'approveTheContract', 'stopTheRun']
const COMMENT = 'Give the file name criterion a check.'

async function open(page: Page, state: ContractState = 'proposed'): Promise<void> {
  await asPersona(page, 'U47')
  await serve(page, CONTRACT_PATH, served(state))
  await page.goto(CONTRACT_ROUTE)
}

async function expectNoAction(page: Page, name: string): Promise<void> {
  const action = page.getByRole('button', { name }).or(page.getByRole('link', { name }))
  if ((await action.count()) > 0) await expect(action.first()).toBeDisabled()
}

test.describe('S-F25-29 Work contract', () => {
  test('Normal shows the criteria with their checks, the contracts, the roles, the checks and the evidence', async ({
    page,
  }) => {
    const t = screenTexts('workContract')
    const data = aContract()
    await open(page)
    await expect(page.getByRole('heading', { name: text(t, 'agentTeam.workContract.title') }).first()).toBeVisible()
    await expect(page.getByText(data.ticket.title).first()).toBeVisible()
    await expect(page.getByText(data.starting_commit.slice(0, 7)).first()).toBeVisible()
    for (const criterion of data.acceptance_criteria) {
      await expect(page.getByText(criterion.text)).toBeVisible()
      if (criterion.check) await expect(page.getByText(criterion.check)).toBeVisible()
    }
    for (const shared of data.shared_contracts) await expect(page.getByText(shared)).toBeVisible()
    for (const role of data.file_ownership) {
      await expect(page.getByText(role.role, { exact: true }).first()).toBeVisible()
      await expect(page.getByText(role.paths[0]).first()).toBeVisible()
    }
    for (const check of data.required_checks) {
      await expect(page.getByText(check, { exact: true }).first()).toBeVisible()
    }
    for (const item of data.handoff_evidence) await expect(page.getByText(item).first()).toBeVisible()
    await expect(page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.askForARevision') })).toBeVisible()
    await expect(page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.approveTheContract') })).toBeVisible()
    await expect(page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.stopTheRun') })).toBeVisible()
    await expect(page.getByRole('link', { name: text(t, 'agentTeam.workContract.actions.openTheStudyNote') })).toBeVisible()
  })

  test('Empty says no contract yet while the Architect writes it', async ({ page }) => {
    const t = screenTexts('workContract')
    await asPersona(page, 'U47')
    await serve(page, CONTRACT_PATH, servedEmpty())
    await page.goto(CONTRACT_ROUTE)
    await expect(page.getByText(text(t, 'agentTeam.workContract.states.empty')).first()).toBeVisible()
    await expect(page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.approveTheContract') })).toHaveCount(0)
  })

  test('Loading shows the headings and placeholders until the contract arrives', async ({ page }) => {
    const t = screenTexts('workContract')
    const first = aContract().acceptance_criteria[0].text
    await asPersona(page, 'U47')
    const release = await hold(page, CONTRACT_PATH)
    await page.goto(CONTRACT_ROUTE)
    await expect(page.getByRole('heading', { name: text(t, 'agentTeam.workContract.title') }).first()).toBeVisible()
    await expect(page.getByText(first)).toHaveCount(0)
    await release(served())
    await expect(page.getByText(first)).toBeVisible()
  })

  test('Error shows the error alert with the Architect reason when the contract cannot be written', async ({
    page,
  }) => {
    const t = screenTexts('workContract')
    await asPersona(page, 'U47')
    await refuse(page, CONTRACT_PATH, 'contract-not-written', { reason: 'no study note' }, { method: 'GET' })
    await page.goto(CONTRACT_ROUTE)
    const alert = page.getByRole('alert').first()
    await expect(alert).toBeVisible()
    await expect(alert).toContainText(text(t, 'agentTeam.workContract.states.error'))
    await expect(alert).toContainText('no study note')
  })

  test('Read-only offers no action on a closed contract', async ({ page }) => {
    const t = screenTexts('workContract')
    await open(page, 'closed')
    await expect(page.getByText(aContract().acceptance_criteria[0].text)).toBeVisible()
    for (const key of MUTATING) await expectNoAction(page, text(t, `agentTeam.workContract.actions.${key}`))
  })

  test('Offline says so on a phone and reloads the screen when the network is back', async ({ page }) => {
    const shared = sharedTexts()
    const t = screenTexts('workContract')
    await page.setViewportSize(PHONE)
    await open(page)
    await expect(page.getByRole('heading', { name: text(t, 'agentTeam.workContract.title') }).first()).toBeVisible()
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly')).first()).toBeVisible()
    await page.context().setOffline(true)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeVisible()
    await page.context().setOffline(false)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline')).first()).toBeHidden()
    await expect(page.getByRole('heading', { name: text(t, 'agentTeam.workContract.title') }).first()).toBeVisible()
  })

  test('A phone asks to continue on a larger screen', async ({ page }) => {
    const shared = sharedTexts()
    await page.setViewportSize(PHONE)
    await open(page)
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly')).first()).toBeVisible()
  })

  for (const state of CONTRACT_STATES) {
    const final = FINAL_STATES.includes(state)
    test(`The ${state} contract shows its badge and ${final ? 'is read-only' : 'offers its actions'}`, async ({
      page,
    }) => {
      const t = screenTexts('workContract')
      await open(page, state)
      await expect(page.getByText(text(t, `agentTeam.workContract.badges.${state}`), { exact: true }).first()).toBeVisible()
      for (const key of MUTATING) {
        const name = text(t, `agentTeam.workContract.actions.${key}`)
        if (final) await expectNoAction(page, name)
        else await expect(page.getByRole('button', { name })).toBeEnabled()
      }
    })
  }

  test('A file owned by two roles is flagged with the file and both roles', async ({ page }) => {
    const t = screenTexts('workContract')
    await open(page)
    const flag = page.getByText(text(t, 'agentTeam.workContract.flags.overlap')).first()
    await expect(flag).toBeVisible()
    const line = page.locator('*', { has: flag }).filter({ hasText: OVERLAP_PATH }).last()
    for (const role of OVERLAP_ROLES) await expect(line).toContainText(role)
  })

  test('A criterion without a check is flagged as a gap', async ({ page }) => {
    const t = screenTexts('workContract')
    await open(page)
    await expect(page.getByText(text(t, 'agentTeam.workContract.flags.gap')).first()).toBeVisible()
    const criterion = aContract().acceptance_criteria[UNCHECKED_CRITERION - 1]
    await expect(page.getByText(criterion.text)).toBeVisible()
  })

  test('Ask for a revision posts the comment to the revise action', async ({ page }) => {
    const t = screenTexts('workContract')
    await asPersona(page, 'U47')
    await serve(page, CONTRACT_PATH, served())
    const posts = await record(page, `contracts/${CONTRACT_ID}/revise`)
    await page.goto(CONTRACT_ROUTE)
    await page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.askForARevision') }).click()
    await page.getByRole('textbox').fill(COMMENT)
    await page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.askForARevision') }).last().click()
    await expect.poll(() => posts.length).toBe(1)
    expect(posts[0]).toMatchObject({ comment: COMMENT })
  })

  test('Stop the run posts to the stop action', async ({ page }) => {
    const t = screenTexts('workContract')
    await asPersona(page, 'U47')
    await serve(page, CONTRACT_PATH, served())
    const posts = await record(page, `contracts/${CONTRACT_ID}/stop`)
    await page.goto(CONTRACT_ROUTE)
    await page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.stopTheRun') }).click()
    const confirm = page.getByRole('dialog').getByRole('button', { name: text(t, 'agentTeam.workContract.actions.stopTheRun') })
    if (await confirm.isVisible()) await confirm.click()
    await expect.poll(() => posts.length).toBe(1)
  })

  test('Approve the contract opens the contract approval', async ({ page }) => {
    const t = screenTexts('workContract')
    await open(page)
    await page.getByRole('button', { name: text(t, 'agentTeam.workContract.actions.approveTheContract') }).click()
    await expect(page).toHaveURL(new RegExp(`${APPROVALS_ROUTE}$`))
  })
})
