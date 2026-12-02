import type { Locator, Page } from '@playwright/test'
import { test, expect } from '../../fixtures/test'
import { asPersona, hold, PHONE, record, refuse, serve } from '../support/agentTeam'
import type { Persona } from '../support/agentTeam'
import { type Texts, screenTexts, sharedTexts, text } from '../support/texts'
import {
  aCheckpoint,
  aRun,
  aRunList,
  checkpointPath,
  MISSING_COMMIT,
  RUNS_PATH,
  STARTING_COMMIT,
  theRerunAnswer,
  theThreeRuns,
} from './run-resume.data'
import type { RunCheckpoint, RunState } from './run-resume.data'

// S-F25-37 Run resume, the hosting engineer's screen (U48): route /agent-team/runs, data stood in with page.route.
// Texts come from the catalogue keys agentTeam.runResume.*, never from written strings. No pixel snapshot.

const ROUTE = '/agent-team/runs'
const SHORT_COMMIT = STARTING_COMMIT.slice(0, 7)
const STATES: RunState[] = ['queued', 'active', 'interrupted', 'finished', 'abandoned']
const ACTIONS = ['rerunFromTheCheckpoint', 'openTheCheckpoint', 'abandon', 'moveInTheQueue'] as const
const COLUMNS = ['run', 'ticket', 'state', 'cause', 'lastCheckpoint', 'elapsed', 'cost']

async function open(page: Page, persona: Persona, runs: RunCheckpoint[]): Promise<void> {
  await asPersona(page, persona)
  await serve(page, RUNS_PATH, aRunList(runs))
  for (const run of runs) await serve(page, checkpointPath(run.run), aCheckpoint(run))
  await page.goto(ROUTE)
}

function rowsOf(page: Page): Locator {
  return page.getByRole('table').getByRole('row').filter({ has: page.getByRole('cell') })
}

test.describe('S-F25-37 Run resume', () => {
  let texts: Texts = {}

  test.beforeEach(() => {
    texts = screenTexts('runResume')
  })

  function action(page: Page, key: (typeof ACTIONS)[number]): Locator {
    return page.getByRole('button', { name: text(texts, `agentTeam.runResume.actions.${key}`) })
  }

  test('Normal: the runs show state, cause, last checkpoint, elapsed time and cost, and the checkpoint of run 81', async ({
    page,
  }) => {
    await open(page, 'U48', theThreeRuns())
    await expect(page.getByRole('heading', { name: text(texts, 'agentTeam.runResume.title') })).toBeVisible()
    for (const column of COLUMNS) {
      await expect(
        page.getByRole('table').getByRole('columnheader', { name: text(texts, `agentTeam.runResume.columns.${column}`) }),
      ).toBeVisible()
    }
    const rows = rowsOf(page)
    await expect(rows).toHaveCount(4)
    await expect(rows.nth(0)).toContainText('314')
    await expect(rows.nth(0)).toContainText(text(texts, 'agentTeam.runResume.badges.interrupted'))
    await expect(rows.nth(0)).toContainText('4.10')
    await expect(rows.nth(0)).toContainText('USD')
    await expect(rows.nth(1)).toContainText(text(texts, 'agentTeam.runResume.badges.active'))
    await expect(rows.nth(2)).toContainText(text(texts, 'agentTeam.runResume.badges.queued'))
    await expect(page.getByText(SHORT_COMMIT).first()).toBeVisible()
    await expect(page.getByText('team/T1.34/backend')).toBeVisible()
    for (const kpi of ['active', 'queued', 'interrupted']) {
      await expect(page.getByText(text(texts, `agentTeam.runResume.kpi.${kpi}`)).first()).toBeVisible()
    }
  })

  test('Empty: the screen says there is no run on this repository yet', async ({ page }) => {
    await open(page, 'U48', [])
    await expect(page.getByText(text(texts, 'agentTeam.runResume.states.empty'))).toBeVisible()
    await expect(rowsOf(page)).toHaveCount(0)
  })

  test('Loading: the headings and the table show as placeholders until the values arrive', async ({ page }) => {
    await asPersona(page, 'U48')
    const release = await hold(page, RUNS_PATH)
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: text(texts, 'agentTeam.runResume.title') })).toBeVisible()
    await expect(page.getByText(text(texts, 'agentTeam.runResume.states.loading'))).toBeVisible()
    await expect(page.locator('[aria-busy="true"]').first()).toBeVisible()
    await serve(page, checkpointPath(81), aCheckpoint(aRun('interrupted')))
    await release(aRunList(theThreeRuns()))
    await expect(page.getByText(text(texts, 'agentTeam.runResume.states.loading'))).toHaveCount(0)
    await expect(page.getByText(text(texts, 'agentTeam.runResume.badges.interrupted')).first()).toBeVisible()
  })

  test('Error: a run that cannot resume names the missing commit', async ({ page }) => {
    await asPersona(page, 'U48')
    await serve(page, RUNS_PATH, aRunList([aRun('interrupted')]))
    await refuse(page, checkpointPath(81), 'DEVOPS-RUN-CHECKPOINT-COMMIT-MISSING', {
      commit: MISSING_COMMIT.slice(0, 7),
    })
    await page.goto(ROUTE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText(MISSING_COMMIT.slice(0, 7))
    await expect(alert).toContainText('DEVOPS-RUN-CHECKPOINT-COMMIT-MISSING')
  })

  test('Error: a run with an unreadable checkpoint is named with its error code', async ({ page }) => {
    await asPersona(page, 'U48')
    await serve(page, RUNS_PATH, aRunList([aRun('interrupted')]))
    await refuse(page, checkpointPath(81), 'DEVOPS-RUN-CHECKPOINT-UNREADABLE', { run: '81' })
    await page.goto(ROUTE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('DEVOPS-RUN-CHECKPOINT-UNREADABLE')
  })

  test('Error: a refused list of runs shows the error message', async ({ page }) => {
    await asPersona(page, 'U48')
    await refuse(page, RUNS_PATH, 'DEVOPS-RUNS-UNAVAILABLE', {}, { status: 500 })
    await page.goto(ROUTE)
    await expect(page.getByRole('alert')).toContainText(text(texts, 'agentTeam.runResume.states.error'))
  })

  test('Read-only: a Finished run shows its checkpoint and metrics and offers no action', async ({ page }) => {
    await open(page, 'U48', [aRun('finished')])
    await expect(page.getByText(text(texts, 'agentTeam.runResume.badges.finished')).first()).toBeVisible()
    await expect(page.getByText(text(texts, 'agentTeam.runResume.states.readOnly'))).toBeVisible()
    await expect(page.getByText(SHORT_COMMIT).first()).toBeVisible()
    for (const key of ACTIONS) await expect(action(page, key)).toHaveCount(0)
  })

  test('Offline: the screen says it is not available offline, at the phone size', async ({ page }) => {
    const shared = sharedTexts()
    await open(page, 'U48', theThreeRuns())
    await page.setViewportSize(PHONE)
    await expect(page.getByText(text(shared, 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await page.context().setOffline(true)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline'))).toBeVisible()
    await page.context().setOffline(false)
    await expect(page.getByText(text(shared, 'agentTeam.shared.offline'))).toHaveCount(0)
  })

  test('Phone: the screen asks to continue on a larger screen', async ({ page }) => {
    await page.setViewportSize(PHONE)
    await open(page, 'U48', theThreeRuns())
    await expect(page.getByText(text(sharedTexts(), 'agentTeam.shared.desktopOnly'))).toBeVisible()
    await expect(page.getByRole('table')).toHaveCount(0)
  })

  for (const state of STATES) {
    test(`Entity state ${state}: the run shows its ${state} badge`, async ({ page }) => {
      await open(page, 'U48', [aRun(state)])
      await expect(page.getByText(text(texts, `agentTeam.runResume.badges.${state}`)).first()).toBeVisible()
      if (state === 'finished' || state === 'abandoned') {
        await expect(page.getByText(text(texts, 'agentTeam.runResume.states.readOnly'))).toBeVisible()
        for (const key of ACTIONS) await expect(action(page, key)).toHaveCount(0)
      } else {
        await expect(action(page, 'openTheCheckpoint')).toBeVisible()
      }
      if (state === 'interrupted') {
        await expect(action(page, 'rerunFromTheCheckpoint')).toBeEnabled()
      }
      if (state === 'queued') await expect(action(page, 'moveInTheQueue')).toBeVisible()
    })
  }

  test('Persona U48: an Interrupted run offers Rerun from the checkpoint and Move in the queue', async ({ page }) => {
    await open(page, 'U48', theThreeRuns())
    await expect(action(page, 'rerunFromTheCheckpoint')).toBeVisible()
    await expect(action(page, 'moveInTheQueue')).toBeVisible()
    await expect(action(page, 'openTheCheckpoint')).toBeVisible()
  })

  test('Persona U47: the maintainer can open the checkpoint and abandon, not rerun or move in the queue', async ({
    page,
  }) => {
    await open(page, 'U47', theThreeRuns())
    await expect(action(page, 'openTheCheckpoint')).toBeVisible()
    await expect(action(page, 'abandon')).toBeVisible()
    await expect(action(page, 'rerunFromTheCheckpoint')).toHaveCount(0)
    await expect(action(page, 'moveInTheQueue')).toHaveCount(0)
  })

  test('Persona U13: the owner sees the runs with no action', async ({ page }) => {
    await open(page, 'U13', theThreeRuns())
    await expect(page.getByText(text(texts, 'agentTeam.runResume.badges.interrupted')).first()).toBeVisible()
    for (const key of ACTIONS) await expect(action(page, key)).toHaveCount(0)
  })

  test('Rerun: a run interrupted after the integration posts the rerun and shows Active with the same commit and branches', async ({
    page,
  }) => {
    await open(page, 'U48', theThreeRuns())
    const answer = theRerunAnswer()
    await serve(page, 'runs/81/rerun', aCheckpoint(answer), { method: 'POST' })
    await serve(page, checkpointPath(81), aCheckpoint(answer))
    const posts = await record(page, 'runs/81/rerun')
    await action(page, 'rerunFromTheCheckpoint').click()
    await expect.poll(() => posts.length).toBe(1)
    expect(answer.state).toBe('active')
    expect(answer.next_stage).toBe('verified')
    expect(answer.starting_commit).toBe(STARTING_COMMIT)
    expect(answer.worker_branches).toHaveLength(3)
    expect(answer.worker_branches.reduce((total, branch) => total + branch.commits, 0)).toBe(5)
    await expect(page.getByText(text(texts, 'agentTeam.runResume.badges.active')).first()).toBeVisible()
    await expect(page.getByText(SHORT_COMMIT).first()).toBeVisible()
    for (const branch of answer.worker_branches) await expect(page.getByText(branch.branch)).toBeVisible()
  })

  test('One run per repository: only one run is Active and the others are Queued', async ({ page }) => {
    await open(page, 'U48', theThreeRuns())
    await expect(rowsOf(page).filter({ hasText: text(texts, 'agentTeam.runResume.badges.active') })).toHaveCount(1)
    await expect(rowsOf(page).filter({ hasText: text(texts, 'agentTeam.runResume.badges.queued') })).toHaveCount(2)
  })

  test('Move in the queue: the new position is posted', async ({ page }) => {
    await open(page, 'U48', theThreeRuns())
    await serve(page, 'runs/84/move', aCheckpoint(aRun('queued', { run: 84, ticket: 321 })), { method: 'POST' })
    const posts = await record(page, 'runs/84/move')
    await page.getByRole('row', { name: /321/ }).click()
    await action(page, 'moveInTheQueue').click()
    await page.getByRole('spinbutton').fill('1')
    await page.getByRole('spinbutton').press('Enter')
    await expect.poll(() => posts.length).toBe(1)
    expect(posts[0]).toEqual({ position: 1 })
  })
})
