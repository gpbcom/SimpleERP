<script setup lang="ts">
import CommitId from '../shared/CommitId.vue'

import { useWorkersText, type WorkersItem } from './types'

defineProps<{ item: WorkersItem; canAct: boolean; busy: boolean }>()
defineEmits<{ (event: 'stop-run'): void }>()

const t = useWorkersText()
</script>

<template>
  <header class="workers-header">
    <h1>{{ t('title') }}</h1>
    <dl class="workers-header__facts">
      <div>
        <dt>{{ t('header.run') }}</dt>
        <dd>{{ item.run }}</dd>
      </div>
      <div>
        <dt>{{ t('header.ticket') }}</dt>
        <dd>{{ item.ticket }}</dd>
      </div>
      <div>
        <dt>{{ t('header.startingCommit') }}</dt>
        <dd><CommitId :commit="item.starting_commit" /></dd>
      </div>
      <div>
        <dt>{{ t('header.contract') }}</dt>
        <dd>{{ t('header.contractValue', { version: item.contract.version, state: item.contract.state }) }}</dd>
      </div>
    </dl>
    <button
      v-if="canAct"
      type="button"
      :disabled="busy"
      @click="$emit('stop-run')"
    >
      {{ t('actions.stopTheRun') }}
    </button>
  </header>
</template>

<style scoped>
.workers-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
.workers-header h1 { margin: 0; }
.workers-header__facts { display: flex; flex-wrap: wrap; gap: var(--space-4); margin: 0; flex: 1; }
.workers-header__facts div { display: flex; gap: var(--space-2); }
dt { color: var(--color-text-muted); }
dd { margin: 0; }
</style>
