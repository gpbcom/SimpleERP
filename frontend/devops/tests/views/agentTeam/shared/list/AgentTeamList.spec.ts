// @vitest-environment jsdom
import { flushPromises, mount, type VueWrapper } from '@vue/test-utils'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import AgentTeamList from '../../../../../src/views/agentTeam/shared/list/AgentTeamList.vue'
import { createDevopsI18n } from '../../../../../src/i18n/createDevopsI18n'

interface Row {
  id: string
  name: string
  state: string
}

interface Query {
  page?: number
  page_size?: number
  sort?: string
  view?: string
  [key: string]: unknown
}

interface Answer {
  items: Row[]
  total: number
  page: number
  page_size: number
}

const COLUMNS = [
  { labelKey: 'name', label: 'Name', field: 'name', sortable: true },
  { labelKey: 'state', label: 'State', field: 'state', sortable: false },
]
const FACETS = [
  {
    id: 'state',
    label: 'State',
    options: [
      { value: 'Running', label: 'Running', count: 3 },
      { value: 'Done', label: 'Done', count: 2 },
    ],
  },
]
const KPIS = [{ id: 'all', label: 'Contracts', value: 120 }]
const VIEWS = [
  { id: 'all', label: 'All' },
  { id: 'mine', label: 'Mine' },
]
const ACTIONS = [
  { id: 'create', label: 'Create contract', roles: ['maintainer'] },
  { id: 'cancel', label: 'Cancel', roles: ['maintainer'], allowed: (row: Row) => row.state === 'Running' },
  { id: 'export', label: 'Export selection', roles: ['maintainer', 'viewer'] },
]

function rows(count: number): Row[] {
  return Array.from({ length: count }, (_, index) => ({
    id: `r${index}`,
    name: `Row ${index}`,
    state: index % 2 === 0 ? 'Running' : 'Done',
  }))
}

class Loader {
  queries: Query[] = []

  constructor(private readonly outcome: (query: Query) => Promise<Answer>) {}

  load = async (query: Query): Promise<Answer> => {
    this.queries.push({ ...query })
    return this.outcome(query)
  }
}

function answer(items: Row[], total: number = items.length): (query: Query) => Promise<Answer> {
  return async () => ({ items, total, page: 1, page_size: 50 })
}

function never(): (query: Query) => Promise<Answer> {
  return () => new Promise<Answer>(() => undefined)
}

function failing(): (query: Query) => Promise<Answer> {
  return async () => {
    throw new Error('query failed')
  }
}

function filteredBy(value: string, match: Answer, otherwise: Answer): (query: Query) => Promise<Answer> {
  return async (query) => (JSON.stringify(query).includes(value) ? match : otherwise)
}

class Viewport {
  constructor(private readonly width: number) {}

  install(): void {
    const width = this.width
    Object.defineProperty(window, 'innerWidth', { configurable: true, value: width })
    Object.defineProperty(window, 'matchMedia', {
      configurable: true,
      value: (query: string) => ({
        matches: width < 768 && query.includes('max-width'),
        media: query,
        addEventListener: () => undefined,
        removeEventListener: () => undefined,
        addListener: () => undefined,
        removeListener: () => undefined,
        onchange: null,
        dispatchEvent: () => false,
      }),
    })
  }
}

const mounted: VueWrapper[] = []

async function mountList(
  loader: Loader,
  roles: string[] = ['maintainer'],
): Promise<VueWrapper> {
  const wrapper = mount(AgentTeamList, {
    attachTo: document.body,
    props: {
      columns: COLUMNS,
      facets: FACETS,
      kpis: KPIS,
      savedViews: VIEWS,
      actions: ACTIONS,
      roles,
      load: loader.load,
    },
    slots: {
      'cell-state': '<template #cell-state="{ row }"><span class="badge">{{ row.state }}</span></template>',
    },
    global: { plugins: [createDevopsI18n('en')] },
  })
  mounted.push(wrapper)
  await flushPromises()
  return wrapper
}

function buttonNamed(wrapper: VueWrapper, name: RegExp) {
  const found = wrapper
    .findAll('button')
    .find((button) => name.test(`${button.text()} ${button.attributes('aria-label') ?? ''}`))
  if (!found) throw new Error(`No button named ${String(name)}`)
  return found
}

async function pickFirstFacet(wrapper: VueWrapper): Promise<void> {
  await wrapper.get('[aria-label="Facets"] input[type="checkbox"]').setValue(true)
  await flushPromises()
}

const EMPTY: Answer = { items: [], total: 0, page: 1, page_size: 50 }
const TWO: Answer = { items: rows(2), total: 2, page: 1, page_size: 50 }
const TEN: Answer = { items: rows(10), total: 10, page: 1, page_size: 50 }

beforeEach(() => new Viewport(1280).install())

afterEach(() => {
  mounted.splice(0).forEach((wrapper) => wrapper.unmount())
  document.body.innerHTML = ''
})

describe('AgentTeamList', () => {
  describe('loading', () => {
    it('shows the table as busy placeholders while the query runs', async () => {
      const wrapper = await mountList(new Loader(never()))
      expect(wrapper.find('tbody[aria-busy="true"]').exists()).toBe(true)
    })

    it('marks the KPI strip and the facets as busy while the query runs', async () => {
      const wrapper = await mountList(new Loader(never()))
      expect(wrapper.get('[aria-label="KPI strip"]').attributes('aria-busy')).toBe('true')
      expect(wrapper.get('[aria-label="Facets"]').attributes('aria-busy')).toBe('true')
    })
  })

  describe('listed', () => {
    it('asks for the first page of fifty rows', async () => {
      const loader = new Loader(answer(rows(50), 120))
      await mountList(loader)
      expect(loader.queries[0]).toMatchObject({ page: 1, page_size: 50 })
    })

    it('renders one table row for each item', async () => {
      const wrapper = await mountList(new Loader(answer(rows(50), 120)))
      expect(wrapper.findAll('tbody tr')).toHaveLength(50)
    })

    it('shows the KPI strip and the facet counts', async () => {
      const wrapper = await mountList(new Loader(answer(rows(5), 5)))
      expect(wrapper.get('[aria-label="KPI strip"]').text()).toContain('120')
      expect(wrapper.get('[aria-label="Facets"]').text()).toContain('Running')
      expect(wrapper.get('[aria-label="Facets"]').text()).toContain('3')
    })

    it('says how many of all the results are shown', async () => {
      const wrapper = await mountList(new Loader(answer(rows(50), 120)))
      expect(wrapper.text()).toContain('50 of 120 results')
    })

    it('draws a cell through the slot of its field', async () => {
      const wrapper = await mountList(new Loader(answer(rows(2), 2)))
      expect(wrapper.findAll('.badge')).toHaveLength(2)
    })

    it('shows the footnote about the records you may see', async () => {
      const wrapper = await mountList(new Loader(answer(rows(2), 2)))
      expect(wrapper.text()).toContain('Counts, totals, facets and the chart use only the records you may see.')
    })
  })

  describe('filtered', () => {
    it('shows one chip for the filter with its remove button', async () => {
      const wrapper = await mountList(new Loader(filteredBy('Running', TWO, TEN)))
      await pickFirstFacet(wrapper)
      expect(wrapper.findAll('[data-chip]')).toHaveLength(1)
      expect(wrapper.get('[data-chip] button').attributes('aria-label')).toMatch(/^Remove /)
    })

    it('announces the result count politely', async () => {
      const wrapper = await mountList(new Loader(filteredBy('Running', TWO, TEN)))
      await pickFirstFacet(wrapper)
      expect(wrapper.get('[aria-live="polite"]').text()).toContain('2 of 2 results')
    })

    it('drops the chip when its remove button is pressed', async () => {
      const wrapper = await mountList(new Loader(filteredBy('Running', TWO, TEN)))
      await pickFirstFacet(wrapper)
      await wrapper.get('[data-chip] button').trigger('click')
      await flushPromises()
      expect(wrapper.findAll('[data-chip]')).toHaveLength(0)
    })
  })

  describe('no result', () => {
    it('says nothing matches and offers Clear filters', async () => {
      const wrapper = await mountList(new Loader(filteredBy('Running', EMPTY, TEN)))
      await pickFirstFacet(wrapper)
      expect(wrapper.text()).toContain('Nothing matches these filters')
      expect(buttonNamed(wrapper, /Clear filters/).exists()).toBe(true)
    })
  })

  describe('empty', () => {
    it('offers the create action to a role that may use it', async () => {
      const wrapper = await mountList(new Loader(answer([], 0)), ['maintainer'])
      expect(wrapper.get('[data-empty]').text()).toContain('Create contract')
    })

    it('leaves the create action out for a role that may not use it', async () => {
      const wrapper = await mountList(new Loader(answer([], 0)), ['viewer'])
      expect(wrapper.find('[data-empty]').exists()).toBe(true)
      expect(wrapper.get('[data-empty]').text()).not.toContain('Create contract')
    })
  })

  describe('selected', () => {
    async function select(wrapper: VueWrapper, indexes: number[]): Promise<void> {
      const boxes = wrapper.findAll('tbody input[type="checkbox"]')
      for (const index of indexes) await boxes[index]!.setValue(true)
    }

    it('offers every action allowed on all the selected rows', async () => {
      const wrapper = await mountList(new Loader(answer(rows(4), 4)))
      await select(wrapper, [0, 2])
      const bar = wrapper.get('[aria-label="Bulk actions"]')
      expect(bar.text()).toContain('2 selected')
      expect(bar.text()).toContain('Cancel')
    })

    it('drops an action that one selected row does not allow', async () => {
      const wrapper = await mountList(new Loader(answer(rows(4), 4)))
      await select(wrapper, [0, 1])
      expect(wrapper.get('[aria-label="Bulk actions"]').text()).not.toContain('Cancel')
    })

    it('drops an action that the role may not use', async () => {
      const wrapper = await mountList(new Loader(answer(rows(4), 4)), ['viewer'])
      await select(wrapper, [0])
      const bar = wrapper.get('[aria-label="Bulk actions"]')
      expect(bar.text()).toContain('Export selection')
      expect(bar.text()).not.toContain('Cancel')
    })
  })

  describe('error', () => {
    it('tells the query failed and offers Retry', async () => {
      const wrapper = await mountList(new Loader(failing()))
      expect(wrapper.get('[role="alert"]').text()).toContain('The query failed')
      expect(buttonNamed(wrapper, /Retry/).exists()).toBe(true)
    })

    it('loads again when Retry is pressed', async () => {
      const loader = new Loader(failing())
      const wrapper = await mountList(loader)
      await buttonNamed(wrapper, /Retry/).trigger('click')
      await flushPromises()
      expect(loader.queries).toHaveLength(2)
    })
  })

  describe('behaviour', () => {
    it('reloads with the sort when a sortable column is pressed', async () => {
      const loader = new Loader(answer(rows(3), 3))
      const wrapper = await mountList(loader)
      await wrapper.get('th button').trigger('click')
      await flushPromises()
      expect(String(loader.queries.at(-1)?.sort)).toContain('name')
    })

    it('gives no sort button to a column that is not sortable', async () => {
      const wrapper = await mountList(new Loader(answer(rows(3), 3)))
      expect(wrapper.findAll('th button')).toHaveLength(1)
    })

    it('reloads with the view when a saved view is chosen', async () => {
      const loader = new Loader(answer(rows(3), 3))
      const wrapper = await mountList(loader)
      await buttonNamed(wrapper, /View/).trigger('click')
      await wrapper.get('[role="menuitemradio"]:last-child, [role="menuitem"]:last-child, [role="option"]:last-child').trigger('click')
      await flushPromises()
      expect(loader.queries.at(-1)?.view).toBe('mine')
    })

    it('emits open with the row when Open is pressed', async () => {
      const items = rows(3)
      const wrapper = await mountList(new Loader(answer(items, 3)))
      await wrapper.findAll('tbody tr')[1]!.get('[data-open]').trigger('click')
      expect(wrapper.emitted('open')).toEqual([[items[1]]])
    })

    it('names its four landmarks', async () => {
      const wrapper = await mountList(new Loader(answer(rows(3), 3)))
      expect(wrapper.find('[aria-label="KPI strip"]').exists()).toBe(true)
      expect(wrapper.find('[aria-label="Facets"]').exists()).toBe(true)
      expect(wrapper.find('[aria-label="List tools"]').exists()).toBe(true)
      expect(wrapper.get('table').attributes('aria-label')).toBeTruthy()
    })
  })

  describe('on a phone', () => {
    beforeEach(() => new Viewport(600).install())

    it('turns the facet panel into a drawer opened by its button', async () => {
      const wrapper = await mountList(new Loader(answer(rows(3), 3)))
      expect(wrapper.find('[role="dialog"]').exists()).toBe(false)
      await buttonNamed(wrapper, /Facets/).trigger('click')
      expect(wrapper.find('[role="dialog"]').exists()).toBe(true)
    })

    it('returns the focus to its button when the drawer closes', async () => {
      const wrapper = await mountList(new Loader(answer(rows(3), 3)))
      const button = buttonNamed(wrapper, /Facets/)
      await button.trigger('click')
      await wrapper.get('[role="dialog"]').trigger('keydown', { key: 'Escape' })
      await flushPromises()
      expect(document.activeElement).toBe(button.element)
    })
  })
})
