<script setup lang="ts">
import { computed, inject } from 'vue'

import { i18nKey } from '@/i18n/createDevopsI18n'

const props = defineProps<{ text: string; masked: boolean }>()
const i18n = inject(i18nKey)
const label = computed(() => (i18n ? i18n.t('work.common.masked') : 'Masked text'))
</script>

<template>
  <span
    v-if="props.masked"
    class="masked-text"
    data-masked="true"
    role="text"
    :aria-label="label"
  >{{ props.text }}</span>
  <span v-else>{{ props.text }}</span>
</template>

<style scoped>
.masked-text { font-family: ui-monospace, monospace; color: var(--color-text-muted); }
</style>
