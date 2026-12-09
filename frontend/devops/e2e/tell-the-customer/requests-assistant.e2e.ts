import type { Page, Route } from '@playwright/test'

import { test, expect } from '../fixtures/test'
import { textOf } from '../fixtures/texts'

/*
 * S-F25-20 Requests assistant. The devops service serves the assistant as the A2A agent mounted at /a2a
 * (backend/devops api/a2a_agent): JSON-RPC 2.0 `message/send`, answered with a task whose state is `completed`,
 * `input-required` (a write waits for its confirmation), `rejected` (another company) or `failed`.
 * The screen interprets no free text in P1 (F3 comes in P3): a question is an example button, the request number and,
 * for a comment, the comment; the call it sends is a `data` part {skill, arguments, confirmed}. The texts of the
 * screen are read from the catalogues (tellCustomer.assistant.*).
 */

const ROUTE = '/requests-assistant'
const AGENT_PATTERN = '**/a2a/'
const PHONE = { width: 390, height: 844 }
const DESKTOP = { width: 1280, height: 800 }
const LOAD_BUDGET_MS = 1000
const REQUEST_NUMBER = '1042'
const STATUS_ONE = 'Where is my request?'
const STATUS_ALL = 'What is the status of all my requests?'
const VOTE = 'I want to vote for a declined request'
const COMMENT = 'I want to comment on my request'
const PLANNED = 'Planned: the specification is approved; development is next.'

type TaskState = 'completed' | 'rejected' | 'failed' | 'input-required'

interface Answer {
  state: TaskState
  text: string
}

interface Call {
  skill: string
  arguments: Record<string, unknown>
  confirmed: boolean
}

interface Agent {
  calls: Call[]
}

function task(state: TaskState, text: string): Record<string, unknown> {
  return {
    jsonrpc: '2.0',
    id: 1,
    result: { kind: 'task', status: { state, message: { parts: [{ kind: 'text', text }] } } },
  }
}

async function standIn(page: Page, answer: (call: Call) => Answer, delayMs = 0): Promise<Agent> {
  const agent: Agent = { calls: [] }
  await page.route(AGENT_PATTERN, async (route: Route) => {
    const body = route.request().postDataJSON() as {
      params?: { message?: { parts?: { kind?: string; data?: Call }[] } }
    }
    const call = body.params?.message?.parts?.find((part) => part.kind === 'data')?.data
    if (!call) {
      await route.fulfill({ status: 400, json: {} })
      return
    }
    agent.calls.push(call)
    if (delayMs) await new Promise((resolve) => setTimeout(resolve, delayMs))
    const reply = answer(call)
    await route.fulfill({ json: task(reply.state, reply.text) })
  })
  return agent
}

async function choose(page: Page, example: string): Promise<void> {
  await page.getByRole('button', { name: example, exact: true }).click()
}

async function askAbout(page: Page, example: string): Promise<void> {
  await choose(page, example)
  await page.getByRole('textbox', { name: 'Request number' }).fill(REQUEST_NUMBER)
  await page.getByRole('button', { name: 'Ask', exact: true }).click()
}

const PERSONAS = [
  { name: 'U13 Owner', role: 'owner' },
  { name: 'U07 Administrator', role: 'administrator' },
]

const ENTITY_STATES = [
  { entity: 'E-F25-09 Request status', state: 'Planned', text: PLANNED },
  { entity: 'E-F25-09 Request status', state: 'Received', text: 'Received: we have your request and will study it.' },
  { entity: 'E-F25-09 Request status', state: 'Shipped', text: 'Shipped: it is in the release.' },
  { entity: 'E-F25-14 Vote', state: 'Counted', text: 'Counted: your vote is counted.' },
  { entity: 'E-F25-14 Vote', state: 'Withdrawn', text: 'Withdrawn: your vote is withdrawn.' },
  { entity: 'E-F25-01 Bug or feature request', state: 'Active', text: 'Active: the request is open.' },
]

test.describe('S-F25-20 Requests assistant', () => {
  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP)
  })

  test('Normal: asking about a request of my company tells its status in plain words', async ({ page }) => {
    const agent = await standIn(page, () => ({ state: 'completed', text: PLANNED }))
    await page.goto(ROUTE)
    await askAbout(page, STATUS_ONE)
    const log = page.getByRole('log')
    await expect(log.getByText(STATUS_ONE)).toBeVisible()
    await expect(log.getByText(PLANNED)).toBeVisible()
    expect(agent.calls).toEqual([
      { skill: 'request-status-get', arguments: { request_id: REQUEST_NUMBER }, confirmed: false },
    ])
  })

  test('Refused: asking about another company request is refused with the D122 pattern', async ({ page }) => {
    await standIn(page, () => ({ state: 'rejected', text: 'This request belongs to another company.' }))
    await page.goto(ROUTE)
    await askAbout(page, STATUS_ONE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert).toContainText('another company')
    await expect(alert.getByRole('button', { name: /retry|try again/i })).toBeVisible()
    await expect(page.getByText(PLANNED)).toHaveCount(0)
  })

  test('Vote: a vote cast from the conversation is counted once confirmed', async ({ page }) => {
    const agent = await standIn(page, (call) =>
      call.confirmed
        ? { state: 'completed', text: 'Counted: your vote is counted.' }
        : { state: 'input-required', text: 'Vote for this request?' },
    )
    await page.goto(ROUTE)
    await askAbout(page, VOTE)
    await page.getByRole('button', { name: 'Confirm', exact: true }).click()
    await expect(page.getByRole('log').getByText('Counted: your vote is counted.')).toBeVisible()
    expect(agent.calls.map((call) => [call.skill, call.confirmed])).toEqual([
      ['request-vote-cast', false],
      ['request-vote-cast', true],
    ])
  })

  test('Comment: a comment from the conversation is added once confirmed', async ({ page }) => {
    const agent = await standIn(page, (call) =>
      call.confirmed
        ? { state: 'completed', text: 'Your comment is added.' }
        : { state: 'input-required', text: 'Add this comment?' },
    )
    await page.goto(ROUTE)
    await choose(page, COMMENT)
    await page.getByRole('textbox', { name: 'Request number' }).fill(REQUEST_NUMBER)
    await page.getByRole('textbox', { name: 'Comment', exact: true }).fill('Please add it to the next release.')
    await page.getByRole('button', { name: 'Ask', exact: true }).click()
    await page.getByRole('button', { name: 'Confirm', exact: true }).click()
    await expect(page.getByRole('log').getByText('Your comment is added.')).toBeVisible()
    expect(agent.calls[1]?.arguments['comment']).toBe('Please add it to the next release.')
  })

  for (const persona of PERSONAS) {
    for (const entry of ENTITY_STATES) {
      test(`Entity states: ${entry.entity} ${entry.state} is shown to ${persona.name}`, async ({ page }) => {
        await page.setExtraHTTPHeaders({ 'X-SimpleERP-Role': persona.role })
        await standIn(page, () => ({ state: 'completed', text: entry.text }))
        await page.goto(ROUTE)
        await askAbout(page, STATUS_ONE)
        await expect(page.getByRole('log').getByText(entry.text)).toBeVisible()
      })
    }
  }

  test('Empty: example questions show before anything is asked', async ({ page }) => {
    await standIn(page, () => ({ state: 'completed', text: PLANNED }))
    await page.goto(ROUTE)
    await expect(page.getByRole('heading', { name: textOf('tellCustomer.assistant.examples') })).toBeVisible()
    await expect(page.getByRole('button', { name: STATUS_ONE, exact: true })).toBeVisible()
    await expect(page.getByRole('button', { name: STATUS_ALL, exact: true })).toBeVisible()
  })

  test('Loading: placeholders show at once and the data replaces them within one second', async ({ page }) => {
    await standIn(page, () => ({ state: 'completed', text: PLANNED }), 300)
    await page.goto(ROUTE)
    await choose(page, STATUS_ALL)
    await expect(page.getByTestId('placeholder-row').first()).toBeVisible()
    await expect(page.getByRole('log').getByText(PLANNED)).toBeVisible({ timeout: LOAD_BUDGET_MS })
    await expect(page.getByTestId('placeholder-row')).toHaveCount(0)
  })

  test('Error: a failed call shows the D122 pattern and keeps the typed request number', async ({ page }) => {
    await standIn(page, () => ({ state: 'failed', text: 'The assistant could not answer.' }))
    await page.goto(ROUTE)
    await askAbout(page, STATUS_ONE)
    const alert = page.getByRole('alert')
    await expect(alert).toBeVisible()
    await expect(alert.getByRole('button', { name: /retry|try again/i })).toBeVisible()
    await expect(page.getByRole('textbox', { name: 'Request number' })).toHaveValue(REQUEST_NUMBER)
  })

  test('Read-only: own company only, with the answer shown and no edit offered', async ({ page }) => {
    await standIn(page, () => ({ state: 'completed', text: PLANNED }))
    await page.goto(ROUTE)
    await askAbout(page, STATUS_ONE)
    await expect(page.getByText('Read only: Own company only')).toBeVisible()
    await expect(page.getByRole('log').getByText(PLANNED)).toBeVisible()
    await expect(page.getByRole('button', { name: /edit|delete/i })).toHaveCount(0)
  })

  test('Offline: on a phone the assistant says it is offline, queues the question and answers it once back', async ({
    page,
    context,
  }) => {
    await page.setViewportSize(PHONE)
    const agent = await standIn(page, () => ({ state: 'completed', text: PLANNED }))
    await page.goto(ROUTE)
    await context.setOffline(true)
    await choose(page, STATUS_ALL)
    await expect(page.getByText(textOf('tellCustomer.assistant.offline'))).toBeVisible()
    await expect(page.getByText(textOf('tellCustomer.assistant.queued'))).toBeVisible()
    expect(agent.calls).toEqual([])
    await context.setOffline(false)
    await expect(page.getByRole('log').getByText(PLANNED)).toBeVisible()
    await expect(page.getByRole('status').filter({ hasText: '1 answered while you were offline' })).toBeVisible()
    expect(agent.calls.map((call) => call.skill)).toEqual(['request-status-list'])
  })
})
