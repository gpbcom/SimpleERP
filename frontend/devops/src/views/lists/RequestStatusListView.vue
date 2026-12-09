<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { computed, inject, nextTick, onMounted, ref } from 'vue'

import type { RequestStatus, RequestStatusQuery, RequestStatusView } from '@/api/requestStatus/requestStatusTypes'
import CountChart from '@/components/shared/CountChart.vue'
import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FacetPanel, { type FacetGroup } from '@/components/shared/FacetPanel.vue'
import KpiStrip, { type KpiItem } from '@/components/shared/KpiStrip.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import type { RequestState } from '@/requests/requestTypes'
import { useRequestStatusStore } from '@/stores/requestStatus/requestStatus'

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const FILTERS = ['state', 'status'] as const
const VIEWS: RequestStatusView[] = ['all', 'recently-changed']
const OPEN_PATH = '/my-requests'
const TONES: Record<string, 'neutral' | 'success' | 'warning' | 'error'> = {
  received: 'neutral',
  studied: 'neutral',
  planned: 'warning',
  shipped: 'success',
  declined: 'error',
}

const store = useRequestStatusStore()
const { page, phase } = storeToRefs(store)

const view = ref<RequestStatusView>('all')
const menuOpen = ref(false)
const viewButton = ref<HTMLButtonElement | null>(null)
const selected = ref<Record<string, string[]>>({})
const picked = ref<string[]>([])
const failed = ref(false)

const rows = computed<RequestStatus[]>(() => page.value?.items ?? [])
const total = computed(() => page.value?.total ?? 0)
const facets = computed(() => page.value?.facets ?? {})
const busy = computed(() => !failed.value && (phase.value === 'idle' || phase.value === 'loading'))
const hasFilters = computed(() => FILTERS.some((id) => (selected.value[id] ?? []).length > 0))
const tableRows = computed<Array<Record<string, unknown>>>(() => rows.value.map((row) => ({ ...row })))
const showTable = computed(() => !failed.value && (busy.value || rows.value.length > 0))
const noResult = computed(() => !failed.value && !busy.value && rows.value.length === 0 && hasFilters.value)
const empty = computed(() => !failed.value && !busy.value && rows.value.length === 0 && !hasFilters.value)

function valueLabel(value: string): string {
  const key = `requestStatus.status.${value}`
  const label = t(key)
  return label === key ? value : label
}

const columns = computed<DataTableColumn[]>(() => [
  { key: 'request', label: t('requestStatus.column.request') },
  { key: 'status', label: t('requestStatus.column.status') },
])

const groups = computed<FacetGroup[]>(() =>
  FILTERS.map((id) => {
    const counts: Record<string, number> = { ...(facets.value[id] ?? {}) }
    for (const value of selected.value[id] ?? []) counts[value] ??= 0
    return {
      id,
      label: t(`requestStatus.facet.${id}`),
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

const kpiItems = computed<KpiItem[]>(() => [{ id: 'count', label: t('requestStatus.kpi.count'), value: total.value }])

const chartItems = computed(() =>
  Object.entries(facets.value['state'] ?? {}).map(([value, count]) => ({ label: valueLabel(value), count })),
)

const resultCount = computed(() => {
  if (busy.value || failed.value) return ''
  const params = { shown: rows.value.length, total: total.value }
  return t(total.value === 1 ? 'lists.resultCountOne' : 'lists.resultCount', params)
})

const viewLabel = computed(() => t(`lists.view.${view.value}`))

function openHref(): string {
  return OPEN_PATH
}

async function reload(): Promise<void> {
  picked.value = []
  failed.value = false
  const query: RequestStatusQuery = { view: view.value }
  for (const id of FILTERS) {
    const value = selected.value[id]?.[0]
    if (value !== undefined) query[id] = value as RequestState
  }
  try {
    await store.load(query)
  } catch {
    failed.value = true
  }
}

async function onFacets(next: Record<string, string[]>): Promise<void> {
  const chosen: Record<string, string[]> = {}
  for (const id of FILTERS) {
    const before = selected.value[id] ?? []
    const after = next[id] ?? []
    const value = after.find((entry) => !before.includes(entry)) ?? after.at(-1)
    if (value !== undefined) chosen[id] = [value]
  }
  selected.value = chosen
  await reload()
}

async function removeChip(group: string): Promise<void> {
  const { [group]: removed, ...rest } = selected.value
  void removed
  selected.value = rest
  await reload()
}

async function clearFilters(): Promise<void> {
  selected.value = {}
  await reload()
}

async function chooseView(id: RequestStatusView): Promise<void> {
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
  <section class="request-status-list">
    <header>
      <h1>{{ t('requestStatus.title') }}</h1>
    </header>

    <KpiStrip
      :label="t('lists.kpi')"
      :items="kpiItems"
      :busy="busy"
    />

    <CountChart
      v-if="chartItems.length > 0"
      :label="t('lists.chart')"
      :items="chartItems"
    />

    <div
      class="request-status-list__toolbar"
      role="toolbar"
      :aria-label="t('lists.toolbar')"
    >
      <div
        class="request-status-list__views"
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
          class="request-status-list__menu"
        >
          <button
            v-for="id in VIEWS"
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

    <div class="request-status-list__body">
      <FacetPanel
        :label="t('lists.facets')"
        :groups="groups"
        :selected="selected"
        :busy="busy"
        @update:selected="onFacets"
      />

      <div class="request-status-list__results">
        <ul
          v-if="chips.length > 0"
          class="request-status-list__chips"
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
          class="request-status-list__count"
        >
          {{ resultCount }}
        </p>

        <section
          v-if="picked.length > 0"
          class="request-status-list__bulk"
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
          v-if="failed"
          :title="t('lists.error.title')"
          :why="t('lists.error.why')"
          :action-label="t('lists.retry')"
          :reference-label="t('lists.error.reference')"
          @action="reload"
        />

        <EmptyState
          v-else-if="noResult"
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
          v-else-if="empty"
          :title="t('requestStatus.empty')"
        />

        <template v-else-if="showTable">
          <DataTable
            v-model:selected="picked"
            :label="t('requestStatus.title')"
            :columns="columns"
            :rows="tableRows"
            row-key="reference"
            :busy="busy"
            selectable
            :open-label="t('lists.open')"
            :open-href="openHref"
            :select-row-label="t('lists.selectRow')"
            :scroll-hint="t('lists.scrollHint')"
          >
            <template #cell-status="{ value }">
              <StateBadge
                :label="valueLabel(String(value))"
                :tone="TONES[String(value)] ?? 'neutral'"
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
.request-status-list { display: flex; flex-direction: column; gap: var(--space-4); }
.request-status-list h1 { margin: 0; }
.request-status-list__toolbar { display: flex; gap: var(--space-2); }
.request-status-list__views { position: relative; }
.request-status-list__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 12rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
.request-status-list__body { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.request-status-list__results { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; }
.request-status-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.request-status-list__count { margin: 0; color: var(--color-text-muted); }
.request-status-list__bulk { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
@media (max-width: 640px) { .request-status-list__body { grid-template-columns: minmax(0, 1fr); } }
</style>
