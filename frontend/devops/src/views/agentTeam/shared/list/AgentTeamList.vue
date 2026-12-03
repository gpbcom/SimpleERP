<script setup lang="ts" generic="T extends object">
import { computed, inject, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'

import DataTable, { type DataTableColumn, type DataTableSort } from '@/components/shared/DataTable.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import KpiStrip, { type KpiItem } from '@/components/shared/KpiStrip.vue'
import { i18nKey, type Params } from '@/i18n/createDevopsI18n'
import messagesEn from '@/locales/agentTeam/list.en.json'
import messagesFr from '@/locales/agentTeam/list.fr.json'

import { useAgentTeamList, type AgentTeamPage, type AgentTeamQuery } from './useAgentTeamList'

/** A column of the table: the field it shows, its label and whether the list can be sorted by it. */
export interface AgentTeamColumn {
  labelKey: string
  label: string
  field: string
  sortable?: boolean
}

export interface AgentTeamFacetOption {
  value: string
  label: string
  count: number
}

export interface AgentTeamFacet {
  id: string
  label: string
  options: AgentTeamFacetOption[]
}

export interface AgentTeamView {
  id: string
  label: string
}

/** An action of the list: the roles that may use it, and the rows it is allowed on. */
export interface AgentTeamAction<R> {
  id: string
  label: string
  roles: string[]
  allowed?(row: R): boolean
}

const props = defineProps<{
  columns: AgentTeamColumn[]
  facets: AgentTeamFacet[]
  kpis: KpiItem[]
  savedViews: AgentTeamView[]
  actions: AgentTeamAction<T>[]
  roles: string[]
  load: (query: AgentTeamQuery) => Promise<AgentTeamPage<T>>
  title?: string
  rowKey?: string
  /** The text of the Empty state, when the screen has its own. */
  emptyLabel?: string
  /** The address of a row's page: when given, Open is a link to it, and the view's `open` event is not sent. */
  openHref?: (row: T) => string
}>()

const emit = defineEmits<{
  (event: 'open', row: T): void
  (event: 'action', id: string, rows: T[]): void
  (event: 'toolbar', id: 'filter' | 'chart' | 'export' | 'ask'): void
}>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')

const MESSAGES: Record<string, unknown> = { en: messagesEn, fr: messagesFr }
const OPEN_FIELD = '__open'
const PHONE_QUERY = '(max-width: 640px)'
const PLACEHOLDER_ROWS = 5

const CONTROL_KEYS = { filter: 'filter', chart: 'chart', export: 'export', ask: 'askAboutThisList' } as const
const TOOLBAR_CONTROLS = ['filter', 'chart', 'export', 'ask'] as const

function lookup(messages: unknown, key: string): string | undefined {
  const found = key.split('.').reduce<unknown>((node, part) => {
    return node && typeof node === 'object' ? (node as Record<string, unknown>)[part] : undefined
  }, messages)
  return typeof found === 'string' ? found : undefined
}

function t(key: string, params: Params = {}): string {
  const template = lookup(MESSAGES[i18n!.locale], key) ?? lookup(messagesEn, key) ?? key
  return template.replace(/\{(\w+)\}/g, (whole, name: string) => String(params[name] ?? whole))
}

const list = useAgentTeamList<T>((query) => props.load(query))
const keyField = computed(() => props.rowKey ?? 'id')
const picked = ref<string[]>([])
const menuOpen = ref(false)
const drawerOpen = ref(false)
const chartShown = ref(true)
const phone = ref(false)
const drawer = ref<HTMLElement | null>(null)
const viewButton = ref<HTMLButtonElement | null>(null)
const facetButton = ref<HTMLButtonElement | null>(null)
const sortState = ref<DataTableSort | undefined>(undefined)
const activeView = ref(props.savedViews[0]?.id ?? '')
let query: MediaQueryList | null = null

const busy = computed(() => list.state.value === 'loading')
const showTable = computed(() => list.state.value === 'listed' || list.state.value === 'filtered')
const tableLabel = computed(() => props.title ?? t('table'))
const viewLabel = computed(() => props.savedViews.find((view) => view.id === activeView.value)?.label ?? '')

const tableColumns = computed<DataTableColumn[]>(() => [
  ...props.columns.map((column) => ({ key: column.field, label: column.label, sortable: column.sortable })),
  ...(props.openHref ? [] : [{ key: OPEN_FIELD, label: '' }]),
])

const resultCount = computed(() => {
  if (busy.value || list.state.value === 'error') return ''
  return t('resultCount', { count: list.items.value.length, total: list.total.value })
})

const chips = computed(() =>
  props.facets.flatMap((facet) => {
    const value = list.filters.value[facet.id]
    if (value === undefined) return []
    const label = facet.options.find((option) => option.value === value)?.label ?? value
    return [{ id: facet.id, label: `${facet.label}: ${label}` }]
  }),
)

const permitted = computed(() => props.actions.filter((action) => action.roles.some((role) => props.roles.includes(role))))
const createAction = computed(() => permitted.value.find((action) => action.id === 'create'))

const selectedRows = computed<T[]>(() =>
  list.items.value.filter((row) => picked.value.includes(String(rowRecord(row)[keyField.value]))),
)

const bulkActions = computed(() =>
  permitted.value.filter(
    (action) => action.id !== 'create' && selectedRows.value.every((row) => (action.allowed ? action.allowed(row) : true)),
  ),
)

function rowRecord(row: T): Record<string, unknown> {
  return row as Record<string, unknown>
}

function rowsOf(): Record<string, unknown>[] {
  return list.items.value.map(rowRecord)
}

function isChecked(facet: AgentTeamFacet, option: AgentTeamFacetOption): boolean {
  return list.filters.value[facet.id] === option.value
}

function onQuery(event: { matches: boolean }): void {
  phone.value = event.matches
  if (!event.matches) drawerOpen.value = false
}

async function reload(): Promise<void> {
  picked.value = []
  await list.reload()
}

async function toggleFacet(facet: AgentTeamFacet, option: AgentTeamFacetOption, checked: boolean): Promise<void> {
  list.setFilter(facet.id, checked ? option.value : undefined)
  await reload()
}

async function removeChip(id: string): Promise<void> {
  list.setFilter(id, undefined)
  await reload()
}

async function clearFilters(): Promise<void> {
  list.clearFilters()
  await reload()
}

async function chooseView(id: string): Promise<void> {
  activeView.value = id
  list.setView(id)
  menuOpen.value = false
  await nextTick()
  viewButton.value?.focus()
  await reload()
}

async function onSort(next: DataTableSort): Promise<void> {
  sortState.value = next
  list.setSort(next.key, next.direction)
  await reload()
}

async function openDrawer(): Promise<void> {
  drawerOpen.value = true
  await nextTick()
  drawer.value?.focus()
}

async function closeDrawer(): Promise<void> {
  drawerOpen.value = false
  await nextTick()
  facetButton.value?.focus()
}

function closeMenu(): void {
  menuOpen.value = false
  viewButton.value?.focus()
}

function onToolbar(id: (typeof TOOLBAR_CONTROLS)[number]): void {
  if (id === 'chart') chartShown.value = !chartShown.value
  emit('toolbar', id)
}

function run(action: AgentTeamAction<T>, rows: T[]): void {
  emit('action', action.id, rows)
}

onMounted(() => {
  if (props.savedViews[0]) list.setView(props.savedViews[0].id)
  if (typeof window.matchMedia === 'function') {
    query = window.matchMedia(PHONE_QUERY)
    onQuery(query)
    query.addEventListener('change', onQuery)
  }
  void reload()
})

onBeforeUnmount(() => {
  query?.removeEventListener('change', onQuery)
})
</script>

<template>
  <section class="agent-team-list">
    <slot name="header" />
    <KpiStrip
      :label="t('landmarks.kpi')"
      :items="kpis"
      :busy="busy"
    />

    <div
      class="agent-team-list__toolbar"
      role="toolbar"
      :aria-label="t('landmarks.toolbar')"
    >
      <div
        v-if="savedViews.length > 0"
        class="agent-team-list__views"
        @keydown.esc="closeMenu"
      >
        <button
          ref="viewButton"
          type="button"
          aria-haspopup="menu"
          :aria-expanded="menuOpen"
          @click="menuOpen = !menuOpen"
        >
          {{ t('view', { name: viewLabel }) }}
        </button>
        <div
          v-if="menuOpen"
          role="menu"
          class="agent-team-list__menu"
        >
          <button
            v-for="view in savedViews"
            :key="view.id"
            type="button"
            role="menuitem"
            :aria-current="view.id === activeView ? 'true' : undefined"
            :class="{ 'agent-team-list__menu-item--active': view.id === activeView }"
            @click="chooseView(view.id)"
          >
            {{ view.label }}
          </button>
        </div>
      </div>
      <button
        v-if="phone"
        ref="facetButton"
        type="button"
        aria-haspopup="dialog"
        :aria-expanded="drawerOpen"
        :aria-label="`${t('filters')} (${t('facets')})`"
        @click="openDrawer"
      >
        {{ t('filters') }}
      </button>
      <button
        v-for="control in TOOLBAR_CONTROLS"
        :key="control"
        type="button"
        :aria-pressed="control === 'chart' ? chartShown : undefined"
        @click="onToolbar(control)"
      >
        {{ t(`toolbarControls.${CONTROL_KEYS[control]}`) }}
      </button>
      <slot name="toolbar" />
      <button
        v-if="createAction && list.state.value !== 'empty'"
        type="button"
        @click="run(createAction, [])"
      >
        {{ createAction.label }}
      </button>
    </div>

    <div
      v-if="chartShown && $slots.chart"
      class="agent-team-list__chart"
    >
      <slot name="chart" />
    </div>

    <div class="agent-team-list__body">
      <component
        :is="phone ? 'div' : 'section'"
        v-if="!phone || drawerOpen"
        ref="drawer"
        class="agent-team-list__facets"
        :class="{ 'agent-team-list__facets--drawer': phone }"
        :role="phone ? 'dialog' : 'region'"
        :aria-modal="phone ? 'true' : undefined"
        :tabindex="phone ? -1 : undefined"
        :aria-label="t('facets')"
        :aria-busy="busy ? 'true' : undefined"
        @keydown.esc="closeDrawer"
      >
        <button
          v-if="phone"
          type="button"
          class="agent-team-list__close"
          :aria-label="t('close')"
          @click="closeDrawer"
        >
          ×
        </button>
        <fieldset
          v-for="facet in facets"
          :key="facet.id"
        >
          <legend>{{ facet.label }}</legend>
          <label
            v-for="option in facet.options"
            :key="option.value"
          >
            <input
              type="checkbox"
              :checked="isChecked(facet, option)"
              @change="toggleFacet(facet, option, ($event.target as HTMLInputElement).checked)"
            >
            {{ option.label }} <span class="agent-team-list__count">{{ option.count }}</span>
          </label>
        </fieldset>
      </component>

      <div class="agent-team-list__results">
        <ul
          v-if="chips.length > 0"
          class="agent-team-list__chips"
        >
          <li
            v-for="chip in chips"
            :key="chip.id"
            data-chip
          >
            <button
              type="button"
              :aria-label="`${t('removeFilter')} ${chip.label}`"
              @click="removeChip(chip.id)"
            >
              {{ chip.label }} <span aria-hidden="true">×</span>
            </button>
          </li>
        </ul>

        <p
          class="agent-team-list__summary"
          role="status"
          aria-live="polite"
        >
          {{ resultCount }}
        </p>

        <section
          v-show="picked.length > 0"
          class="agent-team-list__bulk"
          :aria-label="t('landmarks.bulkBar')"
        >
          <span>{{ t('selected', { count: picked.length }) }}</span>
          <button
            v-for="action in bulkActions"
            :key="action.id"
            type="button"
            @click="run(action, selectedRows)"
          >
            {{ action.label }}
          </button>
          <button
            type="button"
            @click="picked = []"
          >
            {{ t('clearSelection') }}
          </button>
        </section>

        <ErrorMessage
          v-if="list.state.value === 'error'"
          :title="t('errorTitle')"
          :why="t('error')"
          :action-label="t('retry')"
          @action="reload"
        />

        <EmptyState
          v-else-if="list.state.value === 'no-result'"
          :title="t('noResult')"
        >
          <button
            type="button"
            @click="clearFilters"
          >
            {{ t('clearFilters') }}
          </button>
        </EmptyState>

        <EmptyState
          v-else-if="list.state.value === 'empty'"
          data-empty
          :title="emptyLabel ?? t('empty')"
        >
          <button
            v-if="createAction"
            type="button"
            @click="run(createAction, [])"
          >
            {{ createAction.label }}
          </button>
        </EmptyState>

        <table
          v-else-if="busy"
          class="agent-team-list__placeholder"
          :aria-label="tableLabel"
          aria-busy="true"
        >
          <tbody aria-busy="true">
            <tr
              v-for="index in PLACEHOLDER_ROWS"
              :key="index"
            >
              <td :colspan="columns.length + 2" />
            </tr>
          </tbody>
        </table>

        <DataTable
          v-else-if="showTable"
          v-model:selected="picked"
          :label="tableLabel"
          :columns="tableColumns"
          :rows="rowsOf()"
          :row-key="keyField"
          :sort="sortState"
          selectable
          :select-row-label="t('selectRow')"
          :open-label="t('open')"
          :open-href="openHref ? (row) => openHref!(row as T) : undefined"
          :scroll-hint="t('scrollHint')"
          @update:sort="onSort"
        >
          <template
            v-for="column in columns"
            :key="column.field"
            #[`cell-${column.field}`]="slotProps"
          >
            <slot
              :name="`cell-${column.field}`"
              v-bind="slotProps"
            >
              {{ slotProps.value }}
            </slot>
          </template>
          <template
            v-if="!openHref"
            #[`cell-${OPEN_FIELD}`]="{ row }"
          >
            <button
              type="button"
              data-open
              @click="emit('open', row as T)"
            >
              {{ t('open') }} ›
            </button>
          </template>
        </DataTable>

        <p class="agent-team-list__footnote">
          {{ t('footnote') }}
        </p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.agent-team-list button, .agent-team-list :deep(button), .agent-team-list :deep(input[type='checkbox']) { min-height: 24px; min-width: 24px; }
.agent-team-list :deep(input[type='checkbox']) { margin: 4px; }
.agent-team-list__toolbar button, .agent-team-list__chips button, .agent-team-list__bulk button { margin: 2px; }
.agent-team-list__menu-item--active { font-weight: 600; }
.agent-team-list { display: flex; flex-direction: column; gap: var(--space-4); }
.agent-team-list__toolbar { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.agent-team-list__views { position: relative; }
.agent-team-list__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 12rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
.agent-team-list__body { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.agent-team-list__chart { min-width: 0; }
.agent-team-list__facets { display: flex; flex-direction: column; gap: var(--space-4); }
.agent-team-list__facets--drawer { position: fixed; inset: 0 0 0 auto; width: min(320px, 90vw); padding: var(--space-4); background: var(--color-surface); box-shadow: var(--elevation-2); z-index: 20; overflow-y: auto; }
.agent-team-list__facets fieldset { border: 0; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-2); }
.agent-team-list__facets legend { font-weight: 600; margin-bottom: var(--space-2); }
.agent-team-list__facets label { display: flex; align-items: center; gap: var(--space-2); }
.agent-team-list__count { margin-left: auto; font-variant-numeric: tabular-nums; color: var(--color-text-muted); }
.agent-team-list__close { align-self: flex-end; }
.agent-team-list__results { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; }
.agent-team-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.agent-team-list__summary { margin: 0; color: var(--color-text-muted); }
.agent-team-list__bulk { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); padding: var(--space-2) var(--space-3); background: var(--color-surface-alt); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.agent-team-list__placeholder { width: 100%; }
.agent-team-list__placeholder td { height: var(--row-height); background: var(--color-surface-alt); }
.agent-team-list__footnote { margin: 0; font-size: 0.8125rem; color: var(--color-text-muted); }
@media (max-width: 640px) { .agent-team-list__body { grid-template-columns: minmax(0, 1fr); } }
</style>
