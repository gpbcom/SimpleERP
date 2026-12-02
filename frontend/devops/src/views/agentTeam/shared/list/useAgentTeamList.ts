import { computed, ref, shallowRef, type ComputedRef, type Ref } from 'vue'

export const AGENT_TEAM_PAGE_SIZE = 50

export type AgentTeamListState = 'loading' | 'listed' | 'filtered' | 'no-result' | 'empty' | 'error'

/** The query sent to the loader: the page, the sort, the saved view and one value for each filter. */
export interface AgentTeamQuery {
  page?: number
  page_size?: number
  sort?: string
  view?: string
  [filter: string]: unknown
}

/** One page of rows, with the total of the rows the person may see. */
export interface AgentTeamPage<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

export interface AgentTeamListModel<T> {
  state: Ref<AgentTeamListState>
  items: Ref<T[]>
  total: Ref<number>
  filters: Ref<Record<string, string>>
  sort: Ref<string | undefined>
  view: Ref<string | undefined>
  hasFilters: ComputedRef<boolean>
  setFilter: (key: string, value: string | undefined) => void
  clearFilters: () => void
  setSort: (field: string, direction?: 'asc' | 'desc') => void
  setView: (view: string) => void
  reload: () => Promise<void>
  retry: () => Promise<void>
}

/**
 * The state of one aggregated list of the agent team: its query (saved view, sort, filters, first page of fifty)
 * and the states Loading, Listed, Filtered, No result, Empty and Error of S-F25-L19 to S-F25-L23.
 */
export function useAgentTeamList<T>(
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<T>>,
): AgentTeamListModel<T> {
  const state = ref<AgentTeamListState>('loading')
  const items = shallowRef<T[]>([])
  const total = ref(0)
  const filters = ref<Record<string, string>>({})
  const sort = ref<string | undefined>(undefined)
  const view = ref<string | undefined>(undefined)
  const hasFilters = computed(() => Object.keys(filters.value).length > 0)
  let latest = 0

  function setFilter(key: string, value: string | undefined): void {
    if (value === undefined || value === '') {
      const { [key]: removed, ...rest } = filters.value
      void removed
      filters.value = rest
    } else {
      filters.value = { ...filters.value, [key]: value }
    }
  }

  function clearFilters(): void {
    filters.value = {}
  }

  function setSort(field: string, direction: 'asc' | 'desc' = 'asc'): void {
    sort.value = `${field}:${direction}`
  }

  function setView(next: string): void {
    view.value = next
  }

  async function reload(): Promise<void> {
    const mine = ++latest
    state.value = 'loading'
    const query: AgentTeamQuery = { ...filters.value, page: 1, page_size: AGENT_TEAM_PAGE_SIZE }
    if (sort.value !== undefined) query.sort = sort.value
    if (view.value !== undefined) query.view = view.value
    try {
      const page = await load(query)
      if (mine !== latest) return
      items.value = page.items
      total.value = page.total
      if (page.items.length === 0) state.value = hasFilters.value ? 'no-result' : 'empty'
      else state.value = hasFilters.value ? 'filtered' : 'listed'
    } catch {
      if (mine === latest) state.value = 'error'
    }
  }

  return {
    state,
    items,
    total,
    filters,
    sort,
    view,
    hasFilters,
    setFilter,
    clearFilters,
    setSort,
    setView,
    reload,
    retry: reload,
  }
}
