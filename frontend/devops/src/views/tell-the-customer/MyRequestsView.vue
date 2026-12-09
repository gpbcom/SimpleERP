<script setup lang="ts">
import { ApiProblemError } from '@simpleerp/api-client'
import { computed, inject, onMounted, ref } from 'vue'

import type { RequestStatus } from '@/api/requestStatus/requestStatusTypes'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FormField from '@/components/shared/FormField.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useRequestStatusStore } from '@/stores/requestStatus/requestStatus'
import { useRequestVoteStore } from '@/stores/requestVote/requestVote'

const PLACEHOLDER_COUNT = 3
const COMMENTABLE = ['received', 'studied', 'planned']
const TONES: Record<string, string> = {
  received: 'neutral',
  studied: 'neutral',
  planned: 'warning',
  shipped: 'success',
  declined: 'error',
}

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const store = useRequestStatusStore()
const votes = useRequestVoteStore()
const { online } = useConnection()
const voted = ref<number[]>([])
const failure = ref<unknown>(null)

function canComment(row: RequestStatus): boolean {
  return row.request !== null && COMMENTABLE.includes(row.status)
}

function canVote(row: RequestStatus): boolean {
  return row.request !== null && row.status === 'declined'
}

const rows = computed<RequestStatus[]>(() => store.page?.items ?? [])
const loading = computed(() => rows.value.length === 0 && (store.phase === 'idle' || store.phase === 'loading'))
const empty = computed(() => store.phase === 'empty' && rows.value.length === 0)
const shownError = computed(() => failure.value ?? (store.phase === 'error' ? store.error : null))
const errorCode = computed(() => (shownError.value instanceof ApiProblemError ? shownError.value.code : undefined))
const anyAction = computed(() => rows.value.some((row) => canComment(row) || canVote(row)))
const frozen = computed(() => !online.value || (rows.value.length > 0 && !anyAction.value))

function draftOf(row: RequestStatus): string {
  return row.request === null ? '' : (store.drafts[row.request] ?? '')
}

function setDraft(row: RequestStatus, value: string): void {
  if (row.request !== null) store.drafts = { ...store.drafts, [row.request]: value }
}

function sentOf(row: RequestStatus): string[] {
  return row.request === null ? [] : (store.comments[row.request] ?? []).map((comment) => comment.text)
}

async function load(): Promise<void> {
  failure.value = null
  try {
    await store.load()
  } catch {
    // The store holds the error and the view shows it.
  }
}

async function send(row: RequestStatus): Promise<void> {
  if (row.request === null) return
  failure.value = null
  try {
    await store.sendComment(row.request)
  } catch (caught) {
    failure.value = caught
  }
}

async function vote(row: RequestStatus): Promise<void> {
  if (row.request === null) return
  failure.value = null
  try {
    await votes.vote(row.request)
    voted.value = [...voted.value, row.request]
  } catch (caught) {
    failure.value = caught
  }
}

onMounted(() => {
  void load()
})
</script>

<template>
  <section class="my-requests">
    <h1>{{ t('myRequests.title') }}</h1>
    <p class="my-requests__read-only">
      {{ t('myRequests.readOnly') }}
    </p>
    <OfflineBanner
      v-if="!online"
      :title="t('myRequests.offline.banner')"
    />
    <button
      type="button"
      :disabled="frozen"
      @click="load"
    >
      {{ t('myRequests.refresh') }}
    </button>
    <ErrorMessage
      v-if="shownError"
      :title="t('myRequests.error.title')"
      :why="t('myRequests.error.why')"
      :action-label="t('myRequests.error.retry')"
      :reference="errorCode"
      :reference-label="t('myRequests.error.reference')"
      @action="load"
    />
    <div
      v-if="loading"
      class="my-requests__loading"
      role="status"
      :aria-label="t('myRequests.loading')"
    >
      <div
        v-for="index in PLACEHOLDER_COUNT"
        :key="index"
        class="my-requests__placeholder"
        data-placeholder-row
      />
    </div>
    <EmptyState
      v-else-if="empty"
      :title="t('myRequests.empty.title')"
      :message="t('myRequests.empty.message')"
    />
    <ul
      v-else
      class="my-requests__list"
    >
      <li
        v-for="row in rows"
        :key="row.reference"
        class="my-requests__row"
        :data-reference="row.reference"
      >
        <span :class="['my-requests__status', `my-requests__status--${TONES[row.status]}`]">{{
          t(`myRequests.status.${row.status}`)
        }}</span>
        <span
          v-if="row.request === null"
          class="my-requests__active"
        >{{ t('myRequests.active') }}</span>
        <p v-if="(row.status === 'planned' || row.status === 'shipped') && row.release">
          {{ t('myRequests.release', { release: row.release }) }}
        </p>
        <p v-if="row.status === 'declined' && row.reason">
          {{ row.reason }}
        </p>
        <button
          v-if="canVote(row)"
          type="button"
          :disabled="frozen || (row.request !== null && voted.includes(row.request))"
          @click="vote(row)"
        >
          {{ t('myRequests.vote') }}
        </button>
        <p
          v-for="(text, index) in sentOf(row)"
          :key="index"
          class="my-requests__sent"
        >
          {{ t('myRequests.comment.sent', { text }) }}
        </p>
        <template v-if="canComment(row)">
          <FormField
            :id="`comment-${row.reference}`"
            :label="t('myRequests.comment.label')"
          >
            <textarea
              :id="`comment-${row.reference}`"
              :value="draftOf(row)"
              :disabled="frozen"
              rows="2"
              @input="setDraft(row, ($event.target as HTMLTextAreaElement).value)"
            />
          </FormField>
          <button
            type="button"
            :disabled="frozen || draftOf(row).trim() === ''"
            @click="send(row)"
          >
            {{ t('myRequests.comment.send') }}
          </button>
        </template>
      </li>
    </ul>
  </section>
</template>

<style scoped>
.my-requests { display: flex; flex-direction: column; gap: var(--space-3); align-items: flex-start; }
.my-requests__read-only { margin: 0; color: var(--color-text-muted); }
.my-requests__list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-3); width: 100%; }
.my-requests__row { display: flex; flex-direction: column; gap: var(--space-2); align-items: flex-start; padding: var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.my-requests__row p { margin: 0; }
.my-requests__status { display: inline-block; padding: 2px var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.8125rem; font-weight: 600; }
.my-requests__status--neutral { color: var(--color-text-muted); }
.my-requests__status--success { color: var(--color-success); }
.my-requests__status--warning { color: var(--color-warning); }
.my-requests__status--error { color: var(--color-error); }
.my-requests__loading { display: flex; flex-direction: column; gap: var(--space-2); width: 100%; }
.my-requests__placeholder { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); }
</style>
