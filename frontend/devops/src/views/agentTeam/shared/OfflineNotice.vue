<script setup lang="ts">
import { onScopeDispose, ref } from 'vue'

import { useSharedText } from './useScreenState'

const props = defineProps<{ reload: () => void }>()
const t = useSharedText()
const online = ref(navigator.onLine)

const onOnline = (): void => {
  online.value = true
  props.reload()
}
const onOffline = (): void => {
  online.value = false
}
window.addEventListener('online', onOnline)
window.addEventListener('offline', onOffline)
onScopeDispose(() => {
  window.removeEventListener('online', onOnline)
  window.removeEventListener('offline', onOffline)
})
</script>

<template>
  <div
    v-if="!online"
    class="offline-notice"
    role="status"
  >
    <strong>{{ t('offline') }}</strong>
    <p>{{ t('offlineWhy') }}</p>
  </div>
  <slot v-else />
</template>

<style scoped>
.offline-notice { padding: var(--space-4); border: 1px solid var(--color-warning); border-radius: var(--radius-field); background: var(--color-surface-alt); }
</style>
