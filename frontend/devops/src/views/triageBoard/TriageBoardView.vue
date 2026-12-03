<script setup lang="ts">
import { ApiProblemError } from '@simpleerp/api-client'
import { computed, inject, onBeforeUnmount, onMounted, ref } from 'vue'

import type { Severity } from '@/api/triages/triagesTypes'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import TriageRow from '@/components/triage/TriageRow.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useTriageBoardStore } from '@/stores/triageBoard/triageBoard'

const COLUMNS = ['ticket', 'title', 'severity', 'priority', 'acknowledgeBy', 'resolveBy', 'timeLeft']
const CLOCK_TICK_MS = 30_000

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

/** A catalogue text, or the given English text while the catalogue has no such key. */
function textOr(key: string, fallback: string): string {
  const text = t(key)
  return text === key ? fallback : text
}

const store = useTriageBoardStore()
const { online } = useConnection()
const now = ref(new Date())
let timer: ReturnType<typeof setInterval> | undefined

const loading = computed(() => store.status === 'idle' || store.status === 'loading')
const failed = computed(() => store.status === 'error')
const showTable = computed(() => store.rows.length > 0)
const showEmpty = computed(() => store.status === 'ready' && store.rows.length === 0)
const actionsDisabled = computed(() => !online.value || store.readOnly)
const errorCode = computed(() => (store.error instanceof ApiProblemError ? store.error.code : undefined))

async function load(): Promise<void> {
  now.value = new Date()
  try {
    await store.load()
  } catch {
    // The store holds the error and the view shows it.
  }
}

async function confirm(ticket: string): Promise<void> {
  try {
    await store.confirm(ticket)
  } catch {
    // The store holds the error and the view shows it.
  }
  now.value = new Date()
}

async function changeSeverity(ticket: string, severity: Severity): Promise<void> {
  try {
    await store.changeSeverity(ticket, severity)
  } catch {
    // The store holds the error and the view shows it.
  }
  now.value = new Date()
}

onMounted(() => {
  timer = setInterval(() => {
    now.value = new Date()
  }, CLOCK_TICK_MS)
  void load()
})

onBeforeUnmount(() => {
  if (timer !== undefined) clearInterval(timer)
})
</script>

<template>
  <section class="triage-board">
    <header class="triage-board__header">
      <h1>{{ t('triageBoard.title') }}</h1>
      <p class="triage-board__counts">
        <span>{{ t('triageBoard.lateCount', { count: store.lateCount }) }}</span>
        <span>{{ t('triageBoard.criticalCount', { count: store.criticalCount }) }}</span>
      </p>
    </header>

    <OfflineBanner />

    <p
      v-if="store.readOnly"
      class="triage-board__read-only"
    >
      {{ textOr('triageBoard.readOnly', 'Read only: the triage board cannot be changed.') }}
    </p>

    <div
      class="triage-board__live"
      aria-live="polite"
      aria-atomic="true"
    >
      {{ store.lastAnnouncement }}
    </div>

    <LoadProgress
      v-if="loading"
      :delay-ms="1000"
      :label="t('triageBoard.loading')"
    />

    <ErrorMessage
      v-if="failed"
      :title="textOr('triageBoard.error.title', 'The triage board cannot be loaded.')"
      :why="store.error?.message"
      :action-label="textOr('triageBoard.error.retry', 'Try again')"
      :reference="errorCode"
      :reference-label="textOr('triageBoard.error.reference', 'Support code')"
      @action="load"
    />

    <PlaceholderRows v-if="loading" />

    <EmptyState
      v-if="showEmpty"
      :title="t('triageBoard.empty')"
    />

    <div
      v-if="showTable"
      class="triage-board__scroll"
    >
      <table class="triage-board__table">
        <caption class="triage-board__caption">
          {{ t('triageBoard.title') }}
        </caption>
        <thead>
          <tr>
            <th
              v-for="key in COLUMNS"
              :key="key"
              scope="col"
            >
              {{ t(`triageBoard.column.${key}`) }}
            </th>
            <th scope="col">
              <span class="triage-board__caption">{{ t('triageBoard.confirm') }}</span>
            </th>
          </tr>
        </thead>
        <tbody>
          <TriageRow
            v-for="row in store.rows"
            :key="row.ticket"
            :triage="row"
            :now="now"
            :disabled="actionsDisabled"
            @confirm="confirm"
            @change-severity="changeSeverity"
          />
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.triage-board { display: flex; flex-direction: column; gap: var(--space-4); }
.triage-board__header { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: var(--space-3); }
.triage-board__header h1 { margin: 0; }
.triage-board__counts { display: flex; gap: var(--space-4); margin: 0; font-weight: 600; }
.triage-board__read-only { margin: 0; color: var(--color-text-muted); }
.triage-board__scroll { overflow-x: auto; }
.triage-board__table { width: 100%; border-collapse: collapse; }
.triage-board__table th { padding: var(--space-2) var(--space-3); border-bottom: 2px solid var(--color-border-strong); text-align: left; white-space: nowrap; }
.triage-board__live, .triage-board__caption { position: absolute; width: 1px; height: 1px; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
</style>
