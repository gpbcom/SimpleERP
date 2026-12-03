import { flushPromises, mount, type DOMWrapper, type VueWrapper } from '@vue/test-utils'
import { createMemoryHistory, createRouter, type Router } from 'vue-router'
import { describe, expect, it } from 'vitest'

import type { WorkList, WorkListQuery, WorkResource } from '@/api/work/workTypes'
import { createDevopsI18n } from '@/i18n/createDevopsI18n'
import type { WorkListColumn, WorkListKpi } from '@/work/workListTypes'
import WorkListView from '@/work/WorkListView.vue'

interface Row {
  id: string
  state: string
  request: string
  approvalLabel: boolean
  boardStatus: 'Backlog' | 'Ready'
  cost?: number
}

type Handler = (query: WorkListQuery, call: number) => Promise<WorkList<Row>>

class StandInClient {
  readonly calls: { resource: WorkResource; query: WorkListQuery }[] = []

  constructor(private readonly handler: Handler) {}

  list(resource: WorkResource, query: WorkListQuery): Promise<WorkList<Row>> {
    this.calls.push({ resource, query })
    return this.handler(query, this.calls.length)
  }
}

const ROWS: Row[] = [
  { id: 'a1', state: 'recorded', request: 'Add a late fee', approvalLabel: true, boardStatus: 'Ready' },
  { id: 'a2', state: 'recorded', request: 'Export the ledger', approvalLabel: false, boardStatus: 'Ready' },
]

const COLUMNS: WorkListColumn[] = [
  { key: 'request', labelKey: 'work.list.columns.request', format: 'link' },
  { key: 'state', labelKey: 'work.list.columns.state', format: 'badge' },
  { key: 'approvalLabel', labelKey: 'work.list.columns.approvalLabel', format: 'approval-label' },
  { key: 'boardStatus', labelKey: 'work.list.columns.boardStatus', format: 'board-status' },
]

const KPIS: WorkListKpi[] = [
  { labelKey: 'work.list.kpis.total' },
  { labelKey: 'work.list.kpis.recorded', facet: { field: 'state', value: 'recorded' } },
]

const PAGE: WorkList<Row> = { items: ROWS, total: 120, facets: { state: { recorded: 7 } } }
const NOTHING: WorkList<Row> = { items: [], total: 0, facets: { state: { recorded: 0 } } }

function answering(page: WorkList<Row>): Handler {
  return () => Promise.resolve(page)
}

function filteredToNothing(): Handler {
  return (query) => Promise.resolve(query.filters?.state ? NOTHING : PAGE)
}

const COST_COLUMNS: WorkListColumn[] = [
  { key: 'request', labelKey: 'work.list.columns.request', format: 'link' },
  { key: 'cost', labelKey: 'work.list.columns.cost', format: 'amount' },
]

const COST_KPIS: WorkListKpi[] = [{ labelKey: 'work.list.kpis.total' }, { labelKey: 'work.list.kpis.cost', sum: 'cost' }]

const COST_ROWS: Row[] = [
  { id: 'a1', state: 'recorded', request: 'Add a late fee', approvalLabel: true, boardStatus: 'Ready', cost: 12.5 },
  { id: 'a2', state: 'recorded', request: 'Export the ledger', approvalLabel: false, boardStatus: 'Ready', cost: 3 },
]

interface MountOptions {
  columns?: WorkListColumn[]
  kpis?: WorkListKpi[]
}

async function mountList(handler: Handler, options: MountOptions = {}): Promise<{ wrapper: VueWrapper; client: StandInClient; router: Router }> {
  const client = new StandInClient(handler)
  const router = createRouter({
    history: createMemoryHistory(),
    routes: [
      { path: '/', component: { template: '<div />' } },
      { path: '/work/:id', component: { template: '<div />' } },
    ],
  })
  await router.push('/')
  await router.isReady()
  const wrapper = mount(WorkListView, {
    props: {
      screenId: 'S-F25-L04',
      resource: 'study-notes',
      titleKey: 'work.list.studyNotes.title',
      columns: options.columns ?? COLUMNS,
      facets: ['state'],
      kpis: options.kpis ?? KPIS,
      openRoute: (row: { id: string }) => ({ path: `/work/${row.id}` }),
      client: client as never,
    },
    global: { plugins: [router, createDevopsI18n('en')] },
  })
  await flushPromises()
  return { wrapper, client, router }
}

function stateOf(wrapper: VueWrapper): string | undefined {
  return wrapper.find('[data-testid="S-F25-L04"]').attributes('data-screen-state')
}

function lastQuery(client: StandInClient): WorkListQuery | undefined {
  return client.calls[client.calls.length - 1]?.query
}

function control(wrapper: VueWrapper, name: RegExp): DOMWrapper<Element> {
  const found = wrapper
    .findAll('button, [role="tab"], [role="menuitem"], [role="option"], option')
    .find((candidate) => name.test(candidate.text()))
  if (!found) {
    throw new Error(`No control named ${name}`)
  }
  return found
}

async function tickFacet(wrapper: VueWrapper, value: string): Promise<void> {
  const boxes = wrapper.find('[data-testid="facet-panel"]').findAll('input[type="checkbox"]')
  const box = boxes.find((candidate) => {
    const input = candidate.element as HTMLInputElement
    return input.value === value || (input.labels?.[0]?.textContent ?? '').toLowerCase().includes(value)
  })
  if (!box) {
    throw new Error(`No facet value ${value}`)
  }
  await box.setValue(true)
  await flushPromises()
}

async function clickHeader(wrapper: VueWrapper, index: number): Promise<void> {
  const header = wrapper.findAll('th')[index]
  if (!header) {
    throw new Error(`No header ${index}`)
  }
  const inner = header.find('button')
  await (inner.exists() ? inner : header).trigger('click')
  await flushPromises()
}

describe('TestWorkListView', () => {
  it('asks the first page of 50 rows of the view all', async () => {
    const { client } = await mountList(answering(PAGE))
    expect(client.calls).toHaveLength(1)
    expect(client.calls[0]?.resource).toBe('study-notes')
    expect(client.calls[0]?.query).toMatchObject({ page: 1, size: 50, view: 'all' })
  })

  it('shows placeholder rows while the first page loads', async () => {
    const { wrapper } = await mountList(() => new Promise<WorkList<Row>>(() => undefined))
    expect(stateOf(wrapper)).toBe('loading')
    expect(wrapper.find('[data-testid="placeholder-row"]').exists()).toBe(true)
    expect(wrapper.find('[data-testid="kpi-strip"]').exists()).toBe(true)
  })

  it('shows the listed state with the rows, the KPI strip, the chart and the result count', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    expect(stateOf(wrapper)).toBe('listed')
    expect(wrapper.find('[data-testid="placeholder-row"]').exists()).toBe(false)
    expect(wrapper.findAll('[data-testid="row-open"]')).toHaveLength(2)
    expect(wrapper.find('[data-testid="kpi-strip"]').text()).toContain('120')
    expect(wrapper.find('[data-testid="kpi-strip"]').text()).toContain('7')
    expect(wrapper.find('[data-testid="list-chart"]').text()).toContain('7')
    const count = wrapper.find('[data-testid="result-count"]')
    expect(count.attributes('aria-live')).toBe('polite')
    expect(count.text()).toContain('2')
    expect(count.text()).toContain('120')
  })

  it('shows the empty state when no record exists yet', async () => {
    const { wrapper } = await mountList(answering(NOTHING))
    expect(stateOf(wrapper)).toBe('empty')
  })

  it('shows each row state in a badge', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    const badges = wrapper.findAll('[data-testid="state-badge"]')
    expect(badges).toHaveLength(2)
    expect(badges[0]?.attributes('data-state')).toBe('recorded')
  })

  it('links each row to the route openRoute gives', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    const links = wrapper.findAll('[data-testid="row-open"]')
    expect(links[0]?.attributes('href')).toBe('/work/a1')
    expect(links[1]?.attributes('href')).toBe('/work/a2')
  })

  it('adds a filter and its chip when a facet value is ticked', async () => {
    const { wrapper, client } = await mountList(answering(PAGE))
    await tickFacet(wrapper, 'recorded')
    expect(client.calls).toHaveLength(2)
    expect(lastQuery(client)?.filters).toEqual({ state: ['recorded'] })
    expect(wrapper.findAll('[data-testid="filter-chip"]')).toHaveLength(1)
    expect(stateOf(wrapper)).toBe('filtered')
  })

  it('drops the filter when its chip is removed', async () => {
    const { wrapper, client } = await mountList(answering(PAGE))
    await tickFacet(wrapper, 'recorded')
    await wrapper.find('[data-testid="filter-chip"] button').trigger('click')
    await flushPromises()
    expect(wrapper.findAll('[data-testid="filter-chip"]')).toHaveLength(0)
    expect(lastQuery(client)?.filters?.state ?? []).toEqual([])
    expect(stateOf(wrapper)).toBe('listed')
  })

  it('shows the no-result state, and Clear filters brings the list back', async () => {
    const { wrapper } = await mountList(filteredToNothing())
    await tickFacet(wrapper, 'recorded')
    expect(stateOf(wrapper)).toBe('no-result')
    await control(wrapper, /clear filters/i).trigger('click')
    await flushPromises()
    expect(stateOf(wrapper)).toBe('listed')
    expect(wrapper.findAll('[data-testid="filter-chip"]')).toHaveLength(0)
  })

  it('asks the view recent for the saved view Recently changed', async () => {
    const { wrapper, client } = await mountList(answering(PAGE))
    const recent = control(wrapper, /recently changed/i)
    if (recent.element.tagName === 'OPTION') {
      await wrapper.find('select').setValue((recent.element as HTMLOptionElement).value)
    } else {
      await recent.trigger('click')
    }
    await flushPromises()
    expect(lastQuery(client)?.view).toBe('recent')
  })

  it('sorts on a header click, then in reverse on the next one', async () => {
    const { wrapper, client } = await mountList(answering(PAGE))
    await clickHeader(wrapper, 0)
    expect(lastQuery(client)?.sort).toBe('request')
    await clickHeader(wrapper, 0)
    expect(lastQuery(client)?.sort).toBe('-request')
  })

  it('shows the bulk bar once rows are selected', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    expect(wrapper.find('[data-testid="bulk-bar"]').exists()).toBe(false)
    await wrapper.findAll('[data-testid="row-select"]')[0]?.setValue(true)
    expect(wrapper.find('[data-testid="bulk-bar"]').exists()).toBe(true)
    expect(stateOf(wrapper)).toBe('selected')
  })

  it('shows an alert with Retry when the query fails, and Retry asks again', async () => {
    const { wrapper, client } = await mountList((_query, call) =>
      call === 1 ? Promise.reject(new Error('down')) : Promise.resolve(PAGE),
    )
    expect(stateOf(wrapper)).toBe('error')
    expect(wrapper.find('[role="alert"]').exists()).toBe(true)
    await control(wrapper, /retry/i).trigger('click')
    await flushPromises()
    expect(client.calls).toHaveLength(2)
    expect(stateOf(wrapper)).toBe('listed')
    expect(wrapper.find('[role="alert"]').exists()).toBe(false)
  })

  it('shows the board status Backlog when the approval label is on', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    const approvals = wrapper.findAll('[data-testid="approval-label"]')
    expect(approvals[0]?.attributes('data-on')).toBe('true')
    expect(approvals[1]?.attributes('data-on')).toBe('false')
    const boards = wrapper.findAll('[data-testid="board-status"]')
    expect(boards[0]?.attributes('data-status')).toBe('Backlog')
    expect(boards[0]?.text()).toContain('Backlog')
    expect(boards[1]?.attributes('data-status')).toBe('Ready')
  })

  it.each([/^\s*\+?\s*new\b/i, /export/i, /ask about this list/i, /chart/i])(
    'disables the action %s, which has no endpoint yet',
    async (name) => {
      const { wrapper } = await mountList(answering(PAGE))
      const found = wrapper.findAll('button').filter((candidate) => name.test(candidate.text()))
      expect(found.length).toBeGreaterThan(0)
      for (const one of found) {
        expect(one.attributes('disabled')).toBeDefined()
      }
    },
  )

  it.each([/tag/i, /delete/i])('disables the bulk action %s, which has no endpoint yet', async (name) => {
    const { wrapper } = await mountList(answering(PAGE))
    await wrapper.findAll('[data-testid="row-select"]')[0]?.setValue(true)
    const found = wrapper
      .find('[data-testid="bulk-bar"]')
      .findAll('button')
      .filter((candidate) => name.test(candidate.text()))
    expect(found.length).toBeGreaterThan(0)
    for (const one of found) {
      expect(one.attributes('disabled')).toBeDefined()
    }
  })

  it('disables the plain-words filter', async () => {
    const { wrapper } = await mountList(answering(PAGE))
    const box = wrapper.find('input:not([type="checkbox"]), textarea')
    expect(box.exists()).toBe(true)
    expect(box.attributes('disabled')).toBeDefined()
  })

  it('shows an amount with two decimals and EUR, right-aligned', async () => {
    const page: WorkList<Row> = { items: COST_ROWS, total: 2, facets: {}, totals: { cost: 15.5 } }
    const { wrapper } = await mountList(answering(page), { columns: COST_COLUMNS, kpis: COST_KPIS })
    const cells = wrapper.findAll('[data-testid="amount-cell"]')
    expect(cells).toHaveLength(2)
    expect(cells[0]?.text()).toBe('12.50 EUR')
    expect(cells[1]?.text()).toBe('3.00 EUR')
    expect(`${cells[0]?.attributes('class') ?? ''} ${cells[0]?.attributes('style') ?? ''}`).toMatch(/right/)
  })

  it('shows the sum KPI read from the totals of the page', async () => {
    const page: WorkList<Row> = { items: COST_ROWS, total: 2, facets: {}, totals: { cost: 15.5 } }
    const { wrapper } = await mountList(answering(page), { columns: COST_COLUMNS, kpis: COST_KPIS })
    expect(wrapper.find('[data-testid="kpi-strip"]').text()).toContain('15.50 EUR')
  })

  it('shows 0.00 EUR for the sum KPI when the page has no totals', async () => {
    const page: WorkList<Row> = { items: COST_ROWS, total: 2, facets: {} }
    const { wrapper } = await mountList(answering(page), { columns: COST_COLUMNS, kpis: COST_KPIS })
    expect(wrapper.find('[data-testid="kpi-strip"]').text()).toContain('0.00 EUR')
  })
})
