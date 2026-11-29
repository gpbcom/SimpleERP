import { computed, ref, shallowRef, type ComputedRef, type Ref } from 'vue'

export const PAGE_SIZE = 50

export type ListState = 'loading' | 'listed' | 'filtered' | 'no-result' | 'empty' | 'error'

export interface Page<T> {
  items: T[]
  total: number
}

export type PageQuery = Record<string, unknown>

export interface PagedList<T> {
  state: Ref<ListState>
  items: Ref<T[]>
  total: Ref<number>
  hasFilters: ComputedRef<boolean>
  setFilter: (key: string, value: unknown) => void
  clearFilters: () => void
  load: () => Promise<void>
  retry: () => Promise<void>
}

/** A list paged on the server: pages of PAGE_SIZE, with the states of S-F25-L01 to S-F25-L03. */
export function usePagedList<T>(fetchPage: (query: PageQuery) => Promise<Page<T>>): PagedList<T> {
  const state = ref<ListState>('loading')
  const items = shallowRef<T[]>([])
  const total = ref(0)
  const filters = ref<Record<string, unknown>>({})
  const hasFilters = computed(() => Object.keys(filters.value).length > 0)

  function setFilter(key: string, value: unknown): void {
    if (value === undefined || value === null || value === '') {
      const { [key]: _removed, ...rest } = filters.value
      void _removed
      filters.value = rest
    } else {
      filters.value = { ...filters.value, [key]: value }
    }
  }

  function clearFilters(): void {
    filters.value = {}
  }

  async function load(): Promise<void> {
    state.value = 'loading'
    try {
      const page = await fetchPage({ ...filters.value, limit: PAGE_SIZE, offset: 0 })
      items.value = page.items
      total.value = page.total
      if (page.items.length === 0) {
        state.value = hasFilters.value ? 'no-result' : 'empty'
      } else {
        state.value = hasFilters.value ? 'filtered' : 'listed'
      }
    } catch {
      state.value = 'error'
    }
  }

  return { state, items, total, hasFilters, setFilter, clearFilters, load, retry: load }
}
