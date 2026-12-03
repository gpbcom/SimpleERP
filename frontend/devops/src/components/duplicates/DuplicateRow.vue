<script setup lang="ts">
import { computed, inject } from 'vue'

import type { DuplicateCandidate } from '@/api/duplicates/duplicatesTypes'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

const props = defineProps<{ candidate: DuplicateCandidate; enabled: boolean }>()
defineEmits<{ (event: 'link', ticket: string): void; (event: 'file'): void }>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

const percent = computed(() => `${Math.round(props.candidate.similarity * 100)}%`)
const stateLabel = computed(() => {
  const key = `userFeature.state.${props.candidate.state}`
  const label = t(key)
  return label === key ? props.candidate.state : label
})
</script>

<template>
  <tr class="duplicate-row">
    <td>
      <span class="duplicate-row__ticket">#{{ candidate.ticket }}</span>
      <span class="duplicate-row__title">{{ candidate.title }}</span>
      <span
        v-if="candidate.unsure"
        class="duplicate-row__unsure"
      >{{ t('duplicates.unsure') }}</span>
    </td>
    <td>{{ percent }}</td>
    <td>
      <StateBadge
        :label="stateLabel"
        tone="success"
      />
    </td>
    <td class="duplicate-row__actions">
      <span
        v-if="candidate.linked"
        class="duplicate-row__linked"
      >{{ t('duplicates.linked') }}</span>
      <button
        type="button"
        :disabled="!enabled"
        @click="$emit('link', candidate.ticket)"
      >
        {{ t('duplicates.link') }}
      </button>
      <button
        type="button"
        :disabled="!enabled"
        @click="$emit('file')"
      >
        {{ t('duplicates.file') }}
      </button>
    </td>
  </tr>
</template>

<style scoped>
.duplicate-row__ticket { margin-right: var(--space-2); font-weight: 600; }
.duplicate-row__unsure { display: block; font-size: 0.8125rem; color: var(--color-warning); }
.duplicate-row__linked { margin-right: var(--space-2); color: var(--color-success); font-weight: 600; }
.duplicate-row__actions { display: flex; align-items: center; gap: var(--space-2); }
</style>
