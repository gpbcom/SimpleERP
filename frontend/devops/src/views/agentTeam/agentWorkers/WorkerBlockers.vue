<script setup lang="ts">
import { computed, ref } from 'vue'

import { useWorkersText, type Blocker, type Worker } from './types'

const props = defineProps<{ workers: Worker[] }>()

const t = useWorkersText()
const opened = ref<string[]>([])

const blockers = computed(() =>
  props.workers.flatMap((worker) =>
    worker.blockers.map((blocker, index) => ({ id: `${worker.role.name}:${index}`, role: worker.role.name, blocker })),
  ),
)

function toggle(id: string): void {
  opened.value = opened.value.includes(id) ? opened.value.filter((other) => other !== id) : [...opened.value, id]
}
function detailOf(blocker: Blocker): string {
  if (blocker.kind === 'failed_check') return blocker.check ?? ''
  return blocker.path ?? ''
}
</script>

<template>
  <section
    v-if="blockers.length > 0"
    :aria-label="t('blockers')"
  >
    <h2>{{ t('blockers') }}</h2>
    <ul class="worker-blockers">
      <li
        v-for="entry in blockers"
        :key="entry.id"
      >
        <span>{{ entry.role }}: {{ entry.blocker.message }}</span>
        <span v-if="entry.blocker.kind === 'failed_check'">
          <code>{{ entry.blocker.check }}</code>
          {{ t('exitCode', { code: entry.blocker.exit_code ?? 0 }) }}
        </span>
        <button
          type="button"
          :aria-expanded="opened.includes(entry.id)"
          @click="toggle(entry.id)"
        >
          {{ t('actions.open') }}
        </button>
        <p v-if="opened.includes(entry.id)">
          {{ t(`kinds.${entry.blocker.kind}`) }}: <code>{{ detailOf(entry.blocker) }}</code>
        </p>
      </li>
    </ul>
  </section>
</template>

<style scoped>
.worker-blockers { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-2); }
.worker-blockers li { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); }
.worker-blockers p { margin: 0; flex-basis: 100%; }
</style>
