<script setup lang="ts">
import { computed, inject, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import type { RouteLocationRaw } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { WorkClient } from '@/api/work/workClient'
import type { WorkList, WorkListQuery, WorkResource } from '@/api/work/workTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

import { boardStatusOf } from './boardStatus'
import StateBadge from '../components/shared/StateBadge.vue'
import type { WorkListColumn, WorkListKpi, WorkListRow } from './workListTypes'

const props = defineProps<{
  screenId: string
  resource: WorkResource
  titleKey: string
  columns: WorkListColumn[]
  facets: string[]
  kpis?: WorkListKpi[]
  openRoute: (row: WorkListRow) => RouteLocationRaw
  client?: Pick<WorkClient, 'list'>
}>()

const PAGE_SIZE = 50
const FALLBACKS: Record<string, string> = {
  'work.common.retry': 'Retry',
  'work.common.errorTitle': 'The list cannot be shown.',
  'work.common.errorWhy': 'The devops service did not answer.',
  'work.list.new': 'New',
  'work.list.tag': 'Tag',
  'work.list.delete': 'Delete',
  'work.list.export': 'Export',
  'work.list.ask': 'Ask about this list',
  'work.list.chart': 'Chart',
  'work.list.view': 'View',
  'work.list.views.all': 'All',
  'work.list.views.recent': 'Recently changed',
  'work.list.filter': 'Filter',
  'work.list.plainWords': 'Describe what you want to see...',
  'work.list.facets': 'Facets',
  'work.list.filters': 'Filters',
  'work.list.closeFilters': 'Close filters',
  'work.list.clearFilters': 'Clear filters',
  'work.list.removeFilter': 'Remove filter',
  'work.list.clearSelection': 'Clear selection',
  'work.list.selected': 'selected',
  'work.list.results': 'results',
  'work.list.of': 'of',
  'work.list.chartTitle': 'Count by',
  'work.list.kpis.total': 'Total',
  'work.list.select': 'Select the row',
  'work.list.noResultTitle': 'Nothing matches these filters',
  'work.list.noResultWhy': 'Change or clear the filters to see the records.',
  'work.list.emptyTitle': 'No record yet',
  'work.list.emptyWhy': 'The records appear here as the agents work.',
  'work.list.footnote': 'Counts, totals, facets and the chart use only the records you may see.',
  'work.list.approvalOn': 'Approval label on',
  'work.list.approvalOff': 'No approval label',
}

const i18n = inject(i18nKey)
function t(key: string, fallback?: string): string {
  const found = i18n ? i18n.t(key) : key
  return found === key ? (fallback ?? FALLBACKS[key] ?? key) : found
}

type Phase = 'loading' | 'error' | 'loaded'
const phase = ref<Phase>('loading')
const page = ref<WorkList<WorkListRow> | null>(null)
const view = ref<'all' | 'recent'>('all')
const sort = ref<string | undefined>(undefined)
const filters = ref<Record<string, string[]>>({})
const selected = ref<string[]>([])
const drawerOpen = ref(false)
const viewOpen = ref(false)
const drawerButton = ref<HTMLButtonElement | null>(null)
const closeButton = ref<HTMLButtonElement | null>(null)
let request = 0
let alive = true

const rows = computed(() => page.value?.items ?? [])
const chips = computed(() =>
  Object.entries(filters.value).flatMap(([field, values]) => values.map((value) => ({ field, value }))),
)
const hasFilters = computed(() => chips.value.length > 0)
const state = computed(() => {
  if (phase.value === 'loading') return 'loading'
  if (phase.value === 'error') return 'error'
  if (selected.value.length > 0) return 'selected'
  if (rows.value.length === 0) return hasFilters.value || view.value !== 'all' ? 'no-result' : 'empty'
  return hasFilters.value ? 'filtered' : 'listed'
})
const facetGroups = computed(() =>
  props.facets.map((field) => {
    const counts = page.value?.facets[field] ?? {}
    const values = new Set([...Object.keys(counts), ...(filters.value[field] ?? [])])
    return {
      field,
      label: t(`work.list.columns.${field}`, humanize(field)),
      values: [...values].map((value) => ({ value, label: facetLabel(field, value), count: counts[value] ?? 0 })),
    }
  }),
)
const viewLabel = computed(() => t(`work.list.views.${view.value}`))
const chartBars = computed(() => {
  const group = facetGroups.value[0]
  const values = group?.values ?? []
  const max = Math.max(1, ...values.map((entry) => entry.count))
  return { field: group?.label ?? '', bars: values.map((entry) => ({ ...entry, width: (entry.count / max) * 100 })) }
})
const kpiCards = computed(() =>
  (props.kpis ?? []).map((kpi) => {
    let value: string | number = '…'
    if (page.value !== null && kpi.sum !== undefined) {
      value = `${(page.value.totals?.[kpi.sum] ?? 0).toFixed(2)} EUR`
    } else if (page.value !== null) {
      value = kpi.facet ? (page.value.facets[kpi.facet.field]?.[kpi.facet.value] ?? 0) : page.value.total
    }
    return { label: t(kpi.labelKey), value }
  }),
)

function humanize(value: string): string {
  const words = value.replace(/[-_]+/g, ' ').trim()
  return words.charAt(0).toUpperCase() + words.slice(1)
}

function facetLabel(field: string, value: string): string {
  return field === 'state' ? t(`work.states.${value}`, humanize(value)) : humanize(value)
}

function query(): WorkListQuery {
  const result: WorkListQuery = { page: 1, size: PAGE_SIZE, view: view.value }
  if (sort.value !== undefined) result.sort = sort.value
  if (hasFilters.value) result.filters = filters.value
  return result
}

function isChecked(field: string, value: string): boolean {
  return (filters.value[field] ?? []).includes(value)
}

function toggleFilter(field: string, value: string, on: boolean): void {
  const current = (filters.value[field] ?? []).filter((entry) => entry !== value)
  const next = { ...filters.value }
  if (on) current.push(value)
  if (current.length > 0) next[field] = current
  else delete next[field]
  filters.value = next
  if (drawerOpen.value) closeDrawer()
  void load()
}

function clearFilters(): void {
  filters.value = {}
  view.value = 'all'
  void load()
}

function setView(next: 'all' | 'recent'): void {
  view.value = next
  viewOpen.value = false
  void load()
}

function sortOn(key: string): void {
  if (sort.value === key) sort.value = `-${key}`
  else if (sort.value === `-${key}`) sort.value = undefined
  else sort.value = key
  void load()
}

function sortOf(key: string): 'ascending' | 'descending' | 'none' {
  if (sort.value === key) return 'ascending'
  return sort.value === `-${key}` ? 'descending' : 'none'
}

function isSelected(id: string): boolean {
  return selected.value.includes(id)
}

function toggleRow(id: string, on: boolean): void {
  const others = selected.value.filter((entry) => entry !== id)
  selected.value = on ? [...others, id] : others
}

function cell(row: WorkListRow, key: string): string {
  const value = row[key]
  return value === undefined || value === null ? '' : String(value)
}

function amount(row: WorkListRow, key: string): string {
  const value = Number(row[key])
  return `${(Number.isFinite(value) ? value : 0).toFixed(2)} EUR`
}

function boardOf(row: WorkListRow): 'Backlog' | 'Ready' {
  return boardStatusOf({
    approvalLabel: row.approvalLabel === true,
    boardStatus: row.boardStatus === 'Backlog' ? 'Backlog' : 'Ready',
  })
}

function stateLabel(row: WorkListRow): string {
  return t(`work.states.${row.state}`, row.state)
}

function openDrawer(): void {
  drawerOpen.value = true
  void nextTick(() => closeButton.value?.focus())
}

function closeDrawer(): void {
  drawerOpen.value = false
  void nextTick(() => drawerButton.value?.focus())
}

function onEscape(): void {
  if (drawerOpen.value) closeDrawer()
  viewOpen.value = false
}

async function load(): Promise<void> {
  request += 1
  const mine = request
  try {
    const answer = await (props.client ?? workClient).list(props.resource, query())
    if (!alive || mine !== request) return
    page.value = answer as unknown as WorkList<WorkListRow>
    selected.value = []
    phase.value = 'loaded'
  } catch {
    if (!alive || mine !== request) return
    phase.value = 'error'
  }
}

async function retry(): Promise<void> {
  page.value = null
  phase.value = 'loading'
  await load()
}

onMounted(load)
onBeforeUnmount(() => {
  alive = false
})
</script>

<template>
  <section
    :data-testid="props.screenId"
    :data-screen-state="state"
    class="work-list"
    @keydown.esc="onEscape"
  >
    <header class="work-list__head">
      <h1 class="work-list__title">
        {{ t(props.titleKey) }}
      </h1>
      <button
        type="button"
        disabled
      >
        {{ t('work.list.new') }}
      </button>
    </header>

    <div
      class="work-list__kpis"
      data-testid="kpi-strip"
    >
      <div
        v-for="(card, index) in kpiCards"
        :key="index"
        class="work-list__kpi"
      >
        <span class="work-list__kpi-value">{{ card.value }}</span>
        <span class="work-list__kpi-label">{{ card.label }}</span>
      </div>
    </div>

    <div
      v-if="phase === 'loaded' && page"
      class="work-list__chart"
      data-testid="list-chart"
    >
      <p class="work-list__chart-title">
        {{ t('work.list.chartTitle') }} {{ chartBars.field }}
      </p>
      <div
        v-for="bar in chartBars.bars"
        :key="bar.value"
        class="work-list__bar"
      >
        <span>{{ bar.label }}</span>
        <span
          class="work-list__bar-fill"
          :style="{ width: `${bar.width}%` }"
        />
        <span>{{ bar.count }}</span>
      </div>
    </div>

    <div class="work-list__toolbar">
      <div class="work-list__views">
        <button
          type="button"
          aria-haspopup="menu"
          :aria-expanded="viewOpen"
          @click="viewOpen = !viewOpen"
        >
          {{ t('work.list.view') }}: {{ viewLabel }}
        </button>
        <ul
          v-show="viewOpen"
          class="work-list__menu"
          role="menu"
          :aria-label="t('work.list.view')"
        >
          <li
            v-for="entry in (['all', 'recent'] as const)"
            :key="entry"
            role="none"
          >
            <button
              type="button"
              role="menuitem"
              :aria-current="view === entry ? 'true' : undefined"
              @click="setView(entry)"
            >
              {{ t(`work.list.views.${entry}`) }}
            </button>
          </li>
        </ul>
      </div>
      <input
        type="text"
        disabled
        :aria-label="t('work.list.plainWords')"
        :placeholder="t('work.list.plainWords')"
      >
      <button
        ref="drawerButton"
        type="button"
        class="work-list__drawer-button"
        data-testid="facet-drawer-button"
        :aria-expanded="drawerOpen"
        @click="openDrawer"
      >
        {{ t('work.list.filters') }}
      </button>
      <button
        type="button"
        disabled
      >
        {{ t('work.list.chart') }}
      </button>
      <button
        type="button"
        disabled
      >
        {{ t('work.list.export') }}
      </button>
      <button
        type="button"
        disabled
      >
        {{ t('work.list.ask') }}
      </button>
    </div>

    <ul
      v-if="hasFilters"
      class="work-list__chips"
    >
      <li
        v-for="chip in chips"
        :key="`${chip.field}:${chip.value}`"
        class="work-list__chip"
        data-testid="filter-chip"
      >
        <span>{{ chip.field }}: {{ chip.value }}</span>
        <button
          type="button"
          :aria-label="`${t('work.list.removeFilter')} ${chip.value}`"
          @click="toggleFilter(chip.field, chip.value, false)"
        >
          ×
        </button>
      </li>
    </ul>

    <div class="work-list__body">
      <aside
        :class="['work-list__facets', { 'work-list__facets--open': drawerOpen }]"
        data-testid="facet-panel"
      >
        <button
          ref="closeButton"
          type="button"
          class="work-list__drawer-close"
          @click="closeDrawer"
        >
          {{ t('work.list.closeFilters') }}
        </button>
        <p class="work-list__facets-title">
          {{ t('work.list.facets') }} {{ page ? `(${page.total})` : '' }}
        </p>
        <fieldset
          v-for="group in facetGroups"
          :key="group.field"
        >
          <legend>{{ group.label }}</legend>
          <label
            v-for="entry in group.values"
            :key="entry.value"
            class="work-list__facet"
          >
            <input
              type="checkbox"
              :value="entry.value"
              :checked="isChecked(group.field, entry.value)"
              @change="toggleFilter(group.field, entry.value, ($event.target as HTMLInputElement).checked)"
            >
            {{ entry.label }} ({{ entry.count }})
          </label>
        </fieldset>
      </aside>

      <div class="work-list__main">
        <p
          class="work-list__count"
          data-testid="result-count"
          aria-live="polite"
        >
          <template v-if="page">
            {{ rows.length }} {{ t('work.list.of') }} {{ page.total }} {{ t('work.list.results') }}
          </template>
        </p>

        <div
          v-if="selected.length > 0"
          class="work-list__bulk"
          data-testid="bulk-bar"
        >
          <span>{{ selected.length }} {{ t('work.list.selected') }}</span>
          <button
            type="button"
            disabled
          >
            {{ t('work.list.tag') }}
          </button>
          <button
            type="button"
            disabled
          >
            {{ t('work.list.delete') }}
          </button>
          <button
            type="button"
            @click="selected = []"
          >
            {{ t('work.list.clearSelection') }}
          </button>
        </div>

        <ErrorMessage
          v-if="phase === 'error'"
          :title="t('work.common.errorTitle')"
          :why="t('work.common.errorWhy')"
          :action-label="t('work.common.retry')"
          @action="retry"
        />
        <PlaceholderRows v-else-if="phase === 'loading'" />
        <div
          v-else-if="rows.length === 0 && state !== 'empty'"
          class="work-list__none"
        >
          <p>{{ t('work.list.noResultTitle') }}</p>
          <p>{{ t('work.list.noResultWhy') }}</p>
          <button
            type="button"
            @click="clearFilters"
          >
            {{ t('work.list.clearFilters') }}
          </button>
        </div>
        <div
          v-else-if="rows.length === 0"
          class="work-list__none"
        >
          <p>{{ t('work.list.emptyTitle') }}</p>
          <p>{{ t('work.list.emptyWhy') }}</p>
        </div>
        <div
          v-else
          class="work-list__scroll"
        >
          <table>
            <thead>
              <tr>
                <td role="presentation" />
                <th
                  v-for="column in props.columns"
                  :key="column.key"
                  scope="col"
                  :aria-sort="sortOf(column.key)"
                  @click="sortOn(column.key)"
                >
                  <button type="button">
                    {{ t(column.labelKey) }}
                  </button>
                </th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="row in rows"
                :key="row.id"
              >
                <td>
                  <input
                    type="checkbox"
                    data-testid="row-select"
                    :aria-label="t('work.list.select')"
                    :checked="isSelected(row.id)"
                    @change="toggleRow(row.id, ($event.target as HTMLInputElement).checked)"
                  >
                </td>
                <td
                  v-for="column in props.columns"
                  :key="column.key"
                  :class="{ 'work-list__cell--right': column.format === 'amount' }"
                >
                  <RouterLink
                    v-if="column.format === 'link'"
                    data-testid="row-open"
                    :to="props.openRoute(row)"
                  >
                    {{ cell(row, column.key) }}
                  </RouterLink>
                  <StateBadge
                    v-else-if="column.format === 'badge'"
                    :state="row.state"
                    :label="stateLabel(row)"
                  />
                  <span
                    v-else-if="column.format === 'approval-label'"
                    data-testid="approval-label"
                    :data-on="row[column.key] === true ? 'true' : 'false'"
                  >{{ row[column.key] === true ? t('work.list.approvalOn') : t('work.list.approvalOff') }}</span>
                  <span
                    v-else-if="column.format === 'board-status'"
                    data-testid="board-status"
                    :data-status="boardOf(row)"
                  >{{ boardOf(row) }}</span>
                  <span
                    v-else-if="column.format === 'amount'"
                    class="work-list__amount work-list__amount--right"
                    data-testid="amount-cell"
                  >{{ amount(row, column.key) }}</span>
                  <span v-else>{{ cell(row, column.key) }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <p class="work-list__footnote">
          {{ t('work.list.footnote') }}
        </p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.work-list { display: flex; flex-direction: column; gap: var(--space-4); }
.work-list__head { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); }
.work-list__title { margin: 0; font-size: 1.25rem; }
.work-list__kpis { display: flex; flex-wrap: wrap; gap: var(--space-4); padding: var(--space-3) var(--space-4); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.work-list__kpi { display: flex; align-items: baseline; gap: var(--space-2); }
.work-list__kpi-value { font-size: 1.25rem; font-weight: 600; }
.work-list__kpi-label { color: var(--color-text-muted); }
.work-list__chart { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-3) var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.work-list__chart-title { margin: 0; color: var(--color-text-muted); }
.work-list__bar { display: flex; align-items: center; gap: var(--space-2); }
.work-list__bar-fill { height: var(--space-3); background: var(--color-primary); border-radius: var(--radius-badge); }
.work-list__toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); }
.work-list__toolbar input { flex: 1 1 12rem; min-height: var(--field-height); border: 1px solid var(--color-border); border-radius: var(--radius-field); padding: 0 var(--space-3); }
.work-list__views { position: relative; }
.work-list__menu { position: absolute; z-index: 5; margin: 0; padding: var(--space-1); list-style: none; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-field); }
.work-list__menu button { display: block; width: 100%; text-align: left; border: 0; background: none; font: inherit; cursor: pointer; }
.work-list__menu [aria-current='true'] { font-weight: 600; color: var(--color-primary); }
.work-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.work-list__chip { display: inline-flex; align-items: center; gap: var(--space-2); padding: var(--space-1) var(--space-2); border: 1px solid var(--color-border-strong); border-radius: var(--radius-badge); }
.work-list__body { display: flex; gap: var(--space-4); align-items: flex-start; }
.work-list__facets { flex: 0 0 14rem; padding: var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-panel); background: var(--color-surface); }
.work-list__facets-title { margin: 0 0 var(--space-2); font-weight: 600; }
.work-list__facet { display: flex; align-items: center; gap: var(--space-2); min-height: 24px; }
.work-list__facet input { min-width: 24px; min-height: 24px; }
.work-list__facets fieldset { border: 0; margin: 0; padding: 0; }
.work-list__main { flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; gap: var(--space-3); }
.work-list__count { margin: 0; color: var(--color-text-muted); }
.work-list__bulk { display: flex; align-items: center; gap: var(--space-2); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border-radius: var(--radius-field); }
.work-list__none { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.work-list__none p { margin: 0; }
.work-list__scroll { overflow-x: auto; }
.work-list table { width: 100%; min-width: 40rem; border-collapse: collapse; }
.work-list th, .work-list td { padding: var(--cell-padding); text-align: left; border-bottom: 1px solid var(--color-border); white-space: nowrap; }
.work-list td a { display: inline-flex; align-items: center; min-height: 24px; min-width: 24px; }
.work-list .work-list__cell--right { text-align: right; }
.work-list__amount--right { display: block; text-align: right; }
.work-list__amount { font-variant-numeric: tabular-nums; }
.work-list th { cursor: pointer; }
.work-list th button { border: 0; background: none; font: inherit; font-weight: 600; cursor: pointer; }
.work-list__footnote { margin: 0; font-size: 0.8125rem; color: var(--color-text-muted); }
.work-list__drawer-button, .work-list__drawer-close { display: none; }
@media (max-width: 640px) {
  .work-list__body { flex-direction: column; }
  .work-list__drawer-button, .work-list__drawer-close { display: inline-flex; }
  .work-list__facets { display: none; position: fixed; inset: 0; z-index: 10; overflow-y: auto; border-radius: 0; }
  .work-list__facets--open { display: block; }
  .work-list__main { width: 100%; }
}
</style>
