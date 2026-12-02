import type { Locator, Page } from '@playwright/test'

import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import type { Persona } from '../support/agentTeam'
import { screenTexts, text } from '../support/texts'
import {
  LAST_CHECK,
  LAST_EXIT_CODE,
  normalRun,
  REFUSED_WRITE_PATH,
  ROLE_NAMES,
  ROLES_ROUTE,
  ROUTE,
  RUN_ID,
  RUN_STOP_PATH,
  STARTING_COMMIT,
  stopWorkerPath,
  stoppedRun,
  TICKET_ID,
  threeWorkers,
  WORKERS_PATH,
  workersBody,
} from './agent-workers.data'
import type { RoleState, WorkerState } from './agent-workers.data'

// S-F25-31 Agent workers: the workers of a run, each in its own worktree (FL-F25-08 step 3, UC-F25-31).
// Data of the devops service stood in with page.route (../support/agentTeam.ts): GET runs/{run_id}/workers.

const PREFIX = 'agentTeam.agentWorkers.agentTeam.agentWorkers'
const PERSONAS: Persona[] = ['U47', 'U48']
const ROLE_STATES: Array<[RoleState, string]> = [
  ['Active', 'active'],
  ['Suspended', 'suspended'],
  ['Retired', 'retired'],
]
const WORKER_STATES: Array<[WorkerState, string]> = [
  ['handed_over', 'handedOver'],
  ['working', 'working'],
  ['waiting', 'waiting'],
]
const COLUMNS = ['role', 'branch', 'task', 'tools', 'turns', 'cost', 'state']

function words(): (path: string, values?: Record<string, string>) => string {
  const texts = screenTexts('agentWorkers')
  return (path, values) => text(texts, `${PREFIX}.${path}`, values)
}

async function open(page: Page, persona: Persona, roleState: RoleState = 'Active'): Promise<void> {
  await asPersona(page, persona)
  await serve(page, WORKERS_PATH, workersBody(normalRun(roleState)))
  await page.goto(ROUTE)
}

function rowOf(page: Page, roleName: string): Locator {
  return page.getByRole('row').filter({ hasText: roleName })
}

test.describe('S-F25-31 Agent workers', () => {
  test('Normal shows the header and one row per worker with its branch, task, tools, turns, cost and state', async ({
    page,
  }) => {
    const t = words()
    await open(page, 'U47')
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible()
    await expect(page.getByText(`${RUN_ID}`).first()).toBeVisible()
    await expect(page.getByText(`${TICKET_ID}`).first()).toBeVisible()
    await expect(page.getByText(STARTING_COMMIT).first()).toBeVisible()
    for (const column of COLUMNS) {
      await expect(page.getByRole('columnheader', { name: t(`columns.${column}`) })).toBeVisible()
    }
    const backend = rowOf(page, ROLE_NAMES.backend)
    await expect(backend).toContainText('team/314/backend')
    await expect(backend).toContainText('T1')
    await expect(backend).toContainText('write, test')
    await expect(backend).toContainText('31/60')
    await expect(backend).toContainText('0.64')
    await expect(rowOf(page, ROLE_NAMES.reviewer)).toContainText('read only')
    await expect(page.getByText('1.03').first()).toBeVisible()
    await expect(page.getByText('5.00').first()).toBeVisible()
  })

  for (const [state, key] of WORKER_STATES) {
    test(`Normal shows the worker state ${state.replace('_', ' ')} on its row`, async ({ page }) => {
      const t = words()
      await open(page, 'U47')
      const row = page.getByRole('row').filter({ hasText: t(`states.${key}`) })
      await expect(row.first()).toBeVisible()
    })
  }

  test('Empty says that the contract waits for approval and shows no worker', async ({ page }) => {
    const t = words()
    await asPersona(page, 'U47')
    await serve(page, WORKERS_PATH, workersBody(null))
    await page.goto(ROUTE)
    await expect(page.getByText(t('states.empty'))).toBeVisible()
    await expect(rowOf(page, ROLE_NAMES.backend)).toHaveCount(0)
  })

  test('Loading shows the headings and the table as placeholders until the values follow', async ({ page }) => {
    await asPersona(page, 'U47')
    const release = await hold(page, WORKERS_PATH)
    await page.goto(ROUTE)
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await expect(page.getByText(ROLE_NAMES.backend)).toHaveCount(0)
    await release(workersBody(normalRun()))
    await expect(page.getByText(ROLE_NAMES.backend).first()).toBeVisible()
    await expect(page.locator('[aria-busy="true"]')).toHaveCount(0)
  })

  test('Error shows the message pattern of D122 when the workers cannot be read', async ({ page }) => {
    await asPersona(page, 'U47')
    await refuse(page, WORKERS_PATH, 'AGENT-TEAM-01', { run: String(RUN_ID) }, { method: 'GET' })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert').first()).toBeVisible()
  })

  test('Error shows a stopped worker with its blocker and its last check with the exit code', async ({ page }) => {
    const t = words()
    await asPersona(page, 'U47')
    await serve(page, WORKERS_PATH, workersBody(stoppedRun()))
    await page.goto(ROUTE)
    await expect(rowOf(page, ROLE_NAMES.backend)).toContainText(t('states.stopped'))
    await expect(page.getByText(LAST_CHECK).first()).toBeVisible()
    await expect(page.getByText(new RegExp(`\\b${LAST_EXIT_CODE}\\b`)).first()).toBeVisible()
  })

  test('Read-only shows the values and offers no action', async ({ page }) => {
    const t = words()
    await asPersona(page, 'U47')
    await serve(page, WORKERS_PATH, workersBody({ ...normalRun(), contract: { version: 2, state: 'Locked' } }))
    await page.goto(ROUTE)
    await expect(page.getByText(t('states.readOnly'))).toBeVisible()
    await expect(rowOf(page, ROLE_NAMES.backend)).toContainText('31/60')
    await expect(page.getByRole('button', { name: t('actions.stopThisWorker') })).toHaveCount(0)
    await expect(page.getByRole('button', { name: t('actions.stopTheRun') })).toHaveCount(0)
  })

  test('Offline says that the screen is not available offline and reloads when the network is back', async ({
    page,
    context,
  }) => {
    const t = words()
    await page.setViewportSize(PHONE)
    await open(page, 'U47')
    await expect(page.getByText(t('states.largerScreen'))).toBeVisible()
    await context.setOffline(true)
    await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    await expect(page.getByText(t('states.offline'), { exact: true })).toBeVisible()
    await expect(page.getByText(t('states.offlineWhy'), { exact: true })).toBeVisible()
    await context.setOffline(false)
    await page.evaluate(() => window.dispatchEvent(new Event('online')))
    await expect(page.getByText(t('states.offline'), { exact: true })).toHaveCount(0)
    await expect(page.getByText(t('states.largerScreen'))).toBeVisible()
  })

  test('A phone asks to continue on a larger screen', async ({ page }) => {
    const t = words()
    await page.setViewportSize(PHONE)
    await open(page, 'U47')
    await expect(page.getByText(t('states.largerScreen'))).toBeVisible()
  })

  for (const persona of PERSONAS) {
    for (const [roleState, key] of ROLE_STATES) {
      test(`Role state ${roleState} shows its badge on each worker for ${persona}`, async ({ page }) => {
        const t = words()
        await open(page, persona, roleState)
        for (const name of [ROLE_NAMES.test, ROLE_NAMES.backend, ROLE_NAMES.frontend]) {
          await expect(rowOf(page, name).getByText(t(`badges.${key}`), { exact: true })).toBeVisible()
        }
      })
    }

    test(`Stop the run posts runs/{run_id}/stop for ${persona}`, async ({ page }) => {
      const t = words()
      await asPersona(page, persona)
      await serve(page, WORKERS_PATH, workersBody(normalRun()))
      const posts = await record(page, RUN_STOP_PATH, 'POST')
      await page.goto(ROUTE)
      await page.getByRole('button', { name: t('actions.stopTheRun') }).click()
      await expect.poll(() => posts.length).toBe(1)
    })

    test(`Stop this worker posts runs/{run_id}/workers/{role}/stop for ${persona}`, async ({ page }) => {
      const t = words()
      await asPersona(page, persona)
      await serve(page, WORKERS_PATH, workersBody(normalRun()))
      const posts = await record(page, stopWorkerPath(ROLE_NAMES.backend), 'POST')
      await page.goto(ROUTE)
      const stop = rowOf(page, ROLE_NAMES.backend).getByRole('button', { name: t('actions.stopThisWorker') })
      await stop.click()
      await expect.poll(() => posts.length).toBe(1)
    })
  }

  test('An approved contract with three roles shows three workers, each with its own worktree and branch from the one starting commit', async ({
    page,
  }) => {
    await asPersona(page, 'U47')
    const workers = threeWorkers()
    await serve(page, WORKERS_PATH, workersBody({ ...normalRun(), workers }))
    await page.goto(ROUTE)
    await expect(page.getByText(STARTING_COMMIT)).toHaveCount(1)
    for (const worker of workers) {
      const row = rowOf(page, worker.role.name)
      await expect(row).toHaveCount(1)
      await expect(row).toContainText(String(worker.branch))
      await expect(row).toContainText(String(worker.worktree))
    }
    expect(new Set(workers.map((worker) => worker.branch)).size).toBe(workers.length)
    expect(new Set(workers.map((worker) => worker.worktree)).size).toBe(workers.length)
  })

  test('A refused write to a file of another role shows as a blocker with Open', async ({ page }) => {
    const t = words()
    await open(page, 'U47')
    await expect(page.getByText(REFUSED_WRITE_PATH).first()).toBeVisible()
    const action = page
      .getByRole('link', { name: t('actions.open') })
      .or(page.getByRole('button', { name: t('actions.open') }))
    await expect(action.first()).toBeVisible()
  })

  test('Open the role goes to the agent roles', async ({ page }) => {
    const t = words()
    await open(page, 'U48')
    await rowOf(page, ROLE_NAMES.backend).getByRole('link', { name: t('actions.openTheRole') }).click()
    await expect(page).toHaveURL(ROLES_ROUTE)
  })
})
