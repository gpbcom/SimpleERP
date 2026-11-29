<script setup lang="ts">
import { computed } from 'vue'

export interface DataTableColumn {
  key: string
  label: string
  sortable?: boolean
}

export interface DataTableSort {
  key: string
  direction: 'asc' | 'desc'
}

type Row = Record<string, unknown>

const props = withDefaults(
  defineProps<{
    label: string
    columns: DataTableColumn[]
    rows: Row[]
    rowKey: string
    selectable?: boolean
    selected?: string[]
    sort?: DataTableSort
    busy?: boolean
    openLabel?: string
    openHref?: (row: Row) => string
    selectRowLabel?: string
    scrollHint?: string
  }>(),
  { selectable: false, selected: () => [], busy: false, openLabel: 'Open', selectRowLabel: 'Select' },
)

const emit = defineEmits<{
  (event: 'update:selected', value: string[]): void
  (event: 'update:sort', value: DataTableSort): void
}>()

const selectedSet = computed(() => new Set(props.selected))

function keyOf(row: Row): string {
  return String(row[props.rowKey])
}

function toggle(row: Row, checked: boolean): void {
  const next = new Set(props.selected)
  if (checked) next.add(keyOf(row))
  else next.delete(keyOf(row))
  emit('update:selected', [...next])
}

function ariaSort(column: DataTableColumn): 'ascending' | 'descending' | 'none' | undefined {
  if (!column.sortable) return undefined
  if (props.sort?.key !== column.key) return 'none'
  return props.sort.direction === 'asc' ? 'ascending' : 'descending'
}

function sortBy(column: DataTableColumn): void {
  const direction = props.sort?.key === column.key && props.sort.direction === 'asc' ? 'desc' : 'asc'
  emit('update:sort', { key: column.key, direction })
}
</script>

<template>
  <div class="data-table">
    <p
      v-if="scrollHint"
      class="data-table__hint"
    >
      {{ scrollHint }}
    </p>
    <div
      class="data-table__scroll"
      role="group"
      :aria-label="label"
      tabindex="0"
    >
      <table
        :aria-label="label"
        :aria-busy="busy ? 'true' : undefined"
      >
        <thead>
          <tr>
            <th
              v-if="selectable"
              scope="col"
              class="data-table__select"
            />
            <th
              v-for="column in columns"
              :key="column.key"
              scope="col"
              :aria-sort="ariaSort(column)"
            >
              <button
                v-if="column.sortable"
                type="button"
                class="data-table__sort"
                @click="sortBy(column)"
              >
                {{ column.label }}
                <span
                  v-if="sort?.key === column.key"
                  aria-hidden="true"
                >{{ sort.direction === 'asc' ? '↑' : '↓' }}</span>
              </button>
              <template v-else>
                {{ column.label }}
              </template>
            </th>
            <th
              v-if="openHref"
              scope="col"
            >
              <span class="data-table__sr">{{ openLabel }}</span>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="row in rows"
            :key="keyOf(row)"
            :class="{ 'data-table__row--selected': selectedSet.has(keyOf(row)) }"
          >
            <td
              v-if="selectable"
              class="data-table__select"
            >
              <input
                type="checkbox"
                :aria-label="`${selectRowLabel} ${keyOf(row)}`"
                :checked="selectedSet.has(keyOf(row))"
                @change="toggle(row, ($event.target as HTMLInputElement).checked)"
              >
            </td>
            <td
              v-for="column in columns"
              :key="column.key"
            >
              <slot
                :name="`cell-${column.key}`"
                :row="row"
                :value="row[column.key]"
              >
                {{ row[column.key] }}
              </slot>
            </td>
            <td v-if="openHref">
              <a
                :href="openHref(row)"
                :aria-label="`${openLabel} ${keyOf(row)}`"
              >{{ openLabel }} ›</a>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.data-table__scroll { overflow-x: auto; border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.data-table__hint { display: none; margin: 0 0 var(--space-2); font-size: 0.875rem; color: var(--color-text-muted); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 0 var(--cell-padding); height: var(--row-height); text-align: left; white-space: nowrap; }
th { background: var(--color-surface-alt); font-size: 0.8125rem; text-transform: uppercase; color: var(--color-text-muted); }
tbody tr { border-top: 1px solid var(--color-border); }
tbody tr:hover, tbody tr:focus-within { background: var(--color-surface-alt); }
.data-table__row--selected { background: color-mix(in srgb, var(--color-primary) 8%, transparent); }
.data-table__select { width: 40px; }
.data-table__sort { all: unset; cursor: pointer; font: inherit; text-transform: inherit; }
.data-table__sort:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 2px; }
.data-table__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
a { color: var(--color-primary); }
@media (max-width: 640px) { .data-table__hint { display: block; } }
</style>
