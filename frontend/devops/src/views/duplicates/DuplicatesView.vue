<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { computed, inject, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'

import DuplicateRow from '@/components/duplicates/DuplicateRow.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'
import { useDuplicatesStore } from '@/stores/duplicates/duplicates'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

const route = useRoute()
const store = useDuplicatesStore()
const { status, candidates, error, filedTicket } = storeToRefs(store)
const { online } = useConnection()
const { slow, start, stop } = useLoadProgress(1000)

const requestId = computed(() => {
  const id = route.params.requestId
  return typeof id === 'string' ? id : ''
})
const loading = computed(() => status.value === 'loading')
const enabled = computed(() => store.actionsEnabled(online.value) && filedTicket.value === null)
const showTable = computed(() => loading.value || candidates.value.length > 0)
const showEmpty = computed(() => status.value === 'ready' && store.isEmpty)

const code = computed(() => {
  const value = (error.value as { code?: unknown } | null)?.code
  return typeof value === 'string' ? value : undefined
})
const errorTitle = computed(() => {
  const key = `intake.errors.${(code.value ?? '').toLowerCase().replace(/-/g, '_')}.title`
  const label = t(key)
  return label === key ? t('userTicket.error.unavailable') : label
})

async function load(): Promise<void> {
  if (requestId.value === '') return
  start()
  try {
    await store.load(requestId.value)
  } catch {
    // The store keeps the error, which the banner shows.
  } finally {
    stop()
  }
}

async function link(ticket: string): Promise<void> {
  try {
    await store.link(ticket)
  } catch {
    // The store keeps the error, which the banner shows.
  }
}

async function file(): Promise<void> {
  try {
    await store.file()
  } catch {
    // The store keeps the error, which the banner shows.
  }
}

onMounted(load)
watch(requestId, load)
</script>

<template>
  <div class="duplicates">
    <h1>{{ t('duplicates.title') }}</h1>

    <OfflineBanner />

    <div
      v-if="loading && slow"
      role="status"
      class="duplicates__loading"
    >
      <span>{{ t('duplicates.loading') }}</span>
      <LoadProgress
        :label="t('duplicates.loading')"
        :delay-ms="0"
      />
    </div>

    <ErrorMessage
      v-if="status === 'error'"
      :title="errorTitle"
      :action-label="t('userTicket.error.retry')"
      :reference="code"
      :reference-label="t('userTicket.error.reference')"
      @action="load"
    />

    <div
      v-if="showTable"
      class="duplicates__scroll"
      role="region"
      tabindex="0"
      :aria-label="t('duplicates.title')"
    >
      <table :aria-busy="loading ? 'true' : undefined">
        <thead>
          <tr>
            <th scope="col">
              {{ t('lists.column.issue') }}
            </th>
            <th scope="col">
              {{ t('duplicates.similarity') }}
            </th>
            <th scope="col">
              {{ t('lists.column.state') }}
            </th>
            <th scope="col" />
          </tr>
        </thead>
        <PlaceholderRows
          v-if="loading && candidates.length === 0"
          :columns="4"
        />
        <tbody v-else>
          <DuplicateRow
            v-for="candidate in candidates"
            :key="candidate.ticket"
            :candidate="candidate"
            :enabled="enabled"
            @link="link"
            @file="file"
          />
        </tbody>
      </table>
    </div>

    <EmptyState
      v-if="showEmpty"
      :title="t('duplicates.empty')"
    >
      <button
        type="button"
        :disabled="!enabled"
        @click="file"
      >
        {{ t('duplicates.file') }}
      </button>
    </EmptyState>
  </div>
</template>

<style scoped>
.duplicates { display: flex; flex-direction: column; gap: var(--space-4); }
.duplicates__loading { display: flex; flex-direction: column; gap: var(--space-2); }
.duplicates__scroll { overflow-x: auto; border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 0 var(--cell-padding); height: var(--row-height); text-align: left; }
th { background: var(--color-surface-alt); font-size: 0.8125rem; text-transform: uppercase; color: var(--color-text-muted); }
:deep(tbody tr) { border-top: 1px solid var(--color-border); }
</style>
