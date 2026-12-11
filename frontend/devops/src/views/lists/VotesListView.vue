<script setup lang="ts">
import { computed, inject, nextTick, onMounted, ref } from 'vue'

import type { RequestVoteQuery, RequestVoteView } from '@/api/requestVote/requestVoteTypes'
import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FacetPanel, { type FacetGroup } from '@/components/shared/FacetPanel.vue'
import KpiStrip, { type KpiItem } from '@/components/shared/KpiStrip.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { usePagedList, type Page, type PageQuery } from '@/lists/usePagedList'
import { useRequestVoteStore } from '@/stores/requestVote/requestVote'

type VoteRow = Record<string, unknown>

const FILTERS = ['state', 'request', 'company']
const VIEWS: RequestVoteView[] = ['all', 'open-counted', 'recently-changed']
const COLUMNS = ['request', 'state', 'company', 'date']
const OPEN_PATH = '/approvals'

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const store = useRequestVoteStore()
const view = ref<RequestVoteView>('all')
const menuOpen = ref(false)
const viewButton = ref<HTMLButtonElement | null>(null)
const facets = ref<Record<string, Record<string, number>>>({})
const newThisMonth = ref(0)
const selected = ref<Record<string, string[]>>({})
const picked = ref<string[]>([])

const list = usePagedList<VoteRow>(async (query: PageQuery): Promise<Page<VoteRow>> => {
  const { offset, ...rest } = query
  const request: RequestVoteQuery = { limit: 50, view: view.value }
  for (const id of FILTERS) {
    const value = rest[id]
    if (typeof value === 'string' || typeof value === 'number') {
      Object.assign(request, { [id]: String(value) })
    }
  }
  if (typeof offset === 'number' && offset > 0) request.cursor = String(offset)
  await store.loadVotes(request)
  const page = store.votesPage
  facets.value = page?.facets ?? {}
  newThisMonth.value = page?.newThisMonth ?? 0
  const items = (page?.items ?? []).map((item, index): VoteRow => ({ ...item, rowId: String(index) }))
  return { items, total: page?.total ?? 0 }
})

const busy = computed(() => list.state.value === 'loading')
const showTable = computed(() => ['loading', 'listed', 'filtered'].includes(list.state.value))

function valueLabel(id: string, value: string): string {
  return id === 'state' ? t(`votes.state.${value}`) : value
}

function viewText(id: string): string {
  return id === 'open-counted' ? t('votes.view.openCounted') : t(`lists.view.${id}`)
}

const columns = computed<DataTableColumn[]>(() => COLUMNS.map((key) => ({ key, label: t(`votes.column.${key}`) })))

const groups = computed<FacetGroup[]>(() =>
  FILTERS.map((id) => {
    const counts = { ...(facets.value[id] ?? {}) }
    for (const value of selected.value[id] ?? []) counts[value] ??= 0
    return {
      id,
      label: t(`votes.facet.${id}`),
      options: Object.entries(counts).map(([value, count]) => ({ value, label: valueLabel(id, value), count })),
    }
  }),
)

const chips = computed(() =>
  groups.value.flatMap((group) =>
    (selected.value[group.id] ?? []).map((value) => ({
      id: `${group.id}:${value}`,
      group: group.id,
      label: `${group.label}: ${valueLabel(group.id, value)}`,
    })),
  ),
)

const kpiItems = computed<KpiItem[]>(() => [
  { id: 'count', label: t('votes.kpi.count'), value: list.total.value },
  { id: 'new-this-month', label: t('votes.kpi.newThisMonth'), value: newThisMonth.value },
])

const resultCount = computed(() => {
  if (busy.value || list.state.value === 'error') return ''
  const params = { shown: list.items.value.length, total: list.total.value }
  return t(list.total.value === 1 ? 'lists.resultCountOne' : 'lists.resultCount', params)
})

const viewLabel = computed(() => viewText(view.value))

function openHref(): string {
  return OPEN_PATH
}

function toneOf(value: unknown): 'neutral' | 'success' {
  return value === 'counted' ? 'success' : 'neutral'
}

async function reload(): Promise<void> {
  picked.value = []
  await list.load()
}

async function onFacets(next: Record<string, string[]>): Promise<void> {
  const chosen: Record<string, string[]> = {}
  for (const id of FILTERS) {
    const before = selected.value[id] ?? []
    const after = next[id] ?? []
    const value = after.find((entry) => !before.includes(entry)) ?? after.at(-1)
    list.setFilter(id, value)
    if (value !== undefined) chosen[id] = [value]
  }
  selected.value = chosen
  await reload()
}

async function removeChip(group: string): Promise<void> {
  list.setFilter(group, undefined)
  const { [group]: removed, ...rest } = selected.value
  void removed
  selected.value = rest
  await reload()
}

async function clearFilters(): Promise<void> {
  list.clearFilters()
  selected.value = {}
  await reload()
}

async function chooseView(id: RequestVoteView): Promise<void> {
  view.value = id
  menuOpen.value = false
  await nextTick()
  viewButton.value?.focus()
  await reload()
}

function closeMenu(): void {
  menuOpen.value = false
  viewButton.value?.focus()
}

onMounted(() => {
  void reload()
})
</script>

<template>
  <section class="votes-list">
    <header>
      <h1>{{ t('votes.title') }}</h1>
    </header>

    <KpiStrip
      :label="t('lists.kpi')"
      :items="kpiItems"
      :busy="busy"
    />

    <div
      class="votes-list__toolbar"
      role="toolbar"
      :aria-label="t('lists.toolbar')"
    >
      <div
        class="votes-list__views"
        @keydown.esc="closeMenu"
      >
        <button
          ref="viewButton"
          type="button"
          aria-haspopup="menu"
          :aria-expanded="menuOpen"
          @click="menuOpen = !menuOpen"
        >
          {{ t('lists.viewButton', { view: viewLabel }) }}
        </button>
        <div
          v-if="menuOpen"
          role="menu"
          class="votes-list__menu"
        >
          <button
            v-for="id in VIEWS"
            :key="id"
            type="button"
            role="menuitem"
            @click="chooseView(id)"
          >
            {{ viewText(id) }}
          </button>
        </div>
      </div>
    </div>

    <div class="votes-list__body">
      <FacetPanel
        :label="t('lists.facets')"
        :groups="groups"
        :selected="selected"
        :busy="busy"
        @update:selected="onFacets"
      />

      <div class="votes-list__results">
        <ul
          v-if="chips.length > 0"
          class="votes-list__chips"
        >
          <li
            v-for="chip in chips"
            :key="chip.id"
          >
            <button
              type="button"
              :aria-label="t('lists.removeFilter', { filter: chip.label })"
              @click="removeChip(chip.group)"
            >
              {{ chip.label }} ×
            </button>
          </li>
        </ul>

        <p
          role="status"
          class="votes-list__count"
        >
          {{ resultCount }}
        </p>

        <section
          v-if="picked.length > 0"
          class="votes-list__bulk"
          :aria-label="t('lists.bulk')"
        >
          <span>{{ t('lists.selected', { count: picked.length }) }}</span>
          <button
            type="button"
            @click="picked = []"
          >
            {{ t('lists.clearSelection') }}
          </button>
        </section>

        <ErrorMessage
          v-if="list.state.value === 'error'"
          :title="t('lists.error.title')"
          :why="t('lists.error.why')"
          :action-label="t('lists.retry')"
          @action="reload"
        />

        <EmptyState
          v-else-if="list.state.value === 'no-result'"
          :title="t('lists.noResult')"
        >
          <button
            type="button"
            @click="clearFilters"
          >
            {{ t('lists.clearFilters') }}
          </button>
        </EmptyState>

        <EmptyState
          v-else-if="list.state.value === 'empty'"
          :title="t('votes.empty')"
        />

        <template v-else-if="showTable">
          <DataTable
            v-model:selected="picked"
            :label="t('votes.title')"
            :columns="columns"
            :rows="list.items.value"
            row-key="rowId"
            :busy="busy"
            selectable
            :open-label="t('lists.open')"
            :open-href="openHref"
            :select-row-label="t('lists.selectRow')"
            :scroll-hint="t('lists.scrollHint')"
          >
            <template #cell-state="{ value }">
              <StateBadge
                :label="t(`votes.state.${String(value)}`)"
                :tone="toneOf(value)"
              />
            </template>
          </DataTable>
          <PlaceholderRows v-if="busy" />
        </template>
      </div>
    </div>
  </section>
</template>

<style scoped>
.votes-list { display: flex; flex-direction: column; gap: var(--space-4); }
.votes-list h1 { margin: 0; }
.votes-list__toolbar { display: flex; gap: var(--space-2); }
.votes-list__views { position: relative; }
.votes-list__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 12rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
.votes-list__body { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.votes-list__results { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; }
.votes-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.votes-list__count { margin: 0; color: var(--color-text-muted); }
.votes-list__bulk { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
@media (max-width: 640px) { .votes-list__body { grid-template-columns: minmax(0, 1fr); } }
</style>
