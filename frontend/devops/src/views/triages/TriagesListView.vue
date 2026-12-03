<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { computed, inject, nextTick, onMounted, ref } from 'vue'

import type { Severity, TriageState, TriageView } from '@/api/triages/triagesTypes'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import type { FacetGroup } from '@/components/shared/FacetPanel.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import TriageBulkBar from '@/components/triageList/TriageBulkBar.vue'
import TriageFacets from '@/components/triageList/TriageFacets.vue'
import TriageKpiStrip from '@/components/triageList/TriageKpiStrip.vue'
import TriageListTable from '@/components/triageList/TriageListTable.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useTriageListStore, type TriageCellChange, type TriageFacet } from '@/stores/triageList/triageList'

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const FACETS: TriageFacet[] = ['ticket', 'severity', 'state']
const VIEWS: TriageView[] = ['all', 'open', 'needs-attention', 'recently-changed']
const SEVERITIES: Severity[] = ['critical', 'high', 'normal', 'low']
const STATES: TriageState[] = ['triaged', 'acknowledged', 'late', 'resolved']

const store = useTriageListStore()
const { rows, total, status, kpi, selection, sort, order, filters, view, nextCursor, readOnly } = storeToRefs(store)
const { online } = useConnection()

const menuOpen = ref(false)
const viewButton = ref<HTMLButtonElement | null>(null)
const editFailed = ref(false)
const tableVersion = ref(0)

const busy = computed(() => status.value === 'idle' || status.value === 'loading')
const showTable = computed(() => status.value !== 'error' && (busy.value || rows.value.length > 0))
const noResult = computed(() => status.value === 'ready' && rows.value.length === 0 && filters.value.length > 0)
const empty = computed(() => status.value === 'ready' && rows.value.length === 0 && filters.value.length === 0)

function valueLabel(facet: TriageFacet, value: string): string {
  return facet === 'ticket' ? value : t(`triage.${facet}.${value}`)
}

function viewLabel(id: TriageView): string {
  const keys: Record<TriageView, string> = {
    all: 'all',
    open: 'open',
    'needs-attention': 'needsAttention',
    'recently-changed': 'recentlyChanged',
  }
  return t(`triages.view.${keys[id]}`)
}

function orderOf(facet: TriageFacet, values: string[]): string[] {
  const known: string[] = facet === 'severity' ? SEVERITIES : facet === 'state' ? STATES : []
  if (known.length === 0) return values
  return [...values].sort((a, b) => known.indexOf(a) - known.indexOf(b))
}

const groups = computed<FacetGroup[]>(() =>
  FACETS.map((facet) => {
    const counts: Record<string, number> = { ...(store.facets[facet] ?? {}) }
    for (const chip of filters.value) {
      if (chip.facet === facet) counts[chip.value] ??= 0
    }
    return {
      id: facet,
      label: t(`triages.facet.${facet}`),
      options: orderOf(facet, Object.keys(counts)).map((value) => ({
        value,
        label: valueLabel(facet, value),
        count: counts[value] ?? 0,
      })),
    }
  }),
)

const selected = computed<Record<string, string[]>>(() => {
  const chosen: Record<string, string[]> = {}
  for (const chip of filters.value) {
    chosen[chip.facet] = [...(chosen[chip.facet] ?? []), chip.value]
  }
  return chosen
})

const chips = computed(() =>
  filters.value.map((chip) => ({
    key: `${chip.facet}:${chip.value}`,
    facet: chip.facet,
    value: chip.value,
    label: `${t(`triages.facet.${chip.facet}`)}: ${valueLabel(chip.facet, chip.value)}`,
  })),
)

const resultCount = computed(() =>
  busy.value || status.value === 'error' ? '' : t('triages.resultCount', { count: rows.value.length, total: total.value }),
)

const selectedTickets = computed(() => Array.from(selection.value))
const allowed = computed(() => store.allowedTransitions(selectedTickets.value))

async function reload(): Promise<void> {
  try {
    await store.load()
  } catch {
    // The store holds the error status, which the view shows with Retry.
  }
}

async function onFacets(next: Record<string, string[]>): Promise<void> {
  for (const facet of FACETS) {
    const before = selected.value[facet] ?? []
    const after = next[facet] ?? []
    for (const value of after.filter((entry) => !before.includes(entry))) store.addFilter(facet, value)
    for (const value of before.filter((entry) => !after.includes(entry))) store.removeFilter(facet, value)
  }
  await reload()
}

async function removeChip(facet: TriageFacet, value: string): Promise<void> {
  store.removeFilter(facet, value)
  await reload()
}

async function clearFilters(): Promise<void> {
  store.clearFilters()
  await reload()
}

async function chooseView(next: TriageView): Promise<void> {
  store.setView(next)
  menuOpen.value = false
  await nextTick()
  viewButton.value?.focus()
  await reload()
}

function closeMenu(): void {
  menuOpen.value = false
  viewButton.value?.focus()
}

async function onSort(key: string): Promise<void> {
  store.setSort(key)
  await reload()
}

async function onEdit(ticket: string, change: TriageCellChange): Promise<void> {
  editFailed.value = false
  try {
    await store.updateCell(ticket, change)
  } catch {
    editFailed.value = true
    tableVersion.value += 1
  }
}

async function onChangeState(state: TriageState): Promise<void> {
  editFailed.value = false
  try {
    await store.changeState(state)
  } catch {
    editFailed.value = true
  }
}

async function loadMore(): Promise<void> {
  try {
    await store.loadMore()
  } catch {
    // The store holds the error status, which the view shows with Retry.
  }
}

onMounted(() => {
  void reload()
})
</script>

<template>
  <section class="triages-list">
    <header class="triages-list__header">
      <h1>{{ t('triages.title') }}</h1>
    </header>

    <OfflineBanner />

    <TriageKpiStrip
      :kpi="kpi"
      :busy="busy"
    />

    <div
      class="triages-list__toolbar"
      role="toolbar"
      :aria-label="t('lists.toolbar')"
    >
      <div
        class="triages-list__views"
        @keydown.esc="closeMenu"
      >
        <button
          ref="viewButton"
          type="button"
          aria-haspopup="menu"
          :aria-expanded="menuOpen"
          @click="menuOpen = !menuOpen"
        >
          {{ t('lists.viewButton', { view: viewLabel(view) }) }}
        </button>
        <div
          v-if="menuOpen"
          role="menu"
          class="triages-list__menu"
        >
          <button
            v-for="id in VIEWS"
            :key="id"
            type="button"
            role="menuitem"
            @click="chooseView(id)"
          >
            {{ viewLabel(id) }}
          </button>
        </div>
      </div>
    </div>

    <div class="triages-list__body">
      <TriageFacets
        :groups="groups"
        :selected="selected"
        :busy="busy"
        @update:selected="onFacets"
      />

      <div class="triages-list__results">
        <ul
          v-if="chips.length > 0"
          class="triages-list__chips"
        >
          <li
            v-for="chip in chips"
            :key="chip.key"
          >
            <button
              type="button"
              :aria-label="t('lists.removeFilter', { filter: chip.label })"
              @click="removeChip(chip.facet, chip.value)"
            >
              {{ chip.label }} ×
            </button>
          </li>
        </ul>

        <p
          role="status"
          class="triages-list__count"
        >
          {{ resultCount }}
        </p>

        <TriageBulkBar
          v-if="selectedTickets.length > 0"
          :count="selectedTickets.length"
          :allowed="allowed"
          @change-state="onChangeState"
          @clear="selection = new Set()"
        />

        <p
          v-if="editFailed"
          role="alert"
        >
          {{ t('triages.editFailed') }}
        </p>

        <ErrorMessage
          v-if="status === 'error'"
          :title="t('lists.error.title')"
          :why="t('lists.error.why')"
          :action-label="t('triages.retry')"
          @action="reload"
        />

        <EmptyState
          v-else-if="noResult"
          :title="t('triages.noResult')"
        >
          <button
            type="button"
            @click="clearFilters"
          >
            {{ t('triages.clearFilters') }}
          </button>
        </EmptyState>

        <EmptyState
          v-else-if="empty"
          :title="t('triages.empty')"
        />

        <template v-else-if="showTable">
          <TriageListTable
            :key="tableVersion"
            :rows="rows"
            :selection="selection"
            :busy="busy"
            :sort="sort"
            :order="order"
            :read-only="readOnly"
            :online="online"
            @sort="onSort"
            @toggle="store.toggleSelection"
            @edit="onEdit"
          />
          <button
            v-if="nextCursor !== null"
            type="button"
            @click="loadMore"
          >
            {{ t('triages.loadMore') }}
          </button>
        </template>
      </div>
    </div>
  </section>
</template>

<style scoped>
.triages-list { display: flex; flex-direction: column; gap: var(--space-4); }
.triages-list__header h1 { margin: 0; }
.triages-list__toolbar { display: flex; gap: var(--space-2); }
.triages-list__views { position: relative; }
.triages-list__menu { position: absolute; z-index: 10; display: flex; flex-direction: column; min-width: 12rem; background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-panel); box-shadow: var(--elevation-2); }
.triages-list__body { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: var(--space-4); align-items: start; }
.triages-list__results { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; }
.triages-list__chips { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.triages-list__count { margin: 0; color: var(--color-text-muted); }
@media (max-width: 640px) { .triages-list__body { grid-template-columns: minmax(0, 1fr); } }
</style>
