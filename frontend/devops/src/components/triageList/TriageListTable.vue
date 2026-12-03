<script setup lang="ts">
import { computed, inject } from 'vue'
import { RouterLink } from 'vue-router'

import type { Severity, Triage, TriageState } from '@/api/triages/triagesTypes'
import StateBadge from '@/components/shared/StateBadge.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import type { TriageCellChange, TriageTicket } from '@/stores/triageList/triageList'

const props = defineProps<{
  rows: Triage[]
  selection: Set<TriageTicket>
  busy: boolean
  sort: string
  order: 'asc' | 'desc'
  readOnly: boolean
  online: boolean
}>()

const emit = defineEmits<{
  (event: 'sort', key: string): void
  (event: 'toggle', ticket: string): void
  (event: 'edit', ticket: string, change: TriageCellChange): void
}>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const COLUMNS = ['ticket', 'state', 'severity', 'priority']
const SEVERITIES: Severity[] = ['critical', 'high', 'normal', 'low']
const TONES: Record<TriageState, 'neutral' | 'success' | 'warning' | 'error'> = {
  triaged: 'warning',
  acknowledged: 'neutral',
  late: 'error',
  resolved: 'success',
}

const showPlaceholders = computed(() => props.busy && props.rows.length === 0)

function ariaSort(key: string): 'ascending' | 'descending' | 'none' {
  if (props.sort !== key) return 'none'
  return props.order === 'asc' ? 'ascending' : 'descending'
}

function editable(row: Triage): boolean {
  return row.state !== 'resolved' && !props.readOnly && props.online
}

function onSeverity(row: Triage, event: Event): void {
  emit('edit', row.ticket, { severity: (event.target as HTMLSelectElement).value as Severity })
}

function onPriority(row: Triage, event: Event): void {
  emit('edit', row.ticket, { priority: (event.target as HTMLInputElement).value })
}
</script>

<template>
  <div class="triage-table">
    <p class="triage-table__hint">
      {{ t('lists.scrollHint') }}
    </p>
    <div
      class="triage-table__scroll"
      role="group"
      :aria-label="t('triages.title')"
      tabindex="0"
    >
      <table
        :aria-label="t('triages.title')"
        :aria-busy="busy ? 'true' : undefined"
      >
        <thead>
          <tr>
            <th
              scope="col"
              class="triage-table__select"
            />
            <th
              v-for="key in COLUMNS"
              :key="key"
              scope="col"
              :aria-sort="ariaSort(key)"
              :class="{ 'triage-table__end': key === 'priority' }"
            >
              <button
                type="button"
                class="triage-table__sort"
                @click="emit('sort', key)"
              >
                {{ t(`triages.column.${key}`) }}
                <span
                  v-if="sort === key"
                  aria-hidden="true"
                >{{ order === 'asc' ? '↑' : '↓' }}</span>
              </button>
            </th>
            <th scope="col">
              <span class="triage-table__sr">{{ t('triages.open') }}</span>
            </th>
          </tr>
        </thead>
        <tbody v-if="!showPlaceholders">
          <tr
            v-for="row in rows"
            :key="row.ticket"
            :class="{ 'triage-table__row--selected': selection.has(row.ticket) }"
          >
            <td class="triage-table__select">
              <input
                type="checkbox"
                :aria-label="`${t('lists.selectRow')} ${row.ticket}`"
                :checked="selection.has(row.ticket)"
                @change="emit('toggle', row.ticket)"
              >
            </td>
            <td>
              <RouterLink to="/triage">
                {{ row.ticket }}
              </RouterLink>
            </td>
            <td>
              <StateBadge
                :label="t(`triage.state.${row.state}`)"
                :tone="TONES[row.state]"
              />
            </td>
            <td>
              <select
                v-if="editable(row)"
                :aria-label="t('triages.column.severity')"
                :value="row.severity"
                @change="onSeverity(row, $event)"
              >
                <option
                  v-for="severity in SEVERITIES"
                  :key="severity"
                  :value="severity"
                >
                  {{ t(`triage.severity.${severity}`) }}
                </option>
              </select>
              <template v-else>
                {{ t(`triage.severity.${row.severity}`) }}
              </template>
            </td>
            <td class="triage-table__end">
              <input
                v-if="editable(row)"
                type="number"
                min="0"
                :aria-label="t('triages.column.priority')"
                :value="row.priority"
                @change="onPriority(row, $event)"
              >
              <template v-else>
                {{ row.priority }}
              </template>
            </td>
            <td>
              <RouterLink
                to="/triage"
                :aria-label="`${t('triages.open')} ${row.ticket}`"
              >
                {{ t('triages.open') }} ›
              </RouterLink>
            </td>
          </tr>
        </tbody>
        <PlaceholderRows
          v-else
          :columns="COLUMNS.length + 2"
        />
      </table>
    </div>
  </div>
</template>

<style scoped>
.triage-table__scroll { overflow-x: auto; border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.triage-table__hint { display: none; margin: 0 0 var(--space-2); font-size: 0.875rem; color: var(--color-text-muted); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 0 var(--cell-padding); height: var(--row-height); text-align: left; white-space: nowrap; }
th { background: var(--color-surface-alt); font-size: 0.8125rem; text-transform: uppercase; color: var(--color-text-muted); }
tbody tr { border-top: 1px solid var(--color-border); }
tbody tr:hover, tbody tr:focus-within { background: var(--color-surface-alt); }
.triage-table__row--selected { background: color-mix(in srgb, var(--color-primary) 8%, transparent); }
.triage-table__select { width: 40px; }
.triage-table__end { text-align: right; }
.triage-table__sort { all: unset; cursor: pointer; font: inherit; text-transform: inherit; }
.triage-table__sort:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 2px; }
.triage-table__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
a { color: var(--color-primary); }
input[type='number'] { width: 5rem; text-align: right; }
@media (max-width: 640px) { .triage-table__hint { display: block; } }
</style>
