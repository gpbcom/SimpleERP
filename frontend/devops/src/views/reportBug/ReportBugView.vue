<script setup lang="ts">
import { computed, inject, nextTick, ref, watch } from 'vue'

import { createIntakeClient } from '@/api/intake/intakeClient'
import { IntakeError } from '@/api/intake/intakeError'
import type { IntakeInput, IntakeReceipt, RequestItem, ScreenshotInput } from '@/api/intake/intakeTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FormField from '@/components/shared/FormField.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'
import { useOnline } from '@/network/useOnline'

import ScreenshotMasker, { type MaskerChange } from './ScreenshotMasker.vue'

interface Failure {
  title: string
  why: string
  action: string
  reference: string
  retry: boolean
}

const NEXT_STATES: Record<string, string[]> = {
  reported: ['confirmed', 'closed'],
  confirmed: ['fixed'],
  fixed: ['disclosed'],
  closed: [],
}
const COMPANY = 'SimpleERP console'
const REPORTER = 'console user'

type SentRequest = RequestItem & { case_state?: string | null }

const props = defineProps<{ id?: string }>()

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const client = createIntakeClient({ baseUrl: '', retryDelayMs: 400 })
const { online } = useOnline()
const progress = useLoadProgress(1000)

const submissionId = globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(16).slice(2)}`
const text = ref('')
const security = ref(false)
const screenshot = ref<ScreenshotInput | null>(null)
const maskPending = ref(false)
const sending = ref(false)
const failure = ref<Failure | null>(null)
const receipt = ref<{ reference: string; private: boolean } | null>(null)
const loading = ref(false)
const loadFailure = ref<Failure | null>(null)
const record = ref<SentRequest | null>(null)
const dialog = ref<HTMLElement | null>(null)

const readOnly = computed(() => props.id !== undefined)
const caseState = computed(() => record.value?.case_state ?? null)
const nextStates = computed(() => (caseState.value ? (NEXT_STATES[caseState.value] ?? []) : []))
const canSend = computed(
  () =>
    !readOnly.value &&
    online.value &&
    text.value.trim() !== '' &&
    !sending.value &&
    !maskPending.value &&
    receipt.value === null,
)

function failureOf(error: unknown): Failure {
  const known = error instanceof IntakeError ? error : null
  let code = 'DEVOPS-INTAKE-01'
  if (known?.kind === 'refused') code = known.problem?.code ?? 'DEVOPS-REQUEST-01'
  else if (known?.status === 502) code = 'DEVOPS-INTAKE-02'
  const base = `intake.errors.${code.toLowerCase().replace(/-/g, '_')}`
  const key = t(`${base}.title`) === `${base}.title` ? 'intake.errors.generic' : base
  return {
    title: t(`${key}.title`),
    why: t(`${key}.why`),
    action: t(`${key}.action`),
    reference: code,
    retry: known?.kind !== 'refused',
  }
}

function onMasker(change: MaskerChange): void {
  screenshot.value = change.screenshot
  maskPending.value = change.pending
}

async function isPrivate(result: IntakeReceipt): Promise<boolean> {
  if (security.value) return true
  if (result.private !== undefined) return result.private
  try {
    return (await client.getRequest(result.reference)).private
  } catch {
    return false
  }
}

async function load(reference: string): Promise<void> {
  loading.value = true
  loadFailure.value = null
  progress.start()
  try {
    const found = await client.getRequest(reference)
    record.value = found
    text.value = found.text ?? ''
  } catch (error) {
    loadFailure.value = failureOf(error)
  } finally {
    progress.stop()
    loading.value = false
  }
}

async function send(): Promise<void> {
  if (!canSend.value) return
  sending.value = true
  failure.value = null
  const input: IntakeInput = {
    submissionId,
    company: COMPANY,
    reporter: REPORTER,
    text: text.value.trim(),
    security: security.value,
    ...(screenshot.value ? { screenshot: screenshot.value } : {}),
  }
  try {
    const result = await client.sendBugReport(input)
    receipt.value = { reference: result.reference, private: await isPrivate(result) }
  } catch (error) {
    failure.value = failureOf(error)
    await nextTick()
    dialog.value?.focus()
  } finally {
    sending.value = false
  }
}

async function onAction(): Promise<void> {
  const retry = failure.value?.retry ?? false
  failure.value = null
  if (retry) await send()
}

watch(
  () => props.id,
  (reference) => {
    if (reference !== undefined) void load(reference)
  },
  { immediate: true },
)
</script>

<template>
  <div class="intake">
    <h1>{{ t('intake.bug.title') }}</h1>

    <OfflineBanner
      v-if="!online"
      :title="t('intake.common.offlineTitle')"
      :message="t('intake.common.offlineMessage')"
    />

    <template v-if="loading">
      <PlaceholderRows />
      <template v-if="progress.slow.value">
        <p
          role="status"
          class="intake__note"
        >
          {{ t('intake.bug.loading') }}
        </p>
        <LoadProgress :label="t('intake.bug.loading')" />
      </template>
    </template>

    <ErrorMessage
      v-else-if="loadFailure"
      :title="t('intake.bug.loadFailed')"
      :why="loadFailure.why"
      :action-label="t('intake.common.retry')"
      :reference="loadFailure.reference"
      :reference-label="t('intake.common.supportReference')"
      @action="props.id && load(props.id)"
    />

    <div
      v-else-if="receipt"
      role="status"
      class="intake__received"
    >
      <p>{{ t('intake.bug.received') }}</p>
      <p v-if="receipt.private">
        {{ t('intake.common.privateSent') }}
      </p>
      <p>{{ t('intake.common.reference') }} <code>{{ receipt.reference }}</code></p>
    </div>

    <form
      v-else
      class="intake__form"
      @submit.prevent="send"
    >
      <FormField
        id="bug-description"
        :label="t('intake.bug.describe')"
        :help="t('intake.bug.describeHelp')"
        :required="!readOnly"
        :required-mark="t('intake.common.required')"
      >
        <template #default="{ id: fieldId, describedby }">
          <textarea
            :id="fieldId"
            v-model="text"
            rows="6"
            :readonly="readOnly"
            :aria-describedby="describedby"
          />
        </template>
      </FormField>

      <p
        v-if="readOnly && text"
        class="intake__note"
      >
        {{ text }}
      </p>

      <ScreenshotMasker
        v-if="!readOnly"
        @change="onMasker"
      />

      <label
        v-if="!readOnly"
        class="intake__check"
      >
        <input
          v-model="security"
          type="checkbox"
        >
        <span>{{ t('intake.bug.security') }}</span>
      </label>
      <p
        v-if="!readOnly"
        class="intake__note"
      >
        {{ t('intake.bug.securityHelp') }}
      </p>

      <p
        v-if="readOnly && caseState === 'closed'"
        class="intake__note"
      >
        {{ t('intake.case.closedBefore') }}<strong>{{ t('intake.case.closedName') }}</strong>{{ t('intake.case.closedAfter') }}
      </p>
      <p
        v-else-if="readOnly"
        class="intake__note"
      >
        {{ t('intake.common.readOnly') }}
      </p>
      <p
        v-if="readOnly && record?.private"
        class="intake__note"
      >
        {{ t('intake.common.privateSent') }}
      </p>

      <div>
        <button
          type="submit"
          class="intake__send"
          :disabled="!canSend"
        >
          {{ t('intake.common.send') }}
        </button>
      </div>
    </form>

    <section
      v-if="caseState && caseState !== 'closed'"
      class="intake__panel"
      aria-labelledby="bug-case-title"
    >
      <h2 id="bug-case-title">
        {{ t('intake.case.title') }}
      </h2>
      <StateBadge :label="t(`intake.case.state.${caseState}`)" />
      <p v-if="nextStates.length > 0">
        <span>{{ t('intake.case.next') }}</span>
      </p>
      <ul
        v-if="nextStates.length > 0"
        class="intake__next"
      >
        <li
          v-for="next in nextStates"
          :key="next"
        >
          <button
            type="button"
            disabled
          >
            {{ t(`intake.case.state.${next}`) }}
          </button>
        </li>
      </ul>
    </section>
    <section
      v-else-if="caseState === 'closed'"
      class="intake__panel"
      :aria-label="t('intake.case.title')"
    >
      <StateBadge :label="t('intake.case.state.closed')" />
    </section>

    <section
      class="intake__panel"
      aria-labelledby="bug-record-title"
    >
      <h2 id="bug-record-title">
        {{ t('intake.record.heading') }}
      </h2>
      <StateBadge
        :label="t('intake.record.active')"
        tone="success"
      />
      <p>{{ t('intake.record.starts') }}</p>
      <p>{{ t('intake.record.noOther') }}</p>
    </section>

    <div
      v-if="failure"
      class="intake__overlay"
    >
      <div
        ref="dialog"
        class="intake__dialog"
        role="alertdialog"
        aria-modal="true"
        aria-labelledby="bug-dialog-title"
        tabindex="-1"
      >
        <h2 id="bug-dialog-title">
          {{ t('intake.bug.dialogHeading') }}
        </h2>
        <ErrorMessage
          :title="failure.title"
          :why="failure.why"
          :action-label="failure.action"
          :reference="failure.reference"
          :reference-label="t('intake.common.supportReference')"
          @action="onAction"
        />
        <button
          type="button"
          @click="failure = null"
        >
          {{ t('intake.common.cancel') }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.intake { display: flex; flex-direction: column; gap: var(--space-4); max-width: 48rem; }
.intake h1, .intake h2 { margin: 0; }
.intake__form { display: flex; flex-direction: column; gap: var(--space-4); }
.intake__form textarea { width: 100%; box-sizing: border-box; padding: var(--space-2); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); background: var(--color-surface); color: var(--color-text); font: inherit; }
.intake__check { display: flex; align-items: center; gap: var(--space-2); font-weight: 600; }
.intake__note { margin: 0; color: var(--color-text-muted); }
.intake__received { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-success); border-radius: var(--radius-panel); }
.intake__received p { margin: 0; }
.intake__panel { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); background: var(--color-surface-alt); }
.intake__panel p { margin: 0; }
.intake__next { display: flex; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.intake__send { padding: var(--space-2) var(--space-5); border: 0; border-radius: var(--radius-field); background: var(--color-primary); color: var(--color-surface); font: inherit; font-weight: 600; cursor: pointer; }
.intake__send:disabled { background: var(--color-border-strong); cursor: not-allowed; }
.intake__overlay { position: fixed; inset: 0; z-index: 20; display: flex; align-items: center; justify-content: center; padding: var(--space-4); background: rgb(0 0 0 / 50%); }
.intake__dialog { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-3); width: min(32rem, 100%); padding: var(--space-5); border-radius: var(--radius-panel); background: var(--color-surface); color: var(--color-text); }
</style>
