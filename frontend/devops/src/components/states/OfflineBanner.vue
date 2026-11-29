<script setup lang="ts">
import { WifiOff } from 'lucide-vue-next'
import { inject } from 'vue'

import { useConnection } from '../../composables/useConnection'
import { i18nKey } from '../../i18n/createDevopsI18n'

const { online } = useConnection()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
</script>

<template>
  <div
    v-if="!online"
    class="offline-banner"
    role="status"
  >
    <WifiOff
      class="offline-banner__icon"
      :size="16"
      aria-hidden="true"
    />
    <span>{{ t('connection.lost') }}</span>
  </div>
</template>

<style scoped>
.offline-banner { display: flex; align-items: center; gap: var(--space-2); padding: var(--space-3) var(--space-4); border: 1px solid var(--color-warning); border-radius: var(--radius-field); background: var(--color-surface-alt); color: var(--color-warning); }
.offline-banner__icon { flex: none; }
</style>
