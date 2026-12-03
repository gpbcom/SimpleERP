<script setup lang="ts">
import { computed, inject } from 'vue'

import type { Severity, Triage } from '@/api/triages/triagesTypes'
import SeveritySelect from '@/components/triage/SeveritySelect.vue'
import TriageBadges from '@/components/triage/TriageBadges.vue'
import { formatTarget } from '@/format/formatTarget'
import { formatTimeLeft } from '@/format/formatTimeLeft'
import { i18nKey } from '@/i18n/createDevopsI18n'

const NEXT_RELEASE_KEY = 'triageBoard.nextRelease'

const props = defineProps<{ triage: Triage; now: Date; disabled: boolean }>()
const emit = defineEmits<{
  (event: 'confirm', ticket: string): void
  (event: 'change-severity', ticket: string, severity: Severity): void
}>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
const locale = i18n?.locale ?? 'en'

const locked = computed(() => props.disabled || props.triage.state === 'resolved')
const acknowledgeBy = computed(() => formatTarget(props.triage.acknowledgeBy, 'acknowledge', props.now, locale))
const resolveBy = computed(() => {
  const text = formatTarget(props.triage.resolveBy, 'resolve', props.now, locale)
  return text === NEXT_RELEASE_KEY ? t(text) : text
})
const timeLeft = computed(
  () => formatTimeLeft(props.triage.resolveBy ?? props.triage.acknowledgeBy, props.now, locale) ?? '-',
)
const severityLabel = computed(() => `${t('triageBoard.changeSeverity')} #${props.triage.ticket}`)
const confirmLabel = computed(() => `${t('triageBoard.confirm')} #${props.triage.ticket}`)
</script>

<template>
  <tr
    class="triage-row"
    :class="{ 'triage-row--late': triage.state === 'late' }"
  >
    <td>#{{ triage.ticket }}</td>
    <td>{{ triage.title }}</td>
    <td>
      <SeveritySelect
        :model-value="triage.severity"
        :label="severityLabel"
        :disabled="locked"
        @change="(severity) => emit('change-severity', triage.ticket, severity)"
      />
    </td>
    <td>{{ triage.priority }}</td>
    <td>{{ acknowledgeBy }}</td>
    <td>{{ resolveBy }}</td>
    <td>
      <span class="triage-row__left">{{ timeLeft }}</span>
      <TriageBadges
        :state="triage.state"
        :flagged="triage.flagged"
      />
    </td>
    <td>
      <button
        type="button"
        :aria-label="confirmLabel"
        :disabled="locked"
        @click="emit('confirm', triage.ticket)"
      >
        {{ t('triageBoard.confirm') }}
      </button>
    </td>
  </tr>
</template>

<style scoped>
.triage-row td { padding: var(--space-2) var(--space-3); border-bottom: 1px solid var(--color-border); text-align: left; vertical-align: middle; }
.triage-row--late { background: var(--color-surface-alt); }
.triage-row__left { margin-right: var(--space-2); font-variant-numeric: tabular-nums; }
</style>
