<script setup lang="ts">
import { computed, inject, ref, watch } from 'vue'

import type { AssistantCall, AssistantExample } from '@/api/requestsAssistant/requestsAssistantTypes'
import RequestStatusBadge from '@/components/requests/RequestStatusBadge.vue'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FormField from '@/components/shared/FormField.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import type { RequestState } from '@/requests/requestTypes'
import { useRequestsAssistantStore } from '@/stores/requestsAssistant/requestsAssistant'

interface StatusBadge {
  status: RequestState
  release: string | null
  reason: string | null
}

const STATES: string[] = ['received', 'studied', 'planned', 'shipped', 'declined']

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const store = useRequestsAssistantStore()
const { online } = useConnection()

const selected = ref<AssistantExample | null>(null)
const requestNumber = ref('')
const comment = ref('')
const lastCall = ref<AssistantCall | null>(null)
const lastText = ref('')
const answeredOffline = ref(0)

const needsRequest = computed(() => selected.value === null || selected.value.needsRequest)
const needsComment = computed(() => selected.value?.skill === 'request-comment-add')
const asking = computed(() => store.phase === 'asking')
const queued = computed(() => store.queue.length > 0 || store.phase === 'queued')
const lastMessage = computed(() => store.messages[store.messages.length - 1])
const refusal = computed(() => {
  const message = lastMessage.value
  if (store.phase === 'error') {
    return { title: t('requestsAssistant.error.title'), why: t('requestsAssistant.error.why') }
  }
  if (message?.role === 'assistant' && (message.state === 'rejected' || message.state === 'failed')) {
    return { title: message.text, why: t('requestsAssistant.error.why') }
  }
  return null
})
const canAsk = computed(() => selected.value !== null && !asking.value)

function callOf(example: AssistantExample): AssistantCall {
  const args: Record<string, unknown> = {}
  const number = requestNumber.value.trim()
  if (example.needsRequest && number !== '') args.request_id = number
  if (example.skill === 'request-comment-add') args.comment = comment.value.trim()
  return { skill: example.skill, arguments: args, confirmed: false }
}

async function run(example: AssistantExample): Promise<void> {
  const call = callOf(example)
  lastCall.value = call
  lastText.value = t(example.key)
  await store.ask(call, lastText.value)
}

async function choose(example: AssistantExample): Promise<void> {
  selected.value = example
  if (!example.needsRequest) await run(example)
}

async function ask(): Promise<void> {
  if (selected.value) await run(selected.value)
}

async function retry(): Promise<void> {
  const call = lastCall.value
  if (call) await store.ask(call, lastText.value)
}

function badgeOf(content: unknown): StatusBadge | null {
  if (typeof content !== 'object' || content === null) return null
  const record = content as Record<string, unknown>
  const status = record.status
  if (typeof status !== 'string' || !STATES.includes(status)) return null
  const reason = typeof record.reason === 'string' && record.reason.trim() !== '' ? record.reason : null
  if (status === 'declined' && reason === null) return null
  return { status: status as RequestState, release: typeof record.release === 'string' ? record.release : null, reason }
}

watch(online, async (now) => {
  if (!now) return
  const count = await store.flush()
  if (count > 0) answeredOffline.value = count
})
</script>

<template>
  <main class="assistant">
    <h1>{{ t('requestsAssistant.title') }}</h1>
    <p class="assistant__scope">
      {{ t('requestsAssistant.readOnly') }}
    </p>
    <OfflineBanner />
    <p
      v-if="!online"
      class="assistant__offline"
    >
      {{ t('tellCustomer.assistant.offline') }}
    </p>
    <p
      v-if="queued"
      class="assistant__queued"
    >
      {{ t('requestsAssistant.queued') }}
    </p>
    <div
      v-if="answeredOffline > 0"
      role="status"
      class="assistant__notice"
    >
      {{ t('requestsAssistant.answeredOffline', { count: answeredOffline }) }}
    </div>

    <section aria-labelledby="assistant-examples">
      <h2 id="assistant-examples">
        {{ t('requestsAssistant.examplesTitle') }}
      </h2>
      <div class="assistant__examples">
        <button
          v-for="example in store.examples"
          :key="example.skill"
          type="button"
          :aria-pressed="selected?.skill === example.skill"
          @click="choose(example)"
        >
          {{ t(example.key) }}
        </button>
      </div>
    </section>

    <form
      class="assistant__form"
      @submit.prevent="ask"
    >
      <FormField
        v-if="needsRequest"
        id="assistant-request"
        :label="t('requestsAssistant.request')"
      >
        <template #default="{ id }">
          <input
            :id="id"
            v-model="requestNumber"
            type="text"
            inputmode="numeric"
          >
        </template>
      </FormField>
      <FormField
        v-if="needsComment"
        id="assistant-comment"
        :label="t('requestsAssistant.comment')"
      >
        <template #default="{ id }">
          <textarea
            :id="id"
            v-model="comment"
            rows="3"
          />
        </template>
      </FormField>
      <button
        type="submit"
        :disabled="!canAsk"
      >
        {{ t('requestsAssistant.ask') }}
      </button>
    </form>

    <EmptyState
      v-if="store.messages.length === 0 && !asking"
      :title="t('requestsAssistant.examplesTitle')"
    />

    <div
      role="log"
      :aria-label="t('requestsAssistant.conversation')"
      class="assistant__log"
    >
      <div
        v-for="(message, index) in store.messages"
        :key="index"
        :class="['assistant__message', `assistant__message--${message.role}`]"
      >
        <p>{{ message.text }}</p>
        <template v-if="message.role === 'assistant' && message.state === 'completed'">
          <RequestStatusBadge
            v-if="badgeOf(message.outcome?.content)"
            v-bind="badgeOf(message.outcome?.content) as StatusBadge"
          />
        </template>
      </div>
      <div
        v-if="asking"
        class="assistant__loading"
        aria-busy="true"
        :aria-label="t('requestsAssistant.loading')"
      >
        <div
          v-for="row in 3"
          :key="row"
          class="assistant__placeholder"
          data-placeholder-row
          data-testid="placeholder-row"
        />
      </div>
    </div>

    <div
      v-if="store.phase === 'confirming'"
      class="assistant__confirm"
    >
      <p>{{ t('requestsAssistant.confirmPrompt') }}</p>
      <button
        type="button"
        @click="store.confirm()"
      >
        {{ t('requestsAssistant.confirm') }}
      </button>
      <button
        type="button"
        @click="store.cancel()"
      >
        {{ t('requestsAssistant.cancel') }}
      </button>
    </div>

    <ErrorMessage
      v-if="refusal"
      :title="refusal.title"
      :why="refusal.why"
      :action-label="t('requestsAssistant.retry')"
      @action="retry"
    />
  </main>
</template>

<style scoped>
.assistant { display: flex; flex-direction: column; gap: var(--space-4); max-width: 48rem; }
.assistant__scope { margin: 0; color: var(--color-text-muted); }
.assistant__examples { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.assistant__form { display: flex; flex-direction: column; gap: var(--space-3); align-items: flex-start; }
.assistant__log { display: flex; flex-direction: column; gap: var(--space-2); }
.assistant__message { padding: var(--space-3); border-radius: var(--radius-panel); background: var(--color-surface-alt); }
.assistant__message--user { align-self: flex-end; }
.assistant__message p { margin: 0 0 var(--space-1); }
.assistant__confirm { display: flex; align-items: center; gap: var(--space-2); }
.assistant__notice, .assistant__offline, .assistant__queued { margin: 0; color: var(--color-warning); }
.assistant__loading { display: flex; flex-direction: column; gap: var(--space-2); }
.assistant__placeholder { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); animation: pulse 1.2s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) { .assistant__placeholder { animation: none; } }
</style>
