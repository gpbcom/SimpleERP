<script setup lang="ts">
import { computed, inject } from 'vue'

import { i18nKey } from '@/i18n/createDevopsI18n'
import { plainStatus } from '@/requests/plainStatus'
import type { RequestState } from '@/requests/requestTypes'

const props = withDefaults(defineProps<{ status: RequestState; release?: string | null; reason?: string | null }>(), {
  release: null,
  reason: null,
})
const i18n = inject(i18nKey)
const TONES: Record<RequestState, string> = {
  received: 'neutral',
  studied: 'neutral',
  planned: 'warning',
  shipped: 'success',
  declined: 'error',
}
const text = computed(() => {
  const detail = props.status === 'declined' ? props.reason : props.release
  const { key, params } = plainStatus(props.status, detail)
  return i18n ? i18n.t(key, params) : key
})
</script>

<template>
  <span
    :class="['request-status', `request-status--${TONES[status]}`]"
    data-testid="request-status"
    :data-status="status"
  >{{ text }}</span>
</template>

<style scoped>
.request-status { display: inline-block; padding: 2px var(--space-2); border-radius: var(--radius-badge); border: 1px solid currentcolor; font-size: 0.8125rem; font-weight: 600; }
.request-status--neutral { color: var(--color-text-muted); }
.request-status--success { color: var(--color-success); }
.request-status--warning { color: var(--color-warning); }
.request-status--error { color: var(--color-error); }
</style>
