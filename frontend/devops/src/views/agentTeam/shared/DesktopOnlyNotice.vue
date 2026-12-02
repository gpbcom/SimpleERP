<script setup lang="ts">
import { onScopeDispose, ref } from 'vue'

import { useSharedText } from './useScreenState'

const t = useSharedText()
const narrow = ref(false)

if (typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
  const query = window.matchMedia('(max-width: 767px)')
  narrow.value = query.matches
  const update = (event: MediaQueryListEvent): void => {
    narrow.value = event.matches
  }
  query.addEventListener('change', update)
  onScopeDispose(() => query.removeEventListener('change', update))
}
</script>

<template>
  <div
    v-if="narrow"
    class="desktop-only-notice"
    role="status"
  >
    <strong>{{ t('desktopOnly') }}</strong>
    <p>{{ t('desktopOnlyWhy') }}</p>
  </div>
  <slot v-else />
</template>

<style scoped>
.desktop-only-notice { padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-field); }
</style>
