<script setup lang="ts" generic="R extends { readOnly: boolean }">
import { Lock } from 'lucide-vue-next'
import { computed, inject, onBeforeUnmount, onMounted, ref, shallowRef } from 'vue'

import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'

import { useOnline } from '@/network/useOnline'

const props = defineProps<{
  screenId: string
  titleKey: string
  load: () => Promise<R | null>
  emptyKey: string
  readOnlyKey: string
  isEmpty?: (record: R) => boolean
}>()

defineSlots<{
  default(slot: { record: R; offline: boolean }): unknown
  empty(slot: { record: R | null }): unknown
}>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
const { online } = useOnline()
const progress = useLoadProgress(1000)
const phase = ref<'loading' | 'error' | 'loaded'>('loading')
const record = shallowRef<R | null>(null)
let request = 0
let alive = true

const offline = computed(() => !online.value)
const empty = computed(
  () => phase.value === 'loaded' && (record.value === null || (props.isEmpty?.(record.value) ?? false)),
)
const state = computed(() => {
  if (offline.value) return 'offline'
  if (phase.value === 'error') return 'error'
  if (phase.value === 'loading') return 'loading'
  if (empty.value) return 'empty'
  return record.value?.readOnly ? 'read-only' : 'normal'
})
const showRecord = computed(() => phase.value === 'loaded' && record.value !== null && !empty.value)
const shown = computed(() => (showRecord.value && record.value !== null ? { record: record.value as R } : null))
const showReadOnly = computed(() => showRecord.value && record.value?.readOnly === true)

async function run(): Promise<void> {
  request += 1
  const mine = request
  phase.value = 'loading'
  progress.start()
  try {
    const loaded = await props.load()
    if (!alive || mine !== request) return
    record.value = loaded
    phase.value = 'loaded'
  } catch {
    if (!alive || mine !== request) return
    phase.value = 'error'
  } finally {
    if (alive && mine === request) progress.stop()
  }
}

onMounted(run)
onBeforeUnmount(() => {
  alive = false
  progress.stop()
})
</script>

<template>
  <section
    :data-testid="props.screenId"
    :data-screen-state="state"
    class="work-frame"
  >
    <h1 class="work-frame__title">
      {{ t(props.titleKey) }}
    </h1>
    <OfflineBanner
      v-if="offline"
      data-testid="offline-banner"
      :title="t('work.common.offlineTitle')"
      :message="t('work.common.offlineMessage')"
    />
    <div
      v-if="showReadOnly"
      class="work-frame__read-only"
      data-testid="read-only-banner"
    >
      <Lock
        :size="16"
        aria-hidden="true"
      />
      <span>{{ t(props.readOnlyKey) }}</span>
    </div>
    <template v-if="phase === 'loading'">
      <PlaceholderRows />
      <LoadProgress
        v-if="progress.slow.value"
        data-testid="loading-progress"
        :label="t('work.common.loading')"
      />
    </template>
    <ErrorMessage
      v-else-if="phase === 'error'"
      :title="t('work.common.errorTitle')"
      :why="t('work.common.errorWhy')"
      :action-label="t('work.common.retry')"
      @action="run"
    />
    <template v-else-if="empty">
      <p class="work-frame__empty">
        {{ t(props.emptyKey) }}
      </p>
      <slot
        name="empty"
        :record="record"
      />
    </template>
    <slot
      v-else-if="shown"
      :record="shown.record"
      :offline="offline"
    />
  </section>
</template>

<style scoped>
.work-frame { display: flex; flex-direction: column; gap: var(--space-4); }
.work-frame__title { margin: 0; font-size: 1.25rem; }
.work-frame__read-only { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3) var(--space-4); border-radius: var(--radius-field); border: 1px solid var(--color-primary); color: var(--color-primary); font-weight: 500; }
.work-frame__empty { margin: 0; color: var(--color-text-muted); }
</style>
