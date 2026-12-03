<script setup lang="ts">
import { computed, inject, nextTick, onMounted, ref } from 'vue'

import { IntakeError } from '@/api/intake/intakeError'
import type { ListPage } from '@/api/intake/intakeTypes'
import CountChart from '@/components/shared/CountChart.vue'
import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FacetPanel, { type FacetGroup } from '@/components/shared/FacetPanel.vue'
import KpiStrip, { type KpiItem } from '@/components/shared/KpiStrip.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { usePagedList, type Page, type PageQuery } from '@/lists/usePagedList'

export type ListRow = Record<string, unknown>
export type ListRequest = Record<string, string | number | undefined>

/** What a list view configures: its rows, its columns, its facets, its saved views and where a row opens. */
export interface ListConfig {
  id: 'requests' | 'user-features' | 'user-tickets'
  rowKey: string
  linkKey: string
  columns: string[]
  filters: string[]
  views: string[]
  openPath: string
  attention?: { facet: string; value: string }
  fetchPage: (query: ListRequest) => Promise<ListPage<ListRow>>
}

const props = defineProps<{ config: ListConfig }>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const TONES: Record<string, 'neutral' | 'success' | 'warning' | 'error'> = {
  Active: 'success',
  Open: 'warning',
  Late: 'error',
  Flagged: 'warning',
}

const view = ref(props.config.views[0] ?? 'all')
const menuOpen = ref(false)
const viewButton = ref<HTMLButtonElement | null>(null)
const facets = ref<Record<string, Record<string, number>>>({})
const selected = ref<Record<string, string[]>>({})
const picked = ref<string[]>([])
const errorReference = ref<string | undefined>(undefined)

const list = usePagedList<ListRow>(async (query: PageQuery): Promise<Page<ListRow>> => {
  const { offset, ...rest } = query
  const request: ListRequest = { view: view.value }
  for (const [name, value] of Object.entries(rest)) {
    if (typeof value === 'string' || typeof value === 'number') request[name] = value
  }
  if (typeof offset === 'number' && offset > 0) request['cursor'] = String(offset)
  try {
    const page = await props.config.fetchPage(request)
    facets.value = page.facets
    errorReference.value = undefined
    return { items: page.items, total: page.total }
  } catch (error) {
    const reference = error instanceof IntakeError ? error.problem?.reference : undefined
    errorReference.value = typeof reference === 'string' ? reference : undefined
    throw error
  }
})

function text(key: string): string {
  return t(`lists.${props.config.id}.${key}`)
}

function valueLabel(value: string): string {
  const key = `lists.value.${value}`
  const label = t(key)
  return label === key ? value : label
}

const busy = computed(() => list.state.value === 'loading')
const showTable = computed(() => ['loading', 'listed', 'filtered'].includes(list.state.value))

const columns = computed<DataTableColumn[]>(() =>
  props.config.columns.map((key) => ({ key, label: t(`lists.column.${key}`) })),
)

const groups = computed<FacetGroup[]>(() =>
  props.config.filters.map((id) => {
    const counts = { ...(facets.value[id] ?? {}) }
    for (const value of selected.value[id] ?? []) counts[value] ??= 0
    return {
      id,
      label: t(`lists.facet.${id}`),
      options: Object.entries(counts).map(([value, count]) => ({ value, label: valueLabel(value), count })),
    }
  }),
)

const chips = computed(() =>
  groups.value.flatMap((group) =>
    (selected.value[group.id] ?? []).map((value) => ({
      id: `${group.id}:${value}`,
      group: group.id,
      label: `${group.label}: ${valueLabel(value)}`,
    })),
  ),
)

const kpiItems = computed<KpiItem[]>(() => [
  { id: 'count', label: text('kpi.count'), value: list.total.value },
])

const attentionCount = computed(() => {
  const rule = props.config.attention
  return rule ? (facets.value[rule.facet]?.[rule.value] ?? 0) : 0
})

const chartItems = computed(() =>
  Object.entries(facets.value['state'] ?? {}).map(([value, count]) => ({ label: valueLabel(value), count })),
)

const resultCount = computed(() => {
  if (busy.value || list.state.value === 'error') return ''
  const params = { shown: list.items.value.length, total: list.total.value }
  return t(list.total.value === 1 ? 'lists.resultCountOne' : 'lists.resultCount', params)
})

const viewLabel = computed(() => t(`lists.view.${view.value}`))

function openHref(row: ListRow): string {
  return `${props.config.openPath}${String(row[props.config.rowKey])}`
}

function toneOf(value: unknown): 'neutral' | 'success' | 'warning' | 'error' {
  return TONES[String(value)] ?? 'neutral'
}

async function reload(): Promise<void> {
  picked.value = []
  await list.load()
}

async function onFacets(next: Record<string, string[]>): Promise<void> {
  const chosen: Record<string, string[]> = {}
  for (const id of props.config.filters) {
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

async function chooseView(id: string): Promise<void> {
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
  <section class="aggregated-list">
    <header class="aggregated-list__header">
      <h1>{{ text('title') }}</h1>
    </header>

    <KpiStrip
      :label="t('lists.kpi')"
      :items="kpiItems"
      :busy="busy"
    >
      <span
        v-if="config.attention"
        class="aggregated-list__attention"
      ><strong>{{ attentionCount }}</strong> {{ t('lists.needsAttention') }}</span>
    </KpiStrip>

    <CountChart
      v-if="chartItems.length > 0"
      :label="t('lists.chart')"
      :items="chartItems"
    />

    <div
      class="aggregated-list__toolbar"
      role="toolbar"
      :aria-label="t('lists.toolbar')"
    >
      <div
        class="aggregated-list__views"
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
          class="aggregated-list__menu"
        >
          <button
            v-for="id in config.views"
            :key="id"
            type="button"
            role="menuitem"
            @click="chooseView(id)"
          >
            {{ t(`lists.view.${id}`) }}
          </button>
        </div>
      </div>
    </div>

    <div class="aggregated-list__body">
      <FacetPanel
        :label="t('lists.facets')"
        :groups="groups"
        :selected="selected"
        :busy="busy"
        @update:selected="onFacets"
      />

      <div class="aggregated-list__results">
        <ul
          v-if="chips.length > 0"
          class="aggregated-list__chips"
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
          class="aggregated-list__count"
        >
          {{ resultCount }}
        </p>

        <section
          v-if="picked.length > 0"
          class="aggregated-list__bulk"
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
          :reference="errorReference"
          :reference-label="t('lists.error.reference')"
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
          :title="text('empty')"
        />

        <template v-else-if="showTable">
          <DataTable
            v-model:selected="picked"
            :label="text('title')"
            :columns="columns"
            :rows="list.items.value"
            :row-key="config.rowKey"
            :busy="busy"
            selectable
            :open-label="t('lists.open')"
            :open-href="openHref"
            :select-row-label="t('lists.selectRow')"
            :scroll-hint="t('lists.scrollHint')"
          >
            <template
              v-for="key in config.columns"
              :key="key"
              #[`cell-${key}`]="{ row, value }"
            >
              <StateBadge
                v-if="key === 'state'"
                :label="valueLabel(String(value))"
                :tone="toneOf(value)"
              />
              <a
                v-else-if="key === config.linkKey"
                :href="openHref(row)"
              >{{ value }}</a>
              <template v-else>
                {{ typeof value === 'string' ? valueLabel(value) : value }}
              </template>
            </template>
          </DataTable>
          <PlaceholderRows v-if="busy" />
        </template>
      </div>
    </div>
  </section>
</template>

<style scoped>
.aggregated-list { display: flex; flex-direction: column; gap: var(--space-4); }
.aggregated-list__header h1 { margin: 0; }
.aggregated-list__attention { display: flex; align-items: baseline; gap: var(--space-2); }
.aggregated-list__attention strong { font-size: 1.5rem; font-variant-numeric: tabular-nums; }
.aggregated-list__toolbar { display: flex; gap: var(--space-2); }
.aggregated-list__views { position: relative; }
.aggregated-list__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 12rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
.aggregated-list__body { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.aggregated-list__results { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; }
.aggregated-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.aggregated-list__count { margin: 0; color: var(--color-text-muted); }
.aggregated-list__bulk { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
@media (max-width: 640px) { .aggregated-list__body { grid-template-columns: minmax(0, 1fr); } }
</style>
