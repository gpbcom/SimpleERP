<script setup lang="ts">
import { computed, inject } from 'vue'

import type { TriageState } from '@/api/triages/triagesTypes'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

type Tone = 'neutral' | 'success' | 'warning' | 'error'

const TONES: Record<TriageState, Tone> = {
  triaged: 'neutral',
  acknowledged: 'success',
  late: 'error',
  resolved: 'neutral',
}

const props = defineProps<{ state: TriageState; flagged: boolean }>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

const tone = computed<Tone>(() => TONES[props.state])
</script>

<template>
  <span class="triage-badges">
    <StateBadge
      :label="t(`triage.state.${state}`)"
      :tone="tone"
    />
    <StateBadge
      v-if="flagged"
      :label="t('triage.flagged')"
      tone="warning"
    />
  </span>
</template>

<style scoped>
.triage-badges { display: inline-flex; flex-wrap: wrap; gap: var(--space-1); }
</style>
