<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { computed, inject, onMounted, reactive } from 'vue'

import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { toPublicRequest } from '@/requests/publicRequest'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import { useRequestVoteStore } from '@/stores/requestVote/requestVote'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

const store = useRequestVoteStore()
const rolesStore = useCurrentRolesStore()
const { publicPhase, publicPage, error } = storeToRefs(store)
const { roles, loaded } = storeToRefs(rolesStore)
const { online } = useConnection()
const withdrawn = reactive(new Set<number>())

const rows = computed(() =>
  (publicPage.value?.items ?? []).map((row) => ({
    request: row.request,
    voted: row.voted,
    ...toPublicRequest(row as unknown as Record<string, unknown>),
  })),
)
const loading = computed(() => publicPhase.value === 'loading' && rows.value.length === 0)
const showEmpty = computed(() => publicPhase.value === 'empty')
const showTable = computed(() => loading.value || rows.value.length > 0)
const canVote = computed(() => roles.value.includes('owner') || roles.value.includes('administrator'))
const readOnly = computed(() => loaded.value && !canVote.value)

const problem = computed(() => (online.value || publicPhase.value === 'error' ? error.value : null))
const code = computed(() => {
  const value = (problem.value as { code?: unknown } | null)?.code
  return typeof value === 'string' ? value : undefined
})

function translated(suffix: string, fallback: string): string {
  if (code.value === undefined) return fallback
  const key = `errors.${code.value.toLowerCase()}.${suffix}`
  const label = t(key)
  return label === key ? fallback : label
}
const errorTitle = computed(() => translated('title', t('publicRequests.error.title')))
const errorWhy = computed(() => translated('detail', t('publicRequests.error.why')))

async function load(): Promise<void> {
  try {
    await store.loadPublic()
  } catch {
    // The store keeps the error, which the alert shows.
  }
}

async function change(row: { request: number; voted: boolean }): Promise<void> {
  try {
    if (row.voted) {
      await store.withdraw(row.request)
      withdrawn.add(row.request)
    } else {
      await store.vote(row.request)
      withdrawn.delete(row.request)
    }
  } catch {
    return
  }
  await load()
}

onMounted(() => {
  void rolesStore.load()
  void load()
})
</script>

<template>
  <div class="public-requests">
    <h1>{{ t('publicRequests.title') }}</h1>
    <p class="public-requests__subtitle">
      {{ t('publicRequests.subtitle') }}
    </p>

    <OfflineBanner />
    <p
      v-if="!online"
      class="public-requests__offline"
    >
      {{ t('publicRequests.offline') }}
    </p>

    <p
      v-if="readOnly"
      role="status"
    >
      {{ t('publicRequests.readOnly') }}
    </p>

    <ErrorMessage
      v-if="problem !== null"
      :title="errorTitle"
      :why="errorWhy"
      :action-label="t('publicRequests.error.retry')"
      :reference="code"
      :reference-label="t('publicRequests.error.reference')"
      @action="load"
    />

    <div
      v-if="showTable"
      class="public-requests__scroll"
      role="region"
      tabindex="0"
      :aria-label="t('publicRequests.title')"
    >
      <table :aria-busy="loading ? 'true' : undefined">
        <thead>
          <tr>
            <th scope="col">
              {{ t('publicRequests.column.request') }}
            </th>
            <th scope="col">
              {{ t('publicRequests.column.status') }}
            </th>
            <th scope="col">
              {{ t('publicRequests.column.votes') }}
            </th>
            <th scope="col" />
          </tr>
        </thead>
        <PlaceholderRows
          v-if="loading"
          :columns="4"
        />
        <tbody v-else>
          <tr
            v-for="row in rows"
            :key="row.request"
          >
            <td>{{ row.title }}</td>
            <td>
              <span
                :class="['public-requests__status', `public-requests__status--${row.status}`]"
                :data-status="row.status"
              >{{ t(`publicRequests.status.${row.status}`) }}</span>
              <span
                v-if="row.reason !== null"
                class="public-requests__reason"
              > {{ row.reason }}</span>
            </td>
            <td>
              <span>{{ row.votes }}</span>
              <span
                v-if="row.voted"
                class="public-requests__vote"
              > {{ t('publicRequests.vote.counted') }}</span>
              <span
                v-else-if="withdrawn.has(row.request)"
                class="public-requests__vote"
              > {{ t('publicRequests.vote.withdrawn') }}</span>
            </td>
            <td>
              <button
                v-if="canVote && row.status !== 'shipped'"
                type="button"
                :disabled="!online"
                @click="change(row)"
              >
                {{ row.voted ? t('publicRequests.action.withdraw') : t('publicRequests.action.vote') }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <EmptyState
      v-if="showEmpty"
      :title="t('publicRequests.empty')"
    />
  </div>
</template>

<style scoped>
.public-requests { display: flex; flex-direction: column; gap: var(--space-4); }
.public-requests p { margin: 0; }
.public-requests__subtitle, .public-requests__reason, .public-requests__vote { color: var(--color-text-muted); }
.public-requests__scroll { overflow-x: auto; border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 0 var(--cell-padding); height: var(--row-height); text-align: left; }
th { background: var(--color-surface-alt); font-size: 0.8125rem; text-transform: uppercase; color: var(--color-text-muted); }
tbody tr { border-top: 1px solid var(--color-border); }
.public-requests__status { display: inline-block; padding: 2px var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.8125rem; font-weight: 600; }
.public-requests__status--shipped { color: var(--color-success); }
.public-requests__status--planned { color: var(--color-warning); }
.public-requests__status--declined { color: var(--color-error); }
</style>
