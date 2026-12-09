<script setup lang="ts">
import { computed, inject, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'

import type { RequestNotice } from '@/api/requestStatus/requestStatusTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import { useRequestStatusStore } from '@/stores/requestStatus/requestStatus'

type Phase = 'loading' | 'ready' | 'error'

const RATINGS = [1, 2, 3, 4, 5]
const OWNER = 'owner'

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const route = useRoute()
const store = useRequestStatusStore()
const roles = useCurrentRolesStore()
const { online } = useConnection()
const { slow, start, stop } = useLoadProgress(1000)

const phase = ref<Phase>('loading')
const loadFailure = ref<unknown>(null)
const rateFailure = ref<unknown>(null)
const chosen = ref<number | null>(null)
const saving = ref(false)
const saved = ref(false)

const request = computed<number | null>(() => {
  const value = route.params.request
  const number = typeof value === 'string' && value !== '' ? Number(value) : Number.NaN
  return Number.isInteger(number) ? number : null
})

const notice = computed<RequestNotice | null>(() => {
  const found = store.notices
    .filter((candidate) => candidate.kind === 'shipped' && candidate.request === request.value)
    .sort((left, right) => right.createdAt.localeCompare(left.createdAt))
  return found[0] ?? null
})

const canRate = computed(() => notice.value !== null && notice.value.reporter !== null && roles.roles.includes(OWNER))

const reference = computed<string | undefined>(() => {
  const failure = rateFailure.value ?? loadFailure.value
  const code = (failure as { code?: unknown } | null)?.code
  return typeof code === 'string' ? code : undefined
})
const showError = computed(() => phase.value === 'error' || rateFailure.value !== null)

async function load(): Promise<void> {
  phase.value = 'loading'
  loadFailure.value = null
  start()
  try {
    await Promise.all([roles.load(), store.loadNotices()])
    phase.value = 'ready'
  } catch (failure) {
    loadFailure.value = failure
    phase.value = 'error'
  } finally {
    stop()
  }
}

async function save(): Promise<void> {
  if (request.value === null || chosen.value === null || !online.value) return
  saving.value = true
  saved.value = false
  rateFailure.value = null
  try {
    await store.rate(request.value, chosen.value)
    saved.value = true
  } catch (failure) {
    rateFailure.value = failure
  } finally {
    saving.value = false
  }
}

function retry(): void {
  rateFailure.value = null
  if (phase.value === 'error') void load()
}

onMounted(load)
watch(request, load)
</script>

<template>
  <div class="shipped">
    <h1>{{ t('shipped.title') }}</h1>

    <OfflineBanner />
    <p
      v-if="!online"
      class="shipped__muted"
    >
      {{ t('shipped.offline') }}
    </p>
    <p class="shipped__muted">
      {{ t('shipped.readOnly') }}
    </p>

    <LoadProgress
      v-if="phase === 'loading' && slow"
      :label="t('shipped.loading')"
    />

    <ErrorMessage
      v-if="showError"
      :title="t('shipped.error.title')"
      :why="t('shipped.error.why')"
      :action-label="t('shipped.error.retry')"
      :reference="reference"
      :reference-label="t('shipped.error.reference')"
      @action="retry"
    />

    <div
      v-if="phase === 'loading'"
      class="shipped__placeholders"
      aria-busy="true"
    >
      <div
        v-for="index in 3"
        :key="index"
        class="shipped__placeholder"
        data-placeholder-row
        aria-hidden="true"
      />
    </div>

    <template v-else-if="phase === 'ready'">
      <section
        v-if="notice"
        class="shipped__notice"
        :data-notice="notice.request"
      >
        <p>
          <span
            class="shipped__status"
            :data-status="notice.status"
          >{{ t(`shipped.status.${notice.status}`) }}</span>
        </p>
        <p>{{ notice.text }}</p>
        <p class="shipped__muted">
          {{ t('shipped.release', { release: notice.release ?? '' }) }}
        </p>
        <p
          v-if="notice.aiDisclosed"
          class="shipped__muted"
        >
          {{ t('shipped.aiDisclosed') }}
        </p>
      </section>
      <p
        v-else
        class="shipped__muted"
      >
        {{ t('shipped.notFound') }}
      </p>

      <form
        v-if="canRate"
        class="shipped__rating"
        @submit.prevent="save"
      >
        <fieldset
          role="radiogroup"
          :disabled="!online"
        >
          <legend>{{ t('shipped.rating.label') }}</legend>
          <label
            v-for="value in RATINGS"
            :key="value"
          >
            <input
              v-model="chosen"
              type="radio"
              name="rating"
              :value="value"
            >
            {{ value }}
          </label>
        </fieldset>
        <button
          type="submit"
          :disabled="!online || saving || chosen === null"
        >
          {{ t('shipped.rating.save') }}
        </button>
        <p
          v-if="saved"
          role="status"
        >
          {{ t('shipped.rating.saved') }}
        </p>
      </form>
    </template>
  </div>
</template>

<style scoped>
.shipped { display: flex; flex-direction: column; gap: var(--space-3); }
.shipped h1 { margin: 0; font-size: 1.5rem; }
.shipped p { margin: 0; }
.shipped__muted { color: var(--color-text-muted); }
.shipped__notice { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); background: var(--color-surface); }
.shipped__status { display: inline-block; padding: 2px var(--space-2); border: 1px solid currentcolor; border-radius: var(--radius-badge); font-size: 0.8125rem; font-weight: 600; }
.shipped__placeholders { display: flex; flex-direction: column; gap: var(--space-2); }
.shipped__placeholder { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); }
.shipped__rating { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.shipped__rating fieldset { display: flex; gap: var(--space-3); border: 0; padding: 0; margin: 0; }
</style>
