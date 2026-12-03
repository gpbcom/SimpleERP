<script setup lang="ts">
import { computed, inject } from 'vue'

import KpiStrip, { type KpiItem } from '@/components/shared/KpiStrip.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import type { TriageKpi } from '@/stores/triageList/triageList'

const props = defineProps<{ kpi: TriageKpi; busy: boolean }>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const items = computed<KpiItem[]>(() => [
  { id: 'count', label: t('triages.kpi.count'), value: props.kpi.count },
  { id: 'needs-attention', label: t('triages.kpi.needsAttention'), value: props.kpi.needsAttention },
])
</script>

<template>
  <KpiStrip
    :label="t('lists.kpi')"
    :items="items"
    :busy="busy"
  />
</template>
